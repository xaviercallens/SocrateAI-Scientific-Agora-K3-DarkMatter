#!/usr/bin/env python3
"""Controls for check_KK8_intrinsic_minimum_bounds.py (standing rule 1). Window det T <= 120.

Each bound is shown to be sharp (a stronger bound is violated), each hypothesis to be needed, and each closed form to be able
to fail.
"""
import importlib.util
import sys
from fractions import Fraction as Fr
from math import gcd
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("kk8", HERE / "check_KK8_intrinsic_minimum_bounds.py")
kk8 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(kk8)
kk1, kk6 = kk8.kk1, kk8.kk6

results = []


def check(name, cond):
    results.append((name, bool(cond)))
    print(("PASS " if cond else "FAIL ") + name)


W = 120
res, ok = kk8.run(W=W)
check(f"P0 the checker's verdict is positive in the window det T <= {W}", ok)
tab = kk8.dstar_table(W)

# ---- Theorem A is sharp, and its equality set is exactly the two families
check("A1 the bound 4 + 4/det T is attained: D*((1,0,2)) = 9/2 and D*((1,1,1)) = 16/3, D*((1,0,6)) = 25/6",
      tab[(1, 0, 2)][0] == Fr(9, 2) and tab[(1, 1, 1)][0] == Fr(16, 3) and tab[(1, 0, 6)][0] == Fr(25, 6))
check("A2 a stronger bound 4 + 5/det T is violated by the family (so 4/det T cannot be improved)",
      any(v[0] < 4 + Fr(5, kk1.det(T)) for T, v in tab.items() if T != (1, 0, 1)))
check("A3 a lattice outside the two families is strictly above the bound: D*((1,0,3)) = 16/3 > 4 + 4/12",
      tab[(1, 0, 3)][0] == Fr(16, 3) and tab[(1, 0, 3)][0] > 4 + Fr(4, 12))
check("A4 (1,0,1) is the only lattice with D* = 4", [T for T, v in tab.items() if v[0] == 4] == [(1, 0, 1)])

# ---- Theorem B: eps, sharpness, and the lemma's hypothesis
check("B1 eps(N) = 0 iff N is a sum of two COPRIME squares: eps(5) = eps(25) = 0, eps(3) = 1, eps(9) = 1 (9 = 0 + 9 is not coprime)",
      kk8.eps(5) == 0 and kk8.eps(25) == 0 and kk8.eps(3) == 1 and kk8.eps(9) == 1)
check("B2 values used in the brief: eps(8) = 2, eps(19) = 4, eps(23) = 5", kk8.eps(8) == 2 and kk8.eps(19) == 4 and kk8.eps(23) == 5)
sharp = []
for T, v in tab.items():
    a, b, c = T
    for x, y in ((1, 0), (0, 1), (1, 1), (1, -1), (2, 1), (1, 2)):
        N = a * x * x + b * x * y + c * y * y
        e = kk8.eps(N)
        if e > 0 and v[0] == 4 + Fr(e, N):
            sharp.append((T, N, e))
check("B3 Theorem B is attained with eps > 0 on some lattice of the window (so eps cannot be replaced by eps + 1)", len(sharp) > 0)
G = (Fr(1), Fr(0), Fr(1))
P = (Fr(1, 4), Fr(0), Fr(1, 4))
lhs = (G[0] + G[2]) * (G[0] * P[0] + 2 * G[1] * P[1] + G[2] * P[2])
check("B4 the lemma needs det P = 1: for G = 1, P = 1/4 the inequality tr G tr GP >= 2 + tr P fails (1 < 5/2)", lhs < 2 + P[0] + P[2])

# ---- Theorem C / D: the class condition matters
D = 20
check("C1 for a non-principal class the bound of Theorem C need not be attained: D*((2,2,3)) = 6 > 4 S_min^2/D = 5",
      tab[(2, 2, 3)][0] == 6 and Fr(4 * kk8.s_min(D) ** 2, D) == 5 and tab[(1, 0, 5)][0] == 5)
mismatch = []
for T, v in tab.items():
    m = gcd(gcd(T[0], abs(T[1])), T[2])
    Q0 = (T[0] // m, T[1] // m, T[2] // m)
    D0 = kk1.det(Q0)
    if kk8.class_number(D0) == 1:
        continue
    free = min(Fr(4 * kk8.s_min(g1 * g1 * D0) * kk8.s_min((m // g1) ** 2 * D0), m * D0)
               for g1 in range(1, m + 1) if m % g1 == 0 and gcd(g1, m // g1) == 1)
    if free < v[0]:
        mismatch.append(T)
check("D1 Theorem D's formula is WRONG when the class number is not one: the unconstrained minimum is strictly below D* on some lattices",
      len(mismatch) > 0 and (2, 2, 3) in mismatch)
check("D2 the p (1,1,41) family: 2 (1,1,41) has D* formula value 3780/163 and every listed value exceeds 168/sqrt(163)",
      res["D_family_p_times_1_1_41"][0] == [2, "3780/163"]
      and all(Fr(v) ** 2 * 163 > 168 * 168 for _p, v in res["D_family_p_times_1_1_41"]))
check("D3 class-number-one list is what it says: every listed form has a one-element class group",
      all(kk8.class_number(kk1.det(q)) == 1 for q in kk8.CLASS_NUMBER_ONE))

bad = [n for n, okk in results if not okk]
print(f"{len(results) - len(bad)}/{len(results)} controls behave as required")
sys.exit(1 if bad else 0)
