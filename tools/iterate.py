"""Rerun what an edit touches, and nothing else.

    python -m tools.iterate <paper-checkout> [options]

Steps, in order:
  1. Lists the files that changed in this repository and in the paper checkout: `git diff`
     against a base ref (default HEAD) plus untracked files.
  2. If a model under estimates/ changed, regenerates resources.json and docs/CIRCUIT_STATUS.md
     (`python -m estimates --resources --status`, then `python -m estimates --status`).
  3. Assembles a scratch tree in the layout of sync_paper.sh: the paper copied in, paper_tools/
     as scripts/, estimates/ as scripts/estimates/.
  4. Reruns the figure scripts of paper_tools/ whose inputs changed. The inputs of a script are
     the script, the local modules it imports, the estimates modules it imports (and what those
     import), and the files under applications/ it names. The figures are written into the
     scratch tree and compared with the paper's Figures/, PDFs without their dates. With
     --write-figures the ones that differ are copied into the paper's Figures/.
  5. Runs the tests the changes reach (see `select_tests`), with pytest-xdist on up to four
     workers, under nice and OMP_NUM_THREADS=2. Then verify_table.py when the table or a model
     changed, `python -m qac.stale` when a circuit or a model changed, qac/tests when qac/
     changed and tools/ tests when tools/ changed.
  6. With --build, builds the paper in the scratch tree (pdflatex, biber, pdflatex twice) while
     the tests run, reports pages and undefined references, and copies main.pdf into the paper
     checkout.
  7. Prints a summary.

Options
    --base REF          base of the diff in this repository (default HEAD)
    --paper-base REF    base of the diff in the paper checkout (default HEAD)
    --full              run every test of estimates/ (and verify_table.py), whatever changed
    --write-figures     copy changed figures into <paper>/Figures/
    --build             build the paper (see 6)
    --workers N         pytest-xdist workers (default min(4, CPUs)), 0 for a serial run
    --keep-tree         keep the scratch tree and print its path
    --dry-run           list what would run and stop

Nothing is written into the paper checkout without --write-figures or --build.
"""

from __future__ import annotations

import argparse
import ast
import concurrent.futures
import functools
import hashlib
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
EST = REPO / "estimates"
TOOLS = REPO / "paper_tools"
TABLE_TESTS = ("test_table.py", "test_results_table.py")
TABLE_TEX = ("main-overview.tex", "table_standalone.tex")
# Files of estimates/ whose change reaches every test of the package.
EVERYTHING = {"estimates/common.py", "estimates/groups.py", "estimates/__init__.py", "estimates/__main__.py",
              "estimates/tests/conftest.py"}
LATEX_JUNK = ("*.aux", "*.log", "*.bcf", "*.run.xml", "*.toc", "*.out", "*.blg")


# ------------------------------------------------------------------ what changed

def changed_files(repo: Path, base: str) -> list[str]:
    """Paths relative to `repo` that differ from `base`, committed or not, and untracked files."""
    def git(*args):
        return subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, check=True).stdout
    files = set(git("diff", "--name-only", base).split()) | set(git("ls-files", "--others", "--exclude-standard").split())
    return sorted(files)


# ------------------------------------------------------------------ who imports what

_LOCAL_NAMES = ("load", "available", "TEX", "CHAPTERS")   # a file that uses one of these reads every model
_APPS = re.compile(r"applications/[\w./-]+")


@functools.lru_cache(maxsize=None)
def model_names() -> set[str]:
    return {p.stem for p in EST.glob("*.py")}


@functools.lru_cache(maxsize=None)
def estimates_imports(text: str, inside_package: bool = False) -> set[str]:
    """The modules of estimates/ a Python file imports, read from its syntax tree. A file that
    loads chapters by number or reads the package's chapter tables depends on every model."""
    names = model_names()
    found: set[str] = set()
    for node in ast.walk(ast.parse(text)):
        if isinstance(node, ast.Import):
            found |= {a.name.split(".")[1] for a in node.names if a.name.startswith("estimates.")}
        elif isinstance(node, ast.ImportFrom):
            package = node.module == "estimates" or (inside_package and node.level == 1 and node.module is None)
            if package:
                found |= {a.name for a in node.names}
            elif node.module and node.module.startswith("estimates."):
                found.add(node.module.split(".")[1])
            elif inside_package and node.level == 1 and node.module:
                found.add(node.module.split(".")[0])
        elif isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name) and node.value.id == "estimates":
            found.add(node.attr)
            if node.attr == "load":
                found.discard("load")          # estimates.load(<chapter>) is read below
    for node in ast.walk(ast.parse(text)):
        func = node.func if isinstance(node, ast.Call) else None
        if isinstance(func, ast.Attribute) and isinstance(func.value, ast.Name) and func.value.id == "estimates" \
                and func.attr == "load":
            arg = node.args[0] if node.args else None
            if isinstance(arg, ast.Constant) and arg.value in chapters():
                found |= {"__init__", chapters()[arg.value]}
            else:
                found.add("load")
    if found & set(_LOCAL_NAMES):
        found |= names
    return found & names


@functools.lru_cache(maxsize=None)
def chapters() -> dict[int, str]:
    """estimates.CHAPTERS, read from estimates/__init__.py without importing the package."""
    tree = ast.parse((EST / "__init__.py").read_text(encoding="utf-8"))
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(getattr(t, "id", None) == "CHAPTERS" for t in node.targets):
            return ast.literal_eval(node.value)
    return {}


def named_paths(text: str) -> set[str]:
    """Paths under applications/ that a Python file names in its string constants."""
    return {m.rstrip(".") for node in ast.walk(ast.parse(text)) if isinstance(node, ast.Constant)
            and isinstance(node.value, str) for m in _APPS.findall(node.value)}


@functools.lru_cache(maxsize=None)
def model_closure() -> dict[str, set[str]]:
    """{module of estimates/: the modules it imports, directly or not, itself included}."""
    direct = {name: estimates_imports((EST / f"{name}.py").read_text(encoding="utf-8"), inside_package=True)
              for name in model_names()}
    closure = {}
    for name in direct:
        seen, todo = {name}, [name]
        while todo:
            for dep in direct[todo.pop()]:
                if dep not in seen:
                    seen.add(dep)
                    todo.append(dep)
        closure[name] = seen
    return closure


def test_files() -> dict[str, Path]:
    """{name of a test file in the tree's estimates/tests/: its source in this repository}."""
    files = {p.name: p for p in sorted((EST / "tests").glob("test_*.py"))}
    files.update({name: TOOLS / name for name in TABLE_TESTS})
    return files


def select_tests(repo_changes: list[str], paper_changes: list[str]) -> tuple[set[str], list[str]]:
    """(test files of the tree to run, why), for the changes of both repositories.

    estimates/common.py, groups.py, __init__.py, __main__.py, tests/conftest.py   every test
    estimates/<module>.py        the tests that import it or a module that imports it
    estimates/tests/<test>.py, paper_tools/test_table.py, test_results_table.py  that file
    resources.json, docs/        the tests that read them
    applications/<dir>/...       the tests that name that directory
    <paper>/applications/<x>.tex the tests that name that file
    <paper>/main-overview.tex, table_standalone.tex   test_table.py, test_results_table.py
                                 and the tests that name the file
    <paper>/main.tex             the tests that name it
    """
    tests = test_files()
    sources = {name: path.read_text(encoding="utf-8") for name, path in tests.items()}
    closure = model_closure()
    imports = {name: set().union(set(), *(closure[m] for m in estimates_imports(text))) for name, text in sources.items()}
    chosen, why = set(), []

    def add(names, reason):
        names = set(names) - chosen
        if names:
            chosen.update(names)
            why.append(f"{reason}: {', '.join(sorted(names))}")

    for path in repo_changes:
        if path in EVERYTHING:
            add(tests, path)
        elif path.startswith("estimates/tests/") and Path(path).name in tests:
            add([Path(path).name], path)
        elif path.startswith("estimates/") and path.endswith(".py") and Path(path).stem in closure:
            add([t for t, deps in imports.items() if Path(path).stem in deps], path)
        elif path.startswith("paper_tools/") and Path(path).name in TABLE_TESTS:
            add([Path(path).name], path)
        elif path == "resources.json" or path.startswith("docs/"):
            add([t for t, text in sources.items() if Path(path).name in text], path)
        elif path.startswith("applications/"):
            top = "/".join(path.split("/")[:2])
            add([t for t, text in sources.items() if path.split("/")[1] in text or top in text], path)
    for path in paper_changes:
        name = Path(path).name
        if name in TABLE_TEX:
            add(TABLE_TESTS, path)
        if name.endswith(".tex"):
            add([t for t, text in sources.items() if name in text], path)
    return chosen, why


def circuit_tests(repo_changes: list[str]) -> list[str]:
    dirs = sorted({"/".join(p.split("/")[:2]) for p in repo_changes if p.startswith("circuits/") and p.count("/") >= 2})
    return [f"{d}/test_circuit.py" for d in dirs if (REPO / d / "test_circuit.py").exists()]


@functools.lru_cache(maxsize=None)
def figure_inputs() -> dict[str, set[str]]:
    """{figure script: the repository paths it reads}, from its imports and the files it names."""
    closure = model_closure()
    local = {p.stem for p in TOOLS.glob("*.py")}

    def local_closure(name, seen):
        if name in seen or name not in local:
            return seen
        seen.add(name)
        text = (TOOLS / f"{name}.py").read_text(encoding="utf-8")
        for node in ast.walk(ast.parse(text)):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    local_closure(alias.name.split(".")[0], seen)
            elif isinstance(node, ast.ImportFrom) and node.module and not node.level:
                local_closure(node.module.split(".")[0], seen)
        return seen

    out = {}
    for script in sorted(TOOLS.glob("fig_*.py")):
        mods = local_closure(script.stem, set())
        paths = {f"paper_tools/{m}.py" for m in mods}
        for m in mods:
            text = (TOOLS / f"{m}.py").read_text(encoding="utf-8")
            for model in estimates_imports(text):
                paths |= {f"estimates/{dep}.py" for dep in closure[model]}
            paths |= named_paths(text)
            if "resources.json" in text:
                paths.add("resources.json")
        out[script.name] = paths
    return out


def select_figures(repo_changes: list[str]) -> list[str]:
    changed = set(repo_changes)
    return [script for script, paths in figure_inputs().items()
            if any(p in changed or any(c.startswith(p.rstrip("/") + "/") for c in changed) for p in paths)]


# ------------------------------------------------------------------ running

def run(cmd: list[str], cwd: Path, env: dict | None = None, quiet: bool = False) -> subprocess.CompletedProcess:
    full = ["nice", "-n", "10", *cmd]
    done = subprocess.run(full, cwd=cwd, env={**os.environ, "OMP_NUM_THREADS": "2", **(env or {})},
                          capture_output=quiet, text=True, errors="replace")
    return done


def assemble_tree(paper: Path, tree: Path) -> Path:
    """The layout of sync_paper.sh: the paper, scripts/ = paper_tools/, scripts/estimates/."""
    ignore = shutil.ignore_patterns(".git", "scripts", "main_draft.pdf", "__pycache__", *LATEX_JUNK)
    shutil.copytree(paper, tree, ignore=ignore, dirs_exist_ok=True)
    scripts = tree / "scripts"
    shutil.copytree(TOOLS, scripts, ignore=shutil.ignore_patterns("__pycache__", ".pytest_cache", *TABLE_TESTS))
    shutil.copytree(EST, scripts / "estimates", ignore=shutil.ignore_patterns("__pycache__", ".pytest_cache"))
    for name in TABLE_TESTS:
        shutil.copy2(TOOLS / name, scripts / "estimates" / "tests" / name)
    shutil.copy2(REPO / "resources.json", scripts / "resources.json")
    for name in ("CONTRACT.md", "CIRCUIT_STATUS.md", "PAPER_COSTS.md"):
        shutil.copy2(REPO / "docs" / name, scripts / "estimates" / name)
    (scripts / "applications").symlink_to(REPO / "applications", target_is_directory=True)
    (scripts / "circuits").symlink_to(REPO / "circuits", target_is_directory=True)   # as sync_paper.sh does
    return scripts


_PDF_DATES = re.compile(rb"/(?:CreationDate|ModDate) \(D:[^)]*\)")


def digest(path: Path) -> str:
    """sha256 of a file. For a PDF, without its creation and modification dates and without the
    cross-reference table, whose byte offsets move with the length of a date."""
    data = path.read_bytes()
    if path.suffix == ".pdf":
        data = _PDF_DATES.sub(b"", data)
        cut = data.rfind(b"\nxref\n")
        data = data[:cut] if cut > 0 else data
    return hashlib.sha256(data).hexdigest()


def figure_args(script: str, outdir: Path) -> list[str]:
    """The command-line argument a figure script takes for where it writes.

    Some scripts take the output path without suffix (`sys.argv[1] + ".pdf"`), some an output
    directory (`[OUTDIR]` in their usage line), and the rest write to FNALFIG_DIR."""
    text = (TOOLS / script).read_text(encoding="utf-8")
    if 'sys.argv[1] + "' in text:
        return [str(outdir / script[len("fig_"):-len(".py")])]
    if "[OUTDIR]" in text:
        return [str(outdir)]
    return []


def run_figures(scripts: list[str], outdir: Path, paper_figures: Path, where: Path) -> tuple[list[str], list[str]]:
    """(files that differ from the paper's Figures/, scripts that failed). The scripts run from
    `where`, the scripts/ directory of the scratch tree (assemble_tree), as sync_paper.sh runs
    them: estimates/, applications/ and resources.json sit beside them there, which paper_tools/
    of this repository lacks (resources.json is at the repository root). They write into
    `outdir` only. A file differs when the paper has no such PDF or a different one. Side
    outputs the paper does not hold (a PNG preview) are not reported."""
    outdir.mkdir(parents=True, exist_ok=True)
    env = {"FNALFIG_DIR": str(outdir), "MPLBACKEND": "Agg", "SOURCE_DATE_EPOCH": "0",
           "PYTHONPATH": os.pathsep.join([str(where), os.environ.get("PYTHONPATH", "")])}
    failed = [script for script in scripts
              if run([sys.executable, script, *figure_args(script, outdir)], where, env, quiet=True).returncode]
    differ = []
    for made in sorted(outdir.iterdir()):
        theirs = paper_figures / made.name
        if theirs.exists() and digest(theirs) == digest(made):
            continue
        if theirs.exists() or made.suffix == ".pdf":
            differ.append(made.name)
    return differ, failed


def pytest_args(workers: int) -> list[str]:
    return ["-n", str(workers)] if workers > 1 else []


def pytest_tail(output: str) -> str:
    lines = [line for line in output.strip().splitlines() if line.strip()]
    return lines[-1] if lines else "(no output)"


def build_paper(tree: Path) -> dict:
    steps = (["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"], ["biber", "main"],
             ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"],
             ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"])
    for step in steps:
        if run(step, tree, quiet=True).returncode != 0 and step[0] == "pdflatex":
            return {"ok": False, "step": " ".join(step[:1])}
    log = (tree / "main.log").read_text(encoding="utf-8", errors="replace")
    info = subprocess.run(["pdfinfo", str(tree / "main.pdf")], capture_output=True, text=True).stdout
    pages = re.search(r"^Pages:\s+(\d+)", info, re.M)
    undefined = sorted(set(re.findall(r"(?:Reference|Citation) `([^']+)' on page \d+ undefined", log)))
    return {"ok": True, "pages": int(pages.group(1)) if pages else None, "undefined": undefined,
            "errors": len(re.findall(r"^!", log, re.M)), "overfull": log.count("Overfull")}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="python -m tools.iterate", description=__doc__.split("\n\n")[0])
    ap.add_argument("paper", type=Path)
    ap.add_argument("--base", default="HEAD")
    ap.add_argument("--paper-base", default="HEAD")
    ap.add_argument("--full", action="store_true")
    ap.add_argument("--write-figures", action="store_true")
    ap.add_argument("--build", action="store_true")
    ap.add_argument("--workers", type=int, default=min(4, os.cpu_count() or 1))
    ap.add_argument("--keep-tree", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args(argv)
    paper = args.paper.resolve()
    if not (paper / "main.tex").exists():
        raise SystemExit(f"{paper} is not a paper checkout (no main.tex)")
    clock = time.monotonic()
    summary = []

    repo_changes = changed_files(REPO, args.base)
    paper_changes = changed_files(paper, args.paper_base)
    for where, files in (("here", repo_changes), ("in the paper", paper_changes)):
        shown = ", ".join(files[:12]) + (f", and {len(files) - 12} more" if len(files) > 12 else "")
        print(f"changed {where} ({len(files)}): {shown or 'nothing'}")

    models_changed = any(p.startswith("estimates/") and p.endswith(".py") and not p.startswith("estimates/tests/")
                         for p in repo_changes)
    if args.full:
        tests, why = set(test_files()), ["--full: every test"]
    else:
        tests, why = select_tests(repo_changes, paper_changes)
    figures = select_figures(repo_changes)
    circuits = circuit_tests(repo_changes)
    qac_changed = any(p.startswith("qac/") for p in repo_changes)
    table_changed = args.full or models_changed or any(Path(p).name in TABLE_TEX for p in paper_changes) or any(
        p in ("resources.json", "paper_tools/verify_table.py", "paper_tools/resources.py")
        or Path(p).name in TABLE_TESTS for p in repo_changes)
    stale_check = models_changed or any(p.startswith("circuits/") for p in repo_changes)

    print("tests:", " | ".join(why) or "none")
    print("figures:", ", ".join(figures) or "none")
    if circuits:
        print("circuit tests:", ", ".join(circuits))
    if args.dry_run:
        print("regenerate resources.json and CIRCUIT_STATUS.md:", "yes" if models_changed else "no")
        print("verify_table.py:", "yes" if table_changed else "no", "| qac/tests:", "yes" if qac_changed else "no",
              "| qac.stale:", "yes" if stale_check else "no")
        return 0

    status = 0
    if models_changed:
        t0 = time.monotonic()
        for cmd in (["--resources", "--status"], ["--status"]):
            done = run([sys.executable, "-m", "estimates", *cmd], REPO, quiet=True)
            if done.returncode:
                print(done.stdout + done.stderr)
                raise SystemExit(f"python -m estimates {' '.join(cmd)} failed")
        regenerated = [p for p in ("resources.json", "docs/CIRCUIT_STATUS.md") if p in changed_files(REPO, "HEAD")]
        repo_changes = sorted(set(repo_changes) | set(regenerated))
        figures = select_figures(repo_changes)
        summary.append(f"regenerated resources.json and CIRCUIT_STATUS.md ({time.monotonic() - t0:.0f} s), "
                       f"differ from HEAD: {', '.join(regenerated) or 'neither'}")

    need_tree = bool(tests or figures or table_changed or args.build)
    tmp = Path(tempfile.mkdtemp(prefix="iterate-")) if need_tree else None
    try:
        if need_tree:
            scripts = assemble_tree(paper, tmp)
            if figures:
                t0 = time.monotonic()
                figdir = tmp / "figures-made"
                new, failed = run_figures(figures, figdir, paper / "Figures", scripts)
                if args.write_figures:
                    for name in new:
                        shutil.copy2(figdir / name, paper / "Figures" / name)
                        shutil.copy2(figdir / name, tmp / "Figures" / name)      # for --build
                summary.append(f"figures: {len(figures)} script(s) in {time.monotonic() - t0:.0f} s, "
                               f"{len(new)} file(s) differ from the paper's"
                               + (f" ({', '.join(new)})" if new else "")
                               + (f", copied into the paper" if args.write_figures and new
                                  else (", not copied (use --write-figures)" if new else ""))
                               + (f", FAILED: {', '.join(failed)}" if failed else ""))
                status = status or bool(failed)
            # The paper builds in a thread beside the tests. LaTeX writes only into the tree's root.
            build = concurrent.futures.ThreadPoolExecutor(1).submit(build_paper, tmp) if args.build else None
            t_build = time.monotonic()
            table = None
            if table_changed:          # runs beside the tests
                table = subprocess.Popen(["nice", "-n", "10", sys.executable, "verify_table.py"], cwd=scripts,
                                         env={**os.environ, "OMP_NUM_THREADS": "2"}, stdout=subprocess.PIPE,
                                         stderr=subprocess.STDOUT, text=True)
            if tests:
                t0 = time.monotonic()
                files = [f"estimates/tests/{name}" for name in sorted(tests)]
                done = run([sys.executable, "-m", "pytest", *files, "-q", "-p", "no:cacheprovider",
                            *pytest_args(args.workers)], scripts, quiet=True)
                summary.append(f"estimates tests ({len(files)} file(s), {time.monotonic() - t0:.0f} s): "
                               f"{pytest_tail(done.stdout)}")
                if done.returncode:
                    print(done.stdout[-6000:])
                    status = 1
            if table is not None:
                out, _ = table.communicate()
                summary.append(f"verify_table.py: {'PASS' if table.returncode == 0 else 'FAIL'}")
                if table.returncode:
                    print(out[-6000:])
                    status = 1
            if build is not None:
                built = build.result()
                t0 = t_build
                if built["ok"]:
                    shutil.copy2(tmp / "main.pdf", paper / "main.pdf")
                    summary.append(f"paper built ({time.monotonic() - t0:.0f} s): {built['pages']} pages, "
                                   f"{built['errors']} errors, {built['overfull']} overfull, "
                                   f"{len(built['undefined'])} undefined"
                                   + (f" ({', '.join(built['undefined'][:10])})" if built["undefined"] else "")
                                   + ", main.pdf copied into the paper")
                else:
                    summary.append(f"paper build FAILED at {built['step']}")
                    status = 1
        if circuits:
            t0 = time.monotonic()
            done = run([sys.executable, "-m", "pytest", *circuits, "-q", "-p", "no:cacheprovider",
                        *pytest_args(args.workers)], REPO, quiet=True)
            summary.append(f"circuit tests ({time.monotonic() - t0:.0f} s): {pytest_tail(done.stdout)}")
            status = status or done.returncode
        if any(p.startswith("tools/") for p in repo_changes):
            done = run([sys.executable, "-m", "pytest", "tools", "-q", "-p", "no:cacheprovider"], REPO, quiet=True)
            summary.append(f"tools tests: {pytest_tail(done.stdout)}")
            status = status or done.returncode
        if qac_changed:
            t0 = time.monotonic()
            done = run([sys.executable, "-m", "pytest", "qac/tests", "-q", "-p", "no:cacheprovider",
                        *pytest_args(args.workers)], REPO, quiet=True)
            summary.append(f"qac tests ({time.monotonic() - t0:.0f} s): {pytest_tail(done.stdout)}")
            if done.returncode:
                print(done.stdout[-6000:])
                status = 1
        if stale_check:
            done = run([sys.executable, "-m", "qac.stale"], REPO, quiet=True)
            summary.append(f"qac.stale: {pytest_tail(done.stdout)}"
                           + ("" if done.returncode == 0 else " (some records need a rerun: python -m qac.stale)"))
    finally:
        if tmp is not None:
            if args.keep_tree:
                summary.append(f"scratch tree kept at {tmp}")
            else:
                shutil.rmtree(tmp, ignore_errors=True)

    print("\n== summary ==")
    for line in summary or ["nothing to run"]:
        print(" ", line)
    print(f"  total {time.monotonic() - clock:.0f} s, {'ok' if status == 0 else 'FAILED'}")
    return status


if __name__ == "__main__":
    sys.exit(main())
