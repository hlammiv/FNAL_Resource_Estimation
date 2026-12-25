"""Layer schedule of the triton circuit on its 909-LQ register, re-derived from the term structure.

Record since cards MD1223-97 (2026-12-25): the 2033 target is 12C on 8^3, and the triton is the check of the method
(triton_check in the model). The stored json is unchanged and keeps its key effect_on_2033.

Card MD1223-08-N, 2026-12-23 (accepted option (a)). estimates/ch02_nu_nucleus.py holds the rotation layers of each
circuit part as LAYERS_TRITON (was LAYERS_2033). This script rebuilds them from the six-mode Fourier block, the 22 on-site Pauli strings of
triton_resources.json and the register table, compares them with the model, and records what other schedules would give.

    python applications/ch02_neutrino_nucleus/2033_model_study/layer_schedule.py            # print the comparison
    python applications/ch02_neutrino_nucleus/2033_model_study/layer_schedule.py --write    # also store the json

A layer of w commuting rotations runs in ceil(w / m) rounds, with m the rotations in flight.
  loading    875 clean qubits: 864 occupation qubits not yet written, 10 scratch, 1 synthesis. A rotation in flight holds
             one parity qubit and one synthesis qubit, so m = 437.
  evolution  44 clean qubits: 27 coordinate and 5 spin/decoding qubits back at zero, 10 scratch, 1 sorting flag, 1
             synthesis. The rotations act in place, so m = 44.
Assumed: the loader as a multiplexor in the commuting-parity form (Moettoenen et al., quant-ph/0407010, cited from
memory) with fan-out onto the idle qubits, a Givens rotation in two layers of two rotations, the momentum phases as two
rotations per mode in series, the ANDs in series, and Clifford gates and routing at no time. No circuit is compiled.
"""
import itertools
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))

from estimates import ch02_nu_nucleus as m  # noqa: E402

OUT = HERE / "layer_schedule.json"
CARD, DATE = "MD1223-08-N", "2026-12-23"
SITES, MODES = 216, 864
LOADER_BITS = 20
CLEAN_LOADING = {"occupation": 864, "arithmetic_scratch": 10, "synthesis": 1}
CLEAN_EVOLUTION = {"coordinates": 27, "spin_and_decoding": 5, "arithmetic_scratch": 10, "sorting_flag": 1, "synthesis": 1}


def givens_network(n=6):
    """Widths of the layers of the Givens elimination of triton_resources.py, each rotation as early as possible."""
    ready, layer_of = [0] * n, []
    for col in range(n - 1):
        for row in range(n - 1, col, -1):
            lay = max(ready[row - 1], ready[row]) + 1
            ready[row - 1] = ready[row] = lay
            layer_of.append(lay)
    return [layer_of.count(k) for k in range(1, max(layer_of) + 1)]


def rank_f2(vectors):
    basis = []
    for v in vectors:
        for b in basis:
            v = min(v, v ^ b)
        if v:
            basis.append(v)
    return len(basis)


def in_place_layers(vectors, size=4):
    """Exact search: two copies of each string (with and without the Hadamard ancilla) split into layers of `size`
    strings that are independent over F_2, which a CNOT circuit puts on the `size` qubits of one site."""
    def rec(rest):
        if not rest:
            return []
        for combo in itertools.combinations(range(1, len(rest)), size - 1):
            layer = [rest[0]] + [rest[i] for i in combo]
            if rank_f2(layer) == size:
                tail = rec([v for i, v in enumerate(rest) if i and i not in combo])
                if tail is not None:
                    return [layer] + tail
        return None

    layers = rec(sorted(vectors) * 2)
    if layers is None:
        raise AssertionError("no split into in-place layers")
    return len(layers)


def potential():
    """Strings and in-place layers per site of one controlled potential layer."""
    strings = [s for s, _ in json.loads((HERE / "triton_resources.json").read_text())["onsite_nonidentity_paulis"]]
    diag = [sum(1 << i for i, c in enumerate(s) if c == "Z") for s in strings if set(s) <= {"I", "Z"}]
    off = [s for s in strings if set(s) & {"X", "Y"}]
    # An off-diagonal string is XXXX times an even Z string. A Clifford sends XXXX to one Z and the even strings, a
    # space of rank 3, to the other three. The Z part is the set of Y positions, and dropping one bit of an even
    # string loses nothing.
    if any(set(s) & {"I", "Z"} or s.count("Y") % 2 for s in off):
        raise AssertionError("an off-diagonal string is not XXXX times an even Z string")
    off_vec = [1 | (sum(1 << i for i, c in enumerate(s) if c == "Y") & 0b111) << 1 for s in off]
    return {"diagonal_strings": len(diag), "off_diagonal_strings": len(off),
            "ranks": [rank_f2(diag), rank_f2(off_vec)], "layers": [in_place_layers(diag), in_place_layers(off_vec)]}


def rounds(widths, in_flight):
    return sum(math.ceil(w / in_flight) for w in widths)


def interleaved_chain():
    """Depth of the Gray-code chain when the first half of level k starts as soon as level k - 2 is done."""
    done = {-2: 0, -1: 0}
    for k in range(LOADER_BITS):
        half = 2 ** k // 2
        done[k] = max(done[k - 2] + half, done[k - 1]) + 2 ** k - half
    return done[LOADER_BITS - 1]


def layers(evolution, loader, givens_in_series=False):
    """Rotation layers per part with `evolution` rotations in flight in the evolution and `loader` loader layers."""
    blocks = 4 * SITES // 6                                   # six-mode blocks of one direction
    per_direction = []
    for w in givens_network():
        per_direction += [w * blocks] * 4 if givens_in_series else [2 * w * blocks] * 2
    per_direction.append(6 * blocks)
    momentum, pot = [MODES] * 2, [4 * SITES] * sum(potential()["layers"])
    r25, r50 = m.counts("triton", 25)[0], m.counts("triton", 50)[0]
    if 25 * (6 * sum(per_direction) + sum(momentum) + sum(pot)) != r50 - r25:
        raise AssertionError("the layers do not hold the model's rotations")
    return {"loader": max(loader, 7),                         # 21 centre-of-mass rotations, 3 coordinates x 7, beside it
            "current": rounds([MODES // 2], evolution) + 1, "transform": 3 * rounds(per_direction, evolution),
            "momentum": rounds(momentum, evolution), "potential": rounds(pot, evolution)}


def effect(table) -> dict:
    """The triton numbers with the layer table replaced. The model itself is not edited."""
    kept = m.LAYERS_TRITON
    try:
        m.LAYERS_TRITON = table
        i = m.triton_check(m.Assumptions())
    finally:
        m.LAYERS_TRITON = kept
    return {"layers": table, "t_depth_by_time": i["t_depth_by_time"], "f_star_by_time": i["f_star_by_time"],
            "wall_per_shot_by_time_s": i["wall_per_shot_by_time_s"],
            "wall_first_result_d": i["wall_first_result_s"][0] / 86400, "wall_campaign_d": i["wall_campaign_s"][0] / 86400}


def derive() -> dict:
    loading, evolution = sum(CLEAN_LOADING.values()), sum(CLEAN_EVOLUTION.values())
    levels = [2 ** k for k in range(LOADER_BITS)]
    fan_out = rounds(levels, loading // 2)
    derived = layers(evolution, fan_out)
    ands = sum(ccx // (2 * n - 3) * (n - 1) if n else ccx for _, ccx, n in m.TOFFOLI_ITEMS_TRITON)
    return {"card": CARD, "date": DATE,
            "command": "python applications/ch02_neutrino_nucleus/2033_model_study/layer_schedule.py --write",
            "clean_qubits": {"loading": CLEAN_LOADING, "evolution": CLEAN_EVOLUTION},
            "rotations_in_flight": {"loading": loading // 2, "evolution": evolution},
            "givens_layer_widths": givens_network(), "potential_per_site": potential(),
            "rotation_layers": {"model": dict(m.LAYERS_TRITON), "derived": derived},
            "and_layers": {"model": m.depth_triton(m.Assumptions(), 100)["and_layers"], "derived": ands},
            "clean_qubits_if_every_term_ran_at_once": {"loading": 2 * levels[-1], "evolution": MODES},
            "effect_on_2033": {
                "model": effect(derived),
                "givens_rotations_in_series": effect(layers(evolution, fan_out, givens_in_series=True)),
                "evolution_on_scratch_and_synthesis_only": effect(layers(11, fan_out)),
                "loader_as_interleaved_gray_code_chain": effect(layers(evolution, interleaved_chain())),
                "loader_as_gray_code_chain": effect(layers(evolution, sum(levels)))}}


def main(write: bool) -> None:
    text = json.dumps(derive(), indent=1)
    print(text)
    if write:
        OUT.write_text(text + "\n")


if __name__ == "__main__":
    main("--write" in sys.argv[1:])
