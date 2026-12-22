"""Precision of omega from sampled shots of E_w (card R4-ch09-N06, 2026-12-21).

The 2033 target takes 40 shots for the first result (omega to 6%, R to 12%) and 1900 for the campaign
(960 + 480 + 240 + 220, which is 240 per run and 220 for the g = 0 calibration). SUMMARY.md states these numbers
without a variance. This script fits omega to sampled shots and prints the precision that the stated shot counts give.

Signal. Each shot shifts E_w by two units, evolves for a time t in (0, 47.5 / t1] and measures E_w once.
  (1) 32 x 4 with free mirrors: <E_w(t)> from the Ehrenfest run of ehrenfest.py (anomaly-free arm, e^2 = 0.0025,
      kick 2), rerun here over 47.5 / t1.
  (2) 48 x 4, R = 50: a cosine at omega = sqrt(e^2 v R / 2 pi) = 0.1995 (only edge A light, the target).
  (3) 48 x 4, R = 100: a cosine at omega = 0.2821 (the mirrors survive).
Single-shot noise. The holonomy is prepared in a Gaussian state. For H = (e^2 Lx / 2) E^2 + (K / 2) theta^2 the
ground state has Var(E) = omega / (2 e^2 Lx), and a displaced Gaussian keeps it. This is ASSUMED for the kicked state.
It is checked against the exact 4 x 2 ground state of emu_free.out, where <E^2> is 8% above the harmonic value.
E_w is an integer on the Z_256 register. The lattice correction to a Gaussian of this width is below 1e-6.
Schedule. N shots at N evolution times spread evenly over (0, 47.5], one shot per time.
Fits. (a) omega alone, amplitude and phase fixed by the kick. (b) amplitude and omega. (c) amplitude, omega, phase
and offset. The rms of omega_fit / omega_true - 1 over 4000 sampled data sets is the precision.

Run from this folder: python3 shots_omega.py > shots_omega.out   (about a minute, one core)"""
import contextlib
import io
import re
import sys
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import curve_fit

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ehrenfest as eh  # noqa: E402

E2, V, KICK, T_EVOL = 0.0025, 2.0, 2.0, 47.5      # ladder_e2, ladder_velocity, ladder_kick_units, ladder_evolution_time
N_FIRST, N_RUN, N_CALIB = 40, 240, 220            # ladder_shots_first, 960 / 4 = 480 / 2 = 240, the g = 0 calibration
EPS_STATED = 0.06                                 # ladder_eps_omega_first
REPLICAS, SEED = 4000, 20261221


def var_e(omega, Lx):
    """Zero-point variance of E_w for H = (e^2 Lx / 2) E^2 + (K / 2) theta^2 with omega^2 = e^2 Lx K."""
    return omega / (2 * E2 * Lx)


def omega_of(R):
    return float(np.sqrt(E2 * V * R / (2 * np.pi)))


def fits(signal, omega0, sigma, n, rng, replicas=REPLICAS):
    """rms relative error of omega for the three fits, from `replicas` sampled data sets of n shots."""
    t = T_EVOL * (np.arange(n) + 0.5) / n
    mean = signal(t)
    models = {
        "a": (lambda t, w: KICK * np.cos(w * t), [omega0]),
        "b": (lambda t, A, w: A * np.cos(w * t), [KICK, omega0]),
        "c": (lambda t, A, w, ph, c: A * np.cos(w * t + ph) + c, [KICK, omega0, 0.0, 0.0]),
    }
    idx = {"a": 0, "b": 1, "c": 1}
    out, failed = {}, {}
    for key, (f, p0) in models.items():
        err, bad = [], 0
        for _ in range(replicas):
            y = mean + sigma * rng.standard_normal(n)
            try:
                po, _ = curve_fit(f, t, y, p0=p0, maxfev=2000)
                w = abs(po[idx[key]])
                if not 0.5 * omega0 < w < 1.5 * omega0:      # a fit that left the basin of the true frequency
                    bad += 1
                    continue
                err.append(w / omega0 - 1)
            except RuntimeError:
                bad += 1
        out[key] = float(np.sqrt(np.mean(np.square(err))))
        failed[key] = bad / replicas
    return out, failed


def ehrenfest_signal():
    """<E_w(t)> of the 32 x 4 free-mirror ladder over the evolution time, and its fitted omega."""
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        rec = eh.run(32, 4, "af", E2, KICK, T_EVOL)
    line = buf.getvalue().splitlines()[0]
    om = float(re.search(r"omega=([0-9.]+)", line).group(1))
    return CubicSpline(rec[:, 0], rec[:, 2]), om, line


def emu_free_check():
    """Exact <E^2> of the 4 x 2 ground state against the harmonic value (emu_free.out, g2 = 0.01, Lx = 4)."""
    s = (HERE / "emu_free.out").read_text()
    e2x = float(re.search(r"<E\^2> = ([0-9.]+)", s).group(1))
    om = float(re.search(r"omega_harm = ([0-9.]+)", s).group(1))
    return e2x, om / (2 * 0.01 * 4)


if __name__ == "__main__":
    rng = np.random.default_rng(SEED)
    e2x, harm = emu_free_check()
    print(f"variance check, 4 x 2 exact quantum holonomy (emu_free.out): <E^2> = {e2x:.4f}, harmonic omega / (2 e^2 Lx) = "
          f"{harm:.4f}, ratio {e2x / harm:.3f}")
    sig, om_e, line = ehrenfest_signal()
    print("Ehrenfest rerun over 47.5: " + line.strip())
    cases = [("32 x 4 free mirror, Ehrenfest signal", sig, om_e, 32),
             ("48 x 4, R = 50, cosine", None, omega_of(50), 48),
             ("48 x 4, R = 100, cosine", None, omega_of(100), 48)]
    print()
    print(f"e^2 = {E2}, kick = {KICK:.0f}, evolution time {T_EVOL} / t1, {REPLICAS} sampled data sets per entry, seed {SEED}")
    print("rms relative error of omega. Fit (a) omega alone, (b) amplitude and omega, (c) amplitude, omega, phase, offset.")
    print("case                                    omega  periods  sigma_E  shots    (a)     (b)     (c)   R from (c)")
    res = {}
    for name, s, om, Lx in cases:
        sigma = float(np.sqrt(var_e(om, Lx)))
        f = s if s is not None else (lambda t, om=om: KICK * np.cos(om * t))
        for n in (N_FIRST, N_RUN, N_CALIB):
            r, bad = fits(f, om, sigma, n, rng)
            res[(name, n)] = r
            print(f"{name:38s}  {om:.4f}  {om * T_EVOL / (2 * np.pi):7.2f}  {sigma:7.3f}  {n:5d}  {r['a']:6.1%}  {r['b']:6.1%}  "
                  f"{r['c']:6.1%}  {2 * r['c']:9.1%}   (fits outside the basin: {max(bad.values()):.1%})")
    print()
    tgt = res[("48 x 4, R = 50, cosine", N_FIRST)]
    print(f"stated in the model and the chapter: {N_FIRST} shots give omega to {EPS_STATED:.0%} and R to 12%")
    print(f"computed for the target (48 x 4, R = 50) at {N_FIRST} shots: omega to {tgt['a']:.1%} (a), {tgt['b']:.1%} (b), "
          f"{tgt['c']:.1%} (c)")
    sig50 = float(np.sqrt(var_e(omega_of(50), 48)))
    for key in "abc":
        print(f"   single-shot sigma_E at which {N_FIRST} shots give {EPS_STATED:.0%} with fit ({key}): "
              f"{sig50 * EPS_STATED / tgt[key]:.2f} (zero-point value {sig50:.2f})")
    print("The noise here is the zero-point spread of the holonomy alone. Faults (0.1 per shot), Trotter error and")
    print("excitations left by the ramp are not in it.")
    run = res[("48 x 4, R = 50, cosine", N_RUN)]
    print(f"one campaign run of {N_RUN} shots: omega to {run['c']:.1%} and R to {2 * run['c']:.1%} with fit (c)")
    print(f"R = 50 and R = 100 differ by {omega_of(100) / omega_of(50) - 1:.0%} in omega, "
          f"{(omega_of(100) / omega_of(50) - 1) / EPS_STATED:.1f} times the stated {EPS_STATED:.0%}")
    print(f"RESULT: the stated {EPS_STATED:.0%} is not reproduced. With zero-point noise {N_FIRST} shots give omega to "
          f"{tgt['c']:.1%} (four-parameter fit)")
    print(f"or {tgt['a']:.1%} (omega alone), so the stated precision is the looser one and the shot counts are not too few.")
    print("The model keeps 40, 1900 and 6% and records both.")
