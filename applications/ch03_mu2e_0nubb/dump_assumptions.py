"""Print the Ch. 3 assumptions table from the live model.

Run from the repository root:

    python applications/ch03_mu2e_0nubb/dump_assumptions.py          # Markdown tables, grouped
    python applications/ch03_mu2e_0nubb/dump_assumptions.py --raw    # notes exactly as in the code

Every field of estimates.ch03_mu2e_0nubb.Assumptions is printed once, with its value, provenance tag
and source exactly as the code holds them. The note column is the code's note with internal
decision labels and edit history removed (see `clean`); --raw prints the notes verbatim. The script
fails if a field is missing from the grouping or listed twice, so the table cannot drift from the code.
"""

from __future__ import annotations

import re
import sys
from dataclasses import fields
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from estimates import ch03_mu2e_0nubb as m          # noqa: E402
from estimates.common import Provenance              # noqa: E402

# Groups follow the order of the Assumptions dataclass. Every field must appear exactly once.
GROUPS = [
    ("DOE reference budgets", [
        "rfi_lq_2028", "rfi_t_2028", "rfi_lq_2033", "rfi_t_2033"]),
    ("State preparation by projection, Eq. (Ngate11): 2033 and co-design cells", [
        "gap_mev", "gap_large_mev", "gap_small_mev", "dt_gev_inv", "n_trotter_quoted", "c_proj",
        "ch2_response_horizon_gev_inv", "eps_synth_total", "prep_lever"]),
    ("Registers, Eq. (Nq11)", [
        "qubits_per_orb", "n_orb_he4", "n_orb_sd", "n_orb_pf", "n_orb_jj44", "n_orb_jj55", "emax_first",
        "emax_converged_al", "emax_converged_ge", "mass_number_ge", "ho_orbitals_quoted", "n_anc",
        "n_anc_2028", "qrom_and_deficit", "test_qubits"]),
    ("Precision, shots, fault budget and wall-time conventions", [
        "eps_2028", "eps_mu2e", "eps_0nubb", "n_op_mu2e", "n_op_0nubb", "n_pairs_cross_check",
        "n_basis_scans", "n_survey_elements", "t_gate_s", "shot_overhead_s", "campaign_horizon_yr",
        "fault_budget"]),
    ("2028 benchmark: operator insertion, state load and amplitude estimation", [
        "t_be_topdown", "be_queries_2028", "gamma_trunc", "gamma_256", "gamma_512", "select_and_deficit",
        "insertion_t_per_toffoli", "qrom_t_per_amplitude", "d_amplitudes", "d_plausible", "he4_d_fid99",
        "he4_d_fid999", "he4_d_dipole_1pct", "li7_d_fid99", "li7_d_fid999", "li7_d_bias_fid99", "qrom_passes",
        "loads_per_shot", "load_angle_error", "mlae_estimator_constant", "mlae_m_max_cap", "circuit_ladder_t_depth",
        "circuit_logical_qubits", "meas_layer_s", "circuit_ladder_reaction_depth"]),
    ("2028 benchmark: the 4He dipole operator", [
        "he4_charge_radius_fm", "proton_radius_fm", "hbarc_mev_fm", "m_mu_mev", "m_nucleon_mev", "z_he4",
        "mass_number_he4"]),
    ("2033 deliverable: 27Al dipole factor, readout and T-depth", [
        "al27_charge_radius_fm", "z_al27", "mass_number_al27", "z_core_al27", "trotter_concurrency",
        "sd_spin_expectation", "sd_element_expectation", "direct_readout_variance", "projection_success",
        "first_result_scans", "eps_first_generic", "gap_al27_usdb_mev", "gap_al27_usdb_same_j_mev"]),
    ("2033 0nubb validation stage: 48Ca/48Ti truncation ladder and resonant-drive readout", [
        "gap_0plus_f7p3_ca48_mev", "gap_0plus_f7p3_ti48_mev", "gap_0plus_f7p3p1_ca48_mev",
        "gap_0plus_f7p3p1_ti48_mev", "gap_0plus_pf_ca48_mev", "gap_0plus_pf_ti48_mev",
        "gap_0plus_ensdf_ca48_mev", "gap_0plus_ensdf_ti48_mev", "gap_0plus_ensdf_mo100_mev",
        "gap_0plus_ensdf_ru100_mev", "eps_simplified", "lam_over_m_f7p3",
        "p_ref_f7p3", "lam_over_m_f7p3p1", "lam_over_m_pf", "p_ref_f7p3p1_record", "p_ref_pf_record",
        "lam_over_m_toy_f7p3_record", "lam_over_m_toy_f7p3p1_record", "lam_over_m_toy_pf_record",
        "rabi_bias_kb3g_f7p3", "rabi_bias_kb3g_f7p3p1", "rabi_drive_mev", "qdrift_eps", "rabi_shots"]),
    ("External comparison points and the utility box (not used in any T-count)", [
        "fq_light_nucleus_t", "ext_qubitization_sd_toffoli", "ext_qubitization_pb208_toffoli",
        "nme_spread"]),
]

# Notes whose text in the code is mostly edit history; these one-line readings replace them in the
# cleaned table (--raw shows the originals).
NOTE_OVERRIDES = {
    "load_angle_error": "angle-rounding error of the load, 2 pi L / 2^b (Low, Kliuchnikov and Schaeffer); "
                        "set equal to the per-shot synthesis budget",
    "insertion_t_per_toffoli": "4 T per temporary AND, uncomputed by measurement at 0 T (arXiv:1709.06648). Every "
                               "Toffoli of the shot is such an AND. The sources' own count (7 T until 2026-12-20)",
    "qrom_t_per_amplitude": "'D-1 Toffolis per QROM pass' from the source, at its own 4 T per AND (7 T until "
                            "2026-12-20); used only in the lookup-only comparison",
    "d_plausible": "lower end of the priced D band (1e2); D = 1e3 is kept only as a comparison point "
                   "(composed_fraction_at_d_hi)",
    "qrom_passes": "lookup-only accounting (load, uncompute, optional verification pass), kept for comparison; "
                   "the priced shot makes one complete load (loads_per_shot)",
    "trotter_concurrency": "commuting Trotter rotations in flight at once. An explicit schedule of the 27Al sd "
                           "step puts the 12900 strings in 1075 layers of 12 with no empty slot "
                           "(trotter/commuting_schedule.py). 12 keeps F* >= 10 at both band ends",
    "gap_mev": "generic gap band of the survey. It stands for the measured first excited 0+ energies of the jj44 "
               "and jj55 parents and daughters, 1.12-1.96 MeV for seven of eight. 136Xe at 2.58 MeV lies above "
               "it (gaps/ensdf_first_excited_0plus.json)",
    "gap_large_mev": "bounding case. No measured first excited 0+ of a jj44 or jj55 pair reaches it, the "
                     "largest is 2.58 MeV (136Xe). No derivation on record",
    "dt_gev_inv": "Trotter step, chosen and not derived. Error check on the 27Al sd USDB Hamiltonian "
                  "(trotter/trotter_error.py): ground-state infidelity 6.9e-6, gap shift 4.6e-6 of the gap, "
                  "<O_SD> shift 1.7e-6 of itself at this step, growing as dt^2",
    "emax_converged_al": "upper end 10 is the 11 major shells of the 27Al mu-e conversion calculation "
                         "(arXiv:2412.04545, text checked). Lower end 8 has no source on record",
    "emax_converged_ge": "lower end 10: 76Ge matrix element computed to e_Max = 10 and extrapolated "
                         "(arXiv:2308.15634, Fig. 1b). Upper end 14: 'clear convergence by e_max = 14' "
                         "(arXiv:2008.06588, not in the report bibliography yet)",
    "n_anc": "COMPUTED: counted workspace of the 2033 registers, the smallest and the largest over the six "
             "counted rows. Per row: 27Al sd 39-53, pf 41-58, jj44 41-58, 100Mo/Ru 42-59, jj55 43-60, f7/2 p3/2 "
             "38-50. It follows the construction the model costs, with no circuit behind it. The Rabi-readout "
             "rows and the oscillator ladder have no count and take this band (an allowance of 50-150 until "
             "2026-12-22)",
    "n_anc_2028": "COMPUTED: workspace of the Hadamard-test shot as built, above the 40 system qubits, at D = 100 "
                  "and D = 600. The count by rule equals the built circuit register by register. With the system "
                  "qubits it is circuit_logical_qubits, 91-106 (an allowance of 80-130 until 2026-12-22)",
    "sd_spin_expectation": "<S_p>(27Al) in sd, an estimate pending a shell-model value",
    "direct_readout_variance": "per-shot variance of the direct (basis-rotated Z) readout of the SD one-body "
                               "operator, ~1 (estimate); worst case x8.3 (Popoviciu bound)",
    "projection_success": "heralded ground-state projection success p for deformed 27Al (estimate; computable "
                          "exactly in sd); sensitivity band 0.1-0.9",
    "projection_success_band": "sensitivity band on p",
    "first_result_scans": "the first result uses one Hamiltonian (one basis-cutoff scan)",
    "eps_first_generic": "report-wide first-result statistical error, quoted for comparison only",
    "eps_simplified": "30% statistical error on |M| for the 0nubb first light",
    "gap_0plus_ensdf_ca48_mev": "48Ca first excited 0+ (4283 keV); comparison only, the priced gaps are KB3G",
    "gap_0plus_ensdf_ti48_mev": "48Ti first excited 0+ (2997 keV); comparison only, the priced gaps are KB3G",
    "gap_al27_usdb_same_j_mev": "COMPUTED: 5/2+_2 - 5/2+_1, USDB in sd (comparison only)",
    "lam_over_m_f7p3": "lambda/|M| in f7/2 p3/2, computed with KB3G ground states for the companion study's two-body operator (GXPF1A 145.7; the schematic toy gave 69.1)",
    "lam_over_m_f7p3p1": "lambda/|M| in f7/2 p3/2 p1/2, KB3G (GXPF1A 355.3; toy 164); enters the qDRIFT count",
    "lam_over_m_pf": "lambda/|M| in full pf, KB3G (lambda 208.36, |M| 0.148; GXPF1A 1650; the toy gave 600-720 from an extrapolated |M|)",
    "p_ref_f7p3": "closed-f7/2 reference overlap |<ref|48Ca gs>|^2 in f7/2 p3/2, KB3G (GXPF1A 0.983; the toy gave 0.93)",
    "rabi_drive_mev": "theta|M|, the Rabi frequency of the resonant drive; across the 0.3-0.5 MeV band the KB3G fit bias is 7-15% (rabi_bias_kb3g_f7p3)",
    "rabi_shots": "Rabi-readout shots including a 5-10-detuning resonance scan; 250 give ~5% on |M| at "
                  "t_pi/2 (schematic interaction)",
    "utility_fraction": "'about 60% of the $315.7M Mu2e total project cost ... The fraction is not derived.' "
                        "The dollar value is linear in it",
}

# Parentheticals that carry only decision labels, dates or the previous value of a field.
_HISTORY = re.compile(r"\bR\d|\br\d\d\b|R-TOL|ruling|referee|retired|H\. Lamm|\bwas\b|NEEDS_AUTHOR|"
                      r"TRACKED_CHANGES|shot audit")
_FORBIDDEN = re.compile(r"\bR\d+\b|ruling|referee|retired|\bwas\b|NEEDS_AUTHOR|TRACKED_CHANGES|"
                        r"\bround\b|\bagent\b|verifier|workflow|earlier plan")


def _strip_parens(text: str) -> str:
    """Drop every balanced (...) group whose content matches _HISTORY."""
    out, i = [], 0
    while i < len(text):
        if text[i] == "(":
            depth, j = 0, i
            while j < len(text):
                depth += text[j] == "("
                depth -= text[j] == ")"
                if depth == 0:
                    break
                j += 1
            group = text[i:j + 1]
            if _HISTORY.search(group):
                while out and out[-1] == " ":
                    out.pop()
            else:
                out.append(group)
            i = j + 1
        else:
            out.append(text[i])
            i += 1
    return "".join(out)


def clean(name: str, note: str) -> str:
    if name in NOTE_OVERRIDES:
        return NOTE_OVERRIDES[name]
    s = _strip_parens(note)
    s = re.sub(r"\(app11:[\d,]+\)", "", s)                  # chapter line refs repeat the source column
    s = s.strip(" ;")
    return re.sub(r"\s+;", ";", re.sub(r"\s{2,}", " ", s))


def fmt_value(v) -> str:
    if isinstance(v, tuple):
        return "(" + ", ".join(repr(x) for x in v) + ")"
    return repr(v)


def fmt_prov(t) -> str:
    return {Provenance.CITED: "Cited", Provenance.ASSUMED: "Assumed",
            Provenance.STATED: "Stated-not-derived", Provenance.UNCITED: "Uncited"}[t.prov]


def main(raw: bool = False) -> int:
    a = m.Assumptions()
    names = [f.name for f in fields(a)]
    listed = [n for _, g in GROUPS for n in g]
    missing = [n for n in names if n not in listed]
    extra = [n for n in listed if n not in names]
    dup = sorted({n for n in listed if listed.count(n) > 1})
    if missing or extra or dup:
        print(f"grouping out of date: missing {missing}, unknown {extra}, duplicated {dup}", file=sys.stderr)
        return 1
    counts = {}
    leaks = []
    for title, group in GROUPS:
        print(f"#### {title}\n")
        print("| field | value | provenance | source | note |")
        print("|---|---|---|---|---|")
        for n in group:
            t = getattr(a, n)
            counts[fmt_prov(t)] = counts.get(fmt_prov(t), 0) + 1
            note = t.note if raw else clean(n, t.note)
            if not raw and _FORBIDDEN.search(note):
                leaks.append(n)
            cells = (f"`{n}`", fmt_value(t.value), fmt_prov(t), t.src, note)
            print("| " + " | ".join(c.replace("|", "\\|") for c in cells) + " |")
        print()
    print(f"{len(names)} fields: " + ", ".join(f"{k} {v}" for k, v in counts.items()))
    if leaks:
        print(f"note text still carries edit history: {leaks}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(raw="--raw" in sys.argv[1:]))
