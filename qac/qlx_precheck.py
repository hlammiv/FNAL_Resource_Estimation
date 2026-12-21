"""The factory check of the QLX reproduction, made before the scheduler runs.

    python -m qac.qlx_precheck                  every record: the factory term of each scenario
    python -m qac.qlx_precheck <slug> ...       some records
    python -m qac.qlx_precheck --write <slug>   also write attempt.json for a record that stops

The QLX script (qac/reproduce_qlx.py) schedules the whole circuit at the first listed code
distance of a scenario and then stops with the line
    "<scenario id>: the factories alone exceed the failure budget"
when the factory and transfer terms of that schedule exceed the failure budget. QLX's factory
term is the number of states each factory produces times the error of one state, summed over
the factories (qlx.estimate.analytical.buckets.compute_p_factory). It depends on the counts of
the circuit and on the scenario, not on the schedule. The two Ch. 8 runs reached that check
after 2.1 and 3.6 hours.

This module makes the same check from the circuit and the scenario table alone. The states are
those the script schedules: one CCZ state per Toffoli, one T state per T or T-dagger, and a
ladder of T states per rotation, of the length the script uses. The error of one state is QLX's
own: `output_error` of its 15-to-1 T factory and of its catalysed CCZ factory when `qlx` can be
imported, and otherwise the same formulas written out below (35 p^3, and the Gidney-Fowler
formula of qlx/fabric/protocols/ccz_gidney_fowler.py). A tricycle CCZ block has the error of
qac/reproduce_qlx.py. The scenarios are checked in the script's order, and the script's check
on the error rate of a tricycle block, which comes before the factory check, is made as well.

A stop decided here is a stop of the run. The transfer term only adds to the factory term, and
the check comes before any other figure of the scenario is used. It was 0 in every schedule of
qac/side_runs.json. A pass decided here says only that this check does not stop the run.

With --write, and for `python -m qac.registry execute --write`, a record that stops gets
attempt.json in its QLX reproduction directory: the line the script would stop with,
`decided_by: pre-check`, the factory term and the checksums of the inputs. No results.json
and no run.json are written, as for a run that stopped. The record of kind `attempt` is then
built from the record's text as before (qac/build_records.py).
"""

from __future__ import annotations

import hashlib
import json
import math
import sys
from pathlib import Path

from . import reproduce_qlx as X

FACTORY_STOP = "{id}: the factories alone exceed the failure budget"
TRICYCLE_STOP = "{id}: the tricycle error is published at p = {p} only"
ATTEMPT_FILE = "attempt.json"


def _per_unit_cell_error(d: int, p: float) -> float:
    return 0.1 * (100.0 * p) ** ((d + 1) / 2.0)


def _gidney_fowler_error(d1: int, d2: int, p: float) -> float:
    """QLX's per-state error of the catalysed CCZ factory, as qlx/fabric/protocols/ccz_gidney_fowler.py has it."""
    l2_topological = 1000.0 * _per_unit_cell_error(d2, p)
    l1_distillation = 35.0 * (p + 100.0 * _per_unit_cell_error(d1 // 2, p)) ** 3
    l1_factory = 1100.0 * _per_unit_cell_error(d1, p)
    return l2_topological + 28.0 * (l1_distillation + l1_factory) ** 2


def _t_error(p: float) -> float:
    """QLX's per-state error of its 15-to-1 T factory (qlx/fabric/protocols/distill_15to1.py)."""
    return 35.0 * p ** 3


def state_errors(spec: dict, use_qlx: bool | None = None) -> tuple[float, float, str]:
    """(error of one CCZ state, of one T state, where they come from) in one scenario.

    `use_qlx` None: QLX's specs if `qlx` imports, the written-out formulas otherwise.
    """
    p, ccz = spec["p_phys"], spec["ccz_factory"]
    if use_qlx is None:
        try:
            import qlx.fabric.protocols.distill_15to1  # noqa: F401
            use_qlx = True
        except ImportError:
            use_qlx = False
    if use_qlx:
        from qlx.fabric.protocols.ccz_gidney_fowler import ccz_gidney_fowler_factory
        from qlx.fabric.protocols.distill_15to1 import DISTILL_15TO1_T
        t = DISTILL_15TO1_T.output_error(p)
        gf = (lambda: ccz_gidney_fowler_factory(d1=ccz["d1"], d2=ccz["d2"], pipeline_depth=ccz["pipeline_depth"]).output_error(p))
        source = "qlx"
    else:
        t = _t_error(p)
        gf = (lambda: _gidney_fowler_error(ccz["d1"], ccz["d2"], p))
        source = "formulas"
    kind = ccz.get("kind", "gidney_fowler")
    if kind == "tricycle":
        return X.tricycle_state_error(ccz), t, source
    if kind == "gidney_fowler":
        return gf(), t, source
    raise ValueError(f"unknown CCZ factory {kind!r}")


def states(circuit_text: str, eps_syn: float) -> dict[str, int]:
    """The CCZ and T states the QLX script schedules for a circuit, and its ladder length."""
    _, ops = X.parse(circuit_text)
    n_rot = X.count(ops, "rz")
    ladder = math.ceil(X.t_per_rotation(n_rot, eps_syn))
    return {"ccz_states": X.count(ops, "ccx"),
            "t_states": X.count(ops, "t") + X.count(ops, "tdg") + ladder * n_rot,
            "rotations": n_rot, "ladder": ladder}


def decide(circuit_text: str, eps_syn: float, scenarios: list[dict], use_qlx: bool | None = None) -> dict:
    """The check of every scenario in the script's order, up to the first that stops.

    Returns {"stops", "message" (None on a pass), "scenario_id" of the stop, "counts",
    "scenarios": [per scenario: id, factory_term, error_budget, state errors, stops]}.
    """
    counts = states(circuit_text, eps_syn)
    checked = []
    for spec in scenarios:
        ccz = spec["ccz_factory"]
        if ccz.get("kind") == "tricycle" and spec["p_phys"] != ccz["valid_at_p_phys"]:
            checked.append({"scenario_id": spec["id"], "stops": True})
            return {"stops": True, "message": TRICYCLE_STOP.format(id=spec["id"], p=ccz["valid_at_p_phys"]),
                    "scenario_id": spec["id"], "counts": counts, "scenarios": checked}
        e_ccz, e_t, source = state_errors(spec, use_qlx)
        term = counts["ccz_states"] * e_ccz + counts["t_states"] * e_t
        stops = term > spec["max_error"]
        checked.append({"scenario_id": spec["id"], "factory_term": term, "error_budget": spec["max_error"],
                        "ccz_state_error": e_ccz, "t_state_error": e_t, "state_errors_from": source, "stops": stops})
        if stops:
            return {"stops": True, "message": FACTORY_STOP.format(id=spec["id"]), "scenario_id": spec["id"],
                    "counts": counts, "scenarios": checked}
    return {"stops": False, "message": None, "scenario_id": None, "counts": counts, "scenarios": checked}


def decide_dir(repro_dir: Path, use_qlx: bool | None = None) -> dict:
    """`decide` on the files of one QLX reproduction directory, as the script would read them."""
    instance = json.loads((repro_dir / "instance.json").read_text(encoding="utf-8"))
    scenarios = json.loads((repro_dir / "scenarios.json").read_text(encoding="utf-8"))
    circuit = (repro_dir / instance["circuit_file"]).read_bytes()
    if hashlib.sha256(circuit).hexdigest() != instance["circuit_sha256"]:
        raise SystemExit(f"{repro_dir}: circuit.qasm does not match the sha256 in instance.json")
    return decide(circuit.decode("utf-8"), float(instance["eps_syn"]), scenarios, use_qlx)


def attempt_payload(repro_dir: Path, decision: dict) -> dict:
    """The content of attempt.json for a directory whose run the pre-check stops."""
    instance = json.loads((repro_dir / "instance.json").read_text(encoding="utf-8"))
    stop = decision["scenarios"][-1]
    return {
        "schema_version": "1.0",
        "kind": "attempt",
        "claim_id": instance["claim_id"],
        "reproduction_id": instance["reproduction_id"],
        "decided_by": "pre-check",
        "pre_check": "qac/qlx_precheck.py of the source repository",
        "outcome": {"status": "stopped", "message": decision["message"]},
        "check": {**decision["counts"], **{k: v for k, v in stop.items() if k != "stops"}},
        "inputs": {name: hashlib.sha256((repro_dir / name).read_bytes()).hexdigest()
                   for name in ("circuit.qasm", "instance.json", "scenarios.json")},
    }


def write_attempt(repro_dir: Path, decision: dict) -> Path:
    path = repro_dir / ATTEMPT_FILE
    path.write_text(json.dumps(attempt_payload(repro_dir, decision), indent=2) + "\n", encoding="utf-8")
    return path


def decide_record(slug: str, use_qlx: bool | None = None) -> dict:
    """`decide` on what qac/stage.py would stage today for the QLX reproduction of a record."""
    from . import instances as I
    from . import qlx_scenarios as Q
    from .stage import staged_variant
    from .build_records import REPRODUCTIONS
    inst = I.BY_SLUG[slug]
    repro = next(r for r in REPRODUCTIONS if r["id"] == Q.REPRODUCTION_ID)
    text = I.circuit_text(inst, staged_variant(inst, repro))
    return decide(text, I.eps_syn(inst), list(Q.SCENARIOS), use_qlx)


def main(argv: list[str] | None = None) -> int:
    from . import instances as I
    from . import qlx_scenarios as Q
    from .registry import CLAIMS
    args = list(sys.argv[1:] if argv is None else argv)
    write = "--write" in args
    slugs = [a for a in args if a != "--write"] or list(I.BY_SLUG)
    for slug in slugs:
        if slug not in I.BY_SLUG:
            raise SystemExit(f"unknown instance {slug!r}; known: {', '.join(I.BY_SLUG)}")
    for slug in slugs:
        decision = decide_record(slug)
        terms = ", ".join(f"{s['scenario_id']} {s.get('factory_term', float('nan')):.3g}/{s.get('error_budget', float('nan')):g}"
                          for s in decision["scenarios"])
        print(f"{slug}: {'STOP ' + decision['message'] if decision['stops'] else 'pass'} "
              f"(T states {decision['counts']['t_states']:,}, CCZ states {decision['counts']['ccz_states']:,}, "
              f"factory term/budget: {terms})")
        if write and decision["stops"]:
            repro_dir = CLAIMS / slug / "reproductions" / Q.REPRODUCTION_ID
            if (repro_dir / "results.json").exists():
                raise SystemExit(f"{repro_dir.relative_to(CLAIMS)} has results.json, which a stop contradicts")
            print("  wrote", write_attempt(repro_dir, decision).relative_to(CLAIMS))
    return 0


if __name__ == "__main__":
    sys.exit(main())
