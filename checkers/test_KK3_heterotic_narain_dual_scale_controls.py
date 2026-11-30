#!/usr/bin/env python3
"""Controls for check_KK3_heterotic_narain_dual_scale.py (standing rule 1).

Positive anchors; the orbit minimum checked by brute force (a search that could find something smaller); non-reduced frames give
strictly larger values (so 'minimum' is not vacuous); a wrong dictionary is caught by the paper's own eq. (96); the B-field term
matters; the equality case is tau = rho = i and nothing else among the classes.
"""
import importlib.util
import sys
from fractions import Fraction as Fr
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("kk3", HERE / "check_KK3_heterotic_narain_dual_scale.py")
kk3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(kk3)
kk1 = kk3.kk1

results = []


def check(name, cond):
    results.append((name, bool(cond)))
    print(("PASS " if cond else "FAIL ") + name)


res, ok = kk3.run()
check("P0 the checker's verdict is positive on the real inputs", ok)
check("P1 tau = rho = i gives tr H = 4 exactly (G = 1, B = 0)",
      kk3.trace_generalized_metric(kk3.P(0, Fr(1, 2), 4), kk3.P(0, Fr(1, 2), 4)) == 4)
t = kk3.analyse((1, 1, 1))
check("P2 for T_X = A2 both moduli reduce to omega-type points (Re = 1/2, |z| = 1) and tr H min = 16/3",
      t["trH_orbit_minimum"] == "16/3" and t["tau_at_orbifold_point"] and t["rho_at_orbifold_point"])
t = kk3.analyse((2, 0, 2))
check("P3 for T_X = (2,0,2): tau_H = i, rho_H = 2i (BKW rho_H = c tau_X), tr H = 2 * 5/2 = 5", t["trH_orbit_minimum"] == "5")

# ---- the orbit minimum, by brute force
allmin = True
for q in ((1, 0, 1), (1, 1, 1), (1, 0, 3), (2, 2, 2), (1, 1, 2), (2, 1, 3), (3, 0, 3), (8, 8, 8)):
    tau, rho, _abc, Q = kk3.narain_point(q)
    brute = kk3.orbit_min(tau, 7) * kk3.orbit_min(rho, 7) / Q
    allmin &= brute == Fr(kk3.analyse(q)["trH_orbit_minimum"])
check("M1 a brute-force search of both SL(2,Z) orbits (words of length <= 7) finds exactly the reduced-point value on 8 classes", allmin)
z = kk3.P(Fr(0), Fr(1, 2), 4)
check("M2 a non-reduced frame is strictly worse: d(i + 3) > d(i), and d(-1/(2i)) = d(2i)",
      z.translate(3).d_times_sqrtQ() > z.d_times_sqrtQ()
      and kk3.P(0, 1, 4).invert().d_times_sqrtQ() == kk3.P(0, 1, 4).d_times_sqrtQ())
check("M3 reduce_point undoes a random word: reduce(S T^5 S T^-2 z) = reduce(z) for z = (1 + sqrt(-23))/4",
      kk3.reduce_point(kk3.P(Fr(1, 4), Fr(1, 4), 23).translate(-2).invert().translate(5).invert()).key()
      == kk3.reduce_point(kk3.P(Fr(1, 4), Fr(1, 4), 23)).key())

# ---- the B-field and the dictionary
tau, rho, _abc, Q = kk3.narain_point((1, 1, 1))
noB = kk3.P(0, rho.v, Q)
check("B1 the B-field term matters: dropping Re rho changes tr H for T_X = A2 (so tr G + tr G^-1 alone is not what is computed)",
      kk3.trace_generalized_metric(tau, noB) != kk3.trace_generalized_metric(tau, rho))
check("B2 without B the value is the plain tr G + tr G^-1 and still >= 4", kk3.trace_generalized_metric(tau, noB) >= 4)


def wrong_dictionary(q):
    """rho_H = tau_X instead of c tau_X: must violate BKW eq. (96) (Im rho = sqrt(Q)/2) whenever c > 1."""
    tau, _rho, (a, b, c), Q = kk3.narain_point(q)
    return tau.v ** 2 * Q == Fr(Q, 4)


check("D1 the wrong dictionary rho_H = tau_X fails the paper's eq. (96) for (2,0,2) and passes only when c = 1",
      not wrong_dictionary((2, 0, 2)) and wrong_dictionary((1, 0, 1)))
check("D2 the conversion to BKW's convention puts the larger coefficient first: (1, 0, 3) -> [3, 0, 1]", kk3.bkw((1, 0, 3)) == (3, 0, 1))

# ---- the equality case
vals = {tuple(r["form"]): Fr(r["trH_orbit_minimum"]) for r in res["table"]}
check("E1 exactly one class of the census has tr H = 4, and it is (1, 0, 1)", [f for f, v in vals.items() if v == 4] == [(1, 0, 1)])
check("E2 every other class is strictly above 4, the next value being 9/2", sorted(vals.values())[1] == Fr(9, 2))
check("E3 d(z) = 2 only at z = i among the reduced points met: d(omega) sqrt 3 = 4, i.e. d = 4/sqrt 3 > 2 (16/3 > 4 after squaring)",
      kk3.P(Fr(1, 2), Fr(1, 2), 3).d_times_sqrtQ() == 4)

bad = [n for n, okk in results if not okk]
print(f"{len(results) - len(bad)}/{len(results)} controls behave as required")
sys.exit(1 if bad else 0)
