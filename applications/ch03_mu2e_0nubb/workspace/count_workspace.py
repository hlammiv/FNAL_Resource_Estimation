"""Counted workspace of the Ch. 3 registers, beside the registers the model holds.

Card R4-ch03-N08, author comment "we need to rework both inputs", 2026-12-21. The two inputs were
Assumptions.n_anc_2028 = 80-130 (the 2028 register 120-170 LQ) and Assumptions.n_anc = 50-150 (every 2033
register, 74-174 LQ for 27Al). Both were allowances with no count behind them. This script counts the workspace
each construction needs and writes workspace_count.json.

Card R4-ch03-N08-F, option (b), 2026-12-22: the model takes these counts. Its inputs are now n_anc_2028 = 51-66
and n_anc = 38-60, and each counted 2033 row takes its own count (ch03 counted_register_2033). The count here
does not read the model's registers. It reads the modes, the Trotter steps and the string counts, so
model_equals_count compares two counts. The allowances and the registers they gave are kept under
*_before_2026_12_22 (ch03 N_ANC_ALLOWANCE_BEFORE_N08F).

2028. The count is the allocation of the built circuit, circuits/ch03_he4_dipole_hadamard (counts.json and the
qubit declarations of the exported QASM files). Each register is re-derived here from its rule and compared:
  sys    40          the modes
  enum   L           index register of the sparse load, L = ceil(log2 D) (arXiv:2310.18410)
  fou    b           phase-gradient state for the amplitude-angle rotations (arXiv:1812.00954), b = 13 from
                     2 pi L / 2^b <= load_angle_error
  pool   max(2b - 1, 4L - 3, k)   one shared workspace. Step 1 of the load: the b-bit angle register and the
                     b - 1 carries of the adder (arXiv:1709.06648). Steps 2 to 6: the (2L - 1)-bit identifier
                     and the 2L - 2 ANDs of one multi-controlled flip (arXiv:2310.18410). The insertion: the
                     ANDs of the controlled unary iteration (arXiv:1805.03662). Every AND is erased by
                     measurement (arXiv:1709.06648), so no register is added for uncomputation.
  addr   k           LCU address, k = ceil(log2 24) = 5
  test   1           the Hadamard-test qubit
Amplitude estimation has no circuit. Its register is the model's formula (mlae_2028): the reflection about
zero on 40 + L(D = 600) + k + 1 qubits with one AND ancilla per control beyond the second, plus the Fourier state.

2033. No circuit exists. The count follows the construction the model costs, stage by stage:
  system                 4 N_orb modes
  phase register  p      1 qubit if the phase bits are measured one at a time on a recycled qubit
                         (semiclassical Fourier transform, arXiv:quant-ph/9511007. One ancilla also in
                         arXiv:2102.11340), up to ceil(log2 N_Trotter) qubits for a coherent register that
                         counts every controlled Trotter step
  rotations       2 G    G = trotter_concurrency = 12 rotations in flight. Each holds the parity of its
                         Pauli string on one ancilla, because the strings of a layer overlap
                         (trotter/commuting_schedule.py). The synthesis convention behind c_T uses one more
                         ancilla per rotation (arXiv:1404.5320, "one ancilla qubit and measurement")
  address         k      k = ceil(log2 Gamma) for the one block-encoding query. Its PREPARE is a rotation
                         tree with no workspace of its own and runs beside the preparation (depth_2033)
  SELECT          k      ANDs of the controlled unary iteration (arXiv:1805.03662, "only log L ancillae"),
                         erased by measurement
  test            1
Stages: the preparation holds system + p + 2G + k. The query holds system + k + k + 1, plus p for a pair, whose
daughter projection reuses the phase register. The register is the larger stage. The model costs no lookup
table and no phase-gradient register in 2033: PREPARE is a rotation tree and rotations are synthesized.
The low end takes p = 1 and the selection-rule Gamma. The high end takes the coherent phase register at the
top of the c_proj band and the dense Gamma.

Usage (repository root): python3 applications/ch03_mu2e_0nubb/workspace/count_workspace.py
"""
import json
import math
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))
from estimates import ch03_mu2e_0nubb as ch3  # noqa: E402

CIRC = ROOT / "circuits" / "ch03_he4_dipole_hadamard"

SOURCES = {
    "sparse load: index register L, identifier 2L - 1, flip ladder 2L - 2": "arXiv:2310.18410 (bib key arxiv_2310_18410)",
    "phase-gradient state of b qubits for the angle rotations": "arXiv:1812.00954 (arxiv_1812_00954)",
    "b-bit adder with b - 1 carries, AND erased by measurement": "arXiv:1709.06648 (arxiv_1709_06648)",
    "controlled unary iteration over Gamma items, ceil(log2 Gamma) ANDs": "arXiv:1805.03662 (Babbush_PRX_2018)",
    "one synthesis ancilla per rotation": "arXiv:1404.5320, Phys. Rev. Lett. 114, 080502 (the report's synthesis "
                                          "source, common.SYNTHESIS_SRC)",
    "phase bits on one recycled qubit": "arXiv:quant-ph/9511007, Phys. Rev. Lett. 76, 3228. One ancilla also in "
                                        "arXiv:2102.11340, PRX Quantum 3, 010318",
}


def qasm_registers(path):
    reg = {}
    with open(path) as f:
        for _ in range(40):
            m = re.match(r"\s*qubit\[(\d+)\]\s+(\w+);", f.readline())
            if m:
                reg[m.group(2)] = int(m.group(1))
    return reg


def count_2028(a):
    r = ch3.model(a, "2028")
    it = r.intermediates
    counts = json.loads((CIRC / "counts.json").read_text())
    system = it["system_qubits"]
    k = math.ceil(math.log2(ch3.he4_dipole(a)["gamma_lcu"]))
    rows = {}
    for d, tag in ((int(a.d_plausible.lo), "D100"), (int(a.d_amplitudes.value), "D600")):
        L = math.ceil(math.log2(d))
        b = ch3.load_angle_cost(a, d)["b"]
        rule = dict(sys=system, enum=L, pool=max(2 * b - 1, 4 * L - 3, k), fou=b, test=a.test_qubits.value, addr=k)
        built = counts["circuit"][f"{tag}_measured"]["registers"]
        qasm = qasm_registers(CIRC / f"he4_dipole_{tag}_measured.qasm")
        rows[str(d)] = dict(
            L=L, b=b, k=k, by_rule=rule, built=built, qasm_declared=qasm,
            pool_candidates=dict(step1_angle_register_and_carries=2 * b - 1, steps2_6_identifier_and_ladder=4 * L - 3,
                                 insertion_select_ands=k),
            logical_qubits_by_rule=sum(rule.values()),
            logical_qubits_built=counts["without_prepare_dagger"]["circuit"][f"{tag}_measured"]["logical_qubits"],
            workspace_above_system=sum(rule.values()) - system,
            rule_equals_built=rule == built == qasm)
    lo, hi = rows[str(int(a.d_plausible.lo))], rows[str(int(a.d_amplitudes.value))]
    ml = it["mlae"][0]
    mlae = dict(reflection_qubits=ml["reflection_qubits"], reflection_ands=ml["reflection_ands"],
                fourier_state=hi["b"], logical_qubits=it["mlae_peak_lq"],
                workspace_above_system=it["mlae_peak_lq"] - system, built=False,
                note="formula of mlae_2028, no circuit")
    return dict(
        construction="Hadamard-test shot as built, D = 100 and 600",
        by_d=rows,
        counted_register=(lo["logical_qubits_by_rule"], hi["logical_qubits_by_rule"]),
        counted_workspace=(lo["workspace_above_system"], hi["workspace_above_system"]),
        amplitude_estimation=mlae,
        model_register=it["lq_sum"], model_allowance=it["n_anc"],
        model_equals_count=tuple(it["lq_sum"]) == (lo["logical_qubits_by_rule"], hi["logical_qubits_by_rule"]),
        register_before_2026_12_22=it["lq_allowance_superseded_2026_12_22"],
        allowance_before_2026_12_22=it["n_anc_allowance_superseded_2026_12_22"],
        model_field="Assumptions.n_anc_2028", model_circuit_field=tuple(int(x) for x in a.circuit_logical_qubits.value),
        rfi_register=it["rfi_lq_2028"])


def count_2033(a):
    G = int(a.trotter_concurrency.value)
    rot = 2 * G
    s = ch3.survey(a)
    simp = ch3.simplified_0nubb(a)
    band = ch3._band(a.gap_mev)
    old = ch3.N_ANC_ALLOWANCE_BEFORE_N08F["2033"]
    rows = {}

    def row(label, modes, n_trotter, gammas, pair, model_lq, printed):
        p = (1, math.ceil(math.log2(n_trotter[1])))
        k = tuple(math.ceil(math.log2(g)) for g in gammas)
        out = dict(label=label, modes=modes, n_trotter=n_trotter, gamma=gammas, pair=pair,
                   phase_register=p, rotation_ancillae=rot, address=k, select_ands=k, test=a.test_qubits.value)
        prep = tuple(modes + p[i] + rot + k[i] for i in (0, 1))
        query = tuple(modes + 2 * k[i] + a.test_qubits.value + (p[i] if pair else 0) for i in (0, 1))
        reg = tuple(max(prep[i], query[i]) for i in (0, 1))
        out.update(stage_preparation=prep, stage_query=query, counted_register=reg,
                   counted_workspace=tuple(x - modes for x in reg),
                   model_register=model_lq, model_allowance=tuple(x - modes for x in model_lq),
                   model_equals_count=tuple(model_lq) == reg,
                   register_before_2026_12_22=tuple(modes + x for x in old),
                   allowance_before_2026_12_22=old, paper=printed)
        return out

    al = s["al_sd"]
    nt_al = ch3.n_trotter(a, (a.gap_al27_usdb_mev.value, a.gap_al27_usdb_mev.value))
    rows["al_sd"] = row("27Al sd (2033 target)", al["qubits"], nt_al,
                        (al["gamma_ins"]["gamma"], al["gamma_ins_dense"]["gamma"]), False, al["lq"],
                        "app11 2033 target, Logical qubits. Survey table row 1. Table 1.1 2033 cell")
    # the same shot read out directly in the Z basis, which is how the 2033 target counts its shots. No query.
    p_al = rows["al_sd"]["phase_register"]
    rows["al_sd"]["direct_readout_register"] = tuple(al["qubits"] + p_al[i] + rot for i in (0, 1))
    for key, label in (("pf", "48Ca/48Ti pf"), ("jj44", "76Ge/76Se, 82Se/82Kr jj44"), ("mo_ru", "100Mo/100Ru"),
                       ("jj55", "130Te/130Xe, 136Xe/136Ba jj55")):
        c = s[key]
        rows[key] = row(label, c["qubits"], ch3.n_trotter(a, band),
                        (c["gamma_ins"]["gamma"], c["gamma_ins_dense"]["gamma"]), True, c["lq"], "app11 survey table")
    f = simp["f7p3_projection"]
    rows["f7p3"] = row("48Ca/48Ti f7/2 p3/2 (validation stage)", f["modes"], f["n_trotter"],
                       (f["gamma"], f["gamma"]), True, f["lq"], "app11 2033 target, validation stage row")
    return dict(construction="Trotter projection with %d rotations in flight, then one block-encoding query" % G,
                in_flight=G, rows=rows, model_field="Assumptions.n_anc",
                model_n_anc=ch3._band(a.n_anc),
                counted_workspace_band=(min(r["counted_workspace"][0] for r in rows.values()),
                                        max(r["counted_workspace"][1] for r in rows.values())),
                not_in_the_2033_construction=["lookup table", "phase-gradient register"],
                rfi_register=a.rfi_lq_2033.value)


def main():
    a = ch3.Assumptions()
    out = dict(card="R4-ch03-N08", date="2026-12-21",
               applied="R4-ch03-N08-F option (b), 2026-12-22",
               note="Counted workspace beside the model's registers. The model takes these counts since "
                    "2026-12-22. The allowances it held before are under *_before_2026_12_22.",
               sources=SOURCES, era_2028=count_2028(a), era_2033=count_2033(a))
    (HERE / "workspace_count.json").write_text(json.dumps(out, indent=1) + "\n")
    e28, e33 = out["era_2028"], out["era_2033"]
    print("2028  counted", e28["counted_register"], "workspace", e28["counted_workspace"],
          "| amplitude estimation", e28["amplitude_estimation"]["logical_qubits"],
          "| model", e28["model_register"], "workspace", e28["model_allowance"],
          "| before 2026-12-22", e28["register_before_2026_12_22"])
    for d, r in e28["by_d"].items():
        print("   D =", d, r["by_rule"], "sum", r["logical_qubits_by_rule"], "built", r["logical_qubits_built"],
              "equal" if r["rule_equals_built"] else "DIFFER")
    for key, r in e33["rows"].items():
        print(f"2033  {key:6s} modes {r['modes']:3d}  p {r['phase_register']}  rot {r['rotation_ancillae']}  k {r['address']}"
              f"  prep {r['stage_preparation']}  query {r['stage_query']}  counted {r['counted_register']}"
              f"  workspace {r['counted_workspace']}  | model {tuple(r['model_register'])}"
              f"  | before 2026-12-22 {tuple(r['register_before_2026_12_22'])}")
    print("2033  al_sd direct readout, no query:", e33["rows"]["al_sd"]["direct_readout_register"])


if __name__ == "__main__":
    main()
