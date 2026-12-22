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
def test_complete_counts_shots_and_no_invented_schedule(era,limit):
    r=m.model(m.Assumptions(),era);i=r.intermediates
    assert r.breakdown_total()==pytest.approx(r.hard_ops[0])
    assert r.hard_ops[0]<limit and i['study_T_per_shot']<limit
    assert r.shots==(164424,164424)
    assert i['shots_per_estimate']==27404
    assert i['complete_circuit'] and not i['exact_synthesis']
    assert i['t_depth_per_shot'] is None and i['f_star'] is None and i['depth_status']=='serial_t_count_bound'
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
    per circuit; walls are serial T-count bounds (1 us per T + 0.1 ms per shot, one machine)."""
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



def test_2033_campaign_at_the_2028_depth_ratio():
    """AUD1121-6b (2026-11-21): the chapter sizes the missing 2033 T-depth with the 2028 circuit's ratio."""
    r28, r33 = m.model(m.Assumptions(), '2028'), m.model(m.Assumptions(), '2033')
    i = r33.intermediates
    assert m.CIRCUIT_SERIAL_WALL_2028_S == pytest.approx(r28.intermediates['wall_campaign_s'][0], rel=1e-9)
    assert round(i['depth_ratio_2028_circuit'], 2) == 3.70
    assert round(i['wall_campaign_at_2028_depth_ratio_yr'], 1) == 2.5 and i['wall_campaign_at_2028_depth_ratio_yr'] < 5
    tex = Path(m.__file__).resolve().parents[2] / 'applications' / 'app01_neutrino_nucleus.tex'
    if tex.exists():
        assert "the 2033 campaign fits the window at about $2.5$ yr" in tex.read_text()
