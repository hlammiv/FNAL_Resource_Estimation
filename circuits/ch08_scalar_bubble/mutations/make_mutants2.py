"""The reviewer's 40 mutants plus four that touch the lines added in the fix pass."""
import importlib.util, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("mm", os.path.join(HERE, "make_mutants.py"))
mm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mm)
B = mm.B
mm.M += [
    ("M41", "export", "manifest: first_step_replace carries the unit line twice (step 1 without the first centering layer)", B,
     "            out.append([i, qasm_line(u), qasm_line(f)])", "            out.append([i, qasm_line(u), qasm_line(u)])", 1),
    ("M42", "export", "manifest: the record of the exact assembly is taken from the explicit circuit", B,
     "                **_full_record(exact, to_qasm(exact))),", "                **_full_record(explicit, to_qasm(explicit))),", 1),
    ("M43", "depth walker", "rotation_layers: a measurement does not set the time of its classical bit", B,
     "            cl_free[op[2]] = v", "            cl_free[op[2]] = 0", 1),
    ("M44", "depth walker", "rotation_layers: the cap admits one rotation too many per layer", B,
     "                while load.get(v, 0) >= cap:", "                while load.get(v, 0) > cap:", 1),
]
if __name__ == "__main__":
    if "--check" in sys.argv:
        for mid, cat, desc, rel, old, new, n in mm.M:
            t = open(os.path.join(mm.BASE, rel)).read()
            if t.count(old) != n:
                print("NO MATCH", mid, desc, t.count(old))
        print(len(mm.M), "mutants defined")
    else:
        mm.main()
