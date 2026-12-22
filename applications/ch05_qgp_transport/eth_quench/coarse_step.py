"""Energy conservation of the Trotterized quench against the step size. Card R4-ch05-N04, 2026-12-21.

    python applications/ch05_qgp_transport/eth_quench/coarse_step.py           # summary of the stored run
    python applications/ch05_qgp_transport/eth_quench/coarse_step.py --rerun   # also evolves at more steps (1 min)

The chapter runs the quench preparation at the grid step a_t/10 and says a 2 to 5 times coarser step is not
counted. This script is the record behind that range. It reads the stored run of z2trot.py
(output/out_z2trot_4x4_h0.5.json: the dual of 2+1D Z2 gauge theory on 4x4 at h = 0.5, second-order Trotter steps
0.02, 0.1, 0.25, 0.5 and 1.0 in units of 1/J, to t = 20/J) and writes output/coarse_step_summary.json.

What is measured. The exact evolution conserves the energy per site, -1.0 J for the electric vacuum (vac) and
-0.5 J for the second start (rand_cfg). A Trotter step dt conserves a shadow Hamiltonian instead, so the energy of
the true Hamiltonian shifts by a constant of order dt^2 and does not drift, until the step is so coarse that the
state heats. For each step the script gives the mean shift over 5/J <= t <= 20/J, its spread in time and the
largest shift, as fractions of the starting energy. The shadow shift lowers the energy in both starts, so a run
whose mean energy rises above its starting value is marked as heated. The shift is also given as a shift of the matched temperature,
dT = dE / C_V, with T and C_V read from the canonical table of the same model on 5x3 (output/out_z2_5x3_h0.5.json,
curves) at the energy of the electric vacuum.

Matching to the chapter's grid step. An ASSUMPTION of this record, not a result: the steps are compared at equal
theta = (largest local frequency of the two Trotter groups) x dt.
  Chapter: the free-field model of the step rule (ch05_qgp_transport.free_gauge_frequencies on 2^3 at H_I) has
    omega_max = 4.0 / a_s, and the grid step is 0.05 a_s, so theta = 0.2. The second-order step of one oscillator
    is stable for theta < 2 (the map of free_gauge_mode_overlap has trace 2 - theta^2), 10 times the grid step, and
    it conserves p^2 + (1 - theta^2 / 4) x^2, so its energy error is at most theta^2 / 4.
  Toy: flipping one spin changes the ZZ group by at most 8 h = 4 J and the X group by 2 J, so omega_loc = 4 J and
    the matched grid step is 0.05 / J.
Under this matching the stored steps 0.1, 0.25, 0.5 and 1.0 are 2, 5, 10 and 20 times the grid step. The rerun
supports the matching: the toy starts to heat between theta = 2.0 and 2.4, where the free oscillator loses
stability. The summary also gives the steps in units of the inverse matched temperature, the other natural
matching, under which every stored step is 8 or more times the grid step (dt T = 0.011 to 0.015 in the chapter).

Result. At 2 and 5 times the matched grid step the energy of the electric-vacuum quench is conserved to 0.5% and
2.9% and the matched temperature moves by 0.8% and 4.8%. At 10 times the shifts are 7.5% and 12%. The run heats
from 12 times on.

Limits. One toy model on one lattice, a different theory from the 2033 target. The lower end of the range is not
a bound: any factor above one saves gates. No number of the resource model reads this record.
"""
from __future__ import annotations

import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
STORED = os.path.join(HERE, "output", "out_z2trot_4x4_h0.5.json")
CANON = os.path.join(HERE, "output", "out_z2_5x3_h0.5.json")
OUT = os.path.join(HERE, "output", "coarse_step_summary.json")
T_SETTLE = 5.0                 # 1/J: the mean and spread are taken over t >= T_SETTLE
OMEGA_LOC_TOY = 4.0            # J: max(8 h, 2 J) at h = 0.5 (see the module docstring)
EXTRA_STEPS = (0.05, 0.15, 0.2, 0.3, 0.4, 0.6, 0.7, 0.8)


def chapter_theta() -> dict:
    """theta = omega_max x dt of the chapter's grid step in its own free-field model."""
    sys.path.insert(0, REPO)
    from estimates import ch05_qgp_transport as m
    a = m.Assumptions()
    L, d = int(a.L_2033.lo), int(a.dim_2033.lo)
    w = max(m.free_gauge_frequencies((L,) * d, a.trotter_dispersion_2033.value))
    dt = a.dt_over_at_2033.lo * a.a_t_fm.lo / a.a_s_fm.lo
    return dict(omega_max_a_s=w, grid_step_a_s=dt, theta_grid=w * dt, theta_stability_limit=2.0,
                stability_limit_over_grid=2.0 / (w * dt),
                T_a_s=[t * a.a_s_fm.lo / a.hbarc.lo for t in a.T_2033()],
                grid_step_times_T=[dt * t * a.a_s_fm.lo / a.hbarc.lo for t in a.T_2033()])


def canonical_at(e_site: float) -> dict:
    """Matched temperature and heat capacity per site at energy per site e_site, from the stored 5x3 table."""
    with open(CANON) as fh:
        y = json.load(fh)
    n = y["Lx"] * y["Ly"]
    T, e = np.array(y["curves"]["T"]), np.array(y["curves"]["E"]) / n
    Tm = float(np.interp(e_site, e, T))
    cv = float(np.interp(Tm, T, np.gradient(e, T)))
    return dict(lattice=f"{y['Lx']}x{y['Ly']}", e_ground_site=y["E0"] / n, T_matched=Tm, c_v_site=cv)


def row(dt: float, t, e, canon: dict | None, theta_grid: float) -> dict:
    t, e = np.asarray(t), np.asarray(e)
    e0 = e[0]
    late = e[t >= T_SETTLE - 1e-9]
    shift = float(late.mean() - e0)
    heated = bool(shift > 0)                  # the shadow shift is negative here, so a rise is heating
    out = dict(dt=dt, theta=OMEGA_LOC_TOY * dt, over_matched_grid_step=OMEGA_LOC_TOY * dt / theta_grid,
               e0_site=float(e0), mean_shift_site=shift, rel_mean_shift=shift / abs(e0),
               rel_spread_in_time=float(late.std() / abs(e0)), rel_max_shift=float(np.abs(e - e0).max() / abs(e0)),
               shift_over_dt2=shift / dt ** 2, heated=heated)
    if canon is not None:
        out["dt_times_T_matched"] = dt * canon["T_matched"]
        out["rel_T_shift"] = None if heated else shift / canon["c_v_site"] / canon["T_matched"]
    return out


def summarize() -> dict:
    with open(STORED) as fh:
        x = json.load(fh)
    ch = chapter_theta()
    canon = canonical_at(-1.0)
    runs = {}
    for name, r in x["runs"].items():
        start, dt = name.rsplit("_dt", 1)
        runs.setdefault(start, []).append(row(float(dt), r["t"], r["E_per_site"], canon if start == "vac" else None,
                                              ch["theta_grid"]))
    for rows in runs.values():
        rows.sort(key=lambda z: z["dt"])
    vac = {round(z["over_matched_grid_step"], 6): z for z in runs["vac"]}
    stable = [z for z in runs["vac"] if not z["heated"]]
    rng = dict(
        lo=dict(factor=2, dt=vac[2.0]["dt"], rel_energy_shift=vac[2.0]["rel_mean_shift"], rel_T_shift=vac[2.0]["rel_T_shift"]),
        hi=dict(factor=5, dt=vac[5.0]["dt"], rel_energy_shift=vac[5.0]["rel_mean_shift"], rel_T_shift=vac[5.0]["rel_T_shift"]),
        coarsest_stable_stored=dict(factor=stable[-1]["over_matched_grid_step"], dt=stable[-1]["dt"],
                                    rel_energy_shift=stable[-1]["rel_mean_shift"], rel_T_shift=stable[-1]["rel_T_shift"]),
        first_heated_stored=dict(factor=min(z["over_matched_grid_step"] for z in runs["vac"] if z["heated"])),
        free_field_energy_error_bound={"1": ch["theta_grid"] ** 2 / 4, "2": (2 * ch["theta_grid"]) ** 2 / 4,
                                       "5": (5 * ch["theta_grid"]) ** 2 / 4},
    )
    return dict(card="R4-ch05-N04", date="2026-12-21",
                stored_run="output/out_z2trot_4x4_h0.5.json (z2trot.py 4 4 0.5 20, run 2026-10-05)",
                model="dual of 2+1D Z2 gauge theory, 4x4, J = 1, h = 0.5, second-order Trotter",
                settle_time=T_SETTLE, omega_loc_toy=OMEGA_LOC_TOY, matching="equal theta = omega x dt (assumed)",
                chapter=ch, canonical=canon, runs=runs, range_2_to_5=rng)


def evolve(dts, tmax: float = 20.0, Lx: int = 4, Ly: int = 4, h: float = 0.5) -> dict:
    """The evolution of z2trot.py at the steps `dts`, energy per site recorded after every step."""
    J, N = 1.0, Lx * Ly
    D = 2 ** N
    site = lambda x, y: (x % Lx) + Lx * (y % Ly)
    bonds = [(site(x, y), site(x + 1, y)) for y in range(Ly) for x in range(Lx)] \
        + [(site(x, y), site(x, y + 1)) for y in range(Ly) for x in range(Lx)]
    s = np.arange(D)
    spin = lambda p: 1 - 2 * ((s >> p) & 1)
    zzsum = sum(spin(a) * spin(b) for a, b in bonds).astype(float)
    Hzz = -h * zzsum
    flips = [s ^ (1 << p) for p in range(N)]

    def energy(v):
        xv = sum(v[f] for f in flips)
        return float(np.vdot(v, -J * xv + Hzz * v).real / N)

    def expX(v, th):
        c, sn = np.cos(th), 1j * np.sin(th)
        for f in flips:
            v = c * v + sn * v[f]
        return v
    starts = {"vac": np.zeros(D, complex)}
    starts["vac"][0] = starts["vac"][-1] = 1 / np.sqrt(2)
    rng = np.random.default_rng(1)
    tgt = np.abs(zzsum - 0.5 * len(bonds))
    cfg = int(rng.choice(np.where(tgt == tgt.min())[0]))
    v = np.zeros(D, complex)
    v[cfg] = v[cfg ^ (D - 1)] = 1 / np.sqrt(2)
    starts["rand_cfg"] = v
    out = {}
    for name, v0 in starts.items():
        for dt in dts:
            v, ph = v0.copy(), np.exp(-1j * dt * Hzz)
            ts, es, t = [0.0], [energy(v0)], 0.0
            while t < tmax - 1e-9:
                v = expX(v, J * dt / 2)
                v = ph * v
                v = expX(v, J * dt / 2)
                t += dt
                ts.append(t)
                es.append(energy(v))
            out[f"{name}_dt{dt}"] = dict(t=ts, E_per_site=es)
    return out


def rerun(summary: dict) -> dict:
    """More steps between the stored ones, and the stored steps 0.1 to 1.0 again as a check of this code."""
    with open(STORED) as fh:
        stored = json.load(fh)["runs"]
    check_steps = (0.1, 0.25, 0.5, 1.0)
    new = evolve(tuple(sorted(EXTRA_STEPS + check_steps)))
    worst = 0.0
    for name, r in new.items():
        if name in stored:
            t_new = np.array(r["t"])
            for t_s, e_s in zip(stored[name]["t"], stored[name]["E_per_site"]):
                k = int(np.argmin(np.abs(t_new - t_s)))
                assert abs(t_new[k] - t_s) < 1e-6
                worst = max(worst, abs(r["E_per_site"][k] - e_s))
    theta_grid = summary["chapter"]["theta_grid"]
    rows = {}
    for name, r in new.items():
        start, dt = name.rsplit("_dt", 1)
        rows.setdefault(start, []).append(row(float(dt), r["t"], r["E_per_site"],
                                              summary["canonical"] if start == "vac" else None, theta_grid))
    for rr in rows.values():
        rr.sort(key=lambda z: z["dt"])
    stable = [z["dt"] for z in rows["vac"] if not z["heated"]]
    heated = [z["dt"] for z in rows["vac"] if z["heated"]]
    return dict(command="python applications/ch05_qgp_transport/eth_quench/coarse_step.py --rerun",
                note="energy recorded after every step, so the means differ slightly from the stored run's, which "
                     "recorded every 0.5/J",
                max_abs_difference_from_stored_run=worst, runs=rows,
                coarsest_stable_dt=max(stable), finest_heated_dt=min(heated),
                heating_threshold_theta=[OMEGA_LOC_TOY * max(stable), OMEGA_LOC_TOY * min(heated)],
                heating_threshold_over_matched_grid_step=[OMEGA_LOC_TOY * max(stable) / theta_grid,
                                                          OMEGA_LOC_TOY * min(heated) / theta_grid])


def _print(rows):
    print(f"{'dt':>6s}{'theta':>7s}{'x grid':>8s}{'dt T':>7s}{'dE/E mean':>11s}{'spread':>9s}{'max':>8s}{'dT/T':>8s}  heated")
    for z in rows:
        ts = "" if z.get("rel_T_shift") is None else f"{100 * z['rel_T_shift']:7.1f}%"
        dtt = f"{z['dt_times_T_matched']:7.2f}" if "dt_times_T_matched" in z else f"{'':7s}"
        print(f"{z['dt']:6.2f}{z['theta']:7.2f}{z['over_matched_grid_step']:8.1f}{dtt}{100 * z['rel_mean_shift']:10.2f}%"
              f"{100 * z['rel_spread_in_time']:8.2f}%{100 * z['rel_max_shift']:7.1f}%{ts:>8s}  {z['heated']}")


if __name__ == "__main__":
    summary = summarize()
    if "--rerun" in sys.argv[1:]:
        summary["rerun"] = rerun(summary)
    elif os.path.exists(OUT):
        with open(OUT) as fh:
            old = json.load(fh)
        if "rerun" in old:
            summary["rerun"] = old["rerun"]          # keep the stored rerun block
    with open(OUT, "w") as fh:
        json.dump(summary, fh, indent=1)
        fh.write("\n")
    c = summary["chapter"]
    print(f"chapter grid step: theta = {c['omega_max_a_s']:.3f} x {c['grid_step_a_s']:.3f} = {c['theta_grid']:.3f}. "
          f"stable below theta = 2, {c['stability_limit_over_grid']:.1f} times the grid step")
    k = summary["canonical"]
    print(f"toy: T_matched = {k['T_matched']:.3f} J, C_V = {k['c_v_site']:.3f} per site ({k['lattice']} table)")
    for start, rows in summary["runs"].items():
        print(f"stored run, start {start}")
        _print(rows)
    if "rerun" in summary:
        r = summary["rerun"]
        print(f"rerun (largest difference from the stored run {r['max_abs_difference_from_stored_run']:.1e})")
        for start, rows in r["runs"].items():
            print(f"start {start}")
            _print(rows)
        print("heating sets in between dt =", r["coarsest_stable_dt"], "and", r["finest_heated_dt"])
    print(json.dumps(summary["range_2_to_5"], indent=1))
