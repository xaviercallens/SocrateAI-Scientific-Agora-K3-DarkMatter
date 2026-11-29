#!/usr/bin/env python3
"""Controls for check_KK5_dual_scale_range_scan.py (standing rule 1). Run in a smaller window (det T <= 90) to stay fast.

The three statements are each given a way to fail: S1 against a quantity that is NOT constant on a lattice; S2 against the
opposite claim (standard = minimum), which must be false; S3 against a neighbouring family that must give another lattice, and
against a tampered value.
"""
import importlib.util
import sys
from fractions import Fraction as Fr
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("kk5", HERE / "check_KK5_dual_scale_range_scan.py")
kk5 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(kk5)
kk1, kk2, kk3, kk4 = kk5.kk1, kk5.kk2, kk5.kk3, kk5.kk4

results = []


def check(name, cond):
    results.append((name, bool(cond)))
    print(("PASS " if cond else "FAIL ") + name)


W = 90
res, ok = kk5.run(W=W)
check(f"P0 the checker's verdict is positive in the window det T <= {W}", ok)
pts = kk5.all_points(W)
check("P1 the scan contains WP-KK4's lattice (3,0,3) with exactly its two points and values 14/3, 20/3",
      sorted(v[0] for v in pts[(3, 0, 3)].values()) == [Fr(14, 3), Fr(20, 3)])
check("P2 every reduced form with det <= W occurs as the lattice of some Narain point (Shioda-Mitani surjectivity, observed)",
      {min(q, kk1.conj(q)) for q in kk1.reduced_forms(W) if kk1.det(q) <= W} == set(pts))

# ---- S1 could fail: f1 f2 |d_K| is constant on a lattice, but f1 alone is not
multi = {T: p for T, p in pts.items() if len(p) > 1}
f1_values = {kk2.field_of(kk1.det(pair[0]))[1] for pair in pts[(3, 0, 3)]} | {kk2.field_of(kk1.det(pair[1]))[1] for pair in pts[(3, 0, 3)]}
check("S1a the conductors themselves vary on (3,0,3) (so constancy of f1 f2 |d_K| is not vacuous)", len(f1_values) > 1)
check("S1b S1 S2 is NOT constant on lattices with several points (so tr H really varies)",
      all(len({v[2] for v in p.values()}) > 1 for p in multi.values()))

# ---- S2 could fail: the opposite claim is false
std_is_min = [T for T, p in multi.items() if kk5.standard_value(T) == min(v[0] for v in p.values())]
check("S2a 'the standard product is the MINIMUM' is false on every lattice with several distinct values",
      all(len({v[0] for v in pts[T].values()}) == 1 for T in std_is_min))
check("S2b the standard value is the closed form of WP-KK3 and is one of the points, e.g. 20/3 on (3,0,3)",
      kk5.standard_value((3, 0, 3)) == Fr(20, 3))

# ---- S3 could fail
check("S3a the family identity is an identity: k = 1..40 all give 4 + 1/(k(k+1))",
      all(Fr(r["trH"]) == 4 + Fr(1, r["k"] * (r["k"] + 1)) for r in kk5.family()))
# (first version of this control used [k, 0, k+2]; every diagonal form [A, 0, C] is ambiguous, so it could not fail -- rewritten)
check("S3b the lattice identification can fail: for a class that is not of order 2, E x E does not have the principal lattice "
      "([2,1,3], disc -23: T(E x E) is not (1,1,6)), while for [2,0,3] it is (1,0,6)",
      kk2.transcendental_form((2, 1, 3), (2, 1, 3), 23) != (1, 1, 6) and kk2.transcendental_form((2, 0, 3), (2, 0, 3), 6) == (1, 0, 6))
check("S3c the excess over 4 is strictly positive for every k: no member of the family saturates",
      all(Fr(r["excess_over_4"]) > 0 for r in kk5.family()))
check("S3d in the window the family value IS the intrinsic minimum of its lattice (k = 1..4: det 8, 24, 48, 80)",
      all(min(v[0] for v in pts[(1, 0, k * (k + 1))].values()) == 4 + Fr(1, k * (k + 1)) for k in range(1, 5)))

# ---- equality
check("E1 the only lattice of the window with a point at tr H = 4 is (1, 0, 1)", res["lattices_saturating_the_bound"] == [[1, 0, 1]])

bad = [n for n, okk in results if not okk]
print(f"{len(results) - len(bad)}/{len(results)} controls behave as required")
sys.exit(1 if bad else 0)
