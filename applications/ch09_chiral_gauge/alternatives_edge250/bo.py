"""Born-Oppenheimer potential of the rim holonomy theta for instance A2 (dynamical holonomy, my construction).
E(phi) = half-filled ground-state energy of one species at q*theta = phi.  Anomaly-free {L3,L4,R5} and anomalous {L3,L4,L5}."""
import numpy as np
from wil import H_square, ring_index
from pump_rt import region_stats
for n, c in [(6, 1), (8, 2)]:
    N = n * n
    ring = ring_index(n).ravel(); reg = [a for a in range(N) if ring[a] < c]
    phis = np.linspace(-3.0, 3.0, 61)
    E = []; Nr = []
    for p in phis:
        e, v = np.linalg.eigh(H_square(n, theta=p, c=c))
        E.append(e[:N].sum()); Nr.append(region_stats(v[:, :N].astype(complex), n, reg)[0])
    E = np.array(E); Nr = np.array(Nr)
    Ef = lambda x: np.interp(x, phis, E); Nf = lambda x: np.interp(x, phis, Nr)
    co = np.polyfit(phis[25:36], E[25:36], 2)
    sl = np.polyfit(phis[25:36], Nr[25:36], 1)[0]
    P_eff = np.pi / (co[0] * 4 * np.pi ** 2) if co[0] > 0 else float('nan')   # (pi v/L)(phi/2pi)^2 -> L/v
    print(f"n={n} c={c}: E(phi) = E0 + {co[1]:+.4f} phi + {co[0]:.4f} phi^2 near 0;  continuum rim value (pi v/L)/(4 pi^2) with L/v = {P_eff:.1f} (rim sites {4*(n-1)});  dN_region/dphi = {sl:+.4f} (continuum {-1/(2*np.pi):+.4f})")
    th = np.linspace(-0.55, 0.55, 23)
    for name, content in [("anomaly-free {L3,L4,R5}", [(3, 1), (4, 1), (5, -1)]), ("anomalous   {L3,L4,L5}", [(3, 1), (4, 1), (5, 1)])]:
        V = sum(Ef(ch * q * th) for q, ch in content)
        Q = sum(q * Nf(ch * q * th) * 1 for q, ch in content)     # chirality -1: E_-(phi)=E_+(-phi), N_-(phi)=N_+(-phi)
        cv = np.polyfit(th, V, 2); cq = np.polyfit(th, Q, 1)
        K = 2 * cv[0]
        print(f"   {name}: V(theta) = V0 {cv[1]:+.3f} theta + {cv[0]:.3f} theta^2  (K = {K:.3f});  dQ_region/dtheta = {cq[0]:+.3f}  (continuum {-sum(ch*q*q for q,ch in content)/(2*np.pi):+.3f})")
        for g2 in (0.25, 1.0):
            # H_theta = (g2/2) p^2 + (K/2) theta^2 : omega = sqrt(g2 K), <theta^2> = sqrt(g2/K)/2
            om = np.sqrt(g2 * K); th2 = 0.5 * np.sqrt(g2 / K)
            print(f"      g_eff^2={g2}: omega={om:.2f} (period {2*np.pi/om:.1f}), zero-point rms theta={np.sqrt(th2):.3f} rad, rms q*theta for q=5: {5*np.sqrt(th2):.2f} rad, rms dQ_region = {abs(cq[0])*np.sqrt(th2):.2f}")
