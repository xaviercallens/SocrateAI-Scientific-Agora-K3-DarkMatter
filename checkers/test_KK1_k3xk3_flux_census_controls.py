#!/usr/bin/env python3
"""Controls for check_KK1_k3xk3_flux_census.py (standing rule 1: a test that cannot fail is not a test).

Positive anchors first, so a control failing to fail is distinguishable from a broken harness. Then: tampered tables must be
refused or must fail the comparison; the two enumeration methods must agree where the slow one is affordable; pairs excluded by
the perfect-square filter must have no flux by the method that does not use the filter; a strictly larger search box must add
nothing; a smaller tadpole budget must lose the published list.
"""
import importlib.util
import json
import sys
import tempfile
from math import isqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("kk1", HERE / "check_KK1_k3xk3_flux_census.py")
kk1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(kk1)

results = []


def check(name, cond):
    results.append((name, bool(cond)))
    print(("PASS " if cond else "FAIL ") + name)


def refused(fn):
    try:
        fn()
    except kk1.Refuse:
        return True
    return False


def tampered(mutate):
    T = json.loads(kk1.REFS.read_text())
    mutate(T)
    f = tempfile.NamedTemporaryFile("w", suffix=".json", delete=False)
    json.dump(T, f)
    f.close()
    return f.name


A2, SQ = (1, 1, 1), (1, 0, 1)

# ---- positive anchors
res, ok = kk1.run()
check("P0 the checker's verdict is positive on the real inputs", ok)
check("P1 13 pairs at flux 24, 56 (flux, pair) rows in all", res["rows_per_flux"]["24"] == 13 and res["n_flux_pair_rows"] == 56)
check("P2 reduction: (3, -1, 1) and (3, 1, 1) reduce to the same proper class (1, 1, 3)",
      kk1.reduce_form((3, -1, 1)) == kk1.reduce_form((3, 1, 1)) == (1, 1, 3))
check("P3 reduction keeps the two orientations of a non-ambiguous class apart: (2, 1, 3) vs (2, -1, 3)",
      kk1.reduce_form((2, 1, 3)) != kk1.reduce_form((2, -1, 3)) and kk1.conj((2, 1, 3)) == (2, -1, 3))
fl = kk1.fluxes_fast(A2, A2, kk1.G2_MAX)
check("P4 A2 x A2 has fluxes, the smallest with G^2 = 6 (flux 3)", fl and min(g for _n, g in fl) == 6)

# ---- tampered tables
check("T1 an A-K row changed to a pair with non-square det(Q1 Q2) is refused",
      refused(lambda: kk1.load_tables(tampered(lambda T: T["AK_table1"].__setitem__(0, [[4, 0, 2], [2, 1, 2], 0])))))
p = tampered(lambda T: T["AK_table1"].__setitem__(0, [[4, 0, 4], [4, 0, 4], 0]))
check("T2 an A-K row changed to another square-determinant pair is refused (flux-24 block of BKW no longer equals it)",
      refused(lambda: kk1.load_tables(p)))
check("T3 a BKW row deleted is refused (66 rows stated)",
      refused(lambda: kk1.load_tables(tampered(lambda T: T["BKW_table2_be_nonneg"].pop()))))
p = tampered(lambda T: T["BKW_table2_be_nonneg"].__setitem__(-1, [2, [1, 1, 1], [1, 1, 1]]))
r4, ok4 = kk1.run(tables_path=p)
check("T4 a BKW row moved from flux 3 to flux 2 makes the BKW comparison fail", not ok4 and not r4["control_BKW_table2_reproduced"])
p = tampered(lambda T: (T["BKW_table2_be_nonneg"].__setitem__(13, [23, [6, 1, 1], [3, 1, 2]])))
r5, ok5 = kk1.run(tables_path=p)
check("T5 a BKW flux-23 row replaced by a mixed pair [6 1 1] x [3 1 2] makes the comparison fail", not ok5)

# ---- the orientifold (Kummer) column
check("O0 the A-K orientifold column is reproduced; (2,2,2) = 2 x (1,1,1) is Kummer, A2 = (1,1,1) is not",
      res["control_AK_orientifold_column_reproduced"] and kk1.kummer_half((2, 2, 2)) == (1, 1, 1) and kk1.kummer_half(A2) is None)
p = tampered(lambda T: T["AK_table1"].__setitem__(0, [[4, 0, 2], [4, 0, 2], 1]))
check("O1 a ninth tick in the A-K table is refused (8 ticks stated)", refused(lambda: kk1.load_tables(p)))


def swap_ticks(T):
    T["AK_table1"][0][2], T["AK_table1"][1][2] = 1, 0


r7, ok7 = kk1.run(tables_path=tampered(swap_ticks))
check("O2 a tick moved to a non-Kummer row (still 8 ticks) makes the orientifold control fail",
      not ok7 and not r7["control_AK_orientifold_column_reproduced"] and r7["control_AK_table1_reproduced"])

# ---- the two methods, and the perfect-square filter
small = kk1.reduced_forms(3)
agree, nonsquare_empty, n_sq, n_nsq = True, True, 0, 0
for i, q1 in enumerate(small):
    for q2 in small[i:]:
        brute = sorted(kk1.fluxes_brute(q1, q2, kk1.G2_MAX, 4))
        pr = kk1.det(q1) * kk1.det(q2)
        if isqrt(pr) ** 2 == pr:
            n_sq += 1
            agree &= brute == sorted(kk1.fluxes_fast(q1, q2, kk1.G2_MAX))
        else:
            n_nsq += 1
            nonsquare_empty &= brute == []
check(f"M1 method A over the full 4-dim box |N| <= 4 equals method B on all {n_sq} square-determinant pairs with c <= 3", agree and n_sq > 0)
check(f"M2 method A finds no flux on any of the {n_nsq} non-square pairs with c <= 3 (the filter loses nothing there)",
      nonsquare_empty and n_nsq > 0)
check("M3 A2 x <2>+<2> (D = 3, 4) has no flux by brute force", kk1.fluxes_brute(A2, SQ, kk1.G2_MAX, 4) == [])
N0, g0 = fl[0]
bad = ((N0[0][0] + 1, N0[0][1]), N0[1])
check("M4 a genuine flux passes the type condition and a perturbed one does not",
      kk1.type_ok(N0, A2, A2) and not kk1.type_ok(bad, A2, A2))
check("M5 the conjugate-orientation pair is a different problem: a flux of (2,1,3)^2 is not of the right type for (2,1,3) x (2,-1,3)",
      all(not kk1.type_ok(N, (2, 1, 3), (2, -1, 3)) for N, _g in kk1.fluxes_fast((2, 1, 3), (2, 1, 3), kk1.G2_MAX)))

# ---- completeness: a strictly larger box adds nothing; a smaller budget loses the list
base = set(kk1.census())
wide = set(kk1.census(cmax=13))
check("B1 searching c <= 13 instead of c <= 10 adds no (flux, pair) row", wide == base)
check("B2 the bound is not slack by accident: c = 8 forms are needed (searching c <= 7 loses rows)", set(kk1.census(cmax=7)) != base)
r6, ok6 = kk1.run(g2max=46)
check("B3 with the budget lowered to G^2 <= 46 the A-K list is not reproduced", not ok6 and not r6["control_AK_table1_reproduced"])

bad_names = [n for n, okk in results if not okk]
print(f"{len(results) - len(bad_names)}/{len(results)} controls behave as required")
sys.exit(1 if bad_names else 0)
