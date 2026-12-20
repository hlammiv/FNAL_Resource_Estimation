# Second independent review of Ch. 8 (2026-12-20)

The code of the review recorded in `../README.md`, section 10. It uses none of the checkers, tests or
claims of this folder: its own QASM parser and statevector simulator with mid-circuit measurement (`qparse.py`),
and a Hamiltonian and digitization built from the physics (`physics.py`). It reads the step files and
`manifest.json` of the folder above.

| file | what it checks |
|---|---|
| `count_struct.py` | gate counts of the step files and the headline assembly, AND uncompute by measurement with Pauli feed-forward. Seconds |
| `check_struct.py` | blocks and templates, lattice geometry, the diagonal phase on the whole register, the kinetic block per site. Writes `templates.pkl` in the current directory (`REVIEW2_TEMPLATES` overrides) |
| `dynamics.py INST LX LY NSTEPS` | small periodic lattices rebuilt from the templates: the circuit with every measurement sampled, against the Strang product, first order and exact evolution |
| `conv.py INST LX LY NSTEPS` | Strang at tau, tau/2, tau/4, tau/8 against exact evolution |

The two logs are the runs of the record:

    python3 check_struct.py
    python3 dynamics.py bubble_6x6_nphi16 2 2 20 > run_6x6tmpl_2x2_20.txt
    python3 dynamics.py family_8x8_nphi8 3 2 12 > run_8x8tmpl_3x2_12.txt

Each `dynamics.py` run takes a few minutes per initial state on one core.
