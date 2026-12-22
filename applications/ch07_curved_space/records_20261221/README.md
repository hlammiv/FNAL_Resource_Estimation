# Ch. 7: records for the referee cards of 2026-12-21

Each script reads the model `estimates/ch07_curved_space.py`, writes a text file and a JSON file beside itself, and
changes no model value. Run each from this folder. All of them are serial on one core.

| card | script | command | what the stored output says |
|---|---|---|---|
| R4-ch07-N01 | `prep_2028_count.py` | `python3 prep_2028_count.py > prep_2028_count.txt` (about two minutes) | A counted candidate for the 2028 in-vacuum preparation, beside the stated 3e4 T. |
| R4-ch07-N02 | `workspace_count.py` | `python3 workspace_count.py > workspace_count.txt` | The workspace the steps need, beside the allowance N_anc = 30 to 50. |
| R4-ch07-N03, R4-ch07-S05 | `depth_2033.py` | `python3 depth_2033.py > depth_2033.txt` (about a minute) | Rotation layers and T-depth of the explicit 2033 step, beside the factory.json record and the phasing model. |
| R4-ch07-S02 | `read_time.py` | `python3 read_time.py > read_time.txt` | Which observable still changes late in the 2033 run. |

## R4-ch07-N01: the 2028 preparation (differs from the model, model unchanged)

The model keeps `t_prep_2028` = 3e4 T, tagged Stated. The room under the 1e5 target is 31,297 T beside the 68,703 T
of evolution. The candidate is a product Gaussian state (192 rotations) followed by layers of the model's own link
phase (1728 rotations per layer) and kinetic block.

| link layers | rotations added | preparation T | over 3e4 | worst shell error, m = 1 and 1.4 H_inf |
|---|---|---|---|---|
| 1 | 1920 | 39,923 | 1.33 | 25% and 14% |
| 2 | 4416 (+768 T) | 93,445 | 3.11 | 6.7% and 2.9% |
| 3 | 6912 (+1536 T) | 147,641 | 4.92 | 1.7% and 1.1% |

With one layer the shot is 108,626 T, 8.6% over the target, and the lowest shell is 14 to 25% from the target
state. The benchmark asks for 5% on that shell. Two layers reach 3 to 7% and do not fit. The same circuits in
phasing groups of 32 cost 40,920, 60,602 and 80,410 T per shot and need 37 workspace qubits, more than the low
end of N_anc. On the retired K = 4 benchmark one link layer is 18,590 T, near the 2e4 stated then. The link
layer grows as n_q^2, so scaling 2e4 by the qubit ratio 192/128 undercounts it. Not checked: the digitization
error of the preparation on the K = 8 grid, the k = 0 mode, and other circuit families.

Still owed by the author: a compiled preparation, or a ruling on which of these the benchmark takes.

## R4-ch07-N02: the workspace (count 10 and 6 beside 30 to 50, registers unchanged)

The steps need 10 synthesis ancilla at the ten-factory rate with plain synthesis (2028, and the 2033 record). With
phasing groups at 2033 they need 6 inside N_anc, and the 31 carry qubits of one group are added to the register
beside N_anc. Z-string rotations, the QFT, the switch-on, the out-mode change and the evolution control need none.
Between 20 and 40 qubits of the allowance at 2028, and 24 to 44 at 2033, are assigned to no step. The 2028 T-depth
input does use the whole allowance as rotations in flight. Registers at the counted need would be 202 (2028) and
1037 (2033). The model keeps 222 to 242 and 1061 to 1081.

## R4-ch07-N03: the 2033 T-depth record (not reproduced)

The record of 27 to 92 rotation layers per step came from factory.json, which is not on record. The explicit step
has 24,375 rotations. Its greedy schedule gives 110 layers per step with no limit on rotations in one layer
(T-depth 6.7e7, F* 223), and 487 and 813 layers with at most 50 and 30 in one layer, the N_anc allowance (F* 50
and 30). A depth of 27 or 92 layers would need 903 or 265 rotations in one layer. If the Jordan-Wigner tails of
the hop strings block their qubits the step has 4944 layers (F* 5.0). The record is thus below every schedule
derived here. Since card R4-ch07-S05 the model no longer uses it: the 2033 T-depth is derived in `_model_2033`
from the phasing groups. The input `t_depth_layers_per_step_2033` stays as a record and is read only when
`hwp_2033 = 0`.

## R4-ch07-S05: check of the phasing sets

`depth_2033.py` labels every rotation of the step with its equal-angle set. There are 315 sets per step (60 of
size 25, 120 of size 50, 135 of size 125) and no two members of a set share a qubit or a mode. In groups of 32
they give 4725 synthesized rotations, 22,890 ANDs, 840 groups and 6810 AND layers per step, the model's values.
With one group in flight the step has 30,579 T layers and 6810 measurement layers. The shot has T-depth 6.29e8
and F* = 7.4, so its wall time is set by the reaction time: 7686 s against 4680 s at the ten-factory rate.

## R4-ch07-S02: the read time

Part 1 reads the stored exact runs of the reduced instance (`../calibration_20261004/exact_chi_*.json`). Against
the value at m_phi t = 1000 the scalar shell is off by 16 to 59% at t = 100, 17 to 26% at 200, 1.8 to 8.9% at 400
and 2.9 to 10.8% at 700, over the three coupling sets. The fermion shell is within 2.1% from t = 100 and within
0.8% from 400. Part 2 runs the mean-field proxy of the 5^3 instance to the same read times. There the condensate
does not decay and no shell settles: fermion shells above 0.05 move by 9 to 18% between 400 and 1000, and the most
occupied scalar shell by 8% to a factor of 3.5. The proxy has no back-reaction, so part 2 is a check on the trend
and not a second measurement.
