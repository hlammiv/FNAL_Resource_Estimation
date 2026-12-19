"""Physical scenarios of the bicycle-architecture reproduction, as data.

Each reproduction directory gets a copy of this table as scenarios.json, and reproduce.py
(qac/reproduce_bicycle.py) runs IBM's public compiler for the bicycle architecture on the
circuit once per scenario. The architecture is that of Yoder et al., "Tour de gross",
arXiv:2506.03094: modules of one bivariate bicycle code block with a logical processing unit,
joined in a line by adapters, and one T factory.

What comes from where
    code, model          arguments of the tool. `model` names one of the timing and error
                         presets of `bicycle_numerics`, which hold Table 2 of the paper
    module, factory      physical qubits of the parts, Table 1 of the paper: the code block c,
                         the logical processing unit u, the adapter between modules a, the T
                         factory f and its adapter a'. The tool does not count physical
                         qubits. reproduce.py applies Eq. (25), q = M (c + u + a) - a + a' + f,
                         with M = ceil(n / 11) modules for n logical qubits (Sec. 3.1)
    timestep_ns          OUR ASSUMPTION. The paper counts time in timesteps, one physical
                         operation each, and gives no duration. A syndrome cycle averages 8
                         timesteps (Sec. 2.2). We take one syndrome cycle per microsecond, the
                         figure of IBM's decoder paper (Müller et al., arXiv:2506.01779,
                         Sec. VII), so that the clock matches the surface-code scenarios
    max_error            failure budget of one shot for the tool's total (instructions, idling
                         and T injections). The synthesis error is separate: every rotation is
                         synthesized to eps_syn / N_rot, so the rotations together stay
                         within the source's eps_syn. The code is imposed, so the tool's
                         total can come out above the budget. reproduce.py keeps such a
                         scenario with its failure probability and says so in `synthesis`

The gross code [[144,12,12]] is left out. With the tool's presets our four circuits fail on
it with a probability above the budget at both published error rates.

The circuits of Chs. 3 and 8 were added later with the same two scenarios. The two Ch. 8
circuits have about 40,000 synthesized rotations each, and at p = 1e-3 their failure
probability on the two-gross code is above the budget. That scenario stays in their records,
marked. The 8x8 circuit takes 26 modules, more than any other record. The tool sets no limit
on the number of modules in the line.
"""

from __future__ import annotations

from .scenarios import QAC_BUDGET

HEADLINE = "bicycle-two-gross-p1e3"
REPRODUCTION_ID = "tour-de-gross-2026-12"

# Which file of a circuit with a measured and a unitary variant this reproduction is given
# (qac/instances.py, qac/stage.py): "measured", the record's circuit, or "unitary" for a tool
# that cannot take mid-circuit measurement with feed-forward. This tool cannot, for two
# reasons. Qiskit 2.6.3 reads both forms of `if (bit) { ... }` in our files, and its
# LitinskiTransformation then stops with "instructions not supported by the pass: if_else".
# It does take a mid-circuit measurement that no gate is conditioned on. The compiler's input
# (crates/bicycle_compiler/src/language.rs at the pinned commit) has two operations, a Pauli
# rotation and a Pauli measurement, each in a fixed basis. A Clifford gate that depends on an
# outcome changes the basis of every later rotation, and that has no place in a fixed list.
CIRCUIT_VARIANT = "unitary"

# The tool. Built from source at this commit; the binaries are not in this repository.
COMPILER_URL = "https://github.com/qiskit-community/bicycle-architecture-compiler"
COMPILER_COMMIT = "ad97e823fc4077a9ee3d5fe57cabc25b6d9201d6"
COMPILER_VERSION = "0.3.0"

TIMESTEPS_PER_CYCLE = 8          # arXiv:2506.03094 Sec. 2.2
CYCLE_NS = 1000                  # our assumption, see above
DATA_QUBITS_PER_MODULE = 11      # arXiv:2506.03094 Sec. 3.1
assert CYCLE_NS % TIMESTEPS_PER_CYCLE == 0

# arXiv:2506.03094 Table 1, two-gross code [[288,12,18]].
_TWO_GROSS = {"code": 576, "lpu": 158, "adapter": 34}


def _scenario(sid: str, label: str, p_phys: float, model: str, factory: dict) -> dict:
    return {
        "id": sid,
        "label": label,
        "platform": "bicycle architecture, modules in a line",
        "p_phys": p_phys,
        "code": "two-gross",
        "code_parameters": "[[288,12,18]]",
        "distance": 18,
        "model": model,
        "data_qubits_per_module": DATA_QUBITS_PER_MODULE,
        "module": dict(_TWO_GROSS),
        "factory": factory,
        "timestep_ns": CYCLE_NS // TIMESTEPS_PER_CYCLE,
        "timesteps_per_cycle": TIMESTEPS_PER_CYCLE,
        "max_error": QAC_BUDGET,
    }


SCENARIOS = (
    _scenario("bicycle-two-gross-p1e3", "Two-gross code", 1e-3, "two-gross_1e-3",
              {"kind": "cultivation", "qubits": 463, "adapter": 29}),
    _scenario("bicycle-two-gross-p1e4", "Two-gross code, lower error rate", 1e-4, "two-gross_1e-4",
              {"kind": "distillation", "qubits": 18600, "adapter": 49}),
)
IDS = [s["id"] for s in SCENARIOS]
assert HEADLINE in IDS and len(set(IDS)) == len(IDS)
