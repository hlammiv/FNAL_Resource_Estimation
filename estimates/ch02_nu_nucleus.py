"""Ch. 2 — Neutrino–nucleus response benchmarks.
Reproduces applications/app01_neutrino_nucleus.tex after the accepted 2026-10-04 revision.

INPUTS AND SOURCES
2028: explicit 36-qubit circuits in applications/ch02_neutrino_nucleus/neutrino_feasibility.
2033: 908-qubit construction in applications/ch02_neutrino_nucleus/2033_model_study/TRITON.md.
The exported registers are 37 and 909 LQ: each study register plus one synthesis ancilla (REGISTER_STUDY below).
Both include deterministic preparation. Since the ruling of 2026-12-20 (R1) every Toffoli is a temporary AND at
4 T with measured uncompute at 0 T where the register has the clean qubit (toffoli_T below). Since the 2026-10-12 ruling the
rotations are priced with the report convention (randomized BRS fit at eps_syn = 1e-2 per circuit,
E20 / R-TOL); the study files' coherent leading Ross-Selinger count, 3 log2(N_R/0.005), is kept as
circuit(..., convention='study'), with its Toffolis rescaled to 4 T per AND (ruling R2, 2026-12-20); the
study files' own 7-T totals are reproduced by the tests through study_T_per_shot_at_7T.
Historical assumptions are retained only for the codesign scaling comparator.

WHAT IS NOT DERIVED HERE
Physical accuracy, exact synthesis and logical-noise behavior. The 2033 primitive
counts are constructive allowances, not a compiled full-register circuit. The
codesign row remains an evolution scaling estimate, not a complete response shot.

WALL TIME AND FACTORIES
No device schedule has been derived for the accepted benchmarks, so the depth and factory exports are
None (status serial_t_count_bound). Since the 2026-10-12 ruling the walls are the report's serial
T-count bounds on one machine (1 us per T + 0.1 ms per shot): lower bounds. The 2028 circuit's own
walk (circuits/ch02_four_nucleon/counts.json) gives the depth-bound wall, with each measured AND
erasure one reaction layer (ruling 2026-12-20, common.MEAS_LAYER_TIME_S).
"""
from dataclasses import dataclass
import math
from . import ch02_legacy as legacy
from .common import (Result, Published, Primitive, CircuitStatus, DEPTH_EXPORTS, Tagged, Assumed,
                     t_per_rotation, eps_per_rotation, RUS_ANCILLA, toffoli_t, T_PER_TOFFOLI)

# Card CIRC1118-3 rev 2 (2026-11-18): the register holds one clean repeat-until-success ancilla per rotation in
# flight. No T-depth schedule exists, so rotations run one at a time: one ancilla. The 2028 circuit has no idle
# workspace at 104 of its rotations (circuits/ch02_four_nucleon counts.json rus_workspace: 37 qubits), and the 2033
# register table (TRITON.md) itemizes no synthesis qubit. Was 36 and 908.
REGISTER_STUDY = {'2028': 36, '2033': 908}     # the study files' registers, before the synthesis ancilla
RUS_IN_FLIGHT = 1

@dataclass(frozen=True)
class Assumptions(legacy.Assumptions):
    coherent_synthesis_allowance: Tagged = Assumed(.005, "The chapter authors' study convention (sensitivity only since the "
        "2026-10-12 ruling): coherent leading Ross-Selinger synthesis, delta_syn = 0.005 shared among N_R rotations; "
        "reproduces the study files' T_RS_leading_estimate / leading_T", "app01:eq:nu_synthesis (pre-2026-10-12)")
    fault_bias_tolerance: Tagged = Assumed(.02, "The 2033 target holds the fault bias to the statistical tolerance of "
        "one estimate, eta = 0.02. The bias model assumes that a hard fault anywhere in a shot randomizes the Hadamard "
        "ancilla, so a faulty shot reads +1 or -1 with mean zero. No fault-propagation or noise simulation backs this. "
        "Card R4-ch02-N02, 2026-12-21", "app01:2033 target, 'to hold the fault bias below +-0.02'")


# Card R4-ch02-N02 (2026-12-21): the second error rate of the 2033 target, "<~ 1.5e-10 to hold the fault bias below
# +-0.02". Assumption (fault_bias_tolerance above): a hard fault randomizes the Hadamard ancilla. A shot has a fault
# with probability p = N_T eps_l to first order, so the measured mean is (1 - p) C and the complex fault bias is
# p |C|. Holding it below eta needs eps_l <= eta / (|C| N_T) at each time. |C| is the exact finite-volume correlator
# of the study, applications/ch02_neutrino_nucleus/2033_model_study/triton_results.json (rows at dt = 0.002, key
# 'exact', by step count). The test compares these constants with that file. Using |C| for one component is
# conservative, since |Re C| and |Im C| are at most |C|.
TRITON_EXACT_CORRELATOR = {25: (0.8770216686677054, -0.33754379946385143),     # tau = 0.05 MeV^-1
                           50: (0.666322244710466, -0.5301204101711212),       # tau = 0.10
                           100: (0.26461165649797885, -0.5925906468155218)}    # tau = 0.20


def fault_bias_eps_l(eta, c_abs, n_t):
    """Largest eps_l that keeps the fault bias N_T eps_l |C| below eta (card R4-ch02-N02, 2026-12-21)."""
    return eta / (c_abs * n_t)


def counts(era, steps):
    if era == '2028':
        # Independent gate recount: initial + 8 preparation layers + insertion/evolution.
        return 646+91*steps, 1208+172*steps, 456+48*steps
    if era == '2033':
        return (2**20-1+21+432+58752*steps+9504*(steps+1)+1,
                6*63*11*7+3*216*2*17+432*20+256+32, 0)
    raise ValueError(era)


# Toffoli items of the 2033 allowance (triton_resources.py): (ccx in the allowance, controls of the C^nX or None).
# A C^nX clean ladder is 2n - 3 ccx: n - 2 ANDs into scratch, one in-place Toffoli, n - 2 unitary uncomputes. Under
# R1 (2026-12-20) it is n - 1 ANDs (the last into a spare, copied out by CNOT) with every AND erased by measurement:
# (n - 1) x 4 T. C^5X needs 4 and C^10X 9 of the 10 clean scratch qubits, one ladder at a time: no extra qubit.
# The label erase, sort and spin decode have no ladder split in the study: each ccx at 4 T.
TOFFOLI_ITEMS_2033 = (('translations', 6*63*11*7, 5), ('occupation_write', 3*216*2*17, 10),
                      ('neutron_label_erase', 432*20, None), ('neutron_sort', 256, None), ('spin_decode', 32, None))


def toffoli_T(era, steps, convention='and'):
    """T of the Toffolis of one circuit. 'and' (report, ruling R1 2026-12-20): 2028, every ccx of the circuit is
    an AND into a clean workspace qubit or its erasure (counts.json), so ccx / 2 ANDs at 4 T and the erasures at 0 T;
    2033, TOFFOLI_ITEMS_2033. 'textbook': every ccx at 7 T (the study files' convention)."""
    nt = counts(era, steps)[1]
    if convention == 'textbook':
        return toffoli_t(nt, 'textbook')
    if convention != 'and':
        raise ValueError(convention)
    if era == '2028':
        return toffoli_t(nt / 2, 'and')
    tot = 0
    for _, ccx, n in TOFFOLI_ITEMS_2033:
        tot += toffoli_t(ccx // (2*n - 3) * (n - 1), 'and') if n else toffoli_t(ccx, 'and')
    return tot


def circuit(a, era, steps, convention='report', toffoli_convention='and'):
    """T count of the complete circuit with `steps` evolution steps.

    convention='report'  (headline since the 2026-10-12 ruling) randomized synthesis at the report's R-TOL budget
                         eps_syn = 1e-2 per circuit, eps_R = sqrt(eps_syn/N_R), 1.15 log2(1/eps_R) + 9.2 T per rotation (E20)
    convention='coherent' the same BRS fit with coherently adding errors, eps_R = eps_syn/N_R (sensitivity)
    convention='study'   the chapter authors' leading Ross-Selinger count, 3 log2(N_R/delta) at delta = 0.005
                         (what the study files applications/ch02_neutrino_nucleus/{neutrino_feasibility,2033_model_study} record)
    toffoli_convention 'and' (report, R1/R2 2026-12-20) or 'textbook' (7 T per ccx, the study files' own totals).
    Returns (total T, T per rotation)."""
    nr,nt,nfixed=counts(era,steps)
    if convention=='study':
        if not 0<a.coherent_synthesis_allowance.lo<1:
            raise ValueError('coherent synthesis allowance must be between zero and one')
        rate=3*math.log2(nr/a.coherent_synthesis_allowance.lo)
    elif convention in ('report','coherent'):
        eps_r=eps_per_rotation(a.eps_syn.lo,nr,'incoherent' if convention=='report' else 'coherent')
        rate=t_per_rotation(eps_r,'rus')
    else:
        raise ValueError(convention)
    return nr*rate+toffoli_T(era,steps,toffoli_convention)+nfixed, rate


def model(a,era):
    if era=='codesign':
        return legacy.model(a,era)
    if era not in ('2028','2033'):raise ValueError(era)
    steps=(2,4,6) if era=='2028' else (25,50,100)
    lq=REGISTER_STUDY[era]+RUS_IN_FLIGHT*RUS_ANCILLA     # 37, 909 (CIRC1118-3)
    costs=[circuit(a,era,n)[0] for n in steps]
    cost,rate=circuit(a,era,steps[-1]);nr,nt,nfixed=counts(era,steps[-1])
    study_cost=circuit(a,era,steps[-1],'study')[0]                       # rescaled to 4 T per AND (R2)
    study_cost_7=circuit(a,era,steps[-1],'study','textbook')[0]          # the study files' own total
    coherent_cost=circuit(a,era,steps[-1],'coherent')[0]
    repetitions=math.ceil(2*math.log(12/.05)/.02**2)
    campaign=6*repetitions
    # The 2028 box quotes a conservative deepest-shot bound for the campaign volume.
    volume=campaign*cost if era=='2028' else 2*repetitions*sum(costs)
    tg=a.t_gate_s.lo; t0=a.shot_overhead_s.lo
    # Ruling 2026-10-12 (2): walls are serial T-count bounds on one machine (1 us per T + 0.1 ms per shot);
    # no T-depth or factory schedule exists, so the depth keys stay None and the walls are lower bounds.
    wall_campaign=volume*tg+campaign*t0
    inter={key:None for key in DEPTH_EXPORTS}
    inter.update(t_per_shot=(cost,cost),depth_status='serial_t_count_bound',
                 wall_campaign_s=(wall_campaign,wall_campaign),wall_per_shot_s=cost*tg+t0,
                 rotations=nr,toffolis=nt,fixed_T=nfixed,
                 eps_rotation=eps_per_rotation(a.eps_syn.lo,nr,'incoherent'),t_per_rotation=rate,
                 synthesis_convention='randomized BRS fit at eps_syn = 1e-2 per circuit (E20, R-TOL; ruling 2026-10-12)',
                 study_T_per_shot=study_cost,study_T_per_shot_at_7T=study_cost_7,
                 toffoli_T=toffoli_T(era,steps[-1]),study_T_per_rotation=circuit(a,era,steps[-1],'study')[1],
                 coherent_T_per_shot=coherent_cost,study_over_report=study_cost/cost,
                 steps=steps,costs_by_time=costs,costs_by_time_study=[circuit(a,era,n,'study')[0] for n in steps],
                 shots_per_estimate=repetitions,campaign_shots=campaign,campaign_T=volume,
                 campaign_T_scope='deepest-shot upper estimate' if era=='2028' else 'sum of time-specific costs',
                 register_study=REGISTER_STUDY[era],rus_ancilla=RUS_IN_FLIGHT*RUS_ANCILLA,
                 complete_circuit=True,exact_synthesis=False)
    if era=='2028':
        # CIRC1118-4 / AUD1121-1 (2026-11-21), ruling 2026-12-20: the explicit circuit's depth-bound campaign wall
        # (circuits/ch02_four_nucleon/counts.json depth_exports wall_s: shots x (max(N_T t_gate, D_R t_r) + t_0), D_R the
        # reaction depth with each AND as one layer or as Gidney's gadget, each measured erasure one layer). Constants,
        # since the paper test tree has no circuits/. Was 4.6-7.2 h at 7 T per Toffoli without measurement layers.
        inter.update(wall_campaign_depth_s=CIRCUIT_DEPTH_WALL_2028_S,reaction_depth_2028=CIRCUIT_REACTION_DEPTH_2028,
                     wall_campaign_depth_s_superseded_2026_12_20=(16570.20965245071,25908.872258314903))
    if era=='2033':
        # AUD1121-6b (2026-11-21): no 2033 T-depth is derived. The chapter sizes the effect with the 2028 circuit's
        # depth-to-count wall ratio (16,929 s / 4,579 s = 3.70 since 2026-12-20, was 4.04): 3.70 x the serial wall.
        depth_ratio_2028=CIRCUIT_DEPTH_WALL_2028_S[1]/CIRCUIT_SERIAL_WALL_2028_S
        inter.update(depth_ratio_2028_circuit=depth_ratio_2028,
                     wall_campaign_at_2028_depth_ratio_yr=wall_campaign*depth_ratio_2028/(365.25*86400))
        # R4-ch02-N02 (2026-12-21): eps_l that holds the fault bias below eta at each time. The deepest circuit binds.
        eta=a.fault_bias_tolerance.lo
        c_abs=[math.hypot(*TRITON_EXACT_CORRELATOR[n]) for n in steps]                 # 0.9397, 0.8515, 0.6490
        eps_bias=[fault_bias_eps_l(eta,c,t) for c,t in zip(c_abs,costs)]               # 3.03e-10, 2.04e-10, 1.49e-10
        inter.update(fault_bias_tolerance=eta,correlator_abs_by_time=c_abs,eps_l_fault_bias_by_time=eps_bias,
                     eps_l_fault_bias=min(eps_bias),
                     fault_bias_at_fault_budget=a.fault_budget.lo*c_abs[-1],          # 0.065 at eps_l = 0.1/N_T
                     fault_bias_model='a hard fault randomizes the Hadamard ancilla: bias = N_T eps_l |C| '
                                      '(first order, exact |C| of triton_results.json). Card R4-ch02-N02, 2026-12-21')
        nfirst=2*math.ceil(2*math.log(4/.05)/.05**2)
        first_T=nfirst*costs[1]
        inter.update(first_result_shots=nfirst,first_result_T=first_T,
                     wall_first_result_s=(first_T*tg+nfirst*t0,)*2)
    status=CircuitStatus.COMPILED if era=='2028' else CircuitStatus.SCALING
    src='applications/ch02_neutrino_nucleus/neutrino_feasibility/LARGER_BOX.md' if era=='2028' else 'applications/ch02_neutrino_nucleus/2033_model_study/TRITON.md'
    breakdown=(Primitive('rotations',nr,rate,status,src,'randomized BRS synthesis at eps_R = sqrt(1e-2/N_R) (ruling 2026-10-12); '
                         'the study files price the same rotations coherently at 3 log2(N_R/0.005)'),
               Primitive('Toffoli',nt,toffoli_T(era,steps[-1])/nt,status,src,
                         'per ccx: temporary ANDs at 4 T, measured erasures at 0 T (ruling R1 2026-12-20)'),Primitive('fixed_T',nfixed,1,status,src))
    return Result(era=era,lq=(lq,lq),hard_ops=(cost,cost),breakdown=breakdown,
                  intermediates=inter,shots=(campaign,campaign),wall_time_s=(wall_campaign,wall_campaign),
                  epsilon_l=(a.fault_budget.lo/cost,)*2,
                  notes=('Complete correlator; classically checkable finite-volume model. Walls are serial T-count bounds; no depth schedule.',))

CIRCUIT_DEPTH_WALL_2028_S=(16586.65205245071,16928.65397245072)   # 4.61 h, 4.70 h (counts.json depth_exports wall_s)
CIRCUIT_REACTION_DEPTH_2028=(10077.73174989704,10285.731749897046) # D_R: AND one layer / Gidney gadget, + 1,120 erasures
CIRCUIT_SERIAL_WALL_2028_S=4578.931696834834                      # the same campaign at the T-count rate (counts.json wall_serial_s)

PUBLISHED={
    '2028':Published((37,37),(2.77e4,2.77e4),'app01:2028 complete four-nucleon correlator box (report synthesis convention, ruling 2026-10-12; 4 T per AND, 2026-12-20)',rel_tol=.005),
    '2033':Published((909,909),(2.07e8,2.07e8),'app01:2033 complete mobile-triton correlator box (report synthesis convention, ruling 2026-10-12; 4 T per AND, 2026-12-20)',rel_tol=.005),
    'codesign':Published((800,1000),(9.5e12,2.8e13),'app01:longer-term carbon EVOLUTION scaling comparison (Ch. 3 string count, RV1118-2b)',rel_tol=.1),
}

def INSTANCE_ROWS(a,era,r):
    if era=='codesign':
        return [('12C converged-basis evolution scaling (incomplete circuit)',r.lq,r.hard_ops,
                 {'route':'chiral scaling','nucleus':'12C','t_note':'Evolution scaling, not complete response; no step-error validation'})]
    label='Four-nucleon charge correlator, 3^3, complete' if era=='2028' else 'Mobile triton charge response, 6^3, complete'
    return [(label,r.lq,r.hard_ops,{'nucleus':'4N' if era=='2028' else '3H',
                                 't_note':'Randomized BRS synthesis at eps_syn 1e-2 (report convention); complete circuit; walls are serial T-count bounds, no depth schedule'})]
