"""Three-point stiffness from the exact-diagonalization runs (Lx=4, Ly=2, d=0.08): R = 2 pi Lx E0''(0)/v, v = 2."""
import numpy as np
d = 0.08
data = {  # (arm, g): (E(0), E(+d), E(-d))
 ("af", 0): (-29.288222050, -29.258175604, -29.258175604),   # g = 0: E(-d) = E(+d) exactly (free)
 ("af", 4): (-29.487057208, -29.459754859, -29.458621789),
 ("ctl", 4): (-29.493728917, -29.464086807, -29.463379361),
 ("af", 6): (-29.925708102, -29.903401546, -29.900577576),
 ("ctl", 6): (-30.134389112, -30.108232961, -30.107088481),
 ("ctl", 8): (-33.653709756, -33.634125639, -33.634179717)}
for (arm, g), (e0, ep, em) in sorted(data.items(), key=lambda kv: (kv[0][1], kv[0][0])):
    K = (ep + em - 2 * e0) / d ** 2; a = (ep - em) / (2 * d)
    print(f"g={g:2d} arm={arm:3s}: E0={e0:.6f}  E0''={K:.4f}  R={4*np.pi*K:7.2f}  R/R_free={4*np.pi*K/117.99:.3f}  dE0/dtheta={a:+.5f}")
print("not completed: af g=8 (ground state near-degenerate, E0=-33.127871, Lanczos E1 estimate -33.0951); g=12: af E0=-41.493527 (E1 est -41.4876), ctl E0=-41.956272 (E1 est -41.4911)")
