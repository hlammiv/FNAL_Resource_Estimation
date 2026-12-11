"""QLX reproduction of one explicit circuit: logical profile and surface-code scenarios.

Copied unchanged into every claims/<slug>/reproductions/<id>/ as reproduce.py. It reads only
the files beside it and runs inside the CUDA-Q Logical (QLX) alpha container image, whose id
is recorded in results.json. Outside the standard library it needs only `qlx`:

    circuit.qasm     the circuit, byte for byte the file named in instance.json
    instance.json    claim and reproduction ids, the circuit's sha256, walk steps, eps_syn
    scenarios.json   the physical scenarios (see qac/qlx_scenarios.py in the source repository)

What it does
    1. Replays the circuit gate by gate as a `@qlx.logical` kernel on the circuit's own qubits.
       A Toffoli is H, CCZ, H. A swap relabels two wires.
    2. Tier 0 (qlx.logical.logical_profile_k) gives the logical counts with every rotation
       kept as a rotation. These go into the `logical` block.
    3. QLX does not synthesize rotations below Tier 0, so for the physical tiers every rotation
       becomes a ladder of T gates. The ladder length is the source's repeat-until-success
       fit, 1.15 log2(1/eps_rot) + 9.2 with eps_rot = sqrt(eps_syn / N_rot), rounded up.
    4. Tier 3 (qlx.estimate.schedule) on a surface-code device gives physical qubits, wall
       time and the logical failure probability. The compute distance is the smallest listed
       one that meets the scenario's failure budget (see `physical`).

The device follows the reference device that ships with QLX (Gidney and Ekera 2019): surface
code patches with the library's transversal Clifford gadgets, catalysed CCZ factories
(Gidney and Fowler 2019) and 15-to-1 T factories, each with QLX's stock production spec.
Choices made here and recorded in results.json: two tiles per logical qubit in the compute
region, eight tiles per CCZ factory, one output tile plus the spec's scratch blocks per T
factory, S and S-dagger as one round, and a fixed number of factories split between CCZ and T
in proportion to the factory time each kind of state needs.

QLX's scheduler places every production task in the one factory region that the gate's gadget
names, with at most `pipeline_depth` attempts under way at a time. The n factories of a kind
are therefore declared as one bank: a single region with n times the tiles and n times the
pipeline depth of the stock factory.

QLX's scheduler stops expanding a program at 100,000 tasks and then returns a lower bound.
That warning is an error here. A circuit above the limit is cut into consecutive pieces
that are scheduled one after the other, and wall time and failure probability are summed.
Identical pieces are scheduled once. The sum is an upper bound on the schedule of the whole.
"""

from __future__ import annotations

import hashlib
import json
import math
import os
import platform
import re
import warnings
from datetime import datetime, timezone
from importlib import metadata
from pathlib import Path

HERE = Path(__file__).resolve().parent
T_PER_TOFFOLI = 7                    # the source's convention for a Toffoli
RUS_SLOPE, RUS_OFFSET = 1.15, 9.2    # the source's repeat-until-success fit, T per rotation
SCHEDULER_LIMIT = 100_000            # tasks at which qlx.estimate.schedule truncates
ONE_QUBIT = ("x", "y", "z", "h", "s", "sdg", "t", "tdg")
PINNED = ("numpy", "stim", "PyMatching")     # the pip packages of the image that QLX builds on

_DECL = re.compile(r"^(qubit|bit)(?:\[(\d+)\])?\s+([A-Za-z_]\w*)$")
_GATE = re.compile(r"^([a-z]+)\s*(?:\(([^)]*)\))?\s+(.+)$")
_MEASURE = re.compile(r"^(?:[A-Za-z_]\w*(?:\[\d+\])?\s*=\s*)?measure\s+(.+)$")
_OPERAND = re.compile(r"^([A-Za-z_]\w*)(?:\[(\d+)\])?$")
_ARITY = {**{g: 1 for g in ONE_QUBIT}, "rz": 1, "cx": 2, "cz": 2, "swap": 2, "ccx": 3}


# ------------------------------------------------------------------ the circuit file

def parse(text: str) -> tuple[int, list[tuple[str, tuple[int, ...]]]]:
    """(declared qubits, [(gate, flat qubit indices)]) of an OpenQASM 3 file in the circuits'
    gate set. Anything else raises."""
    registers: dict[str, tuple[int, int]] = {}
    n_qubits = 0
    ops: list[tuple[str, tuple[int, ...]]] = []

    def flat(operand: str) -> int:
        m = _OPERAND.match(operand.strip())
        if not m or m.group(1) not in registers:
            raise ValueError(f"unknown qubit operand {operand!r}")
        offset, size = registers[m.group(1)]
        if m.group(2) is None and size != 1:
            raise ValueError(f"whole-register operand {operand!r} is not supported")
        index = int(m.group(2) or 0)
        if index >= size:
            raise ValueError(f"index out of range in {operand!r}")
        return offset + index

    text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
    for line in text.splitlines():
        for stmt in line.split("//", 1)[0].split(";"):
            stmt = stmt.strip()
            if not stmt or stmt.startswith("OPENQASM") or stmt.startswith("include"):
                continue
            decl = _DECL.match(stmt)
            if decl:
                if decl.group(1) == "qubit":
                    registers[decl.group(3)] = (n_qubits, int(decl.group(2) or 1))
                    n_qubits += int(decl.group(2) or 1)
                continue
            meas = _MEASURE.match(stmt)
            if meas:
                ops.append(("measure", (flat(meas.group(1)),)))
                continue
            gate = _GATE.match(stmt)
            if not gate or gate.group(1) not in _ARITY:
                raise ValueError(f"cannot read statement {stmt!r}")
            name = gate.group(1)
            qubits = tuple(flat(o) for o in gate.group(3).split(","))
            if len(qubits) != _ARITY[name] or len(set(qubits)) != len(qubits):
                raise ValueError(f"bad operands in {stmt!r}")
            if (name == "rz") != (gate.group(2) is not None):
                raise ValueError(f"unexpected parameter in {stmt!r}")
            ops.append((name, qubits))
    if n_qubits == 0:
        raise ValueError("no qubit declaration found")
    return n_qubits, ops


def rotation_depth(n_qubits: int, ops: list) -> int:
    """Layers that hold a rotation, with the layering rule of the QDK's logical counter. QLX
    reports a T depth and no rotation depth, so this one figure is counted here."""
    layer = [0] * n_qubits
    with_rotation: set[int] = set()
    for name, qubits in ops:
        if name in ("t", "tdg"):
            layer[qubits[0]] += 1
        elif name == "rz":
            with_rotation.add(layer[qubits[0]])
            layer[qubits[0]] += 1
        elif name == "ccx":
            top = max(layer[q] for q in qubits) + 1
            for q in qubits:
                layer[q] = top
        elif name in ("cx", "cz", "swap"):
            top = max(layer[q] for q in qubits)
            for q in qubits:
                layer[q] = top
    return len(with_rotation)


def t_per_rotation(n_rot: int, eps_syn: float) -> float:
    """The source's expected T gates per rotation (estimates/common.py)."""
    return RUS_SLOPE * math.log2(1.0 / math.sqrt(eps_syn / n_rot)) + RUS_OFFSET if n_rot else 0.0


def count(ops: list, name: str) -> int:
    return sum(1 for op in ops if op[0] == name)


# ------------------------------------------------------------------ kernel and device

def make_kernel(n_qubits: int, ops: list, ladder: int | None):
    """The circuit as a `@qlx.logical` kernel. `ladder` None keeps each rotation as one
    rotation (Tier 0). An integer replaces it by that many T gates (Tiers 1 to 3)."""
    import qlx
    import qlx.logical

    @qlx.logical
    def circuit(m):
        q = list(m.alloc(n_qubits, region=m.compute))
        bit = None
        for name, a in ops:
            if name in ONE_QUBIT:
                q[a[0]] = getattr(m, name)(q[a[0]])
            elif name == "cx":
                q[a[0]], q[a[1]] = m.cx(q[a[0]], q[a[1]])
            elif name == "cz":
                q[a[0]], q[a[1]] = m.cz(q[a[0]], q[a[1]])
            elif name == "swap":
                q[a[0]], q[a[1]] = q[a[1]], q[a[0]]
            elif name == "ccx":
                q[a[2]] = m.h(q[a[2]])
                q[a[0]], q[a[1]], q[a[2]] = m.ccz(q[a[0]], q[a[1]], q[a[2]])
                q[a[2]] = m.h(q[a[2]])
            elif name == "rz":
                if ladder is None:
                    q[a[0]] = m.rz(q[a[0]], 0.3)     # any angle that is not a multiple of pi/4
                else:
                    for _ in range(ladder):
                        q[a[0]] = m.t(q[a[0]])
            elif name == "measure":
                bit = m.mz(q[a[0]])
            else:
                raise ValueError(name)
        return bit

    return circuit


_BUILDS = 0


def build_device(n_qubits: int, distance: int, spec: dict, n_ccz: int, n_t: int):
    """A surface-code `@fq.device` for `n_qubits` logical qubits. See the module docstring."""
    import dataclasses
    import qlx.fabric as fq
    from qlx.fabric.codes import Surface
    from qlx.fabric.protocols.ccz_gidney_fowler import ccz_gidney_fowler_factory
    from qlx.fabric.protocols.distill_15to1 import DISTILL_15TO1_T

    global _BUILDS
    _BUILDS += 1
    tag = f"b{_BUILDS}_d{distance}"          # gadget symbols are global, so every build gets its own
    ccz, tf = spec["ccz_factory"], spec["t_factory"]
    Compute = Surface[distance].default_gadgets()         # extract, h, x, z, cx
    CczCode = Surface[ccz["d2"]]
    TCode = Surface[tf["distance"]]
    stock_ccz = ccz_gidney_fowler_factory(d1=ccz["d1"], d2=ccz["d2"], pipeline_depth=ccz["pipeline_depth"])
    ccz_spec = dataclasses.replace(stock_ccz, name=f"{stock_ccz.name}-bank{n_ccz}-{tag}",
                                   pipeline_depth=max(1, n_ccz) * stock_ccz.pipeline_depth)
    t_spec = dataclasses.replace(DISTILL_15TO1_T, name=f"{DISTILL_15TO1_T.name}-bank{n_t}-{tag}",
                                 on_code=TCode, port_code=TCode,
                                 pipeline_depth=max(1, n_t) * DISTILL_15TO1_T.pipeline_depth)
    t_tiles = 1 + t_spec.scratch_blocks

    def named(fn, name):
        fn.__name__ = fn.__qualname__ = f"{name}_{tag}"
        return fn

    def transport(name, src):
        return fq.TransportSpec(name=f"{name}-handoff-{tag}", kind=fq.InterconnectKind.JOINT_MEAS,
                                src_code=src, dst_code=Compute, cycles=2,
                                error_per_transfer=lambda p: 2.0 * p)

    ccz_inject_spec = fq.InjectionSpec(name=f"ccz-inject-{tag}", consumes=fq.ResourceType.CCZ, on_code=Compute,
                                       cycles=4, clifford_correction_classes=("I", "CZ"))
    t_inject_spec = fq.InjectionSpec(name=f"t-inject-{tag}", consumes=fq.ResourceType.T, on_code=Compute,
                                     cycles=3, clifford_correction_classes=("I", "S"))

    def ccz_inject(p: fq.Patch[Compute], r: fq.Resource[fq.ResourceType.CCZ]) -> fq.Patch[Compute]:
        fq.tick()
        return p
    ccz_inject = fq.injection_protocol(spec=ccz_inject_spec)(named(ccz_inject, "ccz_inject"))

    def t_inject(p: fq.Patch[Compute], r: fq.Resource[fq.ResourceType.T]) -> fq.Patch[Compute]:
        fq.tick()
        return p
    t_inject = fq.injection_protocol(spec=t_inject_spec)(named(t_inject, "t_inject"))

    # One CCZ state per CCZ, as in QLX's reference device.
    def ccz_gate(a: fq.Patch[Compute], b: fq.Patch[Compute], c: fq.Patch[Compute]
                 ) -> tuple[fq.Patch[Compute], fq.Patch[Compute], fq.Patch[Compute]]:
        r = fq.produce_resource(region=Device.ccz_factory_0, resource="CCZ")
        a = fq.inject(a, r, protocol=ccz_inject)
        b, c = fq.transversal_cx(b, c)
        return a, b, c
    if n_ccz:
        fq.gadget(implements=(Compute, "ccz"))(named(ccz_gate, "ccz"))

    # One T state per T or T-dagger.
    for gate in ("t", "tdg"):
        def t_gate(a: fq.Patch[Compute]) -> fq.Patch[Compute]:
            r = fq.produce_resource(region=Device.t_factory_0, resource="T")
            return fq.inject(a, r, protocol=t_inject)
        fq.gadget(implements=(Compute, gate))(named(t_gate, gate))

    # Cliffords the surface-code library does not register: one round each.
    for gate in ("s", "sdg", "y"):
        def one_round(a: fq.Patch[Compute]) -> fq.Patch[Compute]:
            fq.tick()
            return a
        fq.gadget(implements=(Compute, gate))(named(one_round, gate))

    def cz_gate(a: fq.Patch[Compute], b: fq.Patch[Compute]) -> tuple[fq.Patch[Compute], fq.Patch[Compute]]:
        a, b = fq.transversal_cx(a, b)
        return a, b
    fq.gadget(implements=(Compute, "cz"))(named(cz_gate, "cz"))

    members = {
        "p_phys": spec["p_phys"],
        "cycle_time_ns": float(spec["cycle_time_ns"]),
        "reaction_time_ns": float(spec["reaction_time_ns"]),
        "compute": fq.region(code=Compute, role="compute",
                             floorplan=("checkerboard", [n_qubits, spec["compute_tiles_per_qubit"]]),
                             ports=[0, 1]),
        "decoder": fq.decoder_config(decoder="mwpm", weights="circuit-level"),
    }
    # One bank per kind of state (see the module docstring).
    port = 0
    for kind, number, code, produces, tiles in (("ccz", n_ccz, CczCode, ccz_spec, ccz["tiles"]),
                                                ("t", n_t, TCode, t_spec, t_tiles)):
        if number:
            members[f"{kind}_factory_0"] = fq.region(code=code, role="factory", produces=produces,
                                                     floorplan=("direct", [number * tiles]), ports=[0])
            members[f"{kind}_link_0"] = fq.interconnect(f"{kind}_factory_0", 0, "compute", port,
                                                        transport=transport(kind, code), latency_ns=200.0)
            port += 1
    Device = fq.device(type(f"SurfaceDevice_{tag}", (), members))
    return Device


def split_factories(total: int, ccz_work: float, t_work: float) -> tuple[int, int]:
    """`total` factories shared between CCZ and T in proportion to the factory time each kind
    needs (states times rounds per state of one stock factory), with at least one of every
    kind the circuit needs."""
    if ccz_work == 0:
        return 0, total
    if t_work == 0:
        return total, 0
    n_ccz = min(total - 1, max(1, round(total * ccz_work / (ccz_work + t_work))))
    return n_ccz, total - n_ccz


def rounds_per_state(spec: dict) -> tuple[float, float]:
    """(CCZ, T): rounds one stock factory needs per state, cycles per attempt over pipeline depth."""
    from qlx.fabric.protocols.ccz_gidney_fowler import ccz_gidney_fowler_factory
    from qlx.fabric.protocols.distill_15to1 import DISTILL_15TO1_T
    ccz = ccz_gidney_fowler_factory(d1=spec["ccz_factory"]["d1"], d2=spec["ccz_factory"]["d2"],
                                    pipeline_depth=spec["ccz_factory"]["pipeline_depth"])
    return (ccz.cycles_per_attempt / ccz.pipeline_depth,
            DISTILL_15TO1_T.cycles_per_attempt / DISTILL_15TO1_T.pipeline_depth)


# ------------------------------------------------------------------ scheduling in pieces

def tasks_estimate(ops: list, ladder: int) -> int:
    """Rough number of scheduler tasks of a list of gates. A wrong guess cannot pass
    unnoticed, because the scheduler's truncation warning is an error (see `schedule`)."""
    weight = {"ccx": 6, "rz": 2 * ladder, "t": 2, "tdg": 2, "swap": 0}
    return sum(weight.get(name, 1) for name, _ in ops)


def pieces(ops: list, ladder: int, max_tasks: int) -> list[tuple[list, int]]:
    """Cut `ops` into consecutive equal pieces of at most about `max_tasks` tasks.

    Returns [(piece, multiplicity)] with identical pieces merged. Among the smallest few
    numbers of pieces that fit, the one with the fewest distinct pieces is taken, so a circuit
    made of repeated steps is scheduled once per distinct step.
    """
    fewest = max(1, math.ceil(tasks_estimate(ops, ladder) / max_tasks))
    best = None
    for k in range(fewest, fewest + 12):
        size = math.ceil(len(ops) / k)
        cut = [ops[i:i + size] for i in range(0, len(ops), size)]
        merged: dict[tuple, int] = {}
        for piece in cut:
            merged[tuple(piece)] = merged.get(tuple(piece), 0) + 1
        if best is None or len(merged) < len(best):
            best = merged
        if k == 1:
            break
    return [(list(piece), times) for piece, times in best.items()]


def schedule(n_qubits: int, ops: list, ladder: int, distance: int, spec: dict, n_ccz: int, n_t: int) -> dict:
    """Tier 3 on one device. Sums rounds and the failure budget over the pieces."""
    import qlx.estimate as est
    import qlx.logical

    device = build_device(n_qubits, distance, spec, n_ccz, n_t)
    total = {"rounds": 0, "p_gadget": 0.0, "p_idle": 0.0, "p_factory": 0.0, "p_decoder_stall": 0.0,
             "p_transfer": 0.0, "active_volume": 0.0, "pieces": 0, "distinct_pieces": 0}
    regions = None
    for piece, times in pieces(ops, ladder, spec["max_tasks_per_piece"]):
        lowered = qlx.logical.lower(make_kernel(n_qubits, piece, ladder), device)
        with warnings.catch_warnings():
            warnings.simplefilter("error", RuntimeWarning)      # "task count exceeded ...; truncating"
            estimate, diagram = est.schedule(lowered.module)
        if len(list(diagram.entries)) >= SCHEDULER_LIMIT:
            raise SystemExit(f"{spec['id']}: a piece reached the scheduler's {SCHEDULER_LIMIT} task limit")
        budget = estimate.failure_budget
        total["rounds"] += times * int(diagram.total_rounds)
        for key in ("p_gadget", "p_idle", "p_factory", "p_decoder_stall", "p_transfer"):
            total[key] += times * float(getattr(budget, key))
        total["active_volume"] += times * float(estimate.active_volume or 0.0)
        total["pieces"] += times
        total["distinct_pieces"] += 1
        if abs(estimate.wallclock_ns - diagram.total_rounds * spec["cycle_time_ns"]) > 1e-6 * estimate.wallclock_ns:
            raise SystemExit(f"{spec['id']}: wall time is not rounds times the cycle time")
        regions = estimate.per_region
        total["physical_qubits"] = int(estimate.physical_qubits_peak)
    total["failure"] = sum(total[key] for key in ("p_gadget", "p_idle", "p_factory", "p_decoder_stall", "p_transfer"))
    total["compute_qubits"] = sum(int(r.physical_qubits) for r in regions.values() if r.role == "compute")
    total["factory_qubits"] = sum(int(r.physical_qubits) for r in regions.values() if r.role == "factory")
    return total


def physical(n_qubits: int, ops: list, ladder: int, spec: dict) -> dict:
    """One scenario: the smallest listed compute distance that meets the failure budget.

    A schedule of a large circuit takes minutes, so not every distance is scheduled. The
    circuit is scheduled at the first listed distance. The failure probability at the other
    distances is extrapolated with QLX's surface-code scaling law, which multiplies the
    gate and idling terms by a fixed factor per step in distance and leaves the factory and
    transfer terms alone. The first distance that the extrapolation passes is then
    scheduled, and it must meet the budget and agree with the extrapolation to 1%. The
    distance below it is scheduled as well when the extrapolation puts it within 25% of the
    budget. The rounds of the schedule must not depend on the distance.
    """
    from qlx.estimate import Scaling

    ccz_states = count(ops, "ccx")
    t_states = count(ops, "t") + count(ops, "tdg") + ladder * count(ops, "rz")
    ccz_rounds, t_rounds = rounds_per_state(spec)
    n_ccz, n_t = split_factories(spec["factories"], ccz_states * ccz_rounds, t_states * t_rounds)
    distances = spec["distances"]
    scaling = Scaling.surface()            # the default of qlx.estimate.schedule, which the device does not override
    scheduled: dict[int, dict] = {}

    def at(distance: int) -> dict:
        if distance not in scheduled:
            scheduled[distance] = schedule(n_qubits, ops, ladder, distance, spec, n_ccz, n_t)
            found = scheduled[distance]
            print(spec["id"], "d =", distance, "failure", f"{found['failure']:.4g}", "rounds", found["rounds"], flush=True)
        return scheduled[distance]

    first = at(distances[0])
    fixed = first["p_factory"] + first["p_transfer"]
    shrinking = first["failure"] - fixed
    if fixed > spec["max_error"]:
        raise SystemExit(f"{spec['id']}: the factories alone exceed the failure budget")

    def extrapolated(distance: int) -> float:
        ratio = scaling.idle_error_per_round(distance, spec["p_phys"]) / scaling.idle_error_per_round(distances[0], spec["p_phys"])
        return fixed + shrinking * ratio

    passing = [k for k, d in enumerate(distances) if extrapolated(d) <= spec["max_error"]]
    if not passing:
        raise SystemExit(f"{spec['id']}: no distance in {distances} meets the failure budget")
    k = passing[0]
    while at(distances[k])["failure"] > spec["max_error"]:          # the extrapolation was too low: step up
        k += 1
        if k == len(distances):
            raise SystemExit(f"{spec['id']}: no distance in {distances} meets the failure budget")
    while k > 0 and (distances[k - 1] in scheduled or extrapolated(distances[k - 1]) <= 1.25 * spec["max_error"]):
        if at(distances[k - 1])["failure"] > spec["max_error"]:
            break
        k -= 1                                                       # the distance below passes as well: step down
    distance, found = distances[k], at(distances[k])
    for d, other in scheduled.items():
        if other["rounds"] != found["rounds"]:
            raise SystemExit(f"{spec['id']}: the schedule depends on the distance")
        if abs(other["failure"] - extrapolated(d)) > 0.01 * other["failure"]:
            raise SystemExit(f"{spec['id']}: the extrapolated failure probability is off at distance {d}")
    if found["physical_qubits"] != found["compute_qubits"] + found["factory_qubits"]:
        raise SystemExit(f"{spec['id']}: regions do not add up to the device")
    ccz, tf = spec["ccz_factory"], spec["t_factory"]
    factories = ", ".join(part for part in (f"{n_ccz}×CCZ" if n_ccz else "", f"{n_t}×T" if n_t else "") if part)
    cut = "" if found["pieces"] == 1 else f", scheduled in {found['pieces']} consecutive pieces"
    return {
        "scenario_id": spec["id"],
        "architecture": {
            "physical_error_rate": spec["p_phys"],
            "gate_time_ns": spec["gate_time_ns"],
            "measurement_time_ns": spec["measurement_time_ns"],
            "reaction_time_ns": spec["reaction_time_ns"],
            "platform": spec["platform"],
        },
        "code": {
            "family": "surface",
            "distance": distance,
            "distance_source": "selected_by_tool",
            "cycle_time_ns": spec["cycle_time_ns"],
        },
        "factories": factories,
        "synthesis": (f"repeat-until-success T ladders of {ladder} T gates per rotation; "
                      f"catalysed CCZ factories at distances {ccz['d1']} and {ccz['d2']}; "
                      f"15-to-1 T factories at distance {tf['distance']}; QLX Tier 3 schedule{cut}"),
        "physical_qubits": found["physical_qubits"],
        "compute_qubits": found["compute_qubits"],
        "factory_qubits": found["factory_qubits"],
        "memory_qubits": 0,
        "runtime_seconds": found["rounds"] * spec["cycle_time_ns"] / 1e9,
        "error_budget": spec["max_error"],
        "achieved_error": found["failure"],
        "logical_qubits": n_qubits * spec["compute_tiles_per_qubit"],
        "t_states_per_rotation": ladder,
    }


# ------------------------------------------------------------------ main

def main() -> None:
    import qlx
    import qlx.logical

    instance = json.loads((HERE / "instance.json").read_text(encoding="utf-8"))
    scenarios = json.loads((HERE / "scenarios.json").read_text(encoding="utf-8"))
    circuit = HERE / instance["circuit_file"]
    digest = hashlib.sha256(circuit.read_bytes()).hexdigest()
    if digest != instance["circuit_sha256"]:
        raise SystemExit(f"{circuit.name} does not match the sha256 in instance.json")
    n_qubits, ops = parse(circuit.read_text(encoding="utf-8"))
    eps_syn = float(instance["eps_syn"])
    n_rot = count(ops, "rz")
    per_rotation = t_per_rotation(n_rot, eps_syn)
    ladder = math.ceil(per_rotation)

    # Tier 0, without a device.
    machine = qlx.logical.AbstractMachine.from_contract(
        [qlx.logical.RegionSpec("compute", "compute", code="surface", capacity=n_qubits)])
    profile = qlx.logical.logical_profile_k(make_kernel(n_qubits, ops, None), machine)
    laddered = qlx.logical.logical_profile_k(make_kernel(n_qubits, ops, ladder), machine)
    if laddered.rotation_count != 0 or laddered.ccz_count != profile.ccz_count \
            or laddered.t_count != profile.t_count + ladder * profile.rotation_count:
        raise SystemExit("the T-ladder kernel does not hold the counts of the rotation kernel")
    toffoli = int(profile.ccz_count)

    results = {
        "schema_version": "1.0",
        "claim_id": instance["claim_id"],
        "reproduction_id": instance["reproduction_id"],
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "producer": {"entrypoint": "reproduce.py"},
        "tooling": {
            "python": platform.python_version(),
            "packages": {name: metadata.version(name) for name in PINNED},
            "container": {
                "tool": "qlx",
                "tool_version": str(qlx.__version__),
                "image": os.environ.get("QLX_IMAGE", "not recorded"),
                "image_id": os.environ.get("QLX_IMAGE_ID", "not recorded"),
            },
        },
        "inputs": {
            "kind": "openqasm_circuit",
            "file": circuit.name,
            "sha256": digest,
            "source_repository": instance["source_repository"],
            "source_path": instance["source_path"],
            "parameters": instance["parameters"],
        },
        "logical": {
            "walk_steps": int(instance["walk_steps"]),
            "num_qubits": int(profile.logical_qubits_peak),
            "t_count": int(profile.t_count),
            "rotation_count": int(profile.rotation_count),
            "rotation_depth": rotation_depth(n_qubits, ops),
            "ccz_count": toffoli,
            "ccix_count": 0,
            "measurement_count": int(profile.measurement_count),
            "toffoli_count": toffoli,
        },
        "derived": {
            "hard_operations": round(T_PER_TOFFOLI * toffoli + profile.t_count + profile.rotation_count * per_rotation),
            "hard_operations_convention": (
                "7 T per Toffoli + explicit T gates + (1.15 log2(1/eps_rot) + 9.2) T per rotation, "
                "eps_rot = sqrt(eps_syn / rotation_count), applied to QLX's Tier 0 counts"),
            "eps_syn": eps_syn,
        },
        "physical": [physical(n_qubits, ops, ladder, spec) for spec in scenarios],
    }
    (HERE / "results.json").write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(results["logical"], indent=2))
    for item in results["physical"]:
        print(item["scenario_id"], item["physical_qubits"], item["runtime_seconds"],
              "d =", item["code"]["distance"], item["factories"])


if __name__ == "__main__":
    main()
