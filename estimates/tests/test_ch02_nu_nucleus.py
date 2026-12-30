"""Accepted Chapter 2 benchmarks versus independently produced study artifacts.
The superseded model/tests are preserved in editorial_review/ch02_integration_20261004/before.

Cards MD1223-97-1 to -6 (2026-12-25): the 2033 target is 12C on a periodic 8^3 lattice. The triton on 6^3 stays as
a record. Its tests are kept as record tests and read m.triton_check(a), which holds what the model exported for
'2033' until then. The chapter printed the triton as the exact check of the method until card R6-ch02-04 (2026-12-25).

Card MD1223-98-1 (2026-12-25): the charge insertion carries three units of lattice momentum (332 MeV, was 111) and
the step is 0.004 MeV^-1 (0.003 to 0.005), was 0.003 (0.002 to 0.005). Every pin of the 12C shot moved with the step.
The old values are in the comments. Card MD1223-97-7: 8Be is bound by 1.6 MeV in the text (was 1.7).
"""
import importlib.util
from fractions import Fraction
import json
import math
import sys
from pathlib import Path
import pytest
from estimates import ch02_nu_nucleus as m
from estimates import common as c

ROOT=Path(__file__).resolve().parents[3]            # the report tree (editorial_review/...)
MIRROR=Path(__file__).resolve().parents[2]/'applications'/'ch02_neutrino_nucleus'   # the resource repository's copy
TEX=ROOT/'applications'/'app01_neutrino_nucleus.tex'
needs_tex=pytest.mark.skipif(not TEX.exists(),reason='chapter .tex not beside the scripts tree')
needs_study=pytest.mark.skipif(not (MIRROR/'c12_circuit').is_dir(),reason='applications/ not beside the package')
YEAR=365.25*86400

def read(path):
    """Study files live under editorial_review/ in the report tree and under applications/ch02_neutrino_nucleus/
    in the resource repository (mirrored 2026-10-12); read whichever is present."""
    for root,rel in ((ROOT,path),(MIRROR,path.replace('editorial_review/',''))):
        if (root/rel).is_file():return json.loads((root/rel).read_text())
    raise FileNotFoundError(str(ROOT/path))

def study(rel):
    """A file of the 12C studies, which live in the resource repository only."""
    return json.loads((MIRROR/rel).read_text())

def sci(x,digits=1):
    """2.134e7 -> '2.1\\times10^{7}', the chapter's spelling."""
    mant,e=f'{x:.{digits}e}'.split('e')
    return rf'{mant}\times10^{{{int(e)}}}'

def thousands(n):
    """1072 -> '1{,}072' and 800 -> '800', the chapter's spelling of a count in math mode."""
    return f'{n:,}'.replace(',','{,}')

WORDS={18:'eighteen'}

@pytest.fixture(scope='module')
def a():
    return m.Assumptions()

@pytest.fixture(scope='module')
def r33(a):
    return m.model(a,'2033')

@pytest.fixture(scope='module')
def tri(a):
    return m.triton_check(a)

@pytest.fixture(scope='module')
def tex():
    return TEX.read_text()

@pytest.fixture(scope='module')
def counts_file():
    return study('c12_circuit/c12_circuit_counts_target.json')

@pytest.mark.parametrize('steps',[2,6])
def test_2028_matches_independent_circuit_recount(steps):
    x=read(f'editorial_review/neutrino_feasibility/larger_circuit_counts_steps{steps}.json')
    k=x['complete_counts']
    assert m.counts('2028',steps)==(k['rotations'],k['Toffoli'],k['fixed_T'])
    assert m.circuit(m.Assumptions(),'2028',steps,'study','textbook')[0]==pytest.approx(x['T_RS_leading_estimate'])
    # R1/R2 (2026-12-20): the study count rescaled to 4 T per AND, the 1/2 of the ccx that are erasures at 0 T
    assert m.circuit(m.Assumptions(),'2028',steps,'study')[0]==pytest.approx(x['T_RS_leading_estimate']-7*k['Toffoli']+4*k['Toffoli']/2)

def test_triton_record_matches_construction_and_loader_checks(tri):
    """Record. MD1223-97 (2026-12-25): was test_2033_matches_construction_and_loader_checks on model(a, '2033')."""
    x=read('editorial_review/2033_model_study/triton_resources.json')
    for row in x['rows']:
        assert m.counts('triton',row['steps'])[:2]==(row['rotations'],x['total_toffoli_allowance'])
        assert m.circuit(m.Assumptions(),'triton',row['steps'],'study','textbook')[0]==pytest.approx(row['leading_T'])
    assert tri['register_study']==x['total_qubits'] and tri['lq']==x['total_qubits']+1==909   # + RUS ancilla (CIRC1118-3)
    assert x['validation']['loader_amplitude_error']<1e-12
    with pytest.raises(ValueError):
        m.counts('2033',25)      # the 12C target has no such count function: c12_shot composes it

def test_fermionic_reference_and_observable_checks():
    x=read('editorial_review/2033_model_study/triton_crosscheck.json')
    assert x['energy_error']<1e-9
    assert max(x['correlator_errors'])<1e-9
    d=read('editorial_review/2033_model_study/triton_results.json')
    e={r['dt']:r['bias'] for r in d['rows'] if r['tau']==.2}
    assert 3.9<e[.002]/e[.001]<4.1
    assert d['L8_energy_same_couplings']-d['ground_energy']>2 # do not erase the volume limitation

def test_triton_check_numbers_are_the_study_record(tri):
    """MD1223-97-3 (2026-12-25): the triton paragraph that the chapter printed until card R6-ch02-04 rev 2
    (2026-12-25). Was test_triton_check_numbers_the_chapter_prints until 2026-12-28. 909 LQ and 2.07e8 T are the
    record's count, the biases, the form factor and the two energies are the stored exact run (triton_results.json).
    MD1223-98-1 (2026-12-25): the chapter no longer prints the 1.13% of the correlator magnitude. It stays here as a
    record of the stored run."""
    d=read('editorial_review/2033_model_study/triton_results.json')
    bias={(r['dt'],r['steps']):r['bias'] for r in d['rows']}
    assert [f"{bias[.002,n]:.5f}" for n in (25,50,100)]==['0.00205','0.00395','0.00731']
    assert f"{bias[.001,200]:.5f}"=='0.00183'                       # half the step, the same time 0.20
    exact={r['steps']:r for r in d['rows'] if r['dt']==.002}
    assert round(100*bias[.002,100]/math.hypot(*exact[100]['exact']),2)==1.13
    assert f"{d['elastic_weight']:.6f}"=='0.706545' and f"{d['inelastic_strength']:.6f}"=='0.293455'
    assert d['elastic_weight']+d['inelastic_strength']==pytest.approx(1,abs=1e-12)
    assert round(100*.02/math.hypot(*exact[100]['inelastic_exact']))==9    # the tolerance against the elastic-subtracted endpoint
    assert f"{d['ground_energy']:.5f}"=='-8.48180' and f"{d['L8_energy_same_couplings']:.5f}"=='-6.44750'
    assert tri['lq']==909 and f"{tri['T_per_shot']:.2e}"=='2.07e+08'
    assert [round(n*.002,2) for n in tri['steps']]==list(m.TAUS_2033)

@pytest.mark.parametrize('era,limit',[('2028',1e5),('2033',1e9)])
def test_complete_counts_shots_and_depth_status(era,limit):
    r=m.model(m.Assumptions(),era);i=r.intermediates
    assert r.breakdown_total()==pytest.approx(r.hard_ops[0])
    assert r.hard_ops[0]<limit and i['study_T_per_shot']<limit
    assert r.shots==(164424,164424)
    assert i['shots_per_estimate']==27404
    assert not i['exact_synthesis']
    assert r.wall_time_s==i['wall_campaign_s']
    if era=='2028':
        assert i['complete_circuit']
        assert i['t_depth_per_shot'] is None and i['f_star'] is None and i['depth_status']=='serial_t_count_bound'
    else:   # MD1223-08-N (2026-12-23): was None, None and 'serial_t_count_bound' as in 2028
        assert i['depth_status']=='layer_schedule' and i['f_star'][0]==pytest.approx(r.hard_ops[0]/i['t_depth_per_shot'][0])
        # MD1223-97 (2026-12-25): the 12C shot is counted whole but not compiled as one circuit. Was complete_circuit True
        assert i['complete_shot_counted'] and not i['compiled_as_one_circuit'] and not i['clifford_routing_counted']
        assert 'complete_circuit' not in i
        assert i['first_result_shots']==2*m.shots_for(m.CAMPAIGN_TOLERANCE,2)==43822   # R6-ch02-02 (2026-12-25): was '7012'
        # MD1223-97 (2026-12-25): shots are accepted shots, and each total holds the failed attempts.
        # Was first_result_T == 7012 * costs_by_time[1] and campaign_T == 2 * 27404 * sum(costs_by_time)
        assert i['first_result_T']==pytest.approx(43822*i['T_expected_by_time'][0])   # R12-ch02-01 (2026-12-29): was '[1]'   # R6-ch02-02 (2026-12-25): was '7012*'
        assert i['campaign_T']==pytest.approx(2*27404*sum(i['T_expected_by_time']))
        assert all(e>t for e,t in zip(i['T_expected_by_time'],i['costs_by_time']))

def test_tighter_synthesis_budget_increases_count(tri):
    a=m.Assumptions();b=m.Assumptions(eps_syn=m.Assumed(.0025))
    assert m.model(b,'2033').hard_ops[0]>m.model(a,'2033').hard_ops[0]
    assert m.triton_check(b)['T_per_shot']>tri['T_per_shot']
    k=m.Assumptions(coherent_synthesis_allowance=m.Assumed(.0025))   # study convention only
    assert m.model(k,'2033').hard_ops[0]==m.model(a,'2033').hard_ops[0]
    assert m.model(k,'2033').intermediates['study_T_per_shot']>m.model(a,'2033').intermediates['study_T_per_shot']
    assert m.triton_check(k)['T_per_shot']==tri['T_per_shot'] and m.triton_check(k)['study_T_per_shot']>tri['study_T_per_shot']


def test_ruling_2026_10_12_report_synthesis_convention_and_serial_walls(tri):
    """Ruling 2026-10-12 (Ch. 2 items 1 and 2): rotations at the report's randomized BRS fit with eps_syn = 1e-2
    per circuit; walls at 1 us per T + 0.1 ms per shot on one machine. MD1223-08-N (2026-12-23): the triton walls come
    from the layer schedule, which is limited by the T-count, so the values stay (test_triton_depth_and_walls).
    MD1223-97 (2026-12-25): the 2033 half of this test reads the triton record. The 12C pins are in the c12 tests."""
    from estimates.common import t_per_rotation, eps_per_rotation
    a=m.Assumptions()
    r28=m.model(a,'2028');i28=r28.intermediates
    i33=tri
    for cost,i in ((r28.hard_ops[0],i28),(tri['T_per_shot'],i33)):
        nr=i['rotations']
        assert i['eps_rotation']==pytest.approx(eps_per_rotation(1e-2,nr,'incoherent'))
        assert i['t_per_rotation']==pytest.approx(t_per_rotation(i['eps_rotation'],'rus'))
        assert cost==pytest.approx(nr*i['t_per_rotation']+i['toffoli_T']+i['fixed_T'])
        assert i['study_T_per_rotation']==pytest.approx(3*math.log2(nr/.005))
        assert i['coherent_T_per_shot']>cost
    # headlines and the study ratio (2028 box 2.77e4, triton record 2.07e8; study rescaled to 4 T per AND 6.91e4 and
    # 7.23e8, its own 7-T totals 8.03e4 and 7.23e8); R1/R2 2026-12-20
    assert i28['toffoli_T']==4*1120 and i33['toffoli_T']==4*(4158*4+1296*9+8640+256+32)
    assert r28.hard_ops[0]==pytest.approx(2.7748e4,rel=1e-4) and i28['study_T_per_shot']==pytest.approx(6.9102e4,rel=1e-4)
    assert i28['study_T_per_shot_at_7T']==pytest.approx(8.0302e4,rel=1e-4) and i33['study_T_per_shot_at_7T']==pytest.approx(7.2310e8,rel=1e-4)
    assert tri['T_per_shot']==pytest.approx(2.0666e8,rel=1e-4) and i33['study_T_per_shot']==pytest.approx(7.2283e8,rel=1e-4)
    assert round(i28['study_over_report'],1)==2.5 and round(i33['study_over_report'],1)==3.5
    assert i28['coherent_T_per_shot']==pytest.approx(3.93e4,rel=2e-3) and i33['coherent_T_per_shot']==pytest.approx(3.41e8,rel=2e-3)
    # per-tau tables: 1.91e4, 2.34e4, 2.77e4 (chapter) and the record's 7.02e7, 1.15e8, 2.07e8
    assert [round(x/1e4,2) for x in i28['costs_by_time']]==[1.91,2.34,2.77]
    assert round(i33['costs_by_time'][0]/1e7,2)==7.02
    assert [round(x/1e7,1) for x in i33['costs_by_time']]==[7.0,11.5,20.7]
    # campaign volumes, first result, eps_l
    assert i28['campaign_T']==pytest.approx(164424*r28.hard_ops[0]) and round(i28['campaign_T']/1e9,2)==4.56
    assert round(i33['first_result_T']/1e11,2)==8.08 and round(i33['campaign_T']/1e13,2)==2.15
    assert round(r28.epsilon_l[0]/1e-6,1)==3.6 and round(tri['epsilon_l']/1e-10,1)==4.8
    # serial walls: 2028 campaign ~1.3 h; triton record per shot ~3.4 min, first result ~9.3 d, campaign ~250 d (0.68 yr)
    assert i28['wall_per_shot_s']==pytest.approx(r28.hard_ops[0]*1e-6+1e-4)
    assert round(r28.wall_time_s[0]/3600,1)==1.3
    assert round(i33['wall_per_shot_s']/60,1)==3.4
    assert round(i33['wall_first_result_s'][0]/86400,1)==9.3
    assert round(tri['wall_campaign_s'][0]/86400)==249 and round(tri['wall_campaign_s'][0]/3.15576e7,2)==0.68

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


def _script(rel, name):
    f = MIRROR / rel
    spec = importlib.util.spec_from_file_location(name, f)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _study_script(rel, name):
    """Load a script of the 12C studies. They put their folders on sys.path, import one another by bare names
    (circ, potential, prep, scoping) and switch bytecode writing off. All three are put back, so that no other test
    of the same process meets them."""
    path, modules, flag = list(sys.path), set(sys.modules), sys.dont_write_bytecode
    try:
        return _script(rel, name)
    finally:
        sys.path[:] = path
        sys.dont_write_bytecode = flag
        for k in set(sys.modules) - modules:
            if str(getattr(sys.modules[k], '__file__', None) or '').startswith(str(MIRROR)):
                del sys.modules[k]


def test_triton_layer_schedule_record(tri):
    """MD1223-08-N (2026-12-23): the rotation layers of the model are those the record script derives from the Givens
    network, the on-site strings and the register, and the stored json is the script's output.
    MD1223-97 (2026-12-25): a record of the triton check. Was test_2033_layer_schedule_record with m.LAYERS_2033 and
    model(a, '2033').lq. The stored json is unchanged and keeps its key effect_on_2033."""
    stored = read('editorial_review/2033_model_study/layer_schedule.json')
    now = json.loads(json.dumps(_script('2033_model_study/layer_schedule.py', 'ch02_layer_schedule').derive()))
    for x in (stored, now):
        assert x['card'] == 'MD1223-08-N' and x['date'] == '2026-12-23'
        assert x['rotation_layers']['derived'] == x['rotation_layers']['model'] == m.LAYERS_TRITON
        assert x['and_layers'] == {'model': 37224, 'derived': 37224}
    effects = stored.pop('effect_on_2033'), now.pop('effect_on_2033')
    assert stored == now
    assert effects[0].keys() == effects[1].keys()
    for name, e in effects[0].items():
        assert e.keys() == effects[1][name].keys()
        for k, v in e.items():
            assert v == (pytest.approx(effects[1][name][k], rel=1e-9)), (name, k)
    assert stored['givens_layer_widths'] == [1, 1, 2, 2, 3, 2, 2, 1, 1] and stored['potential_per_site']['layers'] == [7, 4]
    # the clean qubits are those of the record's register: 864 + 27 + 5 + 10 + 1 + 1 + the Hadamard ancilla = 909
    q = stored['clean_qubits']
    assert q['loading']['occupation'] + sum(q['evolution'].values()) + 1 == tri['lq'] == 909
    assert stored['rotations_in_flight'] == {'loading': (864 + 10 + 1) // 2, 'evolution': 44} == {'loading': 437, 'evolution': 44}
    # the loader layout decides: a Gray-code chain is reaction-limited, a slower evolution is not
    e = effects[1]
    for k in ('givens_rotations_in_series', 'evolution_on_scratch_and_synthesis_only'):
        assert e[k]['wall_campaign_d'] == pytest.approx(e['model']['wall_campaign_d'], rel=1e-12)
    assert [round(e[k]['wall_campaign_d']) for k in ('loader_as_interleaved_gray_code_chain', 'loader_as_gray_code_chain')] == [391, 562]


def test_triton_depth_and_walls(tri):
    """MD1223-08-N (2026-12-23): D_T = 4.4e6 and F* = 47 at the deepest circuit, and every shot is limited by its
    T-count, so the walls equal the serial T-count walls. This test replaces
    test_2033_campaign_at_the_2028_depth_ratio, which pinned the ratio 3.70, the campaign of 2.5 yr at that ratio and
    the sentence 'the 2033 campaign fits the window at about $2.5$ yr'.
    MD1223-97-5 (2026-12-25): a record of the triton check. Was test_2033_depth_and_walls, with the text pin
    'A layer schedule on the 2033 register gives $D_T=4.4\\times10^{6}$ and $F^*=47$ for the deepest circuit, so its
    shots are limited by the T-count.' The chapter prints the depth of the 12C shot now (test_c12_depth)."""
    a = m.Assumptions()
    i = tri
    d = m.depth_triton(a, 100)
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


def test_triton_fault_bias_threshold(tri):
    """Card R4-ch02-N02 (2026-12-21): the triton target's '<~ 1.5e-10 to hold the fault bias below +-0.02' is
    eta / (|C| N_T) with eta = 0.02, on the assumption that a hard fault randomizes the Hadamard ancilla. |C| is the
    exact correlator of the stored study run (triton_results.json, dt = 0.002) and N_T the record's count at each time.
    MD1223-97-4 (2026-12-25): a record. Was test_2033_fault_bias_threshold with the text pin
    '{\\lesssim}1.5\\times10^{-10}$ to hold the fault bias below $\\pm0.02$'. The 12C target prints no such rate,
    and the model exports none for it."""
    a = m.Assumptions()
    i = tri
    d = read('editorial_review/2033_model_study/triton_results.json')
    exact = {row['steps']: row['exact'] for row in d['rows'] if row['dt'] == .002}
    assert sorted(exact) == list(i['steps']) == sorted(m.TRITON_EXACT_CORRELATOR)
    assert a.fault_bias_tolerance.prov.value == 'assumed' and i['fault_bias_tolerance'] == .02
    for n, cabs, nt, e in zip(i['steps'], i['correlator_abs_by_time'], i['costs_by_time'], i['eps_l_fault_bias_by_time']):
        assert m.TRITON_EXACT_CORRELATOR[n] == pytest.approx(tuple(exact[n]), rel=1e-12)
        assert cabs == pytest.approx(math.hypot(*exact[n]), rel=1e-12)
        assert e == pytest.approx(.02 / (cabs * nt), rel=1e-12)
    # the deepest circuit binds: 3.03e-10, 2.04e-10, 1.49e-10
    assert [round(e / 1e-10, 2) for e in i['eps_l_fault_bias_by_time']] == [3.03, 2.04, 1.49]
    assert i['eps_l_fault_bias'] == min(i['eps_l_fault_bias_by_time']) == i['eps_l_fault_bias_by_time'][-1]
    assert i['eps_l_fault_bias'] == pytest.approx(1.4912e-10, rel=1e-4) and round(i['eps_l_fault_bias'] / 1e-10, 1) == 1.5
    assert i['correlator_abs_by_time'][-1] == pytest.approx(0.64899, rel=1e-4)
    # tighter than the 0.1-fault rate 4.8e-10, where the same model gives a bias of 0.065
    assert i['eps_l_fault_bias'] < i['epsilon_l']
    assert round(i['fault_bias_at_fault_budget'], 3) == 0.065
    assert i['fault_bias_at_fault_budget'] == pytest.approx(i['epsilon_l'] * i['T_per_shot'] * i['correlator_abs_by_time'][-1])
    # the first-order form and the Poisson form 1 - exp(-N_T eps_l) print the same value
    poisson = -math.log(1 - .02 / i['correlator_abs_by_time'][-1]) / i['T_per_shot']
    assert round(poisson / 1e-10, 1) == 1.5
    # the threshold responds to the tolerance input and leaves the count alone
    b = m.triton_check(m.Assumptions(fault_bias_tolerance=m.Assumed(.01)))
    assert b['eps_l_fault_bias'] == pytest.approx(i['eps_l_fault_bias'] / 2)
    assert b['T_per_shot'] == i['T_per_shot'] and b['epsilon_l'] == i['epsilon_l']
    # the 12C target carries the record under triton_check_ keys and no fault-bias rate of its own
    r = m.model(a, '2033'); j = r.intermediates
    assert j['fault_bias_error_rate'] is None and 'eps_l_fault_bias' not in j
    assert j['triton_check_eps_l_fault_bias'] == i['eps_l_fault_bias']
    assert {k[len('triton_check_'):] for k in j if k.startswith('triton_check_')} == set(i)
    assert m.model(m.Assumptions(fault_bias_tolerance=m.Assumed(.01)), '2033').epsilon_l == r.epsilon_l


# ---- 12C on 8^3, the 2033 target (cards MD1223-97-1 to -6, 2026-12-25) -------------------------------------------

def _pairs(tagged):
    return dict(tagged.value)


@needs_study
def test_c12_inputs_are_the_target_study_files(a):
    """Every 12C input of Assumptions is the number of the file and key its source names."""
    inp = study('c12_target_study/c12_target_inputs.json')
    assert a.c12_reference_weight.lo == inp['w']
    assert (a.c12_overlap2.lo,) + a.c12_overlap2_ends.value == tuple(inp['gamma2'])      # central, unfavorable, favorable
    assert (a.c12_gap_mev.lo,) + a.c12_gap_mev_ends.value == tuple(inp['gap'])
    assert (a.c12_step.lo,) + a.c12_step_ends.value == tuple(inp['dt']) == (0.004, 0.003, 0.005)   # MD1223-98-1: was (0.003, 0.002, 0.005)
    for f in ('c12_reference_weight', 'c12_overlap2', 'c12_overlap2_ends', 'c12_gap_mev', 'c12_gap_mev_ends', 'c12_step',
              'c12_step_ends'):
        assert getattr(a, f).src.startswith(m.C12_INPUTS) and getattr(a, f).prov.value == 'assumed'
    assert study('c12_target_study/ov_ref.json')['best_overlap']['w'] == pytest.approx(inp['w'], rel=3e-4)
    h = study('c12_target_study/hamiltonian.json')
    assert _pairs(a.c12_couplings) == h['parameters'] and '8^3' in h['units'] and '1.4 fm' in h['units']
    assert m.A_FM == 1.4 and m.C12_SIDE == 8
    # energies: the fixed-node runs of the frozen couplings and the exact 4He
    runs = [json.loads(line) for line in (MIRROR / 'c12_target_study' / 'fn_target.jsonl').read_text().splitlines() if line.strip()]
    by_tag = {x['tag']: x for x in runs if 'tag' in x}
    frozen = {k: v for k, v in h['parameters'].items()}
    for tag, field, dets, nucleons in (('c12_t44_K12', a.c12_energy_fixed_node, 12, 12), ('be8_t44_K4', a.be8_energy_fixed_node, 4, 8)):
        x = by_tag[tag]
        assert x['E_FN'] == field.lo and x['dets'] == dets and x['A'] == nucleons and x['L'] == 8 and x['h'] == frozen
    traces = study('c12_target_study/traces.json')
    assert traces['c12_t44_K12']['E']['0.3'] == [round(a.c12_energy_fixed_node.lo, 2), a.c12_energy_error.lo]
    assert traces['be8_t44_K4']['E']['0.3'] == [round(a.be8_energy_fixed_node.lo, 2), 0.13]
    he4 = json.loads((MIRROR / 'c12_target_study' / 'he4_L8.json').read_text().strip().splitlines()[-1])
    assert he4['E0'] == a.he4_energy_exact.lo and he4['L'] == 8 and (he4['s3'], he4['C'], he4['D']) == (0.44, -35.56, 19.35)


@needs_study
def test_c12_layer_counts_are_the_gate_list_file(a, counts_file):
    """The counts, the register and the amplification rounds are design point 'best' of c12_circuit_counts_target.json."""
    # MD1223-98-1 (2026-12-25): was 'dt': a.c12_step.lo, which held while both were 0.003. The key is the step of the
    # rotation angles in the gate lists (potential.py PARAMS). The step of the shot is the key inputs.dt. The counts do
    # not depend on the angles: test_c12_gate_lists_do_not_depend_on_the_step builds the layers at the step of the shot.
    assert counts_file['parameters'] == {**{k: v for k, v in _pairs(a.c12_couplings).items() if k != 't'}, 'dt': m.C12_GATE_LIST_STEP}
    assert counts_file['inputs']['dt'] == [a.c12_step.lo, *a.c12_step_ends.value]
    assert counts_file['inputs']['w'] == a.c12_reference_weight.lo
    pt = counts_file['points']['best']
    assert pt['name'] == 'one nucleon at a time' and pt['rotations_in_flight'] == 12
    for field, key in ((a.c12_potential_layer, 'V'), (a.c12_kinetic_layer, 'K'), (a.c12_orbital_step, 'orbital_step'),
                       (a.c12_symmetric_reflection, 'symmetric_reflection'), (a.c12_zero_reflection, 'zero_reflection')):
        got = _pairs(field)
        assert (got['ands'], got['rotations'], got['fixed_T']) == (pt[key]['ands'], pt[key]['rot'], pt[key]['t']), key
        assert pt[key]['erase'] == pt[key]['ands']                         # every AND is erased by measurement
        assert key in field.src and field.src.startswith(m.C12_COUNTS) and field.prov.value == 'stated-not-derived'
    reg = _pairs(a.c12_register)
    assert reg == {k: v for k, v in pt['LQ'].items() if k != 'total'} and max(reg.values()) == pt['LQ']['total'] == 600
    # the two largest parts, rebuilt: positions + control + held ANDs + synthesis, and positions + 8 + four species
    assert reg['potential'] == 108 + 1 + pt['V']['held'] + pt['rotations_in_flight'] == 579
    assert reg['preparation'] == 108 + 8 + 4 * (12 + pt['orbital_step']['lookup_ancillas'] + 1) == 600
    rounds, reached = m.c12_amplification(a.c12_reference_weight.lo)
    assert (rounds, reached) == (pt['amplification']['rounds'], pytest.approx(pt['amplification']['success'], rel=1e-12))
    assert rounds == 84 and reached > 0.9999
    # the design point with one non-Clifford gate per qubit and layer has the same gates
    other = counts_file['points']['best, one gate per qubit and layer']
    for key in ('V', 'K', 'orbital_step', 'symmetric_reflection', 'zero_reflection'):
        assert {k: v for k, v in other[key].items() if k != 'layers'} == {k: v for k, v in pt[key].items() if k != 'layers'}
    assert other['LQ'] == pt['LQ']


@needs_study
def test_c12_layer_split_file(a, counts_file):
    """T layers and measurement layers of each part are c12_layer_split_target.json, their sums are the layers of the
    counts file, and the stored split is what the script derives from the gate lists."""
    split = study('c12_circuit/c12_layer_split_target.json')
    names = {'potential': 'V', 'step': 'step', 'orbital_step': 'orbital_step', 'symmetric_reflection': 'symmetric_reflection',
             'zero_reflection': 'zero_reflection'}
    for field, conv, point in ((a.c12_layers, 'sharing', 'best'),
                               (a.c12_layers_one_gate_per_qubit, 'exclusive', 'best, one gate per qubit and layer')):
        x, pt = split['layers'][conv], counts_file['points'][point]
        assert x['point'] == point and conv in field.src and field.src.startswith(m.C12_SPLIT)
        for part, t_layers, meas in field.value:
            assert (t_layers, meas) == (x[names[part]]['t_layers'], x[names[part]]['meas_layers']), (conv, part)
            total = pt['step_layers'] if part == 'step' else pt[names[part]]['layers']
            assert t_layers + meas == total == x[names[part]]['total'], (conv, part)
    assert a.c12_rotation_t_layers.lo == split['rotation_t_layers'] == 25
    assert a.c12_insertion_t_layers.lo == split['insertion_t_layers'] == 8 and split['rotations_in_flight'] == 12
    # with fan-out a step is one potential and one kinetic layer in series: 2,292 + 317 = 2,609
    lay = {p: (t, n) for p, t, n in a.c12_layers.value}
    kin = split['layers']['sharing']['K']
    assert lay['step'] == (lay['potential'][0] + kin['t_layers'], lay['potential'][1] + kin['meas_layers'])
    assert sum(lay['potential']) == 2292 and kin['total'] == 317 and sum(lay['step']) == 2609
    pytest.importorskip('numpy')
    now = json.loads(json.dumps(_study_script('c12_circuit/c12_layer_split.py', 'ch02_c12_layer_split').derive()))
    assert now == split


@needs_study
def test_c12_gate_lists_do_not_depend_on_the_step(a, counts_file):
    """MD1223-98-1 (2026-12-25): the count file holds gate lists whose rotation angles are those of step 0.003
    (parameters.dt), and the shot runs at 0.004. The potential and kinetic layers built at the step of the shot have
    other angles and the same ANDs, rotations, exact T, held ancillas and layers of both kinds."""
    pytest.importorskip('numpy')
    ls = _study_script('c12_circuit/c12_layer_split.py', 'ch02_c12_layer_split_step')
    cc, pot = ls.cc, ls.pot
    assert pot.PARAMS['dt'] == m.C12_GATE_LIST_STEP == counts_file['parameters']['dt'] != a.c12_step.lo
    h = study('c12_target_study/hamiltonian.json')['parameters']

    def build(dt):
        p = dict(pot.PARAMS); p.update({k: float(h[k]) for k in ('s', 's3', 'c2', 'c3')}); p['dt'] = dt
        V = pot.stored_layer(cc.A, p, [[i] for i in range(cc.A)], control=True)
        K = ls.Circ(V.inputs); ls.kinetic_layer(K, [[3 * i + k for k in range(3)] for i in range(3 * cc.A)], cc.TH * dt, ls.lf(9 * cc.A), None)
        out = {name: dict(counts=cc.counts(x.ops), held=x.peak - x.inputs,
                          layers={e: ls.depth(x.ops, cc.ROT_LAYERS, ls.IN_FLIGHT, exclusive=e) for e in (False, True)})
               for name, x in (('V', V), ('K', K))}
        out['VKV'] = ls.depth(V.ops + K.ops + V.ops, cc.ROT_LAYERS, ls.IN_FLIGHT)
        return out, sorted(op[2] for x in (V, K) for op in x.ops if op[0] == 'P')

    stored, angles_stored = build(m.C12_GATE_LIST_STEP)
    shot, angles_shot = build(a.c12_step.lo)
    assert shot == stored
    assert len(angles_shot) == len(angles_stored) == 397 + 22 and angles_shot != angles_stored
    ratio = a.c12_step.lo / m.C12_GATE_LIST_STEP                       # every angle is linear in the step
    assert sorted(x * ratio for x in angles_stored) == pytest.approx(angles_shot, rel=1e-12)
    # and they are the counts and layers the model holds
    for field, key in ((a.c12_potential_layer, 'V'), (a.c12_kinetic_layer, 'K')):
        got, k = _pairs(field), shot[key]['counts']
        assert (got['ands'], got['rotations'], got['fixed_T']) == (k['ands'], k['rot'], k['t'])
    lay = {p: (t, n) for p, t, n in a.c12_layers.value}
    v, vkv = shot['V']['layers'][False], shot['VKV']
    assert lay['potential'] == (v['t_layers'], v['meas_layers'])
    assert lay['step'] == (vkv['t_layers'] - v['t_layers'], vkv['meas_layers'] - v['meas_layers'])
    excl = {p: (t, n) for p, t, n in a.c12_layers_one_gate_per_qubit.value}
    assert excl['potential'] == (shot['V']['layers'][True]['t_layers'], shot['V']['layers'][True]['meas_layers'])
    assert shot['V']['held'] == counts_file['points']['best']['V']['held'] == 458


@needs_study
def test_c12_insertion_at_three_units_of_momentum(a):
    """MD1223-98-1 (2026-12-25), the hand check of the constant ins = B(fix=16, dep=8) of c12_circuit_counts.py.
    exp(i q x) with q = 2 pi n / 8 per site and x = b0 + 2 b1 + 4 b2 is one phase per bit: exp(i pi n / 4) on b0,
    exp(i pi n / 2) on b1 and exp(i pi n) on b2. For n = 3 these are T cubed, S cubed and Z. Controlled on the Hadamard
    ancilla, T cubed is one AND and one T gate (5 T), S cubed is three T gates and Z is a Clifford gate: 8 T, as for
    n = 1. Built here with the controlled phases of the kinetic layer and run on all 16 basis states."""
    np = pytest.importorskip('numpy')
    cc = _study_script('c12_circuit/c12_circuit_counts.py', 'ch02_c12_circuit_counts_insertion')
    controlled_phase, run_classical = cc.kinetic_layer.__globals__['controlled_phase'], cc.Circ.__init__.__globals__['run_classical']
    assert m.C12_MOMENTUM_UNITS == 3 and m.C12_SIDE == 8
    per_insertion = {}
    for n in (1, 2, 3, 4):
        q = cc.Circ(4)                                                   # qubits 0, 1, 2: the coordinate. Qubit 3: the control
        for bit in range(3):
            controlled_phase(q, 3, bit, (n << bit) % 8)                  # exp(i pi k / 4) on control AND bit, k = n 2^bit mod 8
        k = cc.counts(q.ops)
        basis = np.array([[(x >> b) & 1 for x in range(16)] for b in range(4)], bool)
        final, phase = run_classical(q.ops, q.n, basis)
        x, on = np.arange(16) % 8, np.arange(16) // 8
        want = np.exp(2j * np.pi * n * x / 8) ** on                      # exp(i q x) with the control set, one without
        assert np.allclose(np.exp(-1j * phase), want) and (final[:4] == basis).all() and not final[4:].any(), n
        layers = tuple(cc.depth(q.ops, cc.ROT_LAYERS, exclusive=e)['total'] for e in (False, True))
        per_insertion[n] = (k['t'] + 4 * k['ands'], k['rot'], layers)
    assert per_insertion[3] == per_insertion[1]                          # T cubed, S cubed, Z against T, S, Z
    assert per_insertion[3][:2] == (8, 0)
    assert per_insertion[2][:2] == (3, 0) and per_insertion[4][:2] == (0, 0)   # fewer at two and four units
    assert a.c12_insertion_t.lo == 2 * per_insertion[m.C12_MOMENTUM_UNITS][0] == 16
    # The layers are the same at one and at three units. The constant holds 8 layers for the two insertions and is an
    # estimate, as before this card: the gates built here take 6 layers with fan-out (4 T layers and 2 measured
    # erasures) and 10 with one non-Clifford gate per qubit and layer. The difference is 2 layers in 1.7e6.
    assert [2 * x for x in per_insertion[m.C12_MOMENTUM_UNITS][2]] == [6, 10] and a.c12_insertion_t_layers.lo == 8


@needs_study
def test_c12_step_and_signal_records_are_the_study_files(a, r33):
    """MD1223-98-1 (2026-12-25): the numbers the chapter prints for the step and for the size of the 12C signal are
    records of c12_momentum_study/momentum_result.json and c12_step_study/step_result.json. Each field is the number
    of the file and key its source names."""
    i = r33.intermediates
    mom, stp = study('c12_momentum_study/momentum_result.json'), study('c12_step_study/step_result.json')
    step = i['step']
    assert step == a.c12_step.lo == 0.004                               # 50 whole steps in 0.20 MeV^-1
    for name in ('c12_step_bias_allowance', 'c12_step_exact_cases', 'c12_step_exact_nucleons', 'c12_step_exact_coefficient',
                 'c12_step_coefficient', 'c12_step_coefficient_unfavorable', 'c12_static_strength', 'c12_static_strength_error',
                 'c12_elastic_limit', 'c12_inelastic_strength', 'c12_inelastic_strength_ends'):
        field = getattr(a, name)
        assert field.src.startswith(m.C12_MOMENTUM_RESULT) and 'record' in field.note.lower(), name
    assert m.C12_STEP_RESULT in a.c12_step_exact_cases.src
    # R7-ch02-03 (2026-12-25): the allowance is a third of the campaign tolerance, in the model and in the momentum study. It was
    # the triton's endpoint bias, 0.0073, which the step study keeps as its own record. Was '== mom['allowance'] ==
    # stp['allowance'] ==' and '== mom['allowance'] == 0.0073'
    assert a.c12_step_bias_allowance.lo == mom['allowance'] == i['step_bias_allowance'] == m.CAMPAIGN_TOLERANCE / 3
    tri = read('editorial_review/2033_model_study/triton_results.json')
    assert round(next(r['bias'] for r in tri['rows'] if (r['dt'], r['steps']) == (.002, 100)), 4) == stp['allowance'] == 0.0073
    # R7-ch02-01 (2026-12-25): the size of the correlator at the measured times, from c12_signal_study
    sig = study('c12_signal_study/signal_result.json')['c12']
    fw, mix = sig['G_forward_40'], sig['G_forward_0']
    t0 = f"{m.TAUS_C12[0]:g}"
    assert t0 == '0.04' and a.c12_signal_floor.lo == fw['band'][t0][0] == i['signal_floor_first_time'] < mix['band'][t0][0]
    # the printed 'at least 0.07' (Henry, 2026-12-25: was 0.05, which the floor at 0.05 MeV^-1 needed). Two standard errors. At three it is 0.055
    assert f"{a.c12_signal_floor.lo:.3f}" == '0.077' and a.c12_signal_floor.lo >= 0.07 > fw['band_3sigma'][t0][0] >= 0.05
    assert all(r['band'][t][0] < 1e-6 for r in (fw, mix) for t in ('0.1', '0.2'))          # 'do not fix it at the other two'
    fits = [mod['C'][t] for r in (fw, mix) for mod in r['models'].values() for t in ('0.1', '0.2')]
    assert a.c12_signal_fitted_range.value == (min(fits), max(fits)) == i['signal_fitted_range']
    assert [f"{x:.2f}" for x in i['signal_fitted_range']] == ['0.03', '0.12']
    assert [round(x, 2) for x in i['tolerance_over_fitted_signal']] == [0.17, 0.70]        # 'from a sixth to two thirds'
    for name in ('c12_signal_floor', 'c12_signal_fitted_range'):
        assert getattr(a, name).src.startswith(m.C12_SIGNAL_RESULT) and 'record' in getattr(a, name).note.lower(), name
    # the exact cases: 12 few-body cases with momentum, and the 6 dense lattices of the step study
    few = mom['few_body']
    boxes = [x for x in stp['cases'] if x['group'] == 'box']
    assert [(x['name'], x['c_max']) for x in boxes] == [(x['name'], x['c_max']) for x in mom['step_study']['boxes']]
    assert len({(x['name'], x['n']) for x in few}) == len(few) == 12 and len(boxes) == 6
    first = {x['name']: x['c_max'] for x in few if x['n'] == 1}         # one unit of momentum: the four cases of the step study, not counted twice
    assert first == pytest.approx({x['name']: x['c_max'] for x in stp['cases'] if x['group'] == 'few-body'}, rel=1e-9) and len(first) == 4
    assert a.c12_step_exact_cases.lo == len(few) + len(boxes) == i['step_exact_cases'] == 18
    cases = [(x['A'], x['q_MeV'], x['c_max']) for x in few] + [(x['A'], x['q_MeV'], x['c_max']) for x in mom['step_study']['boxes']]
    assert a.c12_step_exact_nucleons.value == (min(c[0] for c in cases), max(c[0] for c in cases)) == i['step_exact_nucleons'] == (3, 10)
    assert (round(min(c[1] for c in cases)), round(max(c[1] for c in cases))) == (111, 443)
    assert all(x['inside'][str(step)] for x in few)                    # the study's own verdict at 0.004
    assert all(c[2] * step ** 2 <= mom['allowance'] for c in cases)    # every exact case is inside the allowance
    worst = max(few, key=lambda x: x['c_max'])
    assert (worst['name'], worst['n'], round(worst['q_MeV'])) == ('3H 8^3', 2, 221) and worst['c_max'] == max(c[2] for c in cases)
    assert a.c12_step_exact_coefficient.lo == worst['c_max']
    assert i['step_bias_largest_exact'] == pytest.approx(worst['c_max'] * step ** 2) and f"{i['step_bias_largest_exact']:.4f}" == '0.0060'
    # at the favorable end exact 3H is outside, which is why 0.005 is not the central value
    assert not all(x['inside'][str(a.c12_step_ends.value[1])] for x in few)
    assert max(c[2] for c in cases) * a.c12_step_ends.value[1] ** 2 == pytest.approx(0.0094, abs=5e-5)
    # 'without growth in A': no case with A above 3 has a coefficient above the largest of the triton
    assert max(c[2] for c in cases if c[0] > 3) < max(c[2] for c in cases if c[0] == 3)
    assert max(c[2] for c in cases if c[0] >= 6) < min(x['c_max'] for x in few if x['A'] == 3 and x['n'] > 1)
    # the 12C estimate at three units of momentum
    est = mom['c12_step'][f'{m.C12_MOMENTUM_UNITS}00']
    assert est['inputs']['vector'] == [m.C12_MOMENTUM_UNITS, 0, 0] and est['inputs']['A'] == 12
    assert round(est['inputs']['q_MeV']) == round(i['momentum_transfer_mev']) == 332
    assert a.c12_step_coefficient.lo == est['central']['c_max'] and a.c12_step_coefficient_unfavorable.lo == est['unfavorable']['c_max']
    stored = (est['central']['bias'][str(step)]['0.2'], est['unfavorable']['bias'][str(step)]['0.2'])
    assert i['step_bias_c12_estimate'] == pytest.approx(stored, rel=1e-12)
    assert [f"{b:.4f}" for b in i['step_bias_c12_estimate']] == ['0.0003', '0.0013']
    assert est['central']['inside'][str(step)] and est['unfavorable']['inside'][str(step)]
    assert a.c12_step_coefficient.prov.value == 'assumed' and 'ESTIMATED' in a.c12_step_coefficient.note and 'Not a bound' in a.c12_step_coefficient.note
    assert 'Not a bound' in i['step_status']
    # the size of the signal at three units of momentum
    x = next(v for v in mom['c12']['momenta'] if v['vector'] == [m.C12_MOMENTUM_UNITS, 0, 0])
    assert round(x['q_MeV']) == 332 and not x['elastic_line_seen']
    assert (a.c12_static_strength.lo, a.c12_static_strength_error.lo) == (x['S'], x['S_err']) == (i['static_strength'], i['static_strength_error'])
    assert a.c12_elastic_limit.lo == x['A_el_upper'] == x['A_el_range'][1] == i['elastic_strength_limit']
    assert a.c12_inelastic_strength.lo == x['S_inel'] == i['inelastic_strength']
    assert a.c12_inelastic_strength_ends.value == tuple(x['S_inel_range']) == i['inelastic_strength_range']
    assert x['S_inel'] == pytest.approx(x['S'] - x['A_el_upper'] / 2, rel=1e-12)
    assert f"{x['S']:.3f}({1000 * x['S_err']:.0f})" == '0.185(3)' and f"{x['A_el_upper']:.3f}" == '0.024'
    assert mom['tolerance'] == m.CAMPAIGN_TOLERANCE == 0.02
    assert i['tolerance_over_inelastic_strength'] == pytest.approx(x['tolerance_over_S_inel'], rel=1e-12)
    assert round(100 * i['tolerance_over_inelastic_strength']) == 12
    assert [round(100 * t) for t in x['tolerance_over_S_inel_range']] == [11, 14]
    # at one unit, the momentum until this card, the signal was the elastic line
    one = mom['c12']['momenta'][0]
    assert one['vector'] == [1, 0, 0] and one['elastic_line_seen'] and one['tolerance_over_S_inel'] > 1
    # the study's own remark that the count does not depend on the momentum
    assert mom['count']['depends_on_q'] is False


@needs_study
def test_c12_shot_reproduces_the_study_table(a, counts_file):
    """c12_shot composes the shot as c12_circuit_counts.py does. T counts, layers and filter lengths agree with the
    stored table to rounding error in every case. Walls agree to 4e-6: the study takes the larger of T-count and
    depth for each part of the shot, the model for each run, and the two differ by the insertions only (16 T in
    8 layers, 64 us per accepted shot)."""
    cases = {'central': 'central', 'unfavorable': 'unfavorable ends', 'favorable': 'favorable ends'}
    points = {'fan_out': 'best', 'one_gate_per_qubit': 'best, one gate per qubit and layer'}
    for case, name in cases.items():
        for layers, point in points.items():
            x, row = m.c12_shot(a, case, layers), counts_file['table'][point][name]
            for key, want in (('T_shot', 'T_shot'), ('T_preparation', 'T_prep'), ('T_filter', 'T_filter'), ('T_evolution', 'T_evolution'),
                              ('T_step', 'T_step'), ('t_per_rotation', 'c_T'), ('rotations', 'rotations'), ('ands', 'ands')):
                assert x[key] == pytest.approx(row[want], rel=1e-12), (case, layers, key)
            assert x['T_expected_by_time'][-1] == pytest.approx(row['T_expected'], rel=1e-12)
            assert (x['filter_cycles'], x['filter_steps']) == (row['filter_cycles'], row['filter_steps'])
            assert x['t_layers'] + x['meas_layers'] == row['layers_shot'] and row['LQ'] == 600
            assert .1 / x['T_shot'] == pytest.approx(row['eps_l'], rel=1e-12)
            assert x['T_shot'] / (x['t_layers'] + x['meas_layers']) == pytest.approx(row['T_per_layer'], rel=1e-12)
            seg = row['segments']
            assert x['T_preparation'] * 1e-6 == pytest.approx(seg['prep']['T_s'], rel=1e-12)
            assert (x['t_layers_by_part']['preparation'] + x['meas_layers_by_part']['preparation']) == seg['prep']['layers']
            assert (x['t_layers_by_part']['filter'] + x['meas_layers_by_part']['filter']) == seg['filter']['layers']
            assert (x['t_layers_by_part']['evolution'] + x['meas_layers_by_part']['evolution']) == seg['evolution']['layers']
            assert x['first_result_shots'] * x['wall_accepted_by_time_s'][1] / 86400 == pytest.approx(row['first_d'], rel=4e-6)   # R12-ch02-01 (2026-12-29): the study's first result is at 0.10
            assert x['wall_campaign_s'] / YEAR == pytest.approx(row['campaign_yr'], rel=4e-6)
            assert x['wall_campaign_s'] <= row['campaign_yr'] * YEAR * (1 + 1e-12)      # per run is never above per part
            # one side binds in every part, so the two rules can differ by the insertions only
            sides = {seg[k]['T_s'] >= seg[k]['depth_s'] for k in ('prep', 'filter', 'evolution')}
            assert sides == {x['t_count_limited']} == {layers == 'fan_out'}
    # the formulas of the study scripts, imported
    pytest.importorskip('numpy')
    cc = _study_script('c12_circuit/c12_circuit_counts.py', 'ch02_c12_circuit_counts')
    sc, pr = cc.sc, cc.pr
    assert m.RODEO_SURVIVAL == sc.RODEO_S and a.c12_filter_residual.lo == sc.INFID and a.c12_rotation_t_layers.lo == cc.ROT_LAYERS
    # R6-ch02-02 (2026-12-25): was '(sc.SHOTS_FIRST, sc.SHOTS_PER_EST) == (2 * m.shots_for(.05, 2), m.shots_for(.02, 6)) == (7012, 27404)'.
    # The count script holds its own first-result shots at the campaign tolerance. scoping.py keeps the 7,012 of the older studies
    # R7-ch02-02 (2026-12-25): the 12C target has its own time grid, 10, 25 and 50 whole steps. scoping.py keeps the older one
    assert m.TAUS_C12 == cc.TAUS_TARGET == (0.04, 0.10, 0.20)
    assert m.TAUS_2033 == sc.TAUS and (cc.SHOTS_FIRST, sc.SHOTS_PER_EST) == (2 * m.shots_for(m.CAMPAIGN_TOLERANCE, 2), m.shots_for(.02, 6)) == (43822, 27404)
    assert sc.SHOTS_FIRST == 2 * m.shots_for(.05, 2) == 7012
    assert (sc.T_GATE_S, sc.T0_S, sc.FAULTS, cc.LAYER_S) == (a.t_gate_s.lo, a.shot_overhead_s.lo, a.fault_budget.lo, c.REACTION_TIME_S)
    assert sc.T_HOP == dict(a.c12_couplings.value)['t'] and (sc.A_FM, sc.HBARC) == (m.A_FM, m.HBARC_MEV_FM)
    for g2, gap in ((.57, 7.5), (.35, 4.0), (.74, 11.0), (.057, 7.5), (.57, 1.1)):
        assert m.c12_filter(g2, gap, sc.INFID) == sc.rodeo(gap, g2)
    for n in (1, 9, 10, 12, 15):
        assert m.c12_cycles_before_abort(n) == sc.rodeo_cycles_before_abort(n)
    for w in (8.68e-5, 1.95e-4, 0.3):
        assert m.c12_amplification(w) == pr.rounds(w)
    # the three-bit Fourier transform: 7 T gates and one AND, 11 T
    q = cc.Circ(3); cc.kinetic_layer.__globals__['qft8'](q, [0, 1, 2]); k = cc.counts(q.ops)
    assert (k['t'], k['ands'], k['rot']) == (7, 1, 0) and k['t'] + 4 * k['ands'] == 11
    # 36 coordinates, a transform and its inverse each: all 504 exact T of the kinetic layer and 72 of its 194 ANDs
    assert dict(a.c12_kinetic_layer.value)['fixed_T'] == 72 * k['t'] == 504


def test_c12_headline_and_register(a, r33):
    """MD1223-97-4 (2026-12-25): was lq (909, 909), 2.0666e8 T, eps_l 4.8e-10, the mobile triton on 6^3."""
    i = r33.intermediates
    assert r33.lq == (600, 600) and i['position_qubits'] == 108 == 9 * 12 and i['workspace_qubits'] == 492
    assert i['register_by_part'] == {'potential': 579, 'kinetic': 185, 'preparation': 600, 'reflection': 290}
    assert i['occupation_encoding_qubits'] == 4 * 8 ** 3 == 2048
    # MD1223-98-1 (2026-12-25): was 2.56307e7, '2.6e+07', '3.9e-09' and (2.6e7, 2.6e7) at step 0.003
    assert r33.hard_ops[0] == r33.hard_ops[1] == pytest.approx(2.13433e7, rel=1e-5) and f"{r33.hard_ops[0]:.1e}" == '2.1e+07'
    assert r33.epsilon_l[0] == pytest.approx(a.fault_budget.lo / r33.hard_ops[0]) and f"{r33.epsilon_l[0]:.1e}" == '4.7e-09'
    assert m.PUBLISHED['2033'].lq == (600, 600) and m.PUBLISHED['2033'].hard_ops == (2.1e7, 2.1e7)
    assert c.close(r33.hard_ops, m.PUBLISHED['2033'].hard_ops, m.PUBLISHED['2033'].rel_tol)
    assert m.INSTANCE_ROWS(a, '2033', r33)[0][0] == '12C charge correlator, 8^3, first quantization'
    assert m.INSTANCE_ROWS(a, '2033', r33)[0][3]['nucleus'] == '12C'
    # the count: one rate per shot from its 204,271 rotations (MD1223-98-1: was 268,378 rotations, 4,760,614 ANDs,
    # 310,992 T and 23.39 T per rotation)
    assert (i['rotations'], i['ands'], i['fixed_T']) == (204271, 4094452, 233880)
    assert i['eps_rotation'] == pytest.approx(math.sqrt(1e-2 / 204271)) and i['t_per_rotation'] == pytest.approx(c.t_per_rotation(i['eps_rotation'], 'rus'))
    assert r33.hard_ops[0] == pytest.approx(204271 * i['t_per_rotation'] + 4 * 4094452 + 233880, rel=1e-12)
    assert round(i['t_per_rotation'], 2) == 23.16


def test_c12_tally_table(a, r33):
    """MD1223-97-3 (2026-12-25): Table tab:ch02_tally. Was the triton table of T per time, 7.02e7, 1.15e8, 2.07e8.
    MD1223-98-1 (2026-12-25), step 0.004: was 1,072 filter steps (546 run), evolution steps (17, 34, 67) of 0.2 / 67,
    624 potential and 613 kinetic layers, parts 8.4e6, 1.5e7 and 1.9e6 T, shares 33%, 60% and 7%."""
    i = r33.intermediates
    assert i['amplification_rounds'] == 84 and i['filter_cycles'] == 10 and i['filter_steps'] == 800
    assert i['filter_steps'] == math.ceil(10 * .8 * 3 / a.c12_gap_mev.lo / i['step'] - 1e-9)   # ten cycles of 0.8 x 3 / gap
    assert i['filter_steps_run'] == 800 // 2 + 10 == 410          # half the steps, and one more per cycle
    # R7-ch02-02 (2026-12-25): the first time is 0.04 MeV^-1, 10 whole steps. Was 0.05, 12.5 steps counted as 13
    assert i['steps'] == (10, 25, 50) == tuple(round(t / i['step']) for t in m.TAUS_C12) and i['step'] == pytest.approx(.2 / 50) and i['step'] == a.c12_step.lo
    assert i['potential_layers'] == 410 + 10 + 50 + 1 == 471 and i['kinetic_layers'] == 410 + 50 == 460
    parts = [i['T_preparation'], i['T_filter'], i['T_evolution_with_insertions']]
    assert sum(parts) == pytest.approx(r33.hard_ops[0], rel=1e-12)
    assert [f"{x:.1e}" for x in parts] == ['8.4e+06', '1.2e+07', '1.4e+06']
    shares = [i['share_preparation'], i['share_filter'], i['share_evolution_with_insertions']]
    assert [round(100 * s) for s in shares] == [39, 54, 7] and sum(shares) == pytest.approx(1)
    assert i['T_insertions'] == 16 and a.c12_insertion_t.prov.value == 'assumed'
    # one step: 4,160 ANDs and 397 rotations, 194 ANDs, 22 rotations and 504 T
    v, k = dict(a.c12_potential_layer.value), dict(a.c12_kinetic_layer.value)
    assert (v['ands'], v['rotations'], v['fixed_T']) == (4160, 397, 0) and (k['ands'], k['rotations'], k['fixed_T']) == (194, 22, 504)
    assert i['T_step'] == pytest.approx(419 * i['t_per_rotation'] + 4 * 4354 + 504) and f"{i['T_step']:.1e}" == '2.8e+04'
    assert i['T_step'] == pytest.approx(i['T_potential_layer'] + i['T_kinetic_layer'])
    # the breakdown is the same sum by primitive, and names what is a gate list and what is counted or estimated
    by = {p.name: p for p in r33.breakdown}
    assert r33.breakdown_total() == pytest.approx(r33.hard_ops[0], rel=1e-12)
    assert (by['potential layer'].count, by['kinetic layer'].count) == (471, 460)
    assert by['reference loader, four species'].count == 2 * 84 + 1 and by['reflections of one amplification round'].count == 84
    assert by['phase gradient states'].count == 48 and by['filter phase rotations'].count == 20 and by['current insertions'].t_total == 16
    built = ('potential layer', 'kinetic layer', 'reference loader, four species', 'reflections of one amplification round')
    assert {p.name for p in r33.breakdown if p.status is c.CircuitStatus.COMPILED} == set(built)
    assert {p.status for p in r33.breakdown if p.name not in built} == {c.CircuitStatus.SCALING}
    assert 'estimated' in by['current insertions'].note and 'Not built' in by['current insertions'].note
    assert 'three units of momentum' in by['current insertions'].note
    assert sum(by[n].t_total for n in built) / r33.hard_ops[0] > 0.9999
    notes = ' '.join(r33.notes)
    # MD1223-98-1 (2026-12-25): was 'estimates or extrapolations', when the step was extrapolated from A = 3 and 4
    for phrase in ('gate lists tested by state vector on small cases', 'shot totals are counted', 'insertions are estimated',
                   'Overlap and gap are estimates', 'computed for exact cases with A = 3 to 10 and estimated for 12C',
                   'None is a bound for 12C', 'not compiled as one circuit', 'routing and fan-out are not counted',
                   'its strength is a fixed-node estimate'):
        assert phrase in notes, phrase


def test_c12_accepted_shots_and_walls(a, r33):
    """MD1223-97-4 (2026-12-25): the 2033 target rows. Was 7,012 shots and 8.08e11 T, 164,424 shots and 2.15e13 T,
    3.4 min per shot, 9.3 d and 250 d.
    MD1223-98-1 (2026-12-25), step 0.004: was 3.4e7 T and 34 s per accepted shot, 2.3e11 T and 2.7 d, 5.5e12 T and
    64 d (0.17 yr), 177 d and 6.2e7 T at the unfavorable ends. The favorable ends keep step 0.005 and 35 d.
    R6-ch02-02 (2026-12-25), first result at the campaign tolerance 0.02: was 7,012 accepted shots, 2.0e11 T, 2.33 d,
    and 8.0 d with one gate per qubit and layer."""
    i = r33.intermediates
    assert r33.shots == (164424, 164424) and i['first_result_shots'] == 43822 and i['campaign_shots'] == 6 * 27404   # R6-ch02-02 (2026-12-25): was '7012'
    assert i['first_result_shots'] == 2 * m.shots_for(m.CAMPAIGN_TOLERANCE, 2) and m.CAMPAIGN_TOLERANCE == 0.02
    attempts = 1 / a.c12_overlap2.lo
    assert i['attempts_per_accepted_shot'] == pytest.approx(attempts)
    # an accepted shot: the complete circuit once and the average failed attempt 1/overlap^2 - 1 times
    failed = i['T_preparation'] + m.c12_cycles_before_abort(10) / 10 * i['T_filter']
    assert i['T_failed_attempt'] == pytest.approx(failed)
    assert i['T_expected_by_time'] == pytest.approx([(attempts - 1) * failed + t for t in i['costs_by_time']])
    assert i['T_per_accepted_shot'] == i['T_expected_by_time'][-1] and f"{i['T_per_accepted_shot']:.1e}" == '2.9e+07'
    assert i['first_result_T'] == pytest.approx(43822 * i['T_expected_by_time'][0]) and f"{i['first_result_T']:.1e}" == '1.2e+12'   # R12-ch02-01 (2026-12-29): was '[1]' and '1.3e+12'   # R6-ch02-02 (2026-12-25): was '7012 *' and '2.0e+11'
    assert i['campaign_T'] == pytest.approx(2 * 27404 * sum(i['T_expected_by_time'])) and f"{i['campaign_T']:.1e}" == '4.7e+12'
    # every run is limited by its T-count, so the walls are the expected T at 1 us plus 0.1 ms per attempt
    assert i['t_count_limited'] and i['t_count_limited_unfavorable']
    serial = [t * 1e-6 + attempts * 1e-4 for t in i['T_expected_by_time']]
    assert i['wall_accepted_by_time_s'] == pytest.approx(serial, rel=1e-12)
    assert round(i['wall_per_accepted_shot_s']) == 29
    assert i['wall_first_result_s'][0] == pytest.approx(43822 * serial[0]) and round(i['wall_first_result_s'][0] / 86400, 2) == 14.36   # R12-ch02-01 (2026-12-29): was '[1]' and 14.57   # R6-ch02-02 (2026-12-25): was '7012 *' and '2.33'
    assert r33.wall_time_s == i['wall_campaign_s'] and r33.wall_time_s[0] == pytest.approx(2 * 27404 * sum(serial))
    assert round(r33.wall_time_s[0] / 86400) == 55 and round(r33.wall_time_s[0] / YEAR, 4) == 0.1501   # R7-ch02-02 (2026-12-25): was 0.1503 (54.88 d) with the first time at 0.05, now 54.83 d
    assert round(i['wall_campaign_unfavorable_s'] / 86400) == 133 and round(i['wall_campaign_favorable_s'] / 86400) == 35
    assert round(i['wall_campaign_unfavorable_s'] / YEAR, 4) == 0.3653   # R7-ch02-02 (2026-12-25): was 0.3655 with the first time at 0.05
    assert f"{i['T_per_shot_unfavorable']:.1e}" == '4.5e+07' and i['T_per_shot_unfavorable'] < 1e9
    # the step moves the count and the walls: the earlier central step gives the earlier 2.563e7 T and 64 d
    old = m.model(m.Assumptions(c12_step=m.Assumed(.003)), '2033')
    assert old.hard_ops[0] == pytest.approx(2.56307e7, rel=1e-5) and round(old.wall_time_s[0] / 86400) == 64
    assert old.intermediates['filter_steps'] == 1072 and old.intermediates['steps'] == (14, 34, 67)   # R7-ch02-02 (2026-12-25): was 17 first, for 0.05
    # one run of the deepest circuit, without failed attempts
    assert i['wall_per_shot_s'] == pytest.approx(r33.hard_ops[0] * 1e-6 + 1e-4)
    # the inputs move the walls and leave the layer counts alone
    b = m.model(m.Assumptions(c12_overlap2=m.Assumed(.35)), '2033')
    assert b.wall_time_s[0] > r33.wall_time_s[0] and b.lq == r33.lq and b.intermediates['T_step'] < i['T_step'] * 1.02
    g = m.model(m.Assumptions(c12_gap_mev=m.Assumed(4.0)), '2033')
    assert g.intermediates['filter_steps'] == pytest.approx(i['filter_steps'] * 7.5 / 4, abs=1) and g.hard_ops[0] > r33.hard_ops[0]


def test_c12_depth(a, r33):
    """Cards MD1223-97 (2026-12-25), the depth of the 12C shot in the report's convention (common.py: F* = N_T / D_T,
    the wall rule uses D_T + D_M). MD1223-98-1 (2026-12-25), step 0.004: D_T = 1.3e6, D_M = 4.3e5 and F* = 17. Was
    D_T = 1,600,502, D_M = 503,035 and F* = 16.0 at step 0.003.

    The sentence 'A layer schedule in which gates that only read a qubit share a layer gives $D_T=1.3\\times10^{6}$ and
    $F^*=17$' is pinned in test_text_model_and_comparison. Until MD1223-98-1 the chapter printed 2.1e6 and 12, which were
    D_T + D_M and N_T over that sum, and the sentence was left without a pin. The sum and its ratio stay here."""
    i = r33.intermediates
    d_t, d_m = i['t_depth_per_shot'][0], i['meas_layers_per_shot']
    assert (d_t, d_m) == (1270940, 433420) and i['reaction_layers_per_shot'] == d_t + d_m == 1704360
    assert i['f_star'] == (pytest.approx(r33.hard_ops[0] / d_t),) * 2
    assert f"{d_t:.1e}" == '1.3e+06' and f"{d_m:.1e}" == '4.3e+05' and round(i['f_star'][0]) == 17
    assert round(i['f_star'][0], 1) == 16.8
    # the sum of both kinds of layer, which the study calls layers, and N_T over it
    assert f"{d_t + d_m:.1e}" == '1.7e+06' and round(i['t_per_reaction_layer'], 1) == 12.5
    assert i['t_per_reaction_layer'] == pytest.approx(r33.hard_ops[0] / (d_t + d_m))
    # by part: T layers and measurement layers (the preparation does not depend on the step)
    assert i['t_layers_by_part'] == {'preparation': 258700, 'filter': 902610, 'insertions': 8, 'evolution': 109622}
    assert i['meas_layers_by_part'] == {'preparation': 220050, 'filter': 190250, 'insertions': 0, 'evolution': 23120}
    lay = {p: (t, n) for p, t, n in a.c12_layers.value}
    assert i['t_layers_by_part']['filter'] == 410 * lay['step'][0] + 10 * lay['potential'][0] + 25 * 10
    assert i['t_layers_by_part']['evolution'] == 50 * lay['step'][0] + lay['potential'][0]
    assert i['meas_layers_by_part']['preparation'] == 169 * lay['orbital_step'][1] + 84 * (lay['symmetric_reflection'][1] + lay['zero_reflection'][1])
    # limited by the T-count: 21.3 s against 17.0 s for the deepest circuit (was 25.6 s against 21.0 s)
    assert i['run_T_count_s'] == pytest.approx(r33.hard_ops[0] * 1e-6) and i['run_depth_s'] == pytest.approx((d_t + d_m) * 1e-5)
    assert (round(i['run_T_count_s'], 1), round(i['run_depth_s'], 1)) == (21.3, 17.0) and i['t_count_limited']
    # the depth bound of the campaign holds D_T + D_M and the failed attempts: 41.4 d, 0.71 yr at the measured 63 us
    # (was 49.7 d and 0.86 yr at step 0.003, and 41.5 d with the first time at 0.05)
    assert i['floor_wall_s'][0] < r33.wall_time_s[0] and round(i['floor_wall_s'][0] / 86400, 1) == 41.4
    assert round(6.3 * i['floor_wall_s'][0] / YEAR, 2) == 0.71
    assert i['factories_for_1yr'][0] == pytest.approx(10 * i['campaign_T'] * 1e-6 / YEAR) and round(i['factories_for_1yr'][0], 1) == 1.5
    # one non-Clifford gate per qubit and layer: every run is limited by its depth, and the campaign takes 0.52 yr
    # (was 0.66 yr, 10,871,111 layers and 10.1 d)
    x = m.c12_shot(a, layers='one_gate_per_qubit')
    assert not x['t_count_limited'] and x['T_shot'] == r33.hard_ops[0]
    assert i['wall_campaign_one_gate_per_qubit_s'] == x['wall_campaign_s'] and round(x['wall_campaign_s'] / YEAR, 2) == 0.52
    assert i['reaction_layers_one_gate_per_qubit'] == 8469011 and round(x['wall_first_result_s'] / 86400, 1) == 49.0   # R12-ch02-01 (2026-12-29): was 50.2   # R6-ch02-02 (2026-12-25): was '8.0'
    assert i['wall_first_result_one_gate_per_qubit_s'] == x['wall_first_result_s']


def test_c12_ross_selinger_comparison(a, r33):
    """MD1223-97-2 (2026-12-25): '6.91e4 and 4.0e7 T. These are 2.5 and 1.6 times the counts below'. Was 7.23e8 and 3.5
    for the triton. 3 N_rot log2(N_rot / 0.005) for the rotations, the same ANDs at 4 T and the same exact T.
    MD1223-98-1 (2026-12-25), step 0.004: '3.2e7' and '1.5 times'."""
    i = r33.intermediates; i28 = m.model(a, '2028').intermediates
    assert i['study_T_per_rotation'] == pytest.approx(3 * math.log2(204271 / .005))
    assert i['study_T_per_shot'] == pytest.approx(204271 * i['study_T_per_rotation'] + 4 * 4094452 + 233880)
    assert f"{i['study_T_per_shot']:.1e}" == '3.2e+07' and round(i['study_over_report'], 1) == 1.5
    assert f"{i28['study_T_per_shot']:.2e}" == '6.91e+04' and round(i28['study_over_report'], 1) == 2.5


def test_c12_model_and_energies(a, r33):
    """MD1223-97-2 (2026-12-25): the couplings, the energies and the kinematics the chapter prints for 12C."""
    i = r33.intermediates
    assert i['couplings'] == {'t': 10.5794, 's': 0.3, 's3': 0.44, 'c2': -35.56, 'c3': 19.35}
    assert round(i['c12_energy_mev'], 1) == -92.4 and round(i['c12_energy_error_mev'], 1) == 0.5
    assert i['c12_below_three_he4_mev'] == pytest.approx(3 * a.he4_energy_exact.lo - a.c12_energy_fixed_node.lo)
    assert round(i['c12_below_three_he4_mev'], 1) == 7.4
    # MD1223-97-7 (2026-12-25): the chapter prints '$^8$Be is bound by $1.6\,$MeV' (was 1.7, from the rounded -58.3 and
    # -28.32 of the study README). The stored energies -58.29 and twice -28.320 give 1.65(13), printed 1.6. The pin is
    # in test_text_model_and_comparison.
    assert i['be8_bound_against_two_he4_mev'] == pytest.approx(2 * a.he4_energy_exact.lo - a.be8_energy_fixed_node.lo)
    assert (f"{a.be8_energy_fixed_node.lo:.2f}", f"{a.he4_energy_exact.lo:.3f}") == ('-58.29', '-28.320')
    assert round(i['be8_bound_against_two_he4_mev'], 2) == 1.65 and f"{i['be8_bound_against_two_he4_mev']:.1f}" == '1.6'
    # MD1223-98-1 (2026-12-25): three units of lattice momentum, q = 3 pi / (4 a) = 332 MeV. Was one unit, 111 MeV
    assert i['momentum_units'] == m.C12_MOMENTUM_UNITS == 3
    assert round(i['momentum_transfer_mev']) == 332 and i['momentum_transfer_mev'] == pytest.approx(3 * math.pi * 197.3269804 / (4 * 1.4))
    assert round(i['momentum_transfer_mev'] / m.C12_MOMENTUM_UNITS) == 111
    assert 2 * m.C12_MOMENTUM_UNITS < m.C12_SIDE                                       # inside the zone: four units is its edge
    assert round(2 * math.pi * m.HBARC_MEV_FM / (3 * m.A_FM)) == 295                    # the 2028 insertion
    assert round(i['box_fm'], 1) == 11.2 and [f"{t:.2f}" for t in i['times_fm_per_c']] == ['7.89', '19.73', '39.47']   # R7-ch02-02 (2026-12-25): was '9.87' first
    assert round(m.TAUS_2033[-1] / .03, 2) == 6.67
    assert f"{i['reference_weight']:.1e}" == '8.7e-05'
    assert i['overlap2'] == (0.57, 0.35, 0.74) and i['gap_mev'] == (7.5, 4.0, 11.0) and i['step_input'] == (0.004, 0.003, 0.005)
    assert 'step computed for exact cases with A = 3 to 10 and estimated for 12C' in i['input_status']


# ---- text pins on the accepted chapter text (cards MD1223-97-1 to -7 and MD1223-98-1, 2026-12-25) ----------------

@needs_tex
def test_text_2033_target_box(r33, tex):
    i = r33.intermediates
    for s in (
        r"\begin{benchmarkbox}[2033 target: $^{12}$C charge correlator, $8^3$]",   # MD1223-97-4 (2026-12-25): was '[2033 target: fully mobile triton charge response, $6^3$]'
        rf"$8^3$ lattice, ${i['box_fm']:.1f}\,$fm box",
        rf"Logical qubits & {r33.lq[0]} total; {i['position_qubits']} position qubits plus {i['workspace_qubits']} workspace/measurement\\",   # MD1223-97-4 (2026-12-25): was '909 total; 864 occupation modes plus 45 workspace/measurement'
        rf"Per-shot T & ${sci(r33.hard_ops[0])}$; ${sci(i['T_per_accepted_shot'])}$ per accepted shot\\",   # MD1223-97-4 (2026-12-25): was '$2.07\times10^{8}$'
        rf"{i['first_result_shots']:,} accepted shots, ${sci(i['first_result_T'])}$ T in total\\",   # MD1223-97-4 (2026-12-25): was '7,012 shots, $8.08\times10^{11}$ T'
        # R6-ch02-02 (2026-12-25): was '$\pm0.05$ statistical error, 95\% simultaneous coverage: 7,012 accepted shots, $2.0\times10^{11}$ T in total'
        (rf"First result & both components at $\tau=0.04$, where $|C|\ge0.07$, $\pm{m.CAMPAIGN_TOLERANCE}$ statistical error, 95\% simultaneous coverage: "
         r"43,822 accepted shots, $1.2\times10^{12}$ T in total\\"),   # R12-ch02-01 (2026-12-29): was 1.3e12 at tau = 0.10
        rf"{r33.shots[0]:,} accepted shots, ${sci(i['campaign_T'])}$ T in total\\",   # MD1223-97-4 (2026-12-25): was '164,424 shots, $2.15\times10^{13}$ T'
        (rf"\textbf{{Wall time}} & $\approx {i['wall_per_accepted_shot_s']:.0f}\,$s per accepted shot; first result "
         rf"$\approx {i['wall_first_result_s'][0] / 86400:.1f}$ d, campaign $\approx {r33.wall_time_s[0] / 86400:.0f}$ d; "
         rf"${i['wall_campaign_unfavorable_s'] / 86400:.0f}$ d with gap, overlap, and step at their unfavorable ends\\"),   # MD1223-97-4 (2026-12-25): was '$\approx 3.4$ min per shot; first result $\approx 9.3$ d, campaign $\approx 250$ d'
        r"first result $\approx 14.4$ d, campaign $\approx 55$ d; ",   # R6-ch02-02 (2026-12-25): was 'first result $\approx 2.3$ d, campaign $\approx 55$ d; '
        rf"Required $\epsilon_l$ & $\lesssim{sci(r33.epsilon_l[0])}$ at the deepest circuit\\",   # MD1223-97-4 (2026-12-25): was '$\lesssim4.8\times10^{-10}$ ...; ${\lesssim}1.5\times10^{-10}$ to hold the fault bias below $\pm0.02$'
        (rf"step ${i['step_input'][0]}\,\mathrm{{MeV}}^{{-1}}$ exact for $A\le4$ and on $2^3$ to $A={i['step_exact_nucleons'][1]}$, estimated for $^{{12}}$C; gap and overlap "
         rf"estimated; elastic part below {i['elastic_strength_limit']:.3f}; "),   # MD1223-98-1 (2026-12-25): was 'step $0.003\,\mathrm{MeV}^{-1}$ extrapolated from $A=3$ and 4; gap and overlap estimated; elastic part not computed'
        # R7-ch02-02 (2026-12-25): was '$\tau=0.05,0.10,0.20'
        rf"Target observable & Re and Im $C$ at $\tau={','.join(f'{t:.2f}' for t in m.TAUS_C12)}\,\mathrm{{MeV}}^{{-1}}$\\",
    ):
        assert s in tex, s
    # the box has one T count and one register, and the fault-bias rate is gone
    box = tex[tex.index(r"\begin{benchmarkbox}[2033 target"):]
    box = box[:box.index(r"\end{benchmarkbox}")]
    assert "fault bias" not in box and "909" not in box and "triton" not in box


@needs_tex
def test_text_tally_table_and_step(a, r33, tex):
    i = r33.intermediates
    v, k = (dict(f.value) for f in (m.Assumptions().c12_potential_layer, m.Assumptions().c12_kinetic_layer))
    for s in (   # MD1223-97-3 (2026-12-25): was the triton table 'tau, evolution steps, T, absolute complex bias'
        rf"Reference determinant and {i['amplification_rounds']} amplification rounds & ${sci(i['T_preparation'])}$ & ${100 * i['share_preparation']:.0f}\%$ \\",
        # R6-ch02-07 (2026-12-25): was 'Filter, $800$ steps', the window. The circuit runs filter_steps_run steps
        rf"Filter, ${thousands(i['filter_steps_run'])}$ steps in all, forward and backward & ${sci(i['T_filter'])}$ & ${100 * i['share_filter']:.0f}\%$ \\",   # MD1223-98-1 (2026-12-25): was 'Filter, $1{,}072$ steps & $1.5\times10^{7}$ & $60\%$'
        rf"Evolution to $\tau=0.20$, {i['steps'][-1]} steps, with the insertions & ${sci(i['T_evolution_with_insertions'])}$ & ${100 * i['share_evolution_with_insertions']:.0f}\%$ \\ \hline",
        (rf"One step: potential layer ${thousands(v['ands'])}$ ANDs and {v['rotations']} rotations, kinetic layer "
         rf"{k['ands']} ANDs, {k['rotations']} rotations, and {k['fixed_T']} T: ${sci(i['T_step'])}$ T}}"),
        rf"Register: {i['position_qubits']} position, {i['workspace_qubits']} workspace, synthesis, and Hadamard: \textbf{{{r33.lq[0]} LQ}}}}",
        r"The layers are counted from gate lists. The insertions are estimated, and the complete shot is not compiled as one circuit.",
        r"and each three-bit Fourier transform is exact with 11 T",   # R7-ch02-10 (2026-12-25): was 'which is exact with 11 T'
        rf"has weight ${sci(i['reference_weight'])}$, which {i['amplification_rounds']} rounds of amplitude amplification~\cite{{arxiv_quant-ph_0005055}} raise to one",   # R6-ch02-14: cite added
        rf"The filter succeeds with probability ${i['overlap2'][0]}$ (${i['overlap2'][1]}$--${i['overlap2'][2]}$)",   # R6-ch02-05: was 'which we estimate at'
        rf"which we estimate at ${i['gap_mev'][0]}\,$MeV (${i['gap_mev'][1]:.0f}$--${i['gap_mev'][2]:.0f}$)",
        # MD1223-98-1 (2026-12-25): was 'Exact $^3$H and $^4$He biases, scaled by 1.6 for the growth with $A$, give
        # $\Delta\tau=0.003\,\mathrm{MeV}^{-1}$ ($0.002$--$0.005$). This extrapolation is the least tested input.'
        # The numbers are tested against the study files in test_c12_step_and_signal_records_are_the_study_files.
        # R6-ch02-05 (2026-12-25): was 'The filter prepares the eigenstate of the step, so the shift of the ground-state energy cancels.'
        # R6-ch02-04 rev 2 (2026-12-25): was 'For $^{12}$C we allow the same endpoint bias.', after the triton paragraph
        # R7-ch02-03 (c) (2026-12-25): was 'a bias of 0.0073 in $C$ at the last time, about a third of the $\pm0.02$ tolerance.' The
        # allowance holds at every time up to 0.2 (tau_max of the study) and is a third of the tolerance (tested above)
        # R7-ch02-06 (2026-12-25): was 'Only the insertions are controlled ..., so the ground-state phase and its shift cancel in
        # the circuit, and the energy is not needed.' The filter is centered on the energy, so the last clause was wrong
        # Henry 2026-12-29 (main_draft note 'What does this mean?'): was 'We allow the product formula a bias of a third of the'
        (r"We require a Trotter step whose systematic error is at most a third of the $\pm0.02$ tolerance in $C$ at every time. "
         r"Unlike in 2028, the Hadamard qubit controls only the insertions, and the filter prepares the eigenstate of the step, "
         r"so the phase $e^{iE_0\tau}$ of Eq.~\eqref{eq:nu_correlator} and its product-formula shift cancel in the circuit."),
        # R6-ch02-03 (2026-12-25): was '... at $\Delta\tau=0.004$ in eighteen cases with $A=3$ to 10, without growth in $A$, and a
        # fixed-node estimate for $^{12}$C gives 0.0003 (0.0013 unfavorable).' Fifteen of the cases have A <= 4 (twelve on 4^3 to
        # 8^3, 3H and 4He on 3^3, A = 4 on 2^3), three are 2^3 lattices with A = 6, 8, 10 (the model's note on c12_step_exact_cases)
        # R7-ch02-07 (2026-12-25): was 'With these couplings ..., the exact bias, scaled as $\Delta\tau^2$, then stays within the
        # allowance in eighteen cases' and 'below nearly every exact value.' The exact cases with one proton have S = 1, the
        # 12C strength is 0.185, a factor 5.4 (tested below)
        # MD1229-02 (2026-12-29): the reason for the exact cases is stated, was 'With the smeared contacts and ..., the exact
        # error of eighteen smaller systems, scaled as $\Delta\tau^2$, then stays within this limit (Fig. (c)), fifteen with ...'
        (rf"The step cannot be tested on $^{{12}}$C itself, so we test it on the {WORDS[i['step_exact_cases']]} smaller systems we can solve exactly, "
         rf"fifteen with $A\le4$ and three dense eight-site lattices with $A=6$ to {i['step_exact_nucleons'][1]}. "
         rf"With the smeared contacts and $\Delta\tau={i['step_input'][0]}\,\mathrm{{MeV}}^{{-1}}$, their error, scaled as $\Delta\tau^2$, "
         rf"stays within this limit (Fig.~\ref{{fig:nu_c12}}(c)). The estimate for $^{{12}}$C from fixed-node inputs is {i['step_bias_c12_estimate'][0]:.4f} "
         rf"({i['step_bias_c12_estimate'][1]:.4f} unfavorable), below nearly every exact value in part because its signal is five times smaller. "
         rf"We thus use this step (${i['step_input'][1]}$--${i['step_input'][2]}$)."),
        # MD1223-98-1 (2026-12-25): was 'For $^{12}$C the elastic form factor is not computed, so the size of the
        # inelastic signal against this tolerance is not known.'
        # R6-ch02-01 (2026-12-25): was 'gives static strength 0.185(3) and no elastic line, with a limit of 0.024, so the tolerance
        # is about $12\%$ of the inelastic strength.' The correlator is at most S in size, so the tolerances are compared with S.
        # The range of S is the upper end of the inelastic range and the drift quoted in the note of c12_static_strength.
        # The bound and the percentage use the upper end of that range
        # R6-ch02-02 (2026-12-25): was 'of the signal in the campaign and $27\%$ in the first result.' The first result holds the
        # campaign tolerance, so one percentage is left
        (rf"For $^{{12}}$C our fixed-node Monte Carlo gives a static strength of {i['static_strength']:.3f} (0.170--{i['inelastic_strength_range'][1]:.3f}), "
         rf"close to the $1/6$ of uncorrelated protons, and no elastic line above {i['elastic_strength_limit']:.3f}. Thus $|C(\tau)|\lesssim{i['inelastic_strength_range'][1]:.2f}$, "
         # R9-ch02-03 (a) (2026-12-28): the fault shrink against the tolerance, was 'Thus $|C(\tau)|\lesssim0.19$.'
         rf"and at {a.fault_budget.lo:g} expected faults the shrink of $C$ is at most {i['fault_shrink_at_budget']:.3f}, within the tolerance. "
         # R7-ch02-01 (a) (2026-12-25): was 'Thus $|C(\tau)|\le0.19$, and the tolerance is at least $11\%$ of the signal. We have
         # not computed $|C|$ at the three times.' The floor, the fitted range and the two ratios are records of c12_signal_study,
         # tested in test_c12_step_and_signal_records_are_the_study_files. The card printed 'from a fifth': the largest fitted
         # value, 0.12, gives a sixth
         r"The data of Fig.~\ref{fig:nu_c12}(a) require $|C|\ge0.07$ at the first time and do not fix it at the other two, "
         rf"where smooth spectra fitted to them give {i['signal_fitted_range'][0]:.2f}--{i['signal_fitted_range'][1]:.2f}~\cite{{FNAL_Resource_Estimation_repo}}. "
         r"There the tolerance is from a sixth to two thirds of the signal."),
        # MD1223-98-1 (2026-12-25): was 'All three are estimates or extrapolations, and they set the filter, which is $60\%$ of the shot.'
        rf"All three are estimates for $^{{12}}$C, and they set the filter, which is ${100 * i['share_filter']:.0f}\%$ of the shot.",
        r"\item Checks and volume. The $^{12}$C strength is a fixed-node estimate.",   # MD1229-V01 (2026-12-29): was "Validation and volume."   # R7-ch02-10 (2026-12-25): was "No exact $^{12}$C correlator exists on $8^3$, and its strength is ...", a repeat of the baseline.   # was 'and its elastic part is not computed'
    ):
        assert s in tex, s
    assert 0.02 == m.CAMPAIGN_TOLERANCE and r"the $\pm0.02$ tolerance" in tex
    # R9-ch02-03: 'at most 0.019, within the tolerance'
    assert i['fault_shrink_at_budget'] == a.fault_budget.lo * i['inelastic_strength_range'][1] < m.CAMPAIGN_TOLERANCE
    assert f"{i['fault_shrink_at_budget']:.3f}" == '0.019'
    assert round(1 / i['static_strength']) == 5 and i['signal_floor_first_time'] >= 0.07   # 'five times smaller', '$|C|\ge0.07$'
    assert r"with 10, 25, and 50 evolution steps" in tex and i['steps'] == (10, 25, 50)   # R7-ch02-02 (2026-12-25): was '13, 25, and 50'
    assert r"we call $C$ the \emph{charge correlator}, $C(0)$ the \emph{static strength}" in tex   # R7-ch02-01: the definition
    for gone in ("least tested", "scaled by 1.6", "extrapolated from", "This extrapolation", "is not computed", "is not known"):
        assert gone not in tex, gone


@needs_tex
def test_text_model_and_comparison(a, r33, tex):
    i = r33.intermediates; i28 = m.model(a, '2028').intermediates; k = i['couplings']
    q_units = Fraction(2 * i['momentum_units'], m.C12_SIDE)              # q = (2 pi / 8a) x 3 = 3 pi / (4a)
    assert (q_units.numerator, q_units.denominator) == (3, 4)
    for s in (
        r"\item Measure the same components for a $^{12}$C charge correlator on an $8^3$ lattice, with a first result at $\tau=0.04\,\mathrm{MeV}^{-1}$ and a three-time campaign, both to $\pm0.02$ (2033 target).",   # MD1223-97-1 (2026-12-25): was the fully mobile triton on $6^3$. R6-ch02-02 (2026-12-25): was 'to $\pm0.05$ and a three-time campaign at $\pm0.02$ (2033 target).'
        # prose pin retired 2026-12-29 (Henry: 'remove the numbers'): the sentence with the study's coherent counts
        # ('... give $6.91\times10^4$ and $3.2\times10^{7}$ T for the two longest circuits. These are 2.5 and 1.5 times the
        # counts above.') is cut from the chapter. The counts stay pinned on the model (study_T_per_shot, study_over_report)
        # R7-ch02-10 (2026-12-25): was 'nine position qubits per nucleon, 108 in all, where ...'
        rf"Each nucleon has nine position qubits, {i['position_qubits']} in all, where the occupation encoding would need {i['occupation_encoding_qubits']:,}.",
        rf"$a={m.A_FM}\,$fm and $t={k['t']}\,$MeV",
        rf"with density $\rho$, $c_2={k['c2']}\,$MeV, $c_3={k['c3']}\,$MeV, $s={k['s']}$, and $s_3={k['s3']}$",
        # R11-ch02-01 (2026-12-29): the cite moved to the first use, was 'The fixed-node~\cite{arxiv_cond-mat_9412037} energy is'
        (rf"The fixed-node energy is ${i['c12_energy_mev']:.1f}({10 * i['c12_energy_error_mev']:.0f})\,$MeV, "
         rf"${i['c12_below_three_he4_mev']:.1f}({10 * i['c12_energy_error_mev']:.0f})\,$MeV below three $^4$He"),
        # MD1223-97-7 (2026-12-25): pinned since the chapter prints 1.6. Was not pinned, the chapter printed 1.7
        rf"Alas, $^8$Be is bound by ${i['be8_bound_against_two_he4_mev']:.1f}\,$MeV against two $^4$He, while nature has it unbound.",
        # MD1223-98-1 (2026-12-25): was 'with $q=2\pi/(8a)\simeq111\,$MeV'
        rf"with $q={q_units.numerator}\pi/({q_units.denominator}a)\simeq{i['momentum_transfer_mev']:.0f}\,$MeV",
        "or $" + "$, $".join(f"{t:.2f}" for t in i['times_fm_per_c'][:2]) + rf"$, and ${i['times_fm_per_c'][2]:.2f}\,$fm/$c$. We take three units of lattice momentum because at one unit the signal is the elastic line (Fig.~\ref{{fig:nu_c12}}(a,b)).",
        # R6-ch02-08 (2026-12-25): was 'It extends to 6.67 times the 2028 endpoint.' Lattice 2 t (1 - cos q a) against q^2 / 2 m
        (rf"a struck nucleon has lattice kinetic energy ${2 * k['t'] * (1 - math.cos(math.pi * q_units)):.0f}\,$MeV where the continuum has "
         rf"${i['momentum_transfer_mev'] ** 2 / (2 * 938.92):.0f}\,$MeV"),
        # R6-ch02-09 rev 2 (2026-12-25): was 'so the 2033 circuits are verified on $^3$H and $^4$He'
        # R7-ch02-08 (2026-12-25): was '... energy and static strength.' and 'Cross-checks & fixed-node Monte Carlo energy and static
        # strength of $^{12}$C; the same circuits with $A\le4$ against exact results\\'. No cross-check is in the campaign count
        # R11-ch02-01 (2026-12-29): fixed-node glossed at first use, was '... are the fixed-node Monte Carlo energy and static strength, and exact correlators for $A\le4$ with the same Hamiltonian.'
        r"No exact correlator exists for $^{12}$C on $8^3$. Its classical references are exact correlators for $A\le4$ with the same Hamiltonian and the fixed-node Monte Carlo~\cite{arxiv_cond-mat_9412037} energy and static strength, approximate because the nodes come from a trial wave function.",
        r"Cross-checks & energy and static strength of $^{12}$C against fixed-node Monte Carlo; the same circuits with $A\le4$ against exact results; none is counted\\",
        # MD1223-98-1 (2026-12-25): pinned since the chapter prints D_T and N_T / D_T. Was not pinned: the chapter printed
        # '$D_T=2.1\times10^{6}$ and $F^*=12$', which were D_T + D_M and N_T over that sum (test_c12_depth)
        # R7-ch02-10 (2026-12-25): was 'A layer schedule of the 2033 shot gives ... for the deepest circuit'. The clause on gates
        # that only read a qubit is the fan-out convention of c12_circuit/README.md
        (rf"A layer schedule in which gates that only read a qubit share a layer gives $D_T={sci(i['t_depth_per_shot'][0])}$ and "
         rf"$F^*={i['f_star'][0]:.0f}$ (Ch.~\ref{{ch:overview}}) for the deepest 2033 circuit, so its shots are limited by the T-count."),
        rf"With only one non-Clifford gate per qubit per layer, the campaign instead takes ${i['wall_campaign_one_gate_per_qubit_s'] / YEAR:.2f}\,$yr.",   # MD1223-97-5 (2026-12-25): new sentence. MD1223-98-1: was '$0.66\,$yr'
        r"The potential and kinetic layers are built as gate lists, but the 600-qubit shot is not compiled as one circuit, and neither Clifford routing nor a factory schedule is counted.",
    ):
        assert s in tex, s
    assert "fault bias" not in tex                       # MD1223-97-4 (2026-12-25): the triton target's second error rate left the chapter
    assert i['t_count_limited'] and "2\\pi/(8a)" not in tex and r"\simeq111\,$MeV" not in tex


@needs_tex
def test_text_has_no_triton_target(a, tex):
    """R6-ch02-04 rev 2 (2026-12-25): the triton check left the chapter, and Fig. 2.3 is the 12C figure of
    paper_tools/fig_ch02_c12_check.py. Was test_text_triton_check, which pinned the triton paragraph (909 LQ, the
    biases 0.00205, 0.00395, 0.00731 and 0.00183, the elastic weight, the energies on 6^3 and 8^3). The triton
    numbers stay tested against their study file in test_triton_check_numbers_are_the_study_record."""
    lines = [n for n, line in enumerate(tex.splitlines(), 1) if 'triton' in line.lower()]
    assert len(lines) == 1 and 'arxiv_2111_02982' in tex.splitlines()[lines[0] - 1]      # the hardware demonstration, in the literature paragraph
    for gone in ('909 LQ', 'occupation encoding its shot', 'ch02_triton_check', 'fig:nu_triton', '0.00731', '8.48180'):
        assert gone not in tex, gone
    assert r'\includegraphics[width=\textwidth]{Figures/ch02_c12_check.pdf}' in tex and r'\label{fig:nu_c12}' in tex
    allow = a.c12_step_bias_allowance.lo
    # R7-ch02-03 (c) (2026-12-25): was 'allow == 0.0073 and 0.3 < allow / m.CAMPAIGN_TOLERANCE < 0.4', for 'about a third'
    assert allow == m.CAMPAIGN_TOLERANCE / 3 and '0.0073' not in tex                     # 'a third of the $\pm0.02$ tolerance'


@needs_tex
def test_text_overview(r33):
    """MD1223-97-6 (2026-12-25): the Ch. 2 row of Table 1.1 in both copies and the state-preparation item. Was
    '909 LQ, $2{\\times}10^{8}$ T & $9.3$ d & \\fitsyes\\ $250$ d' and 'including loading a classically calculated
    triton state in 2033'."""
    i = r33.intermediates
    cell = (rf"\fitsyes\ {r33.lq[0]} LQ, {c.tex_hard_ops(r33.hard_ops[0], digits=0)} T & ${i['wall_first_result_s'][0] / 86400:.1f}$ d & "
            rf"\fitsyes\ ${r33.wall_time_s[0] / 86400:.0f}$ d \\")
    # MD1223-98-1 (2026-12-25): was '600 LQ, $3{\times}10^{7}$ T & $2.7$ d & \fitsyes\ $64$ d'
    assert cell == r"\fitsyes\ 600 LQ, $2{\times}10^{7}$ T & $14.4$ d & \fitsyes\ $55$ d \\"   # R6-ch02-02 (2026-12-25): was '$2.3$ d'
    for name in ('main-overview.tex', 'table_standalone.tex'):
        row = [line for line in (ROOT / name).read_text().splitlines() if 'Decoding DUNE' in line]
        assert len(row) == 1 and row[0].endswith(cell), (name, row)
    overview = (ROOT / 'main-overview.tex').read_text()
    assert (r"Ch.~\ref{ch:nu_nucleus} counts the preparation in both benchmark circuits, deterministic in 2028 and in 2033 a "
            r"filtered $^{12}$C reference with estimated overlap and gap, but efficient preparation of heavier nuclei remains unknown.") in overview
    assert "triton" not in overview
    # the item's range '$2\\%$ to nearly all of a shot' holds Ch. 2: reference and filter are 93% of the 12C shot
    assert round(100 * (i['share_preparation'] + i['share_filter'])) == 93
    # MD1223-98-1 (2026-12-25): the step of 12C is computed for exact cases and estimated for 12C itself. Was
    # 'set the Trotter step by exact numerics and Ch.~\ref{ch:collider} by the free-field error'
    assert 'estimated for 12C' in i['step_status']
    assert (r"Chs.~\ref{ch:nu_nucleus}, \ref{ch:curved_space} and~\ref{ch:chiral} set the Trotter step by exact numerics, with "
            r"$^{12}$C estimated, and Ch.~\ref{ch:collider} by the free-field error") in overview
    # MD1223-97-7 (2026-12-25): the model exports no fault-bias rate for 12C, and the Overview no longer lists Ch. 2
    # among the chapters that estimate the logical-noise bias. Was 'Chs.~\ref{ch:nu_nucleus}, \ref{ch:curved_space}
    # and~\ref{ch:baryogenesis} estimate it for the correlator, shell occupations and the reflection asymmetry.'
    assert i['fault_bias_error_rate'] is None
    assert (r"Chs.~\ref{ch:curved_space} and~\ref{ch:baryogenesis} estimate it for the shell occupations and the reflection "
            r"asymmetry.") in overview


def test_filter_study():
    """R12-ch02-02 and R12-ch02-03 (2026-12-29): the chapter's 0.003, 20% and 2-4% from c12_filter_study."""
    import json
    from pathlib import Path
    p = Path(__file__).resolve().parents[2] / 'applications/ch02_neutrino_nucleus/c12_filter_study/filter_study.json'
    if not p.exists():
        pytest.skip('study folder not in this tree')
    d = json.loads(p.read_text())
    row = {(r['overlap2'], r['detuning']): r for r in d['filter'] if r['cycles'] == 10}
    # R13-ch02-01 (2026-12-29): the unfavorable case runs twelve cycles and stays below 0.003, ten would give 0.006
    long = {r['detuning']: r for r in d['filter'] if r['overlap2'] == .35 and r['cycles'] != 10}
    assert {r['cycles'] for r in long.values()} == {12} and long[0]['shift_bound'] < long[.1]['shift_bound'] < 0.003
    assert round(row[.35, .1]['shift_bound'], 3) == 0.006
    assert row[.57, 0]['shift_bound'] < row[.57, .1]['shift_bound'] < 0.003
    assert row[.57, 0]['interference_fixed_rms'] > 100 * row[.57, 0]['interference_redrawn']
    assert all(round(row[p2, .1]['relative_acceptance'], 2) == 0.80 for p2 in (.35, .57, .74))
    assert [round(100 * s['share_of_campaign']) for s in d['scan']] == [2, 4]
