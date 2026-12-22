"""Ch. 8 T-depths re-derived from the model's step structure and from the built 2028 circuit.

    python applications/ch08_baryogenesis/tdepth/derive_tdepth.py          # writes tdepth_results.json
    python applications/ch08_baryogenesis/tdepth/derive_tdepth.py --check  # recomputes and compares with the stored file

Record for the referee cards R4-ch08-N02, R4-ch08-N03 and R4-ch08-N04 (2026-12-21). The T-depth inputs of the
model (t_depth_2028, t_depth_2033, t_depth_2033_first) were taken from factory.json, and the label register of the
first result from shot_audit.json. Neither file is on disk. This script derives the same depths again from what
the repository holds and compares them with the inputs. It changes no input.

Ruling of 2026-12-22 (H. Lamm, card R4-ch08-N02-F, option (a)): the model input t_depth_2028 now takes the 2028
range derived here (y2028.derived_band, 28,779 to 30,929 for the 20-step shot). The derivation does not read that
input, so it is unchanged. The input it replaced, (5.4e3, 7.0e3) per 12-step shot at the 3.3x reduction, is kept
here as FORMER_INPUT_2028 and the comparison with it is stored under y2028.former_input.

Rule (the one the inputs were built on, stated in the note of t_depth_2033_first): at most A rotations are
synthesized at a time, one workspace qubit each. A rotation takes its t_rot T gates in sequence. A Trotter step of
N_rot rotations has ceil(N_rot / A) rotation layers, so the T-depth of n steps is n ceil(N_rot / A) t_rot
(estimates.ch08_baryogenesis.rotation_layer_depth). The exact T gates and the ANDs are left out of that figure.

2028 (card N02). Three derivations at A = 30 and 29, the range the input's note names:
  (1) the step structure, 55 x 36 = 1,980 rotations per step.
  (2) the built circuit, rotation layers with at most A rotations per layer times t_rot
      (circuits/ch08_scalar_bubble/build.py rotation_layers, the figure counts.json already stores).
  (3) the built circuit as a list schedule on A synthesis slots. Every gate starts when its qubits are free. A
      rotation also waits for a free slot and holds it for t_rot layers. A T gate and an AND are one layer each. This
      one includes the exact gates. It is a valid schedule and not an optimum.
The script also reads the former input's own note against the step structure and finds the number of rotations in
flight at which the built circuit reaches the upper end of the former input.

2033 (card N03): the step structure only, 87 x 120 = 10,440 rotations per step, A = 40 (bath ancillas borrowed) and
A = 10 (workspace only). No 2033 circuit is built.

First result (card N04): the same at A = 33 and A = 3 (the 7-qubit label taken from the workspace), then the wall
time of the first result without the borrowed bath ancillas over the wall time with them, by the model's own
formula (max of T supply and depth per evolution). The chapter prints that ratio as "about 11% longer".

All wall times are serial on one machine. Runs in about two seconds.
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
OUT = HERE / "tdepth_results.json"
CIRCUIT_DIR = REPO / "circuits" / "ch08_scalar_bubble"

if str(REPO) not in sys.path:
    sys.path.insert(0, str(REPO))

from estimates import ch08_baryogenesis as m          # noqa: E402


def load_builder():
    """circuits/ch08_scalar_bubble/build.py under a name of its own, so that it cannot be mistaken for the build.py
    of another chapter's circuit folder."""
    import importlib.util
    name = "ch08_scalar_bubble_build"
    if name in sys.modules:
        return sys.modules[name]
    spec = importlib.util.spec_from_file_location(name, CIRCUIT_DIR / "build.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod

IN_FLIGHT_2028 = (30, 29)          # the range in the note of t_depth_2028
# The model input until 2026-12-22 (card R4-ch08-N02-F): T-depth per 12-step shot at the 3.3x reduction, from
# factory.json ch08 run 1, a file not on disk. The model scaled it by 3.3 and by 20/12 to 29,700-38,500.
FORMER_INPUT_2028 = (5.4e3, 7.0e3)
FORMER_REF_STEPS_2028 = 12
CAP_SCAN = tuple(range(20, 31))    # rotations in flight scanned on the built circuit


def slot_schedule_depth(circuit, cap: int, t_rot: float) -> float:
    """Derivation (3): T-depth of the built circuit on `cap` synthesis slots, exact gates included.

    Gates are taken in circuit order. A gate starts when all its qubits are free (and the classical bit it reads).
    A rotation takes the slot that frees last among those free by then, or else the slot that frees first, and
    holds it for t_rot layers. Clifford gates and measurements take no layer. T and Toffoli (AND) take one."""
    weight = {"clifford": 0.0, "measure": 0.0, "t": 1.0, "toffoli": 1.0}
    free = [0.0] * circuit.n_qubits
    cl_free = [0.0] * max(circuit.n_clbits, 1)
    slots = [0.0] * cap
    for op, kind in zip(circuit.ops, circuit.kinds()):
        start = max(free[q] for q in op[1])
        if op[3] is not None:
            start = max(start, cl_free[op[3]])
        if kind == "rot":
            ready = [k for k in range(cap) if slots[k] <= start]
            if ready:
                k = max(ready, key=lambda j: slots[j])
            else:
                k = min(range(cap), key=lambda j: slots[j])
                start = slots[k]
            end = start + t_rot
            slots[k] = end
        else:
            end = start + weight[kind]
        for q in op[1]:
            free[q] = end
        if kind == "measure":
            cl_free[op[2]] = end
    return max(free)


def derive_2028(a, i28) -> dict:
    B = load_builder()         # circuits/ch08_scalar_bubble/build.py

    t_rot = i28["t_per_rotation"]
    n_rot_step = i28["n_rot_per_step"]
    n_trot = i28["n_trot"]
    t_shot = i28["t_per_shot"][0]
    d_in = i28["t_depth_scaled"]             # the model input, the derived range since 2026-12-22

    circuit = B.build_circuit(B.BENCHMARKS["bubble_6x6_nphi16"])
    counts = B.count_gates(circuit)
    exact_layers = B.weighted_depth(circuit, 1.0, 1.0, 0.0)
    by_a = {}
    for A in IN_FLIGHT_2028:
        layers_structure = math.ceil(n_rot_step / A)
        layers_circuit = B.rotation_layers(circuit, A)
        d1 = m.rotation_layer_depth(n_rot_step, A, n_trot, t_rot)
        d2 = layers_circuit * t_rot
        d3 = slot_schedule_depth(circuit, A, t_rot)
        by_a[str(A)] = {
            "rotations_in_flight": A,
            "step_structure_layers_per_step": layers_structure,
            "step_structure_t_depth": d1,
            "circuit_rotation_layers": layers_circuit,
            "circuit_rotation_layer_t_depth": d2,
            "circuit_slot_schedule_t_depth": d3,
            "floor_n_rot_t_rot_over_a": i28["n_rot_shot"] * t_rot / A,
            "f_star_step_structure": t_shot / d1,
            "f_star_circuit_rotation_layers": t_shot / d2,
            "f_star_circuit_slot_schedule": t_shot / d3,
        }
    derived = [v[k] for v in by_a.values() for k in ("step_structure_t_depth", "circuit_rotation_layer_t_depth",
                                                    "circuit_slot_schedule_t_depth")]
    band = (min(derived), max(derived))

    # the former input's own note, read against the step structure at its 12 steps
    ref_steps = FORMER_REF_STEPS_2028
    red = float(a.ct_reduction_banked.lo)
    t_rot_ref = m.price_instance(a, int(a.v_2028.lo), ref_steps, int(a.n_phi.lo), 0, 2)["t_rot"]
    lo_in, hi_in = FORMER_INPUT_2028
    d_old = (lo_in * red * n_trot / ref_steps, hi_in * red * n_trot / ref_steps)      # 29,700 and 38,500
    note_low = math.ceil(n_rot_step / 29) * t_rot_ref * ref_steps / red
    hi_layers_per_step = hi_in * red / ref_steps / t_rot_ref

    scan = {str(A): B.rotation_layers(circuit, A) * t_rot for A in CAP_SCAN}
    reach = [A for A in CAP_SCAN if scan[str(A)] <= d_old[1]]
    return {
        "card": "R4-ch08-N02",
        "t_rot": t_rot, "n_rot_per_step": n_rot_step, "n_steps": n_trot, "t_per_shot": t_shot,
        "circuit": {"instance": "bubble_6x6_nphi16", "n_rot": counts["rot"], "n_toffoli": counts["toffoli"],
                    "n_t_fixed": counts["t"], "exact_gate_layers": exact_layers,
                    "rotation_layers_no_limit": B.rotation_layers(circuit)},
        "by_rotations_in_flight": by_a,
        "derived_band": band,
        "derived_f_star": (t_shot / band[1], t_shot / band[0]),
        "model_input_scaled": list(d_in),
        "model_f_star": list(i28["f_star"]),
        "model_input_over_derived": (d_in[0] / band[0], d_in[1] / band[1]),
        "model_input_since": "2026-12-22, card R4-ch08-N02-F: the derived band, stored to two decimals",
        "former_input": {
            "replaced": "2026-12-22, card R4-ch08-N02-F",
            "source": "factory.json ch08 run 1, not on disk",
            "per_ref_steps": list(FORMER_INPUT_2028), "ref_steps": ref_steps, "reduction": red,
            "scaled": list(d_old),
            "f_star": (t_shot / d_old[1], t_shot / d_old[0]),
            "derived_over_former": {"low_end": (band[0] / d_old[0], band[1] / d_old[0]),
                                    "high_end": (band[0] / d_old[1], band[1] / d_old[1])},
            "note_check": {
                "t_rot_at_ref_steps": t_rot_ref,
                "low_end_from_note": note_low, "low_end_input": lo_in, "low_end_ratio": note_low / lo_in,
                "high_end_input": hi_in, "high_end_rotation_layers_per_step": hi_layers_per_step,
                "high_end_rotations_in_flight": n_rot_step / hi_layers_per_step,
            },
            "largest_in_flight_at_or_above_high": max((A for A in CAP_SCAN if scan[str(A)] >= d_old[1]), default=None),
            "smallest_in_flight_at_or_below_high": min(reach) if reach else None,
        },
        "circuit_rotation_layer_t_depth_by_rotations_in_flight": scan,
        "verdict": {
            "former_low_end": "agrees",
            "former_high_end": "differs",
            "model_input": "is the derived band",
            "text": "With 30 and 29 rotations in flight the three derivations give "
                    f"{band[0]:,.0f} to {band[1]:,.0f}. The lower end of the former input, {d_old[0]:,.0f}, lies inside "
                    f"that band. The upper end, {d_old[1]:,.0f}, does not. The built circuit reaches it only with 22 to "
                    f"23 rotations in flight, and the former input's own figure is {hi_layers_per_step:.0f} rotation "
                    f"layers per step, which is {n_rot_step:,} / {n_rot_step / hi_layers_per_step:.0f}. No record says "
                    "why. Since 2026-12-22 (card R4-ch08-N02-F) the model input is the derived band, "
                    f"{d_in[0]:,.0f} to {d_in[1]:,.0f}.",
        },
    }


def derive_2033(a, i33) -> dict:
    n_rot_step, n_trot = i33["n_rot_per_step"], i33["n_trot"]
    t_rot = i33["t_per_rotation"]
    t_shot = i33["base_circuit_t"]
    d = i33["t_depth_step_structure"]
    d_in = (float(a.t_depth_2033.lo), float(a.t_depth_2033.hi))
    n_anc = int(a.n_anc_2033.lo)
    ws = (n_anc, n_anc - int(a.n_bath_anc_2033.lo))
    exact_t_step = i33["t_exact_per_site_step"] * i33["volume"]
    rot_t_step = n_rot_step * t_rot
    return {
        "card": "R4-ch08-N03",
        "t_rot": t_rot, "n_rot_per_step": n_rot_step, "n_steps": n_trot, "t_per_base_circuit": t_shot,
        "rotations_in_flight": ws,
        "rotation_layers_per_step": tuple(math.ceil(n_rot_step / A) for A in ws),
        "step_structure_t_depth": list(d),
        "model_input": list(d_in),
        "derived_over_input": (d[0] / d_in[0], d[1] / d_in[1]),
        "f_star_step_structure": list(i33["f_star_step_structure"]),
        "model_f_star": list(i33["f_star"]),
        "exact_t_share_of_step": exact_t_step / (exact_t_step + rot_t_step),
        "and_measurement_layers_per_base_circuit": list(i33["meas_layers_2033"]),
        "verdict": {
            "both_ends": "agree",
            "text": "The step structure gives both ends of the input to better than 1%. The input is the larger at "
                    f"both ends, by {100 * (1 - d[0] / d_in[0]):.1f}% and {100 * (1 - d[1] / d_in[1]):.1f}%. The exact "
                    f"gates, which this derivation does not schedule, hold {100 * exact_t_step / (exact_t_step + rot_t_step):.1f}% "
                    "of the T count of a step. F* is 10 or more at both ends because F* = A (1 + exact T over rotation "
                    "T) when A divides the rotations of a step.",
        },
    }


def derive_first(a, i33) -> dict:
    d = i33["first_t_depth_step_structure"]
    d_in = (float(a.t_depth_2033_first.lo), float(a.t_depth_2033_first.hi))
    ws = i33["first_workspace_in_flight"]
    n_rot_step = i33["n_rot_per_step"]
    ratio_model = i33["first_result_unborrowed_over_borrowed"]
    ratio_struct = i33["first_result_unborrowed_over_borrowed_step_structure"]
    return {
        "card": "R4-ch08-N04",
        "label_register": int(a.label_register_first.lo),
        "label_bins": i33["first_label_bins"], "label_bits_for_bins": i33["first_label_bits_for_bins"],
        "rotations_in_flight": list(ws),
        "rotation_layers_per_step": tuple(math.ceil(n_rot_step / A) for A in ws),
        "step_structure_t_depth": list(d),
        "model_input": list(d_in),
        "derived_over_input": (d[0] / d_in[0], d[1] / d_in[1]),
        "first_f_star_step_structure": list(i33["first_f_star_step_structure"]),
        "model_first_f_star": list(i33["first_f_star"]),
        "first_result_yr": i33["first_result_yr"],
        "first_result_yr_unborrowed_model": i33["first_result_yr_unborrowed"],
        "first_result_yr_unborrowed_step_structure": i33["first_result_yr_unborrowed_step_structure"],
        "unborrowed_over_borrowed_model": ratio_model,
        "unborrowed_over_borrowed_step_structure": ratio_struct,
        "percent_longer_model": 100.0 * (ratio_model - 1.0),
        "percent_longer_step_structure": 100.0 * (ratio_struct - 1.0),
        "printed_percent": 11,
        "verdict": {
            "t_depth": "agrees",
            "workspace_statement": "agrees",
            "label_register": "no derivation on record",
            "text": "The step structure gives both ends of the first-result input to better than 1%. Without the "
                    f"borrowed bath ancillas the first result takes {100 * (ratio_struct - 1):.1f}% longer at the "
                    f"derived depth and {100 * (ratio_model - 1):.1f}% at the input. The chapter prints about 11%. The "
                    f"{int(a.label_register_first.lo)}-qubit label register has no derivation on record. The "
                    f"{i33['first_label_bins']} (k_z, k_y) bins of the chapter need {i33['first_label_bits_for_bins']} "
                    "qubits. The value of the label register is unchanged.",
        },
    }


def derive() -> dict:
    a = m.Assumptions()
    i28 = m.model(a, "2028").intermediates
    i33 = m.model(a, "2033").intermediates
    return {
        "made_by": "python applications/ch08_baryogenesis/tdepth/derive_tdepth.py",
        "date": "2026-12-22",
        "cards": ["R4-ch08-N02", "R4-ch08-N03", "R4-ch08-N04", "R4-ch08-N02-F"],
        "rule": "At most A rotations in flight, one workspace qubit each. A rotation takes t_rot T gates in sequence. "
                "T-depth of n steps = n ceil(N_rot per step / A) t_rot. Serial on one machine.",
        "y2028": derive_2028(a, i28),
        "y2033": derive_2033(a, i33),
        "first_result": derive_first(a, i33),
    }


def _flat(x, prefix=""):
    if isinstance(x, dict):
        for k, v in x.items():
            yield from _flat(v, f"{prefix}{k}.")
    elif isinstance(x, (list, tuple)):
        for n, v in enumerate(x):
            yield from _flat(v, f"{prefix}{n}.")
    else:
        yield prefix[:-1], x


def differences(new: dict, old: dict, rel: float = 1e-9) -> list:
    """Keys whose values differ between a fresh derivation and the stored file."""
    fa, fb = dict(_flat(json.loads(json.dumps(new)))), dict(_flat(old))
    bad = [k for k in set(fa) ^ set(fb)]
    for k in set(fa) & set(fb):
        x, y = fa[k], fb[k]
        if isinstance(x, (int, float)) and isinstance(y, (int, float)) and not isinstance(x, bool):
            if not math.isclose(x, y, rel_tol=rel, abs_tol=1e-12):
                bad.append(k)
        elif x != y:
            bad.append(k)
    return sorted(bad)


def main(argv) -> int:
    res = derive()
    if "--check" in argv:
        bad = differences(res, json.loads(OUT.read_text()))
        print("stored file agrees" if not bad else f"differs in: {bad}")
        return 1 if bad else 0
    OUT.write_text(json.dumps(res, indent=1) + "\n")
    y, z, f = res["y2028"], res["y2033"], res["first_result"]
    o = y["former_input"]
    print(f"2028  derived {y['derived_band'][0]:.5g}-{y['derived_band'][1]:.5g}  input {y['model_input_scaled'][0]:.5g}-"
          f"{y['model_input_scaled'][1]:.5g}  F* {y['derived_f_star'][0]:.1f}-{y['derived_f_star'][1]:.1f} against "
          f"{y['model_f_star'][0]:.1f}-{y['model_f_star'][1]:.1f}")
    print(f"      former input {o['scaled'][0]:.5g}-{o['scaled'][1]:.5g}  F* {o['f_star'][0]:.1f}-{o['f_star'][1]:.1f}")
    for A, v in y["by_rotations_in_flight"].items():
        print(f"      A = {A}: step structure {v['step_structure_t_depth']:.5g}, circuit layers "
              f"{v['circuit_rotation_layer_t_depth']:.5g}, circuit slots {v['circuit_slot_schedule_t_depth']:.5g}")
    print(f"2033  derived {z['step_structure_t_depth'][0]:.4g}-{z['step_structure_t_depth'][1]:.4g}  input "
          f"{z['model_input'][0]:.4g}-{z['model_input'][1]:.4g}  ratio {z['derived_over_input'][0]:.4f}, "
          f"{z['derived_over_input'][1]:.4f}")
    print(f"first derived {f['step_structure_t_depth'][0]:.4g}-{f['step_structure_t_depth'][1]:.4g}  input "
          f"{f['model_input'][0]:.4g}-{f['model_input'][1]:.4g}  ratio {f['derived_over_input'][0]:.4f}, "
          f"{f['derived_over_input'][1]:.4f}")
    print(f"first result without the bath ancillas: +{f['percent_longer_step_structure']:.1f}% derived, "
          f"+{f['percent_longer_model']:.1f}% at the input, printed about {f['printed_percent']}%")
    print(f"wrote {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
