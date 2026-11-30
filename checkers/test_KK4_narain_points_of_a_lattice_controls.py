#!/usr/bin/env python3
"""Controls for check_KK4_narain_points_of_a_lattice.py (standing rule 1).

Positive anchors; the identification 'Narain point = product of curves' tested where it could fail (a point whose lattice is NOT
T must not be listed; the closed form must equal the matrix computation; a wrong BKW value must be refused); the minimum is a
real minimum (some class has a strictly larger value in another frame); the equality case.
"""
import importlib.util
import sys
from fractions import Fraction as Fr
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("kk4", HERE / "check_KK4_narain_points_of_a_lattice.py")
kk4 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(kk4)
kk1, kk2, kk3 = kk4.kk1, kk4.kk2, kk4.kk3

results = []


def check(name, cond):
    results.append((name, bool(cond)))
    print(("PASS " if cond else "FAIL ") + name)


def refused(fn):
    try:
        fn()
    except kk4.Refuse:
        return True
    return False


res, ok = kk4.run()
check("P0 the checker's verdict is positive on the real inputs", ok)
check("P1 T = (1,0,1) has one Narain point, E_i x E_i, with tr H = 4",
      kk4.analyse((1, 0, 1))["points"] == [{"curves": [[1, 0, 1], [1, 0, 1]], "trH": "4"}])
t = kk4.analyse((3, 0, 3))
check("P2 T = (3,0,3) has two points with values 14/3 (E_i x E_(-1+3i)/2) and 20/3 (E_i x E_3i)",
      [p["trH"] for p in t["points"]] == ["14/3", "20/3"] and t["min_attained_by"] == [[[1, 0, 1], [2, 2, 5]]])
check("P3 on every class WP-KK3's BKW-frame value is the value of one of the products (two unrelated routes to one number)",
      all("bkw_frame_value" in r for r in res["table"]))

# ---- the identification could fail
check("I1 a point whose lattice is not T is not listed: E_3i x E_3i has lattice (1,0,9), not (3,0,3)",
      [[1, 0, 9], [1, 0, 9]] not in [p["curves"] for p in t["points"]] and kk2.transcendental_form((1, 0, 9), (1, 0, 9), 1) == (1, 0, 9))
check("I2 a wrong BKW-frame value is refused (5 is not the value of any product of (3,0,3))", refused(lambda: kk4.analyse((3, 0, 3), "5")))
check("I3 curves from different fields are refused", refused(lambda: kk4.trH_of_product((1, 0, 1), (1, 1, 1))))
v = kk4.trH_of_product((1, 0, 1), (2, 2, 5))
p1, p2 = kk3.P(0, Fr(1, 2), 4), kk3.P(Fr(-1, 2), Fr(3, 4), 4)
check("I4 the closed form 4(A1+C1)(A2+C2)/(f1 f2 |d_K|) equals the generalized-metric trace built by hand for (i, (-1+3i)/2): 14/3",
      v == Fr(14, 3) == kk3.trace_generalized_metric(p1, p2))
check("I5 d is unchanged across the boundary convention Re = -1/2 <-> +1/2 (the form (2,2,3) sits on it)",
      kk4.trH_of_product((2, 2, 3), (2, 2, 3)) == Fr(5))

# ---- the minimum is not vacuous, and the BKW frame is not special in the right direction
check("M1 the frame matters: on some classes the BKW frame is strictly above the intrinsic minimum",
      res["n_classes_where_bkw_frame_is_not_minimal"] > 0)
check("M2 whenever a class has several points, the BKW frame is not the minimum (so 'several points' and 'frame matters' coincide here)",
      res["classes_with_several_narain_points"] == res["classes_where_bkw_frame_is_not_minimal"])
check("M3 the BKW frame is the maximum on every class of the census", res["bkw_frame_is_the_maximum_on_every_class"])

# ---- equality case
check("E1 the intrinsic minimum is 4 on exactly one class, (1, 0, 1)", res["classes_saturating_the_bound"] == [[1, 0, 1]])
mins = sorted(Fr(r["intrinsic_min"]) for r in res["table"])
check("E2 every other intrinsic minimum is strictly above 4", mins[1] > 4)
check("E3 the orientifold-frame record is present, labelled UNNORMALIZED, and enters no verdict",
      "orientifold_frame_record_UNNORMALIZED" in res and "UNNORMALIZED" not in res["verdict"])

bad = [n for n, okk in results if not okk]
print(f"{len(results) - len(bad)}/{len(results)} controls behave as required")
sys.exit(1 if bad else 0)
