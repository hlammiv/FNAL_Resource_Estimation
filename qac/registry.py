"""Run QAC's own tools (`qacclaims validate | build | execute`) against qac/claims.

    python -m qac.registry validate              records against QAC's schemas plus our proposal
    python -m qac.registry validate --stock      records against QAC's schemas v1.0 as they are
    python -m qac.registry build                 render each claim's README.md from narrative.md
    python -m qac.registry execute [slug ...]    rerun the reproductions and compare with results.json
    python -m qac.registry execute --write ...   rerun and write results.json, run.json and the lockfile

QAC's tools want a root that holds `schemas/` and `claims/`. Each call assembles one in a
temporary directory: `schemas/` and `qacclaims/` from a checkout of QAC's repository at the
pinned commit (`instances.QAC_COMMIT`), the schema proposal applied unless --stock, and
`claims/` linked to qac/claims so that what the tools write lands here.

The checkout is found through --qac or the environment variable QAC_CLAIMS_DIR. Nothing of
QAC's is copied into this repository. Needs `jsonschema` and `PyYAML` in the interpreter that
runs this module, and `git`.

`execute` runs each QDK reproduction with the interpreter named by --python (default "python",
so put the pinned environment first on PATH). The command recorded in run.json is then
"python reproduce.py", with no local path in it. A QLX reproduction runs inside the QLX
container image through qac/bin/qlx-python, which needs `docker` and the image loaded locally.
A bicycle-architecture reproduction runs through qac/bin/bicycle-python, which needs a Python
with Qiskit and the binaries of IBM's compiler (see that file). A Pauli-based-computation
reproduction runs through qac/bin/pbc-python, which needs the Python and a checkout of the
compiler of arXiv:2612.14103 (see that file). A cost-table reproduction runs through
qac/bin/tables-python and needs the standard library only.

Before a QLX reproduction is run, `execute` makes the script's factory check from the circuit
and the scenarios (qac/qlx_precheck.py). When it stops, the scheduler is not run, and with
--write attempt.json is written in its place. --no-precheck runs the tool anyway. Every run
that `execute --write` writes is pinned in qac/run_inputs.json (qac/stale.py).
"""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
import tempfile
from contextlib import contextmanager
from pathlib import Path

from .instances import QAC_COMMIT

QAC_DIR_ENV = "QAC_CLAIMS_DIR"
HERE = Path(__file__).resolve().parent
CLAIMS = HERE / "claims"
PATCH = HERE / "schema_proposal" / f"qac-claims-{QAC_COMMIT[:7]}.patch"
REPRODUCTION_ID = "qdk-2026-12"
QLX_REPRODUCTION_ID = "qlx-2026-12"
BIN = HERE / "bin"
# Reproductions that do not run in a pip environment: reproduction id -> interpreter in qac/bin.
INTERPRETERS = {"pbc-2026-12": "pbc-python", "qlx-2026-12": "qlx-python", "tour-de-gross-2026-12": "bicycle-python",
                "vendor-tables-2026-12": "tables-python"}

_RUN = ("import sys; sys.path.insert(0, sys.argv[1]); "
        "from qacclaims.cli import main; sys.exit(main(sys.argv[2:]))")


def qac_checkout(explicit: str | None = None) -> Path:
    where = explicit or os.environ.get(QAC_DIR_ENV)
    if not where:
        raise SystemExit(f"point --qac or ${QAC_DIR_ENV} at a checkout of QAC's qac-claims repository")
    path = Path(where).resolve()
    head = subprocess.run(["git", "-C", str(path), "rev-parse", "HEAD"], capture_output=True, text=True)
    if head.returncode != 0:
        raise SystemExit(f"{path} is not a git checkout")
    if head.stdout.strip() != QAC_COMMIT:
        raise SystemExit(f"{path} is at {head.stdout.strip()[:12]}, the records are pinned to {QAC_COMMIT[:12]}")
    dirty = subprocess.run(["git", "-C", str(path), "status", "--porcelain", "--", "schemas", "qacclaims"],
                           capture_output=True, text=True, check=True).stdout.strip()
    if dirty:
        raise SystemExit(f"{path} has local changes under schemas/ or qacclaims/")
    return path


@contextmanager
def assembled_root(checkout: Path, stock: bool = False, claims: Path = CLAIMS):
    """A temporary QAC root: pinned schemas and tools, our claims, the proposal unless `stock`."""
    with tempfile.TemporaryDirectory(prefix="qacroot-") as tmp:
        root = Path(tmp)
        for name in ("schemas", "qacclaims"):
            shutil.copytree(checkout / name, root / name, ignore=shutil.ignore_patterns("__pycache__"))
        if not stock:
            # A temporary directory is outside any repository, so the patch applies to `root`.
            applied = subprocess.run(["git", "apply", str(PATCH)], cwd=root, capture_output=True, text=True)
            if applied.returncode != 0:
                raise SystemExit(f"the schema proposal does not apply to {checkout}:\n{applied.stderr}")
        (root / "claims").symlink_to(claims, target_is_directory=True)
        yield root


def qacclaims(root: Path, *args: str, env: dict | None = None) -> subprocess.CompletedProcess:
    """Run QAC's command line from the assembled root. `-I` keeps it to that root's code."""
    return subprocess.run([sys.executable, "-I", "-c", _RUN, str(root), "--root", str(root), *args],
                          capture_output=True, text=True, env=env)


def validate(checkout: Path, stock: bool = False, claims: Path = CLAIMS) -> tuple[int, list[str]]:
    """(exit code, problem lines) of `qacclaims validate`."""
    with assembled_root(checkout, stock, claims) as root:
        done = qacclaims(root, "validate")
    lines = [line for line in done.stdout.splitlines() if line.startswith("[")]
    if done.returncode not in (0, 1):
        raise SystemExit(done.stderr)
    return done.returncode, lines


def reproduction_dirs(slugs: list[str] | None = None, claims: Path = CLAIMS) -> list[Path]:
    found = sorted(claims.glob("*/reproductions/*/reproduce.py"))
    return [p.parent for p in found if not slugs or p.parents[2].name in slugs]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="python -m qac.registry", description=__doc__.split("\n\n")[0])
    parser.add_argument("--qac", default=None, help=f"checkout of qac-claims (default ${QAC_DIR_ENV})")
    sub = parser.add_subparsers(dest="command", required=True)
    p_validate = sub.add_parser("validate")
    p_validate.add_argument("--stock", action="store_true", help="QAC's schemas without the proposal")
    sub.add_parser("build")
    p_execute = sub.add_parser("execute")
    p_execute.add_argument("slugs", nargs="*")
    p_execute.add_argument("--reproduction", default=None, help="only this reproduction id")
    p_execute.add_argument("--timeout", type=int, default=3600, help="seconds allowed per reproduction")
    p_execute.add_argument("--write", action="store_true")
    p_execute.add_argument("--python", default="python", help="interpreter of the pinned environment")
    p_execute.add_argument("--operator", default=None)
    p_execute.add_argument("--no-precheck", action="store_true",
                           help="run a QLX reproduction even when qac/qlx_precheck.py says it stops")
    args = parser.parse_args(argv)
    checkout = qac_checkout(args.qac)

    if args.command == "validate":
        code, lines = validate(checkout, args.stock)
        print("\n".join(lines))
        print(f"{len(lines)} problem(s) against {'QAC schemas v1.0' if args.stock else 'QAC schemas v1.0 + proposal'}")
        return code

    if args.command == "build":
        with assembled_root(checkout) as root:
            done = qacclaims(root, "build", "--out", str(root / "dist"))
        print(done.stdout + done.stderr, end="")
        return done.returncode

    status = 0
    env = dict(os.environ, PATH=f"{BIN}{os.pathsep}{os.environ.get('PATH', '')}")
    with assembled_root(checkout) as root:
        for repro in reproduction_dirs(args.slugs):
            if args.reproduction and repro.name != args.reproduction:
                continue
            if repro.name == QLX_REPRODUCTION_ID and not args.no_precheck:
                from .qlx_precheck import decide_dir, write_attempt
                decision = decide_dir(repro)
                if decision["stops"]:
                    print(f"== {repro.relative_to(CLAIMS)}\npre-check: {decision['message']}\n"
                          "the scheduler is not run (qac/qlx_precheck.py)", end="\n")
                    if args.write:
                        print("wrote", write_attempt(repro, decision).relative_to(CLAIMS))
                    status = status or 1
                    continue
            call = ["execute", str(root / "claims" / repro.relative_to(CLAIMS)),
                    "--python", INTERPRETERS.get(repro.name, args.python), "--timeout", str(args.timeout)]
            if args.write:
                call += ["--write", "--refresh-lock"]
                if args.operator:
                    call += ["--operator", args.operator]
            done = qacclaims(root, *call, env=env)
            print(f"== {repro.relative_to(CLAIMS)}\n{done.stdout}{done.stderr}", end="")
            status = status or done.returncode
            if args.write and done.returncode == 0 and (repro / "results.json").exists():
                from .stale import pin
                pin(repro)                     # the inputs of this run, for python -m qac.stale
                (repro / "attempt.json").unlink(missing_ok=True)
    return status


if __name__ == "__main__":
    sys.exit(main())
