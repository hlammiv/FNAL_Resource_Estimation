"""Accepted Chapter 2 benchmarks versus independently produced study artifacts.
The superseded model/tests are preserved in editorial_review/ch02_integration_20261004/before.
"""
import json
import math
from pathlib import Path
import pytest
from estimates import ch02_nu_nucleus as m

ROOT=Path(__file__).resolve().parents[3]            # the report tree (editorial_review/...)
MIRROR=Path(__file__).resolve().parents[2]/'applications'/'ch02_neutrino_nucleus'   # the resource repository's copy

def read(path):
    """Study files live under editorial_review/ in the report tree and under applications/ch02_neutrino_nucleus/
    in the resource repository (mirrored 2026-10-12); read whichever is present."""
    for root,rel in ((ROOT,path),(MIRROR,path.replace('editorial_review/',''))):
        if (root/rel).is_file():return json.loads((root/rel).read_text())
    raise FileNotFoundError(str(ROOT/path))

@pytest.mark.parametrize('steps',[2,6])
def test_2028_matches_independent_circuit_recount(steps):
    x=read(f'editorial_review/neutrino_feasibility/larger_circuit_counts_steps{steps}.json')
    c=x['complete_counts']
    assert m.counts('2028',steps)==(c['rotations'],c['Toffoli'],c['fixed_T'])
    assert m.circuit(m.Assumptions(),'2028',steps,'study','textbook')[0]==pytest.approx(x['T_RS_leading_estimate'])
    # R1/R2 (2026-12-20): the study count rescaled to 4 T per AND, the 1/2 of the ccx that are erasures at 0 T
    assert m.circuit(m.Assumptions(),'2028',steps,'study')[0]==pytest.approx(x['T_RS_leading_estimate']-7*c['Toffoli']+4*c['Toffoli']/2)

def test_2033_matches_construction_and_loader_checks():
    x=read('editorial_review/2033_model_study/triton_resources.json')
    for row in x['rows']:
        assert m.counts('2033',row['steps'])[:2]==(row['rotations'],x['total_toffoli_allowance'])
        assert m.circuit(m.Assumptions(),'2033',row['steps'],'study','textbook')[0]==pytest.approx(row['leading_T'])
    r=m.model(m.Assumptions(),'2033')
    assert r.intermediates['register_study']==x['total_qubits'] and r.lq==(x['total_qubits']+1,)*2   # + RUS ancilla (CIRC1118-3)
    assert x['validation']['loader_amplitude_error']<1e-12

def test_fermionic_reference_and_observable_checks():
    x=read('editorial_review/2033_model_study/triton_crosscheck.json')
    assert x['energy_error']<1e-9
    assert max(x['correlator_errors'])<1e-9
    d=read('editorial_review/2033_model_study/triton_results.json')
    e={r['dt']:r['bias'] for r in d['rows'] if r['tau']==.2}
    assert 3.9<e[.002]/e[.001]<4.1
    assert d['L8_energy_same_couplings']-d['ground_energy']>2 # do not erase the volume limitation

@pytest.mark.parametrize('era,limit',[('2028',1e5),('2033',1e9)])
def test_complete_counts_shots_and_depth_status(era,limit):
    r=m.model(m.Assumptions(),era);i=r.intermediates
    assert r.breakdown_total()==pytest.approx(r.hard_ops[0])
    assert r.hard_ops[0]<limit and i['study_T_per_shot']<limit
    assert r.shots==(164424,164424)
    assert i['shots_per_estimate']==27404
    assert i['complete_circuit'] and not i['exact_synthesis']
    if era=='2028':
        assert i['t_depth_per_shot'] is None and i['f_star'] is None and i['depth_status']=='serial_t_count_bound'
    else:   # MD1223-08-N (2026-12-23): was None, None and 'serial_t_count_bound' as in 2028
        assert i['depth_status']=='layer_schedule' and i['f_star'][0]==pytest.approx(r.hard_ops[0]/i['t_depth_per_shot'][0])
    assert r.wall_time_s==i['wall_campaign_s']
    if era=='2033':
        assert i['first_result_shots']==7012
        assert i['first_result_T']==pytest.approx(7012*i['costs_by_time'][1])
        assert i['campaign_T']==pytest.approx(2*27404*sum(i['costs_by_time']))

def test_tighter_synthesis_budget_increases_count():
    a=m.Assumptions();b=m.Assumptions(eps_syn=m.Assumed(.0025))
    assert m.model(b,'2033').hard_ops[0]>m.model(a,'2033').hard_ops[0]
    c=m.Assumptions(coherent_synthesis_allowance=m.Assumed(.0025))   # study convention only
    assert m.model(c,'2033').hard_ops[0]==m.model(a,'2033').hard_ops[0]
    assert m.model(c,'2033').intermediates['study_T_per_shot']>m.model(a,'2033').intermediates['study_T_per_shot']


def test_ruling_2026_10_12_report_synthesis_convention_and_serial_walls():
    """Ruling 2026-10-12 (Ch. 2 items 1 and 2): rotations at the report's randomized BRS fit with eps_syn = 1e-2
    per circuit; walls at 1 us per T + 0.1 ms per shot on one machine. MD1223-08-N (2026-12-23): the 2033 walls come
    from the layer schedule, which is limited by the T-count, so the values stay (test_2033_depth_and_walls)."""
    from estimates.common import t_per_rotation, eps_per_rotation
    a=m.Assumptions()
    r28=m.model(a,'2028');i28=r28.intermediates
    r33=m.model(a,'2033');i33=r33.intermediates
    for r,i in ((r28,i28),(r33,i33)):
        nr=i['rotations']
        assert i['eps_rotation']==pytest.approx(eps_per_rotation(1e-2,nr,'incoherent'))
        assert i['t_per_rotation']==pytest.approx(t_per_rotation(i['eps_rotation'],'rus'))
        assert r.hard_ops[0]==pytest.approx(nr*i['t_per_rotation']+i['toffoli_T']+i['fixed_T'])
        assert i['study_T_per_rotation']==pytest.approx(3*math.log2(nr/.005))
        assert i['coherent_T_per_shot']>r.hard_ops[0]
    # headlines and the study ratio (box: 2.77e4 and 2.07e8; study rescaled to 4 T per AND 6.91e4 and 7.23e8,
    # its own 7-T totals 8.03e4 and 7.23e8); R1/R2 2026-12-20
    assert i28['toffoli_T']==4*1120 and i33['toffoli_T']==4*(4158*4+1296*9+8640+256+32)
    assert r28.hard_ops[0]==pytest.approx(2.7748e4,rel=1e-4) and i28['study_T_per_shot']==pytest.approx(6.9102e4,rel=1e-4)
    assert i28['study_T_per_shot_at_7T']==pytest.approx(8.0302e4,rel=1e-4) and i33['study_T_per_shot_at_7T']==pytest.approx(7.2310e8,rel=1e-4)
    assert r33.hard_ops[0]==pytest.approx(2.0666e8,rel=1e-4) and i33['study_T_per_shot']==pytest.approx(7.2283e8,rel=1e-4)
    assert round(i28['study_over_report'],1)==2.5 and round(i33['study_over_report'],1)==3.5
    assert i28['coherent_T_per_shot']==pytest.approx(3.93e4,rel=2e-3) and i33['coherent_T_per_shot']==pytest.approx(3.41e8,rel=2e-3)
    # per-tau tables (chapter): 1.91e4, 2.34e4, 2.77e4 and 7.02e7, 1.15e8, 2.07e8
    assert [round(c/1e4,2) for c in i28['costs_by_time']]==[1.91,2.34,2.77]
    assert round(i33['costs_by_time'][0]/1e7,2)==7.02
    assert [round(c/1e7,1) for c in i33['costs_by_time']]==[7.0,11.5,20.7]
    # campaign volumes, first result, eps_l
    assert i28['campaign_T']==pytest.approx(164424*r28.hard_ops[0]) and round(i28['campaign_T']/1e9,2)==4.56
    assert round(i33['first_result_T']/1e11,2)==8.08 and round(i33['campaign_T']/1e13,2)==2.15
    assert round(r28.epsilon_l[0]/1e-6,1)==3.6 and round(r33.epsilon_l[0]/1e-10,1)==4.8
    # serial walls: 2028 campaign ~1.3 h; 2033 per shot ~3.4 min, first result ~9.3 d, campaign ~250 d (0.68 yr)
    assert i28['wall_per_shot_s']==pytest.approx(r28.hard_ops[0]*1e-6+1e-4)
    assert round(r28.wall_time_s[0]/3600,1)==1.3
    assert round(i33['wall_per_shot_s']/60,1)==3.4
    assert round(i33['wall_first_result_s'][0]/86400,1)==9.3
    assert round(r33.wall_time_s[0]/86400)==249 and round(r33.wall_time_s[0]/3.15576e7,2)==0.68

def test_2028_register_holds_the_rus_ancilla():
    """CIRC1118-3 (rev 2): the explicit 2028 circuit has no idle workspace at some rotations, so with repeat-until-
    success synthesis its register is 36 + 1 = 37, the model's."""
    f=Path(__file__).resolve().parents[2]/'circuits'/'ch02_four_nucleon'/'counts.json'
    if not f.is_file():
        pytest.skip('circuits/ not beside the package (paper-tree layout)')
    x=json.loads(f.read_text())
    w=x['benchmark']['rus_workspace']
    assert w['min_idle_workspace_at_a_rotation']==0 and w['qubits_if_rus_needs_its_own_ancilla']==37
    r=m.model(m.Assumptions(),'2028')
    assert r.lq==(37,37) and r.intermediates['register_study']==x['benchmark']['qubits']['total']==36


def test_2028_depth_wall_matches_the_circuit():
    """AUD1121-1 (2026-11-21), ruling 2026-12-20: the 2028 box's '4.6--4.7 h with the circuit's depth' (reaction
    depth, one layer per measured AND erasure) is the model constant, and the constant is
    circuits/ch02_four_nucleon/counts.json (compared when the circuits folder is present)."""
    import json, pathlib
    lo, hi = m.model(m.Assumptions(), '2028').intermediates['wall_campaign_depth_s']
    assert round(lo / 3600, 1) == 4.6 and round(hi / 3600, 1) == 4.7
    counts = pathlib.Path(m.__file__).resolve().parents[1] / 'circuits' / 'ch02_four_nucleon' / 'counts.json'
    if not counts.exists():
        pytest.skip('circuits/ not beside the package')
    d = json.loads(counts.read_text())['depth_exports']
    assert d['t_depth_toffoli_one_layer']['wall_s'] == pytest.approx(lo, rel=1e-9)
    assert d['t_depth_report']['wall_s'] == pytest.approx(hi, rel=1e-9)
    assert (d['t_depth_toffoli_one_layer']['reaction_depth'], d['t_depth_report']['reaction_depth']) == pytest.approx(
        m.CIRCUIT_REACTION_DEPTH_2028, rel=1e-9)
    # MD1223-08-N (2026-12-23): the serial campaign, was the constant CIRCUIT_SERIAL_WALL_2028_S in the retired ratio test
    assert m.model(m.Assumptions(), '2028').wall_time_s[0] == pytest.approx(d['model_wall_campaign_s'], rel=1e-9)


def _layer_schedule():
    import importlib.util
    f = MIRROR / '2033_model_study' / 'layer_schedule.py'
    spec = importlib.util.spec_from_file_location('ch02_layer_schedule', f)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_2033_layer_schedule_record():
    """MD1223-08-N (2026-12-23): the rotation layers of the model are those the record script derives from the Givens
    network, the on-site strings and the register, and the stored json is the script's output."""
    stored = read('editorial_review/2033_model_study/layer_schedule.json')
    now = json.loads(json.dumps(_layer_schedule().derive()))
    for x in (stored, now):
        assert x['card'] == 'MD1223-08-N' and x['date'] == '2026-12-23'
        assert x['rotation_layers']['derived'] == x['rotation_layers']['model'] == m.LAYERS_2033
        assert x['and_layers'] == {'model': 37224, 'derived': 37224}
    effects = stored.pop('effect_on_2033'), now.pop('effect_on_2033')
    assert stored == now
    assert effects[0].keys() == effects[1].keys()
    for name, e in effects[0].items():
        assert e.keys() == effects[1][name].keys()
        for k, v in e.items():
            assert v == (pytest.approx(effects[1][name][k], rel=1e-9)), (name, k)
    assert stored['givens_layer_widths'] == [1, 1, 2, 2, 3, 2, 2, 1, 1] and stored['potential_per_site']['layers'] == [7, 4]
    # the clean qubits are those of the printed register: 864 + 27 + 5 + 10 + 1 + 1 + the Hadamard ancilla = 909
    q = stored['clean_qubits']
    assert q['loading']['occupation'] + sum(q['evolution'].values()) + 1 == m.model(m.Assumptions(), '2033').lq[0] == 909
    assert stored['rotations_in_flight'] == {'loading': (864 + 10 + 1) // 2, 'evolution': 44} == {'loading': 437, 'evolution': 44}
    # the loader layout decides: a Gray-code chain is reaction-limited, a slower evolution is not
    e = effects[1]
    for k in ('givens_rotations_in_series', 'evolution_on_scratch_and_synthesis_only'):
        assert e[k]['wall_campaign_d'] == pytest.approx(e['model']['wall_campaign_d'], rel=1e-12)
    assert [round(e[k]['wall_campaign_d']) for k in ('loader_as_interleaved_gray_code_chain', 'loader_as_gray_code_chain')] == [391, 562]


def test_2033_depth_and_walls():
    """MD1223-08-N (2026-12-23): D_T = 4.4e6 and F* = 47 at the deepest circuit, and every shot is limited by its
    T-count, so the walls equal the serial T-count walls. This test replaces
    test_2033_campaign_at_the_2028_depth_ratio, which pinned the ratio 3.70, the campaign of 2.5 yr at that ratio and
    the sentence 'the 2033 campaign fits the window at about $2.5$ yr'."""
    a = m.Assumptions()
    r = m.model(a, '2033'); i = r.intermediates
    d = m.depth_2033(a, 100)
    assert d['rotation_layers'] == 2411 + 11 + 100 * (2 * 684 + 40) + 101 * 220 == i['rotation_layers']
    assert d['t_depth'] == pytest.approx(d['rotation_layers'] * i['t_per_rotation'] + 37224) and d['meas_layers'] == 37224
    assert i['t_depth_per_shot'] == (d['t_depth'],) * 2 and i['t_depth_by_time'][-1] == d['t_depth']
    assert round(d['t_depth'] / 1e6, 1) == 4.4 and round(i['f_star'][0]) == 47
    assert [round(f) for f in i['f_star_by_time']] == [62, 52, 47]
    serial = [t * 1e-6 + 1e-4 for t in i['costs_by_time']]
    assert i['wall_per_shot_by_time_s'] == pytest.approx(serial, rel=1e-12)
    assert i['wall_campaign_s'][0] == pytest.approx(2 * 27404 * sum(serial), rel=1e-12)
    assert i['wall_first_result_s'][0] == pytest.approx(7012 * serial[1], rel=1e-12)
    # the depth bound holds D_T + D_M: 49.6 d, and 0.86 yr at the measured 63 us, inside the window
    floor = 2 * 27404 * sum(t + 37224 for t in i['t_depth_by_time']) * 1e-5
    assert i['floor_wall_s'][0] == pytest.approx(floor) and round(floor / 86400, 1) == 49.6
    tex = Path(m.__file__).resolve().parents[2] / 'applications' / 'app01_neutrino_nucleus.tex'
    if tex.exists():
        assert (r"A layer schedule on the 2033 register gives $D_T=4.4\times10^{6}$ and $F^*=47$ for the deepest circuit, "
                "so its shots are limited by the T-count.") in tex.read_text()


def test_2033_fault_bias_threshold():
    """Card R4-ch02-N02 (2026-12-21): the 2033 target's '<~ 1.5e-10 to hold the fault bias below +-0.02' is
    eta / (|C| N_T) with eta = 0.02, on the assumption that a hard fault randomizes the Hadamard ancilla. |C| is the
    exact correlator of the stored study run (triton_results.json, dt = 0.002) and N_T the model's count at each time."""
    a = m.Assumptions()
    r = m.model(a, '2033'); i = r.intermediates
    d = read('editorial_review/2033_model_study/triton_results.json')
    exact = {row['steps']: row['exact'] for row in d['rows'] if row['dt'] == .002}
    assert sorted(exact) == list(i['steps']) == sorted(m.TRITON_EXACT_CORRELATOR)
    assert a.fault_bias_tolerance.prov.value == 'assumed' and i['fault_bias_tolerance'] == .02
    for n, c, nt, e in zip(i['steps'], i['correlator_abs_by_time'], i['costs_by_time'], i['eps_l_fault_bias_by_time']):
        assert m.TRITON_EXACT_CORRELATOR[n] == pytest.approx(tuple(exact[n]), rel=1e-12)
        assert c == pytest.approx(math.hypot(*exact[n]), rel=1e-12)
        assert e == pytest.approx(.02 / (c * nt), rel=1e-12)
    # the deepest circuit binds: 3.03e-10, 2.04e-10, 1.49e-10
    assert [round(e / 1e-10, 2) for e in i['eps_l_fault_bias_by_time']] == [3.03, 2.04, 1.49]
    assert i['eps_l_fault_bias'] == min(i['eps_l_fault_bias_by_time']) == i['eps_l_fault_bias_by_time'][-1]
    assert i['eps_l_fault_bias'] == pytest.approx(1.4912e-10, rel=1e-4) and round(i['eps_l_fault_bias'] / 1e-10, 1) == 1.5
    assert i['correlator_abs_by_time'][-1] == pytest.approx(0.64899, rel=1e-4)
    # tighter than the 0.1-fault rate 4.8e-10, where the same model gives a bias of 0.065
    assert i['eps_l_fault_bias'] < r.epsilon_l[0]
    assert round(i['fault_bias_at_fault_budget'], 3) == 0.065
    assert i['fault_bias_at_fault_budget'] == pytest.approx(r.epsilon_l[0] * r.hard_ops[0] * i['correlator_abs_by_time'][-1])
    # the first-order form and the Poisson form 1 - exp(-N_T eps_l) print the same value
    poisson = -math.log(1 - .02 / i['correlator_abs_by_time'][-1]) / r.hard_ops[0]
    assert round(poisson / 1e-10, 1) == 1.5
    # the threshold responds to the tolerance input and leaves the headline alone
    b = m.model(m.Assumptions(fault_bias_tolerance=m.Assumed(.01)), '2033')
    assert b.intermediates['eps_l_fault_bias'] == pytest.approx(i['eps_l_fault_bias'] / 2)
    assert b.hard_ops == r.hard_ops and b.epsilon_l == r.epsilon_l
    tex = Path(m.__file__).resolve().parents[2] / 'applications' / 'app01_neutrino_nucleus.tex'
    if tex.exists():
        assert r"{\lesssim}1.5\times10^{-10}$ to hold the fault bias below $\pm0.02$" in tex.read_text()
