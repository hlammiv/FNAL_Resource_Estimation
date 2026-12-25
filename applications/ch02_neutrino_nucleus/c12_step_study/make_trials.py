"""Trial states for wmc.cpp, written as raw float64 files in a scratch folder (not stored in the repository).

c12ref  the reference determinant of ../c12_target_study (reference_orbitals_A12.npy) with its 48 cubic images, as in fnrun.py
c12b1   the lowest determinant of ../c12_target_study/B12.npz with its images, a second set of nodes
be8b1   the lowest determinant of ../c12_target_study/B8.npz with its images
he4     one orbital exp(-kappa d) for all four nucleons, kappa from the environment KAPPA (default 1.5, near the variational minimum on 6^3 and 8^3), any L
Usage: make_trials.py outdir [L for he4]
"""
import itertools
import os
import sys
import numpy as np
import model as md
TS = os.path.join(md.HERE, "..", "c12_target_study")


def images(x, L=8):
    """Cubic images of the orbitals x (n, L^3). Images with equal density are the same determinant: one copy, weight = multiplicity."""
    s = md.sites(L); grp = {}
    for p in itertools.permutations(range(3)):
        for g in itertools.product((1, -1), repeat=3):
            o = np.ravel_multi_index(((s[:, p] * np.array(g)) % L).T, (L,) * 3); y = x[:, o]
            grp.setdefault(np.round((y ** 2).sum(0), 6).tobytes(), []).append(y)
    orb = np.array([q[0] for q in grp.values()]); co = np.array([float(len(q)) for q in grp.values()])
    return orb, co / co.max()


def write(out, tag, orb, co):
    orb.tofile(os.path.join(out, tag + ".orb")); co.tofile(os.path.join(out, tag + ".coef"))
    return dict(n=orb.shape[1], K=len(orb), orb=os.path.join(out, tag + ".orb"), coef=os.path.join(out, tag + ".coef"))


def lowest(f):
    z = np.load(f); e = np.diag(z["H"]) / np.diag(z["S"]); return z["D"][int(np.argmin(e))]


def main(out, L4=8):
    os.makedirs(out, exist_ok=True); t = {}
    t["c12ref"] = write(out, "c12ref", *images(np.load(os.path.join(TS, "reference_orbitals_A12.npy")).reshape(3, -1)))
    t["c12b1"] = write(out, "c12b1", *images(lowest(os.path.join(TS, "B12.npz"))))
    if os.path.exists(os.path.join(TS, "B8.npz")):
        t["be8b1"] = write(out, "be8b1", *images(lowest(os.path.join(TS, "B8.npz"))))
    x = md.sites(L4); d = np.sqrt((np.minimum(x, L4 - x) ** 2).sum(1)); phi = np.exp(-float(os.environ.get("KAPPA", 1.5)) * d)
    t[f"he4_L{L4}"] = write(out, f"he4_L{L4}", (phi / np.linalg.norm(phi))[None, None], np.ones(1))
    return t


if __name__ == "__main__":
    print(main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 8))
