"""Gauge-group registers and gate costs, as the published papers state them.

Rewritten 2026-09-28 from the LaTeX sources on the author's instruction to use
the papers' values rather than any inference. Every stated number carries its
paper and line; the quotable record is PAPER_COSTS.md next to this file.

Sources (bib keys): arxiv_2208_12309 (2T), arxiv_2312_10285 (2O),
arxiv_2405_05973 (Sigma(36x3)), arxiv_2408_00075 (fast Fourier transforms),
arxiv_2511_17437 (Sigma(72x3) register, magnetic primitives and dense transform), arxiv_2611_08161
(Sigma(216x3), Table 11; replaced the October draft on 2026-11-06, ruling S648; its transform cut at the X
level is the Sigma(72x3) one, card MD1223-55); arxiv_2612_19261 (the fermion hop and mass, since 2026-12-21;
replaced the authors' unpublished draft; its Table XIII prints the Sigma(72x3) transform and phase gate).

What the papers give, and what they do not:
- Register per link: 2T 5, 2O 6, Sigma(36x3) 8, Sigma(72x3) 9. The 7 and 8 that
  the chapters printed for the Sigma groups before ruling R1 are ceil(log2|G|),
  an encoding no paper builds a circuit on. `link_qubits_chapter` records what
  the chapters printed before R1 (they print the compiled 8 and 9 since, and
  ceil(log2|G|) only as a column of the Ch. 11 group table);
  `link_qubits_compiled` what the circuits use; `link_qubits` is the ACTIVE
  value the models read: the compiled register (ruling R1, 2026-09-28).
- Primitive T-costs as "a + b log2(1/eps)" (Table tab:tgatecost of each paper),
  printed in the papers' convention: 7 T per Toffoli, 1.15 log2(1/eps) T per R_Z
  with no offset, coherent (linear) synthesis-error splitting. E20 ruling
  (2026-10-01, supersedes R2): every rotation in every circuit is priced at the
  full BRS fit 1.15 log2(1/eps) + 9.2 under R-TOL. Each primitive's rotation
  count is n_rot = b / 1.15 (the paper's printed coefficient); `a` stays.
  PrimitiveCost.t is that price (one function, `rotation_t`); t_papers and
  c_t_stated keep the papers' slope-only price as the legacy record.
- Multiplicities per link per Trotter step (tab:primcost, group-independent)
  and closed-form C_T per link per step. NO paper states a per-plaquette cost.
  The chapters' "per plaquette" figure is the magnetic term's per-link cost;
  `magnetic_per_link` and `electric_per_link` price the two pieces separately
  from the papers' tables so the split is explicit.
- Fast Fourier transforms exist for 2T, 2O and Sigma(36x3) (arxiv_2408_00075), for Sigma(216x3)
  (arxiv_2611_08161) and, as the truncation of the latter, for Sigma(72x3) (card MD1223-55, 2026-12-23;
  until then the entry was the estimate of arxiv_2511_17437 :905, 532 T + 448 rotations) and Sigma(36x3)
  (card MD1223-92, 2026-12-24: 669 T + 48 rotations, arxiv_2612_19261 Table XIII; the transform of
  arxiv_2408_00075, 532 T + 102 rotations, stays as U_FFT_2408_00075 for that paper's closed form). Z3's U_FFT
  (4 T + 2 rotations) is an explicit circuit DERIVED HERE (Ch. 6 round E, 2026-09-29) on
  the published two-level structure of arxiv_2409_17349; `t_gates` carries its 4 exact T.
- Not in any paper: a controlled/multiplexed group action; "190 T" (the figure
  Ch. 9 used until 2026-09-28, retired in favor of the sourced U_mul = 392 T);
  that the 2O fundamental irrep is the single-qubit Clifford group (Ch. 9 now
  states it as the authors' own observation).
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Mapping

from .common import CircuitStatus, Cited, Stated, Tagged


# --------------------------------------------------------------------------- #
# Primitive costs, as stated
# --------------------------------------------------------------------------- #

@dataclass(frozen=True)
class PrimitiveCost:
    """T-count of one primitive. The paper prints t_const + t_log*log2(1/eps) (slope-only rotations).

    E20 ruling (2026-10-01; apply_log/r18_core.md): every rotation is priced at the full
    Bocharov-Roetteler-Svore fit 1.15 log2(1/eps) + 9.2 (common.t_per_rotation, "rus"). The paper's log
    coefficient is read as a rotation count, n_rot = t_log / 1.15 (PAPER_COSTS.md sec. 6-7), and the
    paper's constant t_const (Toffolis at 7 T, plus any exact T in t_gates) stays as printed:

        t(eps) = t_const + n_rot * (1.15 log2(1/eps) + 9.2)  =  t_papers(eps) + 9.2 n_rot

    `t_papers` is the paper's own slope-only price, kept as the legacy record (rule R2, superseded). Exception:
    arxiv_2611_08161 (Sigma(216x3)) prints the full fit, 9.2 T per rotation inside its constant, so there t_const is
    that constant less 9.2 n_rot, t(eps) is the printed expression and t_papers is only the slope-only record.
    `toffoli` is the count implied at 7 T per Toffoli (derived, flagged as such in `note`).
    """
    t_const: float
    t_log: float
    ancilla: int = 0
    status: CircuitStatus = CircuitStatus.COMPILED
    src: str = ""
    note: str = ""
    t_gates: float = 0.0    # exact T/T^dag gates inside t_const that are NOT from Toffolis (Z3 U_FFT: 4, Sigma(72x3) U_FFT: 51)

    @staticmethod
    def _snap(x: float) -> float:
        """The implied counts are integers by construction; snap float residue."""
        r = round(x)
        return float(r) if abs(x - r) < 1e-6 else x

    @property
    def toffoli(self) -> float:
        return self._snap((self.t_const - self.t_gates) / 7.0)

    @property
    def n_rot(self) -> float:
        """Synthesized rotations, from the paper's printed log coefficient: t_log / 1.15. Integer for every
        primitive except the dense 2O U_F (11370.1 -> 9887.04) and Sigma(36x3) U_F (185898 -> 161650.4),
        where the printed coefficient is carried exactly (carry exact, round once)."""
        from .common import RUS_SLOPE
        return self._snap(self.t_log / RUS_SLOPE)

    @property
    def rot(self) -> float:
        """Alias of n_rot (the name the chapter models use)."""
        return self.n_rot

    def t(self, eps: float) -> float:
        """T-count at per-rotation tolerance eps, report convention (E20): rotations at the full fit."""
        return self.t_const + self.n_rot * rotation_t(eps)

    def t_papers(self, eps: float) -> float:
        """LEGACY: the paper's own slope-only price t_const + t_log log2(1/eps) (rule R2, superseded by E20)."""
        return self.t_const + self.t_log * math.log2(1.0 / eps)

    def t_report(self, eps_rot: float, toffoli_convention: str = "textbook") -> float:
        """Re-costed at a named Toffoli convention; at "textbook" (7 T) this equals t(eps_rot)."""
        from .common import T_PER_TOFFOLI
        return self.t_gates + self.toffoli * T_PER_TOFFOLI[toffoli_convention] + self.n_rot * rotation_t(eps_rot)


def rotation_t(eps: float) -> float:
    """The ONE price of a synthesized rotation for every gauge primitive (E20): the full BRS fit
    1.15 log2(1/eps) + 9.2 (common.t_per_rotation, model "rus")."""
    from .common import t_per_rotation
    return t_per_rotation(eps, "rus")


def papers_convention_t(pc: "PrimitiveCost", eps: float) -> float:
    """LEGACY record: a primitive in its paper's slope-only convention (rule R2, superseded by E20)."""
    return pc.t_papers(eps)


def _pc(const, log, anc, src, note="", status=CircuitStatus.COMPILED, t_gates=0.0):
    return PrimitiveCost(const, log, anc, status, src, note, t_gates)


# Multiplicities per link per Trotter step. Source: arxiv_2203_02823 Table I (tab:gateperlink), reprinted as
# tab:primcost in arxiv_2208_12309:548-561 (H_I only), arxiv_2312_10285:797-810, arxiv_2405_05973:647-658,
# arxiv_2511_17437:934-947 and arxiv_2611_08161 Table 13. Callables of the spatial dimension d.
# U_mul (card CIRC1118-1, 2026-11-18): the table prints 6(d-1) (KS) and 4+26(d-1) (I), twice the multiplications in
# the circuits it is built from: arxiv_2203_02823 Fig. 2a (plaquette, 6 U_x), Fig. 2b (rectangle, 10 U_x), Fig. 2d
# (K_2L, 2 U_x) and arxiv_1903_08807 Fig. 1 and Table I (6 N_P). Every other row agrees with those figures. Counted
# from the figures: KS 6 x (d-1)/2 = 3(d-1); I adds 2 (K_2L) + 10 x (d-1) rectangles, 2 + 13(d-1). The explicit 2T
# circuit (circuits/ch05_bt_link_step) needs 6 per plaquette and is exact on all 24^4 configurations. The table value
# is kept in PRIMCOST_TABLE for the papers' closed forms (GROUPS[...].c_t), which use it.
PRIMCOST = {
    "KS": {"U_F": lambda d: 2,       "U_Tr": lambda d: 0.5 * (d - 1),  "U_inv": lambda d: 3 * (d - 1),      "U_mul": lambda d: 3 * (d - 1)},
    "I":  {"U_F": lambda d: 4,       "U_Tr": lambda d: 1.5 * (d - 1),  "U_inv": lambda d: 2 + 11 * (d - 1), "U_mul": lambda d: 2 + 13 * (d - 1)},
}
PRIMCOST_TABLE_U_MUL = {"KS": lambda d: 6 * (d - 1), "I": lambda d: 4 + 26 * (d - 1)}   # as printed, record only
MAGNETIC = ("U_inv", "U_mul", "U_Tr")   # the plaquette (Wilson-loop) term
ELECTRIC = ("U_F",)                      # plus U_phi where the paper lists it separately


@dataclass(frozen=True)
class Group:
    name: str
    order: int
    link_qubits_chapter: Tagged             # what the chapters printed before ruling R1 (2026-09-28); they print the compiled register since
    link_qubits_compiled: Tagged | None     # the register every circuit in the paper is built on
    plaquette_t: Tagged | None              # the chapter's working "per plaquette" figure (not in any paper)
    primitives: Mapping[str, PrimitiveCost] = field(default_factory=dict)
    c_t: Mapping[str, object] = field(default_factory=dict)   # {"KS": f(d, eps), "I": ..., "I_fft": ...} per link per step, as stated
    benchmark: Mapping[str, float] = field(default_factory=dict)  # stated totals, L^3=10^3, N_t=50, eps_T=1e-8
    dominant: str = ""
    used_by: tuple[str, ...] = ()
    note: str = ""
    # U_phi (electric phase) calls per link per step, by Hamiltonian. Absent -> 1 (the Sigma(36x3)/(72x3) papers
    # add it once). The Sigma(216x3) paper's Table 13 lists U_Ph at 1 (H_KS) and 2 (H_I).
    phi_mult: Mapping[str, float] = field(default_factory=dict)

    @property
    def link_qubits(self) -> int:
        """ACTIVE width the models read: the register the published circuits are
        built on (ruling R1, 2026-09-28). Falls back to the chapter value only
        where no compiled register is recorded."""
        src = self.link_qubits_compiled or self.link_qubits_chapter
        return int(src.lo)

    @property
    def link_width_conflict(self) -> bool:
        return (self.link_qubits_compiled is not None
                and self.link_qubits_compiled.lo != self.link_qubits_chapter.lo)

    @property
    def has_fft(self) -> bool:
        p = self.primitives.get("U_FFT")
        return p is not None and p.status is CircuitStatus.COMPILED


def _log(eps):
    return math.log2(1.0 / eps)


GROUPS: dict[str, Group] = {
    "Z2": Group("Z2", 2, Cited(1, "Lamm_QC_RoundTable"), Cited(1, "Lamm_QC_RoundTable"), None,
                used_by=("fig_qubit_budget",)),
    # Z3 primitives (Ch. 6 round D, H. Lamm ruling 2026-09-29: "the dihedral-group primitive costs with the extra Z2
    # dropped (D_N = Z_N x| Z_2) are an acceptable basis"; apply_log/ch06_roundD.md).
    # BASIS. arxiv_2108_13305 (Alam, Hadfield, Lamm, Li) gives the four D_N primitives. At m = 0 (the Z2 factor
    # dropped) they reduce to Z_N primitives: inversion k -> N-k (Eq. 17), multiplication k1+k2 mod N (Eq. 18),
    # trace by the direct Walsh method (Eqs. 21-22), Fourier transform the F_{Z_N} factor of Eq. 27 / Fig. 6, on
    # ceil(log2 N) qubits (Sec. III). WHAT IS DROPPED WITH THE Z2: the m qubit, every m-controlled gate of Figs.
    # 2-4 and 12 (the controlled two's complement of the multiplier), the Lambda_{m=0} controls of the trace, and
    # Phi(omega) plus the m-Hadamard of the Fourier transform. SCOPE LIMIT: that paper builds circuits only for
    # N = 2^n and prints no T-count, so its circuits give Z_{2^n}, not Z3 (checked: its inversion sends g=1 to the
    # forbidden |11>, its mod-4 adder fails on (1,2), (2,1), (2,2)). The Z3 circuits are therefore those of
    # arxiv_2408_00075 (main.tex): register :237-241 (|0>=|00>, |1>=|01>, |2>=|10>, |11> forbidden), chi = 2 CNOT
    # + X (Fig. clockmatrixqubit :259-270), controlled-sum rule (:233, :257), single-qubit control on |01>/|10>
    # (:306), X_{1,2} = SWAP (Fig. z2qubit :283-304), H_3 = 3 CNOT + 14 R_z (:250, :717). Each circuit is checked
    # on every basis state in tests/test_ch06_collider.py (test_z3_*). Convention as the other groups: 7 T per
    # Toffoli; the rotation count is the log coefficient / 1.15, each priced at the full fit (E20). COMPILED = the paper draws the gates; SCALING = a stated count or a
    # circuit derived here that no paper draws.
    "Z3": Group(
        "Z3", 3,
        link_qubits_chapter=Cited(2, "arxiv_2108_13305", "'|k> uses ceil(log2 N) qubits' (Sec. III) = ceil(log2 3)"),
        link_qubits_compiled=Cited(2, "arxiv_2408_00075", "qutrit on two qubits: |0>=|00>, |1>=|01>, |2>=|10>, |11> forbidden (:237-241)"),
        plaquette_t=None,
        primitives={
            "U_inv": _pc(0, 0, 0, "arxiv_2108_13305 Eq. (17) at m=0; arxiv_2408_00075 Fig. z2qubit :283-304",
                         "DERIVED HERE from the two sources: k -> -k mod 3 exchanges |01> and |10>, the drawn X_{1,2} = SWAP; "
                         "Clifford, 0 T. Dropped with the Z2: the m=0 control of Figs. 2, 3, 12 of arxiv_2108_13305"),
            "U_mul": _pc(28, 0, 0, "arxiv_2108_13305 Eq. (18) at m1=m2=0; arxiv_2408_00075 Fig. clockmatrixqubit :259-270, rule :257, :306",
                         "DERIVED HERE from the drawn chi and the paper's stated control rule: (g, h) -> (g, g+h mod 3) = chi on h "
                         "controlled on g0 (g=1), chi^-1 controlled on g1 (g=2); each controlled chi is 2 Toffoli + 1 CNOT: "
                         "4 Toffoli, no ancilla. Dropped with the Z2: the m2-controlled two's complement of Fig. 4 "
                         "(arxiv_2108_13305), whose mod-2^n adder does not apply to N=3"),
            "U_Tr":  _pc(0, 1.15, 0, "arxiv_2108_13305 Eqs. (21)-(22), direct Walsh method, Lambda_{m=0} dropped",
                         "DERIVED HERE: Re Tr(omega^g 1_3) = 3, -3/2, -3/2 on |00>, |01>, |10>; with the never-occupied |11> "
                         "(arxiv_2408_00075 :306) set to the |00> value, the diagonal is one Z Z rotation: CNOT, one R_Z, CNOT "
                         "(3 rotations if |11> is fixed at 0)",
                         status=CircuitStatus.SCALING),
            "U_phi": _pc(0, 1.15, 0, "arxiv_2108_13305 Eq. (22) Walsh method on the Fourier-basis electric diagonal",
                         "DERIVED HERE: a class-function electric term is equal on the conjugate irreps e=1, 2 "
                         "(-2cos(2 pi e/3) = -2, 1, 1), so diag(a, b, b, free) is one Z Z rotation",
                         status=CircuitStatus.SCALING),
            "U_F":   _pc(0, 16.1, 0, "arxiv_2408_00075 :250, :717",
                         "STATED: H_3 on the two-qubit register 'decomposed using available transpilers ... to 3 CNOTs and "
                         "14 R_z gates'; 14 x 1.15. The circuit is not printed. arxiv_2108_13305 Eq. (27) with m dropped "
                         "reduces U_F to F_{Z_N}, which it builds only for N=2^n (the standard QFT). KEPT FOR THE RECORD: "
                         "since Ch. 6 round E (H. Lamm, 2026-09-29) the models price U_FFT below",
                         status=CircuitStatus.SCALING),
            # Ch. 6 round E ruling (H. Lamm, 2026-09-29, 'Structured Z3 Fourier transform adopted'). Explicit circuit,
            # index 2 q1 + q0, g = 0, 1, 2 -> |00>, |01>, |10>:
            #   F3 (+) i = B X B^dag,  B = CNOT(q1->q0) CH(q0->q1),  CH = Ry_q1(pi/4) CZ Ry_q1(-pi/4),
            #   X = Ry_q0(th) S_q1 Z_q0 CZ Ry_q0(-th),  th = arccos(1/sqrt 3),  Ry(b) = S H Rz(b) H S^dag.
            # Rz(+-pi/4) = T / T^dag (4 T in all), 2 synthesized Rz(+-th), 2 CNOT + 3 CZ, 0 Toffoli. Verified in plain
            # Python (round-E scratchpad z3fft/circuit/circuit.py): 3x3 block = F3 to 5.6e-16, global phase 1, no
            # leakage to or from |11> (6.8e-17), |11> -> i|11>; checked again with numpy in the round-E apply. The
            # same two-level structure (Eq. (19): V = e^{-i pi/4 Y_b} e^{-i phi Y_a} e^{-i 3pi/4 X_b}, a = {0,1}, b = {1,2},
            # cos phi = 1/sqrt 3; checked numerically to 5e-16, ../notes/check_z3_fourier.py) is published by
            # arxiv_2409_17349 (Hidaka, Yamamoto, PRD 111 014510), Sec. IV Eqs. (18)-(20), V = F3 diag(1,1,i), in the
            # |00>,|01>,|11> encoding (one CNOT from this one); that paper gives no T-count. The qubit circuit and its
            # 4 T + 2 rotations are DERIVED HERE. Ancilla-free optimality evidence (Pauli-support bound, PTM filter,
            # one-rotation lemma) is in the scratchpad; it is a filter, not an exact-synthesis proof.
            "U_FFT": _pc(4, 2.3, 0, "arxiv_2409_17349 Sec. IV Eqs. (18)-(20) (structure); qubit circuit derived here",
                         "DERIVED HERE, circuit explicit and verified: F3 (+) i = B X B^dag with 2 CH (T, T^dag each: 4 T "
                         "exact) around X = Ry(th) [S_q1 Z_q0 CZ] Ry(-th), th = arccos(1/sqrt 3): 2 synthesized rotations. "
                         "4 + 2 x 1.15 log2(1/eps) = 34.56 T at eps=1e-4, 26.92 at 1e-3 (the transpiler U_F: 213.9, 160.4). "
                         "Structure as arxiv_2409_17349 Eqs. (18)-(20), which prints no T-count", t_gates=4),
        },
        dominant="U_mul, 70% of the gauge step at H_KS, d=2, eps=1e-3; the two U_FFT 23% (derived here). With the "
                 "transpiler U_F at eps=1e-4 it was U_F, 69%",
        used_by=("Ch9 2028 domain-wall benchmark", "Ch6 2028"),
        note=("Ch. 9 uses Z3 as the 2028 toy; Ch. 6 as the first-generation species-count benchmark; 2 qubits/link. "
              "Primitive table: the D_N primitives of arxiv_2108_13305 with the Z2 dropped, on the circuits of "
              "arxiv_2408_00075 (round D, 2026-09-29). Multiplicities are tab:primcost (group-independent); an "
              "abelian-specific plaquette would be cheaper."),
    ),

    "2T": Group(
        "2T", 24,
        link_qubits_chapter=Cited(5, "arxiv_2208_12309", "'five qubits ... per gauge link' (abstract :95)"),
        link_qubits_compiled=Cited(5, "arxiv_2208_12309", "binary |qponm>, :146; = ceil(log2 24), :136"),
        plaquette_t=Stated(1e3, "app03:78 / app10", "chapters' working figure; the paper's magnetic term per link at H_KS, d=2, eps=1e-4 is 1.09e3"),
        primitives={
            "U_inv": _pc(28, 0, 0, "arxiv_2208_12309 tab:tgatecost :526-544"),
            "U_mul": _pc(154, 0, 1, "arxiv_2208_12309 tab:tgatecost"),
            "U_Tr":  _pc(0, 12.65, 0, "arxiv_2208_12309 tab:tgatecost"),
            "U_F":   _pc(0, 1150, 0, "arxiv_2208_12309 tab:tgatecost", "naive; 1025 CNOT, 2139 R_Z, 1109 R_Y (:484)"),
            "U_FFT": _pc(98, 48.3, 2, "arxiv_2408_00075 tab:tgatecostbt :871-893"),
        },
        c_t={"I": lambda d, e: 4312 * d - 3640 + (4581.03 + 18.975 * d) * _log(e)},   # :564-566
        benchmark={"I": 2.0e10, "I_superseded_by_BO_paper": 1.1e11, "I_fft": 3.4e9},
        dominant="U_F, 44% (:568)",
        used_by=("Ch5 2028",),
        note="Toffoli 7 T; C^nNOT = 4(n-1) Toffoli + (n-1) clean ancilla; R_Z 'at worst 1.15 log(1/eps)' (:546).",
    ),

    "2O": Group(
        "2O", 48,
        link_qubits_chapter=Stated(6, "app06:99", "'six-qubit links'"),
        link_qubits_compiled=Cited(6, "arxiv_2312_10285", "'a total of six -- per gauge link' (abstract :104); 16 forbidden states (:153)"),
        plaquette_t=None,
        primitives={
            "U_inv": _pc(112, 0, 1, "arxiv_2312_10285 tab:tgatecost :774-793"),
            "U_mul": _pc(392, 0, 4, "arxiv_2312_10285 tab:tgatecost", "the '392 T' Ch. 9 cites; at 7 T/Toffoli"),
            "U_Tr":  _pc(350, 4.6, 2, "arxiv_2312_10285 tab:tgatecost", "188 + 4.6 log with 6 more ancilla (footnote :790)"),
            "U_F":   _pc(0, 11370.1, 0, "arxiv_2312_10285 tab:tgatecost"),
            "U_FFT": _pc(216, 48.3, 4, "arxiv_2408_00075 tab:tgatecostbt"),
            # Historical: Ch. 9 priced a '~190 T controlled 2O group action' until the
            # round-B ruling (2026-09-28) replaced it with U_mul. Never in the paper; no
            # controlled U_mul exists there. Nearest number is 188 (ancilla-assisted U_Tr).
            "controlled_group_action": _pc(190, 0, 0, "", "NOT IN PAPER; no controlled/multiplexed U_mul in arxiv_2312_10285. RETIRED 2026-09-28 (ruling VERTEX, H. Lamm): Ch. 9 prices each controlled 2O group action at one U_mul (392 T) instead; the 190-T figure is kept UNSOURCED for the record",
                                           status=CircuitStatus.UNSOURCED),
        },
        c_t={"KS": lambda d, e: 2863 * (d - 1) + (22737.8 + 2.3 * d) * _log(e),      # :813
             "I":  lambda d, e: 11949 * d - 10157 + (45473.3 + 6.9 * d) * _log(e)},   # :821
        benchmark={"I": 4.1e11, "KS": 2.0e11, "I_fft": 5.6e9},
        dominant="U_F, 99% (H_KS) / 98% (H_I) (:827)",
        used_by=("Ch9 2033",),
        note=("Toffoli 7 T; C^nNOT = 2ceil(log2 n)-1 Toffoli, n-2 dirty ancilla; R_Z 'on average 1.15 log2(1/eps)' (:795). "
              "The paper does NOT say the 2O fundamental irrep is the single-qubit Clifford group (app06:99 claims it)."),
    ),

    "S36x3": Group(
        "Σ(36×3)", 108,
        link_qubits_chapter=Stated(7, "app07:87", "= ceil(log2 108), printed before ruling R1 (2026-09-28); the chapter prints the compiled 8 since; no paper builds circuits on this"),
        link_qubits_compiled=Cited(8, "arxiv_2405_05973", "'an eight-qubit encoding' (abstract :128); '8 qubits ... or 3 qutrits and 2 qubits' (:186-188)"),
        plaquette_t=Stated((1e3, 1e4), "app07:96", "chapters' working figure; paper magnetic per link at H_KS: 2.4e3 (d=2), 4.9e3 (d=3) at eps=1e-4"),
        primitives={
            "U_inv": _pc(119, 0, 4, "arxiv_2405_05973 tab:tgatecost :622-642", "alternatives 203 T/2 anc, 420 T (App. A)"),
            "U_mul": _pc(308, 0, 2, "arxiv_2405_05973 tab:tgatecost"),
            "U_Tr":  _pc(378, 8.05, 7, "arxiv_2405_05973 tab:tgatecost"),
            "U_phi": _pc(0, 294.4, 0, "arxiv_2405_05973 tab:tgatecost", "electric phase; 256 R_Z + 254 CNOT (:588)"),
            "U_F":   _pc(0, 185898, 0, "arxiv_2405_05973 tab:tgatecost", "naive; 30956 CNOT, 2666 R_X, 32806 R_Y, 55234 R_Z (:586)"),
            # Card MD1223-92 (2026-12-24, accepted option (a)): the transform is the recursive Sigma(216x3) transform cut
            # after its V level (arxiv_2612_19261 Table XIII, footnote a; level costs arxiv_2611_08161 Table 9, qubit
            # columns, T and R_Z): Delta(27) 9, 38; V^2 210, 2; V 450, 8. Sum 669 T + 48 R_Z = the printed 1110.6 + 55.2 log.
            # TOFFOLI SPLIT, inferred from the level split recorded at the Sigma(72x3) entry below: Delta(27) 0 Toffolis
            # + 9 T; V^2 30 + 0; V 62 + 16. Sum 92 Toffolis + 25 T, and 7 x 92 + 25 = 669. CLEAN ANCILLAS: 9, the printed
            # value of the whole Sigma(216x3) transform (none is printed for the truncation, so an upper bound). Same
            # 8-qubit encoding and subgroup chain as arxiv_2408_00075. The output agrees with the irrep basis up to a
            # unitary on the multiplicity index and a phase, which the 256-rotation diagonal U_phi absorbs.
            "U_FFT": _pc(669, 55.2, 9, "arxiv_2612_19261 Table XIII; arxiv_2611_08161 Table 9",
                         "truncation of the recursive Sigma(216x3) transform: printed 1110.6 + 55.2 log2(1/eps); t_const = "
                         "1110.6 - 48 x 9.2 = 669, 48 rotations. 92 Toffolis + 25 T (split inferred from the level "
                         "circuits); 9 clean ancillas (upper bound). Flags are counted per sector without sharing, so the "
                         "paper calls it an upper bound",
                         t_gates=25),
            # The transform of arxiv_2408_00075: 76 Toffolis (24 Delta(27) + 18 Delta(54) + 34 last level) + 102 R_Z.
            "U_FFT_2408_00075": _pc(532, 117.3, 8, "arxiv_2408_00075 :835, tab:tgatecostbt",
                                    "LEGACY: T-width 8; 76 Toffoli at 7 T + implied 102 R_Z; read by that paper's closed "
                                    "form (c_t['I_fft']) and the comparison in Ch. 10 only"),
        },
        c_t={"KS":    lambda d, e: 2394 * (d - 1) + (371791 + 4.025 * d) * _log(e),     # :666-681
             "I":     lambda d, e: 9884 * d - 8414 + (744167 + 12.075 * d) * _log(e),
             "I_fft": lambda d, e: 9632 * d - 6034 + (1045.93 + 12.075 * d) * _log(e)},  # arxiv_2408_00075 tab:simcost
        benchmark={"I": 7.0e12, "KS": 3.5e12, "I_fft": 1.2e10},
        dominant="U_F, 'over 99% ... regardless of Hamiltonian' (:682); 51% with the FFT of arxiv_2408_00075",
        used_by=("Ch10 2028", "Ch10 2033"),
        note="LINK-WIDTH: chapter 7 (ceil log2) before ruling R1, compiled 8, which the chapter prints since. Toffoli 7 T; C^nNOT = 2ceil(log2 n)-1; R_Z 1.15 log2 average; fiducial eps 1e-8 (:664).",
    ),

    "S72x3": Group(
        "Σ(72×3)", 216,
        link_qubits_chapter=Stated(8, "app03:68 / app10:78", "= ceil(log2 216), printed before ruling R1 (2026-09-28); the chapters print the compiled 9 since; no paper builds circuits on this"),
        link_qubits_compiled=Cited(9, "arxiv_2511_17437", "'a register consisting of 9 qubits' (:150); '3 qutrits and 3 qubits' hybrid (:300-306)"),
        plaquette_t=Stated(5e3, "app03:78 / app10", "chapters' working figure; paper magnetic per link at H_KS, d=3, eps=1e-4 is 1.9e4 -- the 5e3 coincides with Sigma(36x3)'s"),
        primitives={
            "U_inv": _pc(637, 0, 4, "arxiv_2511_17437 tab:tgatecost :874-893"),
            "U_mul": _pc(1120, 0, 5, "arxiv_2511_17437 tab:tgatecost"),
            "U_Tr":  _pc(1414, 8.05, 12, "arxiv_2511_17437 tab:tgatecost"),
            # Card MD1223-55 (2026-12-23, accepted option (a)): the electric term is the pair arxiv_2612_19261 Table XIII
            # prints, the truncated transform and a diagonal of 2^9 rotations on the 9-qubit register. That diagonal
            # holds for any output layout of the transform. The transform's output agrees with the irrep basis only up to
            # a unitary on the multiplicity index and a phase, so the phase gate of arxiv_2511_17437, 256 rotations with no
            # printed circuit, does not carry over. It is kept below for that paper's closed form (c_t) only.
            "U_phi": _pc(0, 588.8, 0, "arxiv_2612_19261 Table XIII", "2^9 = 512 R_Z, a general diagonal on the register"),
            "U_phi_2511_17437": _pc(0, 294.4, 0, "arxiv_2511_17437 tab:tgatecost",
                                    "LEGACY: 256 rotations, no circuit printed; read by that paper's closed form only"),
            "U_F":   _pc(112, 186295.4, 5, "arxiv_2511_17437 tab:tgatecost"),
            # The recursive Sigma(216x3) transform cut before its D level (arxiv_2611_08161 Table 9, qubit columns, T and
            # R_Z): Delta(27) 9, 38; V^2 210, 2; V 450, 8; X 4177, 14. Sum 4846 T + 62 R_Z = the printed 5416.4 + 71.3 log.
            # TOFFOLI SPLIT, read here from the qubit circuits of the paper's App. D and its Table XIX (the paper
            # prints T only): Delta(27) 0 Toffolis + 9 T (three H_3 at 3 T); V^2 30 + 0; V 62 + 16 (four controlled S at
            # 3 T, two Y windows at 2 T); X 593 + 26 (six controlled S, four Y windows). Sum 685 Toffolis + 51 T, and
            # 7 x 685 + 51 = 4846. CLEAN ANCILLAS: 9, the printed value of the whole transform. The X level sets it: six
            # sector flags, the two-qubit phase register and one staircase qubit.
            "U_FFT": _pc(4846, 71.3, 9, "arxiv_2611_08161 Table 9; arxiv_2612_19261 Table XIII",
                         "truncation of the recursive Sigma(216x3) transform: printed 5416.4 + 71.3 log2(1/eps); t_const = "
                         "5416.4 - 62 x 9.2 = 4846, 62 rotations. 685 Toffolis + 51 T, split read from the level circuits; "
                         "9 clean ancillas. Flags are counted per sector without sharing, so the paper calls it an upper bound",
                         t_gates=51),
        },
        c_t={"KS": lambda d, e: 9338 * d - 9114 + (372881 + 4.025 * d) * _log(e),     # :949-964
             "I":  lambda d, e: 38248 * d - 32046 + (745758 + 12.075 * d) * _log(e)},
        benchmark={"I": 7.1e12, "KS": 3.5e12},
        dominant="U_F, 'over 99%' (:965); '700 times more expensive than Sigma(36x3) with the fast Fourier transform'",
        used_by=("Ch6 2033",),
        note="LINK-WIDTH: chapter 8 (ceil log2) before ruling R1, compiled 9, which the chapters print since. Toffoli 7 T; C^nNOT = 4(n-1) clean; R_Z 1.15 log average; eps 1e-10 in Fig., eps_T 1e-8 benchmark.",
    ),

    # Sigma(216x3) (order 648; the qutrit Clifford group). Author ruling (H. Lamm, 2026-10-05): Ch. 5 2033 moves to
    # this group with H_I. Author ruling (S648, 2026-11-06): costs move from the October draft to the published paper.
    # Source: E. J. Gustafson, H. Lamm, E. Murairi, S. Osorio Perez, "Primitive Quantum Gates for an SU(3) Discrete
    # Subgroup: Sigma(216x3)", arxiv_2611_08161. QUBIT ENCODING only (Table 11); the mixed rows (Table 12) are not used.
    # READING THE TABLE. Table 11 prints a + b log2(1/eps) with rotations at 1.15 log2(1/eps) + 9.2 (Table 3), so its
    # constant a already holds 9.2 T per rotation. PrimitiveCost.t adds the 9.2 itself, so t_const here is the
    # non-rotation T: a - 9.2 n_rot, n_rot = b / 1.15. U_Tr 30924 - 15 x 9.2 = 30786; U_FFT 13597.2 - 426 x 9.2 = 9678
    # (Table 9: 9678 T, 426 R_Z); U_phi 330 - 10 x 9.2 = 238 (Table 10: 238 T, 10 R_Z). t(eps) is then exactly Table 11.
    # Multiplicities: Table 13 = PRIMCOST, plus U_Ph at 1 (KS) / 2 (I) per link per step (phi_mult). Composition
    # reproduces Table 14 exactly (tests). Rotations per link per step: KS 854.5 + 7.5 d, I 1701.5 + 22.5 d (Table 14's
    # synthesis-error column). The T-width and clean-ancilla columns are recorded here; see the S648 note below.
    # S648 NOTE ON WIDTH AND ANCILLAS. No model reads this entry's T-width, and no model reads its `ancilla`: the Ch. 5
    # and Ch. 6 registers carry a 100-200 ancilla allowance, and SCHED_2033 in ch05_qgp_transport.py assumes the whole
    # electric layer runs at once. That layer now needs 81 x 9 (U_FFT) and 81 x 18 (U_Ph) clean ancillas if run at once.
    "S216x3": Group(
        "Σ(216×3)", 648,
        link_qubits_chapter=Cited(11, "arxiv_2611_08161", "the 11-qubit element register; ceil(log2 648) = 10 is not used"),
        link_qubits_compiled=Cited(11, "arxiv_2611_08161", "omega^p C^q E^r V^(2s+t) X^u D^y: 4 qutrits (p,q,r,y) as qubit pairs + 3 qubits (s,t,u) = 11"),
        plaquette_t=None,
        primitives={
            "U_inv": _pc(2065, 0, 4, "arxiv_2611_08161 Table 11",
                         "T-width 2; 4 clean ancillas; 295 Toffoli implied at 7 T"),
            "U_mul": _pc(2548, 0, 5, "arxiv_2611_08161 Table 11",
                         "T-width 3; 5 clean ancillas; 364 Toffoli implied at 7 T"),
            "U_Tr":  _pc(30786, 17.25, 10, "arxiv_2611_08161 Table 11",
                         "printed 30924 + 17.25 log2(1/eps), T-width 1, 10 clean ancillas; t_const = 30924 - 15 x 9.2 = 30786 "
                         "(4398 Toffoli implied at 7 T), 15 rotations"),
            "U_phi": _pc(238, 11.5, 18, "arxiv_2611_08161 Table 11; Table 10; Sec. VIII.1",
                         "kinetic phase U_Ph: printed 330 + 11.5 log2(1/eps), T-width 1, 18 clean ancillas; t_const = 330 - "
                         "10 x 9.2 = 238 = 34 Toffoli (17 to compute the flags, 17 to uncompute), 10 rotations (ten nonzero "
                         "phase classes). Called 1 x (H_KS), 2 x (H_I) per link per step"),
            "U_FFT": _pc(9678, 489.9, 9, "arxiv_2611_08161 Table 11; Table 9",
                         "printed 13597.2 + 489.9 log2(1/eps), T-width 1, 9 clean ancillas; t_const = 13597.2 - 426 x 9.2 = "
                         "9678, 426 rotations. Table 9 by level (T, R_Z): Delta(27) 9, 38; V^2 210, 2; V 450, 8; X 4177, 14; "
                         "D 4832, 364. An upper bound: flags are counted per sector without sharing. The paper does not split "
                         "the 9678 T into Toffolis and exact T; t_gates = 4 is the remainder of 9678 / 7, DERIVED HERE, and "
                         "enters only the implied Toffoli count (1382) that sets the T-depth schedule",
                         t_gates=4),
        },
        # Table 14 prints its constants with the 9.2 T per rotation inside: KS 36945 d - 9420.6 + (8.625 d + 982.675) log,
        # I 135349 d - 65978.2 + (25.875 d + 1956.725) log. c_t is the slope-only record the other groups keep, so 9.2 T per
        # rotation comes off here and c_t_full puts it back: c_t_full is the printed Table 14 expression.
        c_t={"KS": lambda d, e: 36876 * d - 17282 + (8.625 * d + 982.675) * _log(e),
             "I":  lambda d, e: 135142 * d - 81632 + (25.875 * d + 1956.725) * _log(e)},
        benchmark={"KS": 2.3e10, "I": 6.8e10},   # Table 14 / Table 15 (L^3 = 10^3, N_t = 50, eps_T = 1e-8, d = 3)
        dominant="no single primitive (unlike U_F for Sigma(72x3)). Report convention (E20), d=3, eps=1e-10: H_I U_mul 35%, "
                 "U_FFT 29%, U_Tr 23%, U_inv 12%, U_phi <1%; H_KS U_FFT 44%, U_Tr 23%, U_mul 23%, U_inv 9%",
        used_by=("Ch5 2033",),
        phi_mult={"KS": 1, "I": 2},
        note=("Published: arxiv_2611_08161 (Gustafson, Lamm, Murairi, Osorio Perez), Table 11. Qubit encoding, 11 qubits/link, "
              "no ceil(log2) conflict. Freezing beta_f^{3+1} = 3.80(5) (Table 1). 7 T per Toffoli; R_Z 1.15 log2(1/eps) + 9.2 "
              "per synthesis (Table 3), already inside the printed constants; eps_T 1e-8 fiducial; error budget (7.5d+854.5) / "
              "(22.5d+1701.5) d L^d N_t eps (Table 14). T-width (U_inv 2, U_mul 3, U_Tr 1, U_FFT 1, U_Ph 1) and clean ancillas "
              "(4, 5, 10, 9, 18) are recorded in each primitive's note and `ancilla`; no model reads them for this group."),
    ),

    "SU2": Group("SU(2)", 0, Cited(12, "Lamm_QC_RoundTable", "digitized, per site"), None, None,
                 used_by=(), note="Continuous group; order 0 = digitization-dependent. R5-ch01-K01 (2026-12-23): "
                 "fig_qubit_budget.py no longer draws this per-site value, it draws the subgroups' link_qubits."),
    "SU3": Group("SU(3)", 0, Cited(27, "Lamm_QC_RoundTable", "digitized, per site"), None, None,
                 used_by=(), note="Continuous group; order 0 = digitization-dependent. R5-ch01-K01 (2026-12-23): "
                 "fig_qubit_budget.py no longer draws this per-site value, it draws the subgroups' link_qubits."),
}


# --------------------------------------------------------------------------- #
# Per-link-per-step pricing from the papers' own tables
# --------------------------------------------------------------------------- #

def _price(pc: PrimitiveCost, eps: float, papers: bool) -> float:
    return pc.t_papers(eps) if papers else pc.t(eps)


def magnetic_per_link(group: str, ham: str, d: int, eps: float, papers: bool = False) -> float:
    """T per link per Trotter step for the plaquette term.

    Sum over tab:primcost multiplicities of the magnetic primitives (U_inv, U_mul, U_Tr). This is what the
    chapters call their 'per plaquette' figure. Rotations at the full fit (E20); papers=True gives the
    papers' slope-only price (legacy record, rule R2).
    """
    g = GROUPS[group]
    return sum(PRIMCOST[ham][p](d) * _price(g.primitives[p], eps, papers) for p in MAGNETIC)


def electric_per_link(group: str, ham: str, d: int, eps: float, fft: bool = True, papers: bool = False) -> float:
    """T per link per Trotter step for the electric term: nF Fourier transforms
    (FFT if one is COMPILED for the group and fft=True, else the naive U_F)
    plus the electric phase U_phi where the paper lists it separately. Full fit (E20) unless papers=True."""
    g = GROUPS[group]
    # A group with no naive U_F in its paper (Sigma(216x3) builds only the FFT) always uses U_FFT.
    key = "U_FFT" if ((fft and g.has_fft) or "U_F" not in g.primitives) else "U_F"
    t = PRIMCOST[ham]["U_F"](d) * _price(g.primitives[key], eps, papers)
    if "U_phi" in g.primitives:
        t += g.phi_mult.get(ham, 1) * _price(g.primitives["U_phi"], eps, papers)
    return t


def c_t_stated(group: str, ham: str, d: int, eps: float) -> float | None:
    """LEGACY record: the paper's closed-form C_T per link per step, as printed (slope-only rotations)."""
    f = GROUPS[group].c_t.get(ham)
    return None if f is None else f(d, eps)


def c_t_log_coefficient(group: str, ham: str, d: int) -> float | None:
    """The printed log2(1/eps) coefficient of the paper's C_T at dimension d (C_T(eps=1/2) - C_T(eps=1))."""
    f = GROUPS[group].c_t.get(ham)
    return None if f is None else f(d, 0.5) - f(d, 1.0)


def c_t_rotations(group: str, ham: str, d: int) -> float | None:
    """Rotations per link per step implied by the paper's C_T: log coefficient / 1.15 (E20)."""
    from .common import RUS_SLOPE
    b = c_t_log_coefficient(group, ham, d)
    return None if b is None else b / RUS_SLOPE


def c_t_full(group: str, ham: str, d: int, eps: float) -> float | None:
    """The paper's closed-form C_T per link per step at the report convention (E20): the printed formula plus
    9.2 T per implied rotation, i.e. const + n_rot (1.15 log2(1/eps) + 9.2), n_rot = log coefficient / 1.15."""
    f = GROUPS[group].c_t.get(ham)
    if f is None:
        return None
    from .common import RUS_OFFSET
    return f(d, eps) + RUS_OFFSET * c_t_rotations(group, ham, d)


def plaquette_t_from_primitives(group: str, toffoli_convention: str, t_per_rot: float,
                                multiplicity: Mapping[str, float]) -> float:
    """Sum multiplicity[prim] x (toffoli x T + rot x t_per_rot). Kept for callers
    that price in the report's convention with their own multiplicities."""
    from .common import T_PER_TOFFOLI
    g = GROUPS[group]
    tt = T_PER_TOFFOLI[toffoli_convention]
    return sum(m * (g.primitives[p].t_gates + g.primitives[p].toffoli * tt + g.primitives[p].rot * t_per_rot)
               for p, m in multiplicity.items())


# --------------------------------------------------------------------------- #
# Rule R-HOP: a gauge-covariant fermion hop, per link per Trotter step
# --------------------------------------------------------------------------- #
# DERIVED HERE (Ch. 6 round D, apply_log/ch06_roundD.md; ruled report-wide by H. Lamm 2026-09-29,
# TRACKED_CHANGES.md "RULING, R-HOP report-wide"). No published circuit prices a gauge-covariant hop
# on a discrete-group link; the rule is assembled from costs the report already uses:
#
#   T_hop = moves_per_field N_stag C_W(G) + n_P(G) HWP_T(k),     k = N_c N_stag by default
#
#   C_W(G)  = 0 where D(g) is diagonal on the register (Z3 as the center of SU(3): D(g) = omega^g on
#             every color), otherwise one U_mul of the group's published table (ruling VERTEX), status
#             SCALING: a comparison, no compiled circuit, not a floor.
#   moves   = 2 per field (move across the link and back: W and W^dag).
#   n_P(G)  = Pauli strings per color-flavor copy: 2 for the plain XX+YY bilinear after a move; 8 for
#             the Z3-dressed hop in the group basis of arxiv_2408_00075 (Walsh expansion of Re/Im omega^g
#             after one Clifford CNOT; checked in tests/test_ch06_collider.py test_z3_hop_*).
#   HWP_T   = common.hwp_group: one Hamming-weight-phasing group of k per (link, Pauli string),
#             floor(log2 k)+1 rotations at the chapter's synthesis tolerance + k - w(k) Toffolis,
#             measurement-based uncompute (Ch. 9's rule).
# Default synthesis since r17 (2026-10-01) is the report's full fit 1.15 log2(1/eps) + 9.2 ("rus"); it was the
# slope-only "rus-slope" (15.3 T per rotation at 1e-4), a latent bug no ruling adopted. Every chapter passes
# `synthesis` explicitly, so the fix moves no chapter number. 7 T per Toffoli. The staggered mass is NOT part of
# R-HOP (see staggered_mass_site).
#
# LEGACY (r17, author ruling (e), 2026-10-01): R-HOP is RETIRED for the non-diagonal groups (2T, 2O, Sigma(36x3),
# Sigma(72x3)) in favor of hop_link_cost below, which prices the hop from the fermion-primitive gate counts
# (arxiv_2612_19261 since 2026-12-21). rhop_link is kept, unchanged in logic, as the recorded legacy comparison; hop_link_cost reports it
# beside the new price. For Z3 (diagonal link, no FP entry) hop_link_cost still uses the R-HOP structure, priced
# at the full fit.

DIAGONAL_LINK = frozenset({"Z3"})        # D(g) diagonal on the published register: no color move
RHOP_N_PAULI_DIAGONAL = {"Z3": 8}        # dressed hop, strings per copy (derived here, Ch. 6 round D)
RHOP_N_PAULI_MOVED = 2                   # plain XX+YY after the move (app06:108, app10:88,90)
RHOP_MOVES_PER_FIELD = 2                 # W and W^dag per field per link (app10:88,90)
RHOP_SRC = ("DERIVED HERE: rule R-HOP (apply_log/ch06_roundD.md; TRACKED_CHANGES.md E6b and 'RULING, R-HOP "
            "report-wide'); moves at U_mul by ruling VERTEX; phasing arxiv_1709_06648,arxiv_1902_10673")


def rhop_link(group: str, n_stag: int, n_c: int, eps: float, *, k: int | None = None,
              n_pauli: int | None = None, moves_per_field: int = RHOP_MOVES_PER_FIELD,
              synthesis: str = "rus", toffoli_convention: str = "textbook") -> dict:
    """LEGACY rule R-HOP: T per link per Trotter step of the hop of `n_stag` fields of `n_c` colors.

    Superseded for non-diagonal groups by hop_link_cost (r17); kept as the recorded comparison.

    `k` is the number of copies that share one link and one Pauli string and so form one phasing
    group; the default N_c N_stag is Ch. 6's. A chapter whose own grouping ruling differs (Ch. 9's
    color-and-s copies) passes its k. `n_pauli` and `moves_per_field` default to the rule; a chapter
    passes its own Stated inputs so their provenance stays in its Assumptions.

    Returns {"k", "hwp", "n_pauli", "n_moves", "t_move", "t_moves", "t_phasing", "t"}: `hwp` is the
    common.hwp_group dict, t_moves = n_moves t_move, t_phasing = n_pauli hwp["t"], t = the sum.
    """
    from .common import hwp_group
    if group not in GROUPS:
        raise KeyError(f"unknown group {group!r}")
    if n_stag < 1 or n_c < 1:
        raise ValueError("R-HOP needs n_stag >= 1 and n_c >= 1")
    if k is None:
        k = n_c * n_stag
    h = hwp_group(k, eps, synthesis, toffoli_convention)
    if group in DIAGONAL_LINK:
        n_moves, t_move = 0, 0.0
        if n_pauli is None:
            n_pauli = RHOP_N_PAULI_DIAGONAL[group]
    else:
        if "U_mul" not in GROUPS[group].primitives:
            raise ValueError(f"R-HOP: {group} has no published U_mul to price the color move")
        n_moves = moves_per_field * n_stag
        t_move = GROUPS[group].primitives["U_mul"].t(eps)
        if n_pauli is None:
            n_pauli = RHOP_N_PAULI_MOVED
    t_move_total = n_moves * t_move
    t_phase = n_pauli * h["t"]
    return {"k": k, "hwp": h, "n_pauli": n_pauli, "n_moves": n_moves, "t_move": t_move, "t_moves": t_move_total,
            "t_phasing": t_phase, "t": t_move_total + t_phase}


# --------------------------------------------------------------------------- #
# Fermion hop and mass from arxiv_2612_19261 (Hidalgo, Murairi, Lamm, Gustafson)
# --------------------------------------------------------------------------- #
# Source: "Primitive Quantum Gates for Lattice Gauge Theories with Fermions", arXiv:2612.19261 v1 (11 Dec 2026),
# bib key arxiv_2612_19261 (FP below). Author ruling 2026-12-21 ("full alignment with the citation"): the hop's
# component counts are the paper's printed ones. FP replaces the unpublished draft of the same authors that the
# models used from r17 (2026-10-01, ruling (e)) to 2026-12-20; the draft's constants are in the git history
# (groups.FERMION_DRAFT before 2026-12-21). Equation and table numbers are those of the arXiv HTML.
#
# STRUCTURE of one gauge-covariant hop on a link, per field and per spinor register (FP Fig. 1, Fig. 10-11):
#   color frame V_C on both sites (squish of g into the angle registers, flags, controlled rotations)
#   ->  [spinor frame V_S, Wilson only]  ->  eigen-class squish of g  ->  per (class, color) controlled
#   diagonalizer T_diag  ->  phasing U_P  ->  T_diag^dag  ->  squish^dag  ->  V_C^dag on both sites.
#
# COMPONENT COUNTS (FP, base-angle codes, Sec. IV.C; the counts FP uses in its resource estimates):
#   color squish T       Tab. 5 "Squish" (after ->): optimized ESOP/XAG circuits after ZX reduction (App. B), each AND
#                        computed with a Toffoli and uncomputed coherently. Given as T counts only, so no AND split:
#                        taken as printed (7-T convention), not re-priced at 4 T per AND.
#   color flags          Tab. 5 "Toffoli" (after ->): SU(3) only (SU(2) base-angle rotations need no flag). Each flag
#                        is computed and uncomputed around its rotation (2 per base angle, 2w per value for the
#                        per-value theta codes, Sec. IV.B-C), so the printed count is half computes, half uncomputes.
#   color rotations      per frame application: 4 N_B (SU(2): 4 R_Z per controlled rotation, Sec. IV.A), 2 N_B (SU(3),
#                        Sec. IV.B). N_B of Tab. 5.
#   C_G                  Tab. 12 = squish + flags at 7 T + rotations at 9.2 + 1.15 L, one squish per C_G (Sec. IV.A
#                        end: "the p,q registers are kept ... returned to 0 by the inverse squish in V_C^dag").
#   eigen-classes        Tab. 8 (SU(2)), Tab. 9 (SU(3)).
#   hop squish T         Tab. 10, as printed (same reading as the color squish).
#   hop flags            Tab. 11 (SU(3)), one compute; C_hop counts it twice (compute and uncompute).
#   diagonalizer         C_VH = 38.8 + 4.6 L (Eq. 49) = 2 T (controlled H) + 4 R_Z.
#   C_hop                Tab. 12 = 2 (hop squish + 7 x flags) + n_diag C_VH, n_diag = 2 n_cls N for BO and the SU(3)
#                        groups but n_cls N for Q8 and BT (FP's own counting; followed here as printed).
#   C^S, C^W             Eq. 53 C^S = 2 C_G + C_hop. Eq. 54/57 C^W = 2 ceil(d/2) [2 C_G + C_hop] + C_spinor
#                        = 2 ceil(d/2) [C^S + 4N]: the color frame, its squish and flags repeated for each of the
#                        2 ceil(d/2) spinor components (FP Sec. IX notes they could be shared).
#   spinor frame         Eq. 39 C_spinor = 8 ceil(d/2) N T, no Toffoli: four W applications (both sites, apply and
#                        undo) of 2 ceil(d/2) N T each (Sec. V).
#   mass                 Eq. 51/52: N_psi R_Z (staggered), 2 ceil(d/2) N_psi (Wilson).
#   flavors              FP's KS total takes N_f copies of the fermion link cost (Sec. VIII): squish and flags are
#                        repeated per field (share="field", the default). share="link" (sensitivity, FP Sec. IX):
#                        the g-only color squish and hop squish + flags computed once per link and shared by every
#                        field and spinor component; the color flags stay per field (they AND the fermionic
#                        scratch qubit, Sec. IV.B).
#
# THE REPORT'S RULES ON TOP (not part of FP's printed counts):
#   frame undo (undo=True, default; author ruling E21 (1), 2026-10-01): FP's 2 C_G holds two rotation sets per link
#                        (one per site) and its spinor frame counts its undo, but no V_C^dag rotations are counted.
#                        The model adds them: 4 color-rotation sets and 4 flag sets per link, per field and spinor
#                        component. The squish count is FP's (compute and inverse, the registers held through).
#   Toffolis             FP prices every Toffoli at 7 T, compute and uncompute. Under the report's 4-T AND rule
#                        (toffoli_convention="and") each flag compute is an AND into a clean scratch qubit at 4 T and
#                        its uncompute is measured (0 T): "toffoli" counts the computes, "uncompute_toffoli" the
#                        coherent uncomputes FP prices, charged only under "textbook" (7 T). The squish T stays as
#                        printed under every convention.
#   rotations            R_Z at the full fit 9.2 + 1.15 log2(1/eps) as FP, but at the chapters' R-TOL tolerance
#                        eps = sqrt(1e-2 / N_rot) (FP: eps_T / N_R, eps_T = 1e-8).
#   phasing U_P          Rz(-th) Rz(th) per (color, spinor) pair (FP Fig. 10), not in FP's C_hop. After the frames
#                        every pair carries the same |phi lambda| (staggered) or 1 - r gamma^0 weight (Wilson), so the
#                        2 N n_spin n_stag rotations on one link are one equal-angle Hamming-weight-phasing group (HWP;
#                        arxiv_1709_06648, arxiv_1902_10673). A block encoding drops them (phasing="none").
# Z3 has no FP entry; D(g) is diagonal on the register: the R-HOP structure (C_W = 0, 8 strings, HWP(k)) at the full fit.

MCX_CONVENTIONS = ("mbu", "2n-3", "draft-color")


def mcx_toffolis(n_controls: int, convention: str = "mbu") -> int:
    """Toffolis in one C^nX. "mbu": n-1 (the report's rule: the n-2 AND temporaries uncomputed by measurement);
    "2n-3": clean-ancilla ladder with coherent uncompute (FP Sec. III); "draft-color": 2(n-2) for n >= 3 (the
    retired draft's color-squish convention, kept for the records)."""
    n = int(n_controls)
    if n < 1:
        raise ValueError("need >= 1 control")
    if n == 1:
        return 0
    if n == 2:
        return 1
    if convention == "mbu":
        return n - 1
    if convention == "2n-3":
        return 2 * n - 3
    if convention == "draft-color":
        return 2 * (n - 2)
    raise ValueError(f"unknown C^nX convention {convention!r}")


def mcx_table_toffolis(table: Mapping[int, int], convention: str = "mbu") -> int:
    """Toffolis of a C^nX gate table {n_controls: count} (CX entries, n=1, cost nothing)."""
    return sum(cnt * mcx_toffolis(n, convention) for n, cnt in table.items())


@dataclass(frozen=True)
class FermionPrimitiveGroup:
    """One group's fermion-hop counts as arxiv_2612_19261 prints them (base-angle codes)."""
    key: str
    name: str
    n: int                         # fiducial irrep dimension N
    n_base: int                    # N_B, controlled color rotations per frame application (Tab. 5)
    rot_per_base: int              # R_Z per controlled rotation: 4 (SU(2), Sec. IV.A), 2 (SU(3), Sec. IV.B)
    col_squish_t: float            # color squish T (Tab. 5)
    col_squish_ns: int             # its clean scratch n_s (Tab. 5)
    col_flag_toffoli: int          # color flag Toffolis per frame application, compute + uncompute (Tab. 5)
    hop_squish_t: float            # eigen-class squish T (Tab. 10)
    hop_squish_ns: int             # its scratch n_s (Tab. 10)
    hop_flag_toffoli: int          # eigen-class flag Toffolis, one compute (Tab. 11)
    n_classes: int                 # eigen-classes (Tab. 8, Tab. 9)
    n_diag: int                    # diagonalizers in C_hop per spinor register (2 n_cls N; n_cls N for Q8, BT)
    eig_bits: int                  # eigen-class register (3 SU(2), 5 SU(3); Tab. 8, Tab. 9)
    angle_bits: int | None         # angle register held through the hop: one bit per base angle, ceil(log2 values)
    #                                for a per-value angle (Sec. IV.C, Tab. 6); None where no model needs it
    printed: Mapping[str, tuple[float, float]]   # FP's a + b log2(1/eps): C_G, C_hop (Tab. 12), C_S (Eq. 55/56)
    per_value: Mapping[str, float]               # the per-value code (Tab. 5 before ->), recorded
    note: str = ""


FP_KEY = "arxiv_2612_19261"
FP_DIR = "arXiv:2612.19261 (Hidalgo, Murairi, Lamm, Gustafson); counts as constants in groups.FERMION_PRIMITIVES"
FP_C_VH = (38.8, 4.6)           # diagonalizer, Eq. 49
FP_DIAG_T, FP_DIAG_ROT = 2, 4   # 38.8 = 2 + 4 x 9.2, 4.6 = 4 x 1.15
FP_T_PER_TOFFOLI = 7            # FP Sec. III: 7 T for compute and for uncompute


def _fp(key, name, n, nb, sq, ns, fl, hsq, hns, hfl, ncls, ndiag, cg, ch, cs, pv, angle_bits=None, note=""):
    return FermionPrimitiveGroup(key, name, n, nb, 4 if n == 2 else 2, sq, ns, fl, hsq, hns, hfl, ncls, ndiag,
                                 3 if n == 2 else 5, angle_bits, {"C_G": cg, "C_hop": ch, "C_S": cs}, pv, note)


# Tab. 5 (N_B, squish, Toffoli, n_s after ->), Tab. 10 (hop squish T, n_s), Tab. 11, Tab. 8/9, Tab. 12, Eq. 55/56.
FERMION_PRIMITIVES: dict[str, FermionPrimitiveGroup] = {
    "Q8": _fp("Q8", "Q8", 2, 4, 26, 1, 0, 15, 1, 0, 3, 6, (173.2, 18.4), (262.8, 27.6), (609.2, 64.4),
              {"n_nonzero": 5, "squish_t": 22, "flag_toffoli": 10}, 4, "n_diag = n_cls N (FP's count, as BT)"),
    "2T": _fp("2T", "BT", 2, 6, 86, 5, 0, 35, 3, 0, 5, 10, (306.8, 27.6), (458, 46), (1071.6, 101.2),
              {"n_nonzero": 11, "squish_t": 52, "flag_toffoli": 44}, 6,
              "n_diag = n_cls N = 10 (C_hop slope 46 = 10 x 4.6); BO and SU(3) count 2 n_cls N. FP's own "
              "inconsistency, followed as printed"),
    "2O": _fp("2O", "BO", 2, 7, 281, 11, 0, 66, 5, 0, 7, 28, (538.6, 32.2), (1218.4, 128.8), (2295.6, 193.2),
              {"n_nonzero": 13, "squish_t": 125, "flag_toffoli": 52}, 7),
    "D27": _fp("D27", "Delta(27)", 3, 18, 199, 5, 36, 20, 1, 8, 4, 24, (782.2, 41.4), (1083.2, 110.4),
               (2647.6, 193.2), {"n_nonzero": 29, "squish_t": 179, "flag_toffoli": 180}),
    "D54": _fp("D54", "Delta(54)", 3, 26, 822, 31, 52, 106, 11, 28, 7, 42, (1664.4, 59.8), (2233.6, 193.2),
               (5562.4, 312.8), {"n_nonzero": 59, "squish_t": 711, "flag_toffoli": 520}),
    # Sigma(36x3), Sigma(72x3): theta_1, theta_2 per value (8 and 7 values, 3 bits each), theta_3 4 base angles,
    # phi_2 7, phi_4 6, phi_5 6 (Sec. IV.C): 29 bits; N_B = 7 + 6 + 4 + 19 = 36
    "S36x3": _fp("S36x3", "Sigma(36x3)", 3, 36, 3124, 47, 124, 214, 23, 100, 10, 60, (4654.4, 82.8), (4156, 276),
                 (13464.8, 441.6), {"n_nonzero": 76, "squish_t": 2400, "flag_toffoli": 700}, 29),
    "S72x3": _fp("S72x3", "Sigma(72x3)", 3, 36, 5708, 86, 124, 340, 39, 100, 10, 60, (7238.4, 82.8), (4408, 276),
                 (18884.8, 441.6), {"n_nonzero": 86, "squish_t": 5244, "flag_toffoli": 814}, 29,
                 "10 eigen-classes, as Sigma(36x3) (Tab. 9 lists no Sigma(72x3) row). Hop squish 340 T, 39 scratch: the circuit of the paper's repository pull request 3 (07159e2), which Tab. 10's 343 / 51 came from before its pyzx pass; C_hop 4414 -> 4408, C_S 18890.8 -> 18884.8 (ruling 2026-12-21)"),
    # Sigma(216x3): all three theta per value (13, 19, 15 values: 4 + 5 + 4 bits), phi 7 + 6 + 6: 32 bits;
    # N_B = 12 + 18 + 14 + 19 = 63
    "S216x3": _fp("S216x3", "Sigma(216x3)", 3, 63, 18778, 251, 426, 2252, 150, 220, 22, 132, (22919.2, 144.9),
                  (12705.6, 607.2), (58544, 897), {"n_nonzero": 130, "squish_t": 17103, "flag_toffoli": 1314}, 32),
}


# Measured squish layers (ruling 2026-12-21, "switch"): the paper's own squish circuits
# (github.com/luisdh2/discrete_subgroups_with_fermions at b09644e, arxiv_2612_19261's repository), checked on every
# group element and layered ASAP in circuits/hop_squish (counts.json, "fp_serial"): the angle circuits of a color
# squish one after another in the paper's workspace, each AND a 4-T temporary AND, uncomputed by measurement.
# (D_T AND layers, D_M measurement layers) per squish. Longer than T / 7 (the serial Toffoli-equivalent count the
# models used before): the paper's ANDs mostly write into qubits that already hold data. Sigma(72x3) eig: the
# file at b09644e has 637 T against Tab. 10's 343; the costed circuit is pull request 3 (07159e2, 340 T, 83 Toffolis,
# 39 ancillas), checked on all 512 inputs: 29 AND layers, 17 measurement layers (ruling 2026-12-21; was 99 / 88).
SQUISH_LAYERS_MEASURED: dict[str, dict[str, tuple[float, float]]] = {
    "S216x3": {"colour": (4586.0, 4148.0), "eig": (470.0, 425.0)},
    "S72x3": {"colour": (1367.0, 1239.0), "eig": (29.0, 17.0)},
    "S36x3": {"colour": (648.0, 562.0), "eig": (25.0, 13.0)},
}


def squish_layers(group: str, colour_t: float, eig_t: float) -> tuple[float, float]:
    """(D_T, D_M) of the squish circuits in one hop link whose color and eigen-class squish T totals are colour_t and
    eig_t (whole multiples of the paper's per-squish T), from SQUISH_LAYERS_MEASURED."""
    g, m = FERMION_PRIMITIVES[group], SQUISH_LAYERS_MEASURED[group]
    n_col, n_eig = colour_t / g.col_squish_t, eig_t / g.hop_squish_t
    return (n_col * m["colour"][0] + n_eig * m["eig"][0], n_col * m["colour"][1] + n_eig * m["eig"][1])


def hop_workspace(group: str) -> dict:
    """Clean qubits one link's hop needs beyond the fermion and link registers, one field at a time (serial reuse).
    The angle register (angle_bits) is held from the color squish to its inverse; the color squish scratch
    (col_squish_ns) is released when the squish ends, before the eigen-class squish (hop_squish_ns, beside the
    eig_bits register) runs. peak = the larger of the two stages (FP Tab. 5, Tab. 10; Sec. IV.A end)."""
    g = FERMION_PRIMITIVES[group]
    held = g.angle_bits or 0
    colour = held + g.col_squish_ns
    hop = held + g.eig_bits + g.hop_squish_ns
    return {"angle_register": held, "colour_squish_scratch": g.col_squish_ns, "eig_register": g.eig_bits,
            "hop_squish_scratch": g.hop_squish_ns, "colour_stage": colour, "hop_stage": hop, "peak": max(colour, hop)}


def fp_printed(group: str, quantity: str, eps: float) -> float:
    """FP's printed a + b log2(1/eps) for `quantity` ("C_G", "C_hop", "C_S")."""
    a, b = FERMION_PRIMITIVES[group].printed[quantity]
    return a + b * _log(eps)


def fp_reconstruct(group: str, quantity: str) -> tuple[float, float]:
    """FP's printed constants rebuilt from the component counts in FP's conventions (7 T per Toffoli, compute and
    uncompute; 9.2 + 1.15 L per R_Z; C_VH = 38.8 + 4.6 L). Returns (a, b)."""
    g = FERMION_PRIMITIVES[group]
    n_rot = g.rot_per_base * g.n_base
    c_g = (g.col_squish_t + FP_T_PER_TOFFOLI * g.col_flag_toffoli + 9.2 * n_rot, 1.15 * n_rot)
    c_hop = (2 * (g.hop_squish_t + FP_T_PER_TOFFOLI * g.hop_flag_toffoli) + g.n_diag * FP_C_VH[0], g.n_diag * FP_C_VH[1])
    if quantity == "C_G":
        return c_g
    if quantity == "C_hop":
        return c_hop
    if quantity == "C_S":
        return 2 * c_g[0] + c_hop[0], 2 * c_g[1] + c_hop[1]
    raise KeyError(quantity)


def spinor_components(d: int) -> int:
    """Spinor components of the Wilson hop after V_S: 2 ceil(d/2) (FP Sec. VIII, Eq. 54)."""
    return 2 * math.ceil(int(d) / 2)


def spinor_counts(d: int, n: int) -> dict:
    """Wilson spinor frame per link per field, all N colors: 8 ceil(d/2) N T and no Toffoli (FP Eq. 39): four W
    applications (both sites, apply and undo) of 2 ceil(d/2) N T each, every controlled rotation exact in Clifford+T
    (Sec. V)."""
    return {"toffoli": 0, "t_direct": 8 * math.ceil(int(d) / 2) * int(n), "n_rot": 0}


def _hwp_counts(k: int) -> tuple[int, int]:
    from .common import hwp_synth_rotations, hwp_toffolis
    return hwp_synth_rotations(k), hwp_toffolis(k)


def fermion_hop_counts(group: str, n_stag: int = 1, *, fermion: str = "staggered", d: int | None = None,
                       n_c: int = 3, k: int | None = None, undo: bool = True, share: str = "field",
                       phasing: str = "hwp", n_spin: int | None = None) -> dict:
    """Gate counts (eps-free) of one gauge-covariant hop on one link per Trotter step: AND computes ("toffoli"),
    their coherent uncomputes ("uncompute_toffoli", charged at 7 T only), direct T gates, synthesized rotations,
    with a breakdown. See the block comment above for every reading.

    group     a FERMION_PRIMITIVES key (FP counts) or "Z3" (R-HOP structure; n_c, k used there only).
    fermion   "staggered" or "wilson" (needs d). n_spin: spinor components that carry the color frame and the hop;
              default 1 (staggered) and 2 ceil(d/2) (Wilson, FP Eq. 54).
    undo      add the V_C^dag rotation and flag sets on both sites (default True, the model's addition).
              False = FP's literal 2 C_G.
    share     "field" (FP, default): squish and flags per field and per spinor component. "link" (sensitivity, FP
              Sec. IX): the g-only color squish and hop squish + flags once per link.
    phasing   "hwp" (one group of 2 N n_spin n_stag), "plain" (that many rotations), "none" (block encoding, or FP's
              C_hop, which does not count U_P).
    """
    if n_stag < 1:
        raise ValueError("n_stag >= 1")
    if share not in ("field", "link"):
        raise ValueError(f"unknown share {share!r}")
    if phasing not in ("hwp", "plain", "none"):
        raise ValueError(f"unknown phasing {phasing!r}")
    items: list[dict] = []

    def add(name, toffoli=0, uncompute_toffoli=0, t_direct=0, n_rot=0, status=CircuitStatus.COMPILED, src="", note=""):
        items.append({"name": name, "toffoli": toffoli, "uncompute_toffoli": uncompute_toffoli, "t_direct": t_direct,
                      "n_rot": n_rot, "status": status, "src": src, "note": note})

    if group == "Z3":
        if fermion != "staggered":
            raise ValueError("Z3: staggered only (no FP entry, R-HOP structure)")
        kk = n_c * n_stag if k is None else int(k)
        r, t = _hwp_counts(kk)
        npl = RHOP_N_PAULI_DIAGONAL["Z3"]
        add("z3_hop_hwp", toffoli=npl * t, n_rot=npl * r, status=CircuitStatus.SCALING, src=RHOP_SRC,
            note=f"no FP entry; R-HOP structure: C_W = 0 (diagonal), {npl} strings x HWP(k={kk}); rotations at the "
                 "full fit (r17 rule 6)")
        out = {"group": group, "fermion": fermion, "n_stag": n_stag, "k": kk, "items": items}
    else:
        if group not in FERMION_PRIMITIVES:
            raise KeyError(f"no {FP_KEY} counts for {group!r}")
        g = FERMION_PRIMITIVES[group]
        if fermion == "staggered":
            ns = 1 if n_spin is None else int(n_spin)
        elif fermion == "wilson":
            if d is None:
                raise ValueError("Wilson needs d")
            ns = spinor_components(d) if n_spin is None else int(n_spin)
        else:
            raise ValueError(f"unknown fermion {fermion!r}")
        n_app = 4 if undo else 2
        copies = n_stag * ns                                  # FP: N_f copies x 2 ceil(d/2) spinor components
        g_copies = copies if share == "field" else 1
        src_fp = f"{FP_KEY} ({FP_DIR})"
        est = CircuitStatus.SCALING if undo else CircuitStatus.COMPILED
        flag_and = n_app * copies * (g.col_flag_toffoli // 2)
        add("colour_squish_and_parity", toffoli=flag_and, uncompute_toffoli=flag_and,
            t_direct=g_copies * 2 * g.col_squish_t, src=f"{src_fp} Tab. 5, Sec. IV.A-C", status=est,
            note=f"{g_copies} x 2 x {g.col_squish_t:g} squish T (compute + inverse, as printed; "
                 + ("per field and spinor component, FP's N_f copies" if share == "field" else
                    "share='link': once per link, held for every field")
                 + f"); flags {n_app} frame applications x {copies} x {g.col_flag_toffoli // 2} AND computes"
                 + (" (V_C^dag flags are the model's addition)" if undo and g.col_flag_toffoli else ""))
        rot_sets = n_app * copies
        add("colour_rotations", n_rot=rot_sets * g.rot_per_base * g.n_base, src=f"{src_fp} Tab. 5, Tab. 12",
            note=f"{rot_sets} sets (= {n_app} frame applications x {n_stag} fields x {ns} spinor) x "
                 f"{g.rot_per_base} x N_B={g.n_base} rotations"
                 + ("; the V_C^dag half is the model's addition (FP's 2 C_G counts two sites, forward)" if undo
                    else "; FP's literal 2 C_G (no undo)"), status=est)
        add("hop_squish_and_flags", toffoli=g_copies * g.hop_flag_toffoli, uncompute_toffoli=g_copies * g.hop_flag_toffoli,
            t_direct=g_copies * 2 * g.hop_squish_t, src=f"{src_fp} Tab. 10, Tab. 11",
            note=f"{g_copies} x 2 x ({g.hop_squish_t:g} squish T + {g.hop_flag_toffoli} flags): compute + uncompute")
        n_diag = g.n_diag * copies
        add("hop_diagonalizers", t_direct=FP_DIAG_T * n_diag, n_rot=FP_DIAG_ROT * n_diag, src=f"{src_fp} Eq. 49, Tab. 12",
            note=f"{n_diag} = {g.n_diag} per spinor register (Tab. 12) x {copies}; each 2 T + 4 rotations "
                 "(C_VH = 38.8 + 4.6 L)")
        n_ph = 2 * g.n * ns * n_stag
        if phasing == "hwp":
            r, t = _hwp_counts(n_ph)
            add("hop_phasing_hwp", toffoli=t, n_rot=r, status=CircuitStatus.SCALING,
                src="FP Fig. 10; arxiv_1709_06648,arxiv_1902_10673",
                note=f"Rz(-th), Rz(th) per pair: {n_ph} equal-angle rotations as one HWP group (derived here; FP does "
                     "not count U_P)")
        elif phasing == "plain":
            add("hop_phasing_plain", n_rot=n_ph, src="FP Fig. 10", note=f"{n_ph} rotations")
        if fermion == "wilson":
            sp = spinor_counts(d, g.n)
            add("spinor_frame", t_direct=n_stag * sp["t_direct"], src=f"{src_fp} Eq. 39",
                note=f"8 ceil(d/2) N = {sp['t_direct']} T per field (d={d})")
        out = {"group": group, "fermion": fermion, "n_stag": n_stag, "d": d, "n_spin": ns, "undo": undo,
               "share": share, "phasing": phasing, "items": items}
    for i in items:
        i.setdefault("uncompute_toffoli", 0)
    out["toffoli"] = sum(i["toffoli"] for i in items)
    out["uncompute_toffoli"] = sum(i["uncompute_toffoli"] for i in items)
    out["t_direct"] = sum(i["t_direct"] for i in items)
    out["n_rot"] = sum(i["n_rot"] for i in items)
    return out


def _uncompute_t(convention: str) -> float:
    """T per coherently uncomputed Toffoli: 7 under "textbook" (FP's convention), 0 when the uncompute is measured."""
    from .common import T_PER_TOFFOLI
    return T_PER_TOFFOLI[convention] if convention == "textbook" else 0.0


def hop_link_cost(group: str, n_stag: int = 1, d: int | None = None, n_rot_circuit: float | None = None, *,
                  eps: float | None = None, synthesis: str = "rus", toffoli_convention: str = "textbook",
                  legacy: bool = True, **kw) -> dict:
    """T per link per Trotter step of the gauge-covariant hop, priced under the report's rules.

    Counts from fermion_hop_counts (keyword arguments pass through). The rotation tolerance is `eps` if given,
    else R-TOL at the circuit's own rotation count: eps = sqrt(1e-2 / n_rot_circuit). Rotations at the full
    fit 1.15 log2(1/eps) + 9.2 (synthesis="rus"). Each AND compute at T_PER_TOFFOLI[toffoli_convention]; the
    coherent uncomputes FP counts at 7 T under "textbook", measured at 0 T otherwise. With legacy=True the
    result also carries the retired R-HOP price at the same eps and the ratio new / old.

    Returns the counts dict plus {"eps", "t_rot", "t_toffoli", "t_rotations", "t", "legacy"}.
    """
    from .common import T_PER_TOFFOLI, eps_rot_for, t_per_rotation
    if eps is None:
        if n_rot_circuit is None:
            raise ValueError("give eps or n_rot_circuit (R-TOL)")
        eps = eps_rot_for(n_rot_circuit)
    c = fermion_hop_counts(group, n_stag, d=d, **kw)
    t_rot = t_per_rotation(eps, synthesis)
    t_and, t_unc = T_PER_TOFFOLI[toffoli_convention], _uncompute_t(toffoli_convention)
    c["eps"], c["t_rot"] = eps, t_rot
    c["t_toffoli"] = c["toffoli"] * t_and + c["uncompute_toffoli"] * t_unc
    c["t_rotations"] = c["n_rot"] * t_rot
    c["t"] = c["t_toffoli"] + c["t_direct"] + c["t_rotations"]
    for i in c["items"]:
        i["t"] = i["toffoli"] * t_and + i["uncompute_toffoli"] * t_unc + i["t_direct"] + i["n_rot"] * t_rot
    if legacy and kw.get("fermion", "staggered") == "staggered" and group in GROUPS:
        n_c = FERMION_PRIMITIVES[group].n if group in FERMION_PRIMITIVES else kw.get("n_c", 3)
        old = rhop_link(group, n_stag, n_c, eps, k=kw.get("k"), synthesis="rus-slope")
        old_full = rhop_link(group, n_stag, n_c, eps, k=kw.get("k"), synthesis="rus")
        c["legacy"] = {"rhop_rus_slope": old["t"], "rhop_rus": old_full["t"],
                       "ratio_new_over_rhop_rus_slope": c["t"] / old["t"],
                       "ratio_new_over_rhop_rus": c["t"] / old_full["t"]}
    return c


def fiducial_link_cost(group: str, fermion: str = "staggered", d: int = 3) -> tuple[float, float]:
    """FP's fermion link cost C^S or C^W as (a, b) of a + b log2(1/eps), rebuilt from fermion_hop_counts in FP's own
    reading (undo=False, share="field", no U_P, 7 T per Toffoli for compute and uncompute). Equals Eq. 53-57."""
    c = fermion_hop_counts(group, 1, fermion=fermion, d=d if fermion == "wilson" else None, undo=False,
                           share="field", phasing="none")
    return (FP_T_PER_TOFFOLI * (c["toffoli"] + c["uncompute_toffoli"]) + c["t_direct"] + 9.2 * c["n_rot"],
            1.15 * c["n_rot"])


def staggered_mass_site(n_c: int, n_stag: int, eps: float | None = None, n_rot_circuit: float | None = None, *,
                        synthesis: str = "rus", toffoli_convention: str = "textbook") -> dict:
    """Staggered mass per site per Trotter step: one R_Z per color-flavor copy (FP Eq. 51), the N_c N_stag
    equal-angle copies grouped as one HWP group (Ch. 6's ruled form; option M-B). A baryon chemical potential
    mu_B N_B commutes with H and adds the same (-mu_B/3) dt to every copy on a site, so it folds into this angle at
    no extra cost. eps as hop_link_cost (or R-TOL from n_rot_circuit)."""
    from .common import eps_rot_for, hwp_group
    if eps is None:
        if n_rot_circuit is None:
            raise ValueError("give eps or n_rot_circuit (R-TOL)")
        eps = eps_rot_for(n_rot_circuit)
    h = hwp_group(int(n_c) * int(n_stag), eps, synthesis, toffoli_convention)
    h["src"] = f"{FP_KEY} Eq. 51; HWP arxiv_1709_06648,arxiv_1902_10673"
    h["eps"] = eps
    return h


def wilson_mass_rotations(n_c: int, n_f: int, d: int) -> int:
    """Wilson on-site term per site per Trotter step, plain R_Z count: 2 ceil(d/2) N, N = N_c N_f (FP Eq. 52):
    2N at d = 1, 2 and 4N at d = 3, 4. Callers may group equal angles by HWP."""
    return spinor_components(d) * int(n_c) * int(n_f)


def conflicts() -> list[tuple[str, int, int]]:
    """(group, active_width, compiled_width) for every group whose pre-R1 chapter width (`link_qubits_chapter`)
    differs from the compiled one. The active width is the compiled one since ruling R1, so the two numbers agree."""
    return [(k, g.link_qubits, int(g.link_qubits_compiled.lo))
            for k, g in GROUPS.items() if g.link_width_conflict]
