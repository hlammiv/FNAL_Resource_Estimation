# Proposed changes to QAC's schema v1.0

QAC's schema v1.0 was written for its first record, a quantum-chemistry estimate. The records in
`qac/claims/` need a few additions. `qac-claims-62513b3.patch` is the diff against QAC's repository
at commit `62513b3`. QAC's FeMoCo record validates with and without it, so the proposal changes no
existing record.

| file | change | why |
|---|---|---|
| `results.schema.json` | `inputs` may be an OpenQASM circuit (file, checksum, source path, parameters) in place of a chemistry Hamiltonian | Our input is a circuit file. The chemistry fields have no meaning for it |
| `results.schema.json` | `tooling.packages` has no fixed names and may be empty | v1.0 requires pins of `qdk-chemistry` and `qdk`. The other reproductions have neither, and the cost table needs the standard library only |
| `results.schema.json` | optional `tooling.container` (tool, version, image, image id) | QLX is distributed as a container image and is not a pip package |
| `results.schema.json` | optional `tooling.built_from_source` (tool, version, repository, commit) | IBM's bicycle compiler is built from its public source and is not a pip package |
| `results.schema.json` | optional `tooling.published_tables` (list of papers) | A cost table runs no estimator. The papers are its tooling |
| `results.schema.json` | optional `tool_counts` in a physical scenario, a map of names to numbers | A tool reports counts that have no field, such as modules, timesteps and T injections |
| `results.schema.json` | optional `derived` block: `hard_operations`, its convention and `eps_syn` | The report's main figure is a T count folded from Toffoli gates, T gates and rotations |
| `results.schema.json` | optional `logical_qubits` and `t_states_per_rotation` in a physical scenario | Both are chosen by the tool and are needed to read a comparison |
| `results.schema.json` | optional `architecture.reaction_time_ns` and `architecture.platform` | QLX devices carry a reaction time |
| `results.schema.json` | optional `scope` in a physical scenario. With `logical_schedule` the scenario needs no `architecture`, qubit counts or failure probability | The PBC compiler schedules Pauli measurements on a code-surgery cost model and does not count physical qubits. Its run time is a count of code cycles at an assumed cycle time |
| `results.schema.json` | `code.family` may be `bivariate_bicycle` or `qldpc`, with free `code.parameters` | The bicycle, walking cat and PBC scenarios use codes other than the surface code. The QDK scenarios use `code.parameters` to name a variant of the surface code |
| `results.schema.json` | a value of `inputs.parameters` may be one map of names to scalars | The Ch. 8 instance records its stand-in couplings as one named set |
| `estimate.schema.json` | figures and figure maps may hold `rotation_count` and `hard_operations` | The report states both |
| `estimate.schema.json`, `qacclaims/validate.py`, `qacclaims/build.py` | a third kind of record, `attempt`, in `estimates/attempt-<id>.yaml`: the tool, the scenarios, and an `outcome` with the status `stopped`, the message the script stopped with and the reason | v1.0 requires `results.json` and `run.json` in every directory under `reproductions/`. A run that stopped has neither, and leaving its directory out would hide that the tool was tried |
| `claim.schema.json` | `domain` may be `high_energy_physics` or `nuclear_physics` | v1.0 has no domain for these applications |
| `claim.schema.json`, `qacclaims/loader.py` | findings may name the two new figures, with their units | Follows from the two new figures |

An attempt holds the script and its inputs and no results. The validator requires its entry point
and refuses a `results.json` or a `run.json` beside it. An attempt may hold no number, as a
reproduction record may not. The built record lists attempts under `attempts`, apart from
`reproductions`, so no comparison is made from them.

The proposal adds no field for measurements with feed-forward. A tool that counts them puts the
counts in `tool_counts`.

`python -m qac.registry validate` applies the patch to a temporary copy of QAC's schemas and tools.
`python -m qac.registry validate --stock` leaves them as they are. The tests pin which rules of
v1.0 our records break, so a change at QAC shows up as a failing test.
