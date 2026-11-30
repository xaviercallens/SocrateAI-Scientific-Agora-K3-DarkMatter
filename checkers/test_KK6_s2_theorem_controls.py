#!/usr/bin/env python3
"""Controls for check_KK6_s2_theorem.py (standing rule 1). Quick windows.

Each ingredient of the proof is given a way to fail: the finite remainder must be refused when the window is too small; each
hypothesis is shown to be needed (the inequality is FALSE without it); the analytic threshold is shown to be where it is; the
constant is shown to be sharp; and the uniqueness of the maximizer is shown not to be vacuous.
"""
import importlib.util
import sys
from fractions import Fraction as Fr
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("kk6", HERE / "check_KK6_s2_theorem.py")
kk6 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(kk6)
kk1, kk2, kk5 = kk6.kk1, kk6.kk2, kk6.kk5

results = []


def check(name, cond):
    results.append((name, bool(cond)))
    print(("PASS " if cond else "FAIL ") + name)


def refused(fn):
    try:
        fn()
    except kk6.Refuse:
        return True
    return False


res, ok = kk6.run(quick=True)
check("P0 the checker's verdict is positive on its quick windows", ok)
check("P1 the quick window still covers the whole finite remainder D < 256", res["finite_remainder_D_below_256_covered_exhaustively"])

# ---- the finite remainder is part of the proof
check("F1 a window that stops before D = 255 is refused (the analytic argument starts at D = 256)", refused(lambda: kk6.check_prim(200)))
D, al = 12, 2
gg = (Fr(5 * al, 4) + Fr(D, 4 * al)) ** 2
check("F2 the Case 2 inequality is FALSE at D = 12, alpha = beta = 2 (16 > sqrt(12) * 4): small D needs the exhaustive check",
      gg * gg > Fr(D * (D + 4) ** 2, 16))
lo, hi = Fr(1732, 1000), Fr(17321, 10000)
q15_upper = 225 * (Fr(1, 8) - Fr(5, 32) / hi) - Fr(25 * 15, 48) - (Fr(5, 8) * lo - 1)
check("F3 the closing polynomial is negative at x = 15 (so the threshold x >= 16, D >= 256, cannot be lowered with this bound)",
      q15_upper < 0)

# ---- hypotheses are needed
_n, _eq, viol = kk6.check_LA(300, require_hypothesis=False)
check("H1 Lemma A is FALSE without the hypothesis A_abar <= A_a (violations exist, e.g. a principal and abar not)", viol > 0)
D = 23
forms = kk6.prim_forms(D)
a = (2, 1, 3)
inv = kk6.product_class(a, kk1.conj(a))
check("H2 L2 can be strict: for a = (2,1,3), the class a * a^-1 is principal, minimum 1 < 2 * 2", inv == (1, 1, 6) and inv[0] < a[0] * a[0])
sq = kk6.product_class(a, a)
check("H3 PRIM is strict for non-principal factors: at D = 23, a = b = (2,1,3): S(a)^2 = 25 < S(a^2) S(P) = 5 * 7",
      kk6.S(a) ** 2 == 25 and kk6.S(sq) * kk6.S(kk6.principal(D)) == 35)
check("H4 the reverse inequality of PRIM is false (same case): 25 >= 35 does not hold", not kk6.S(a) ** 2 >= kk6.S(sq) * kk6.S(kk6.principal(D)))

# ---- sharpness of the constant
D = 5999
a = (2, 1, (D + 1) // 8)
sq = kk6.product_class(a, a)
ratio = Fr(kk6.S(a) ** 2, kk6.S(sq) * kk6.S(kk6.principal(D)))
check("S1 the constant cannot be lowered to 0.99: at D = 5999 the family has ratio 565504/568879 > 0.99, with both classes non-principal",
      ratio == Fr(565504, 568879) and ratio > Fr(99, 100) and a != kk6.principal(D))
check("S2 the family ratio stays strictly below 1 (no equality without a principal factor)", ratio < 1)

# ---- uniqueness of the maximizer is not vacuous
pts = kk5.all_points(40)
vals = sorted(v[2] for v in pts[(3, 0, 3)].values())
bound = kk6.S((1, 0, 1)) * kk6.S(kk6.principal(36))
check("U1 on T = (3,0,3) there are two points; one is strictly below the bound S(Q0) S(P) = 2 * 10 = 20 and one attains it",
      vals == [14, 20] and bound == 20)
check("U2 the maximizer is the standard pair {(1,0,1), (1,0,9)} and not the other one",
      [p for p, v in pts[(3, 0, 3)].items() if v[2] == 20] == [kk1.pair_key((1, 0, 1), (1, 0, 9))])

# ---- Lemma B has a real case distinction
# (first version compared a quantity with itself for the equality case -- a test that could not fail; rewritten)
x, g1, g2 = 23, 2, 3
gap16 = 16 * (kk6.S(kk6.principal(x)) * kk6.S(kk6.principal(g1 * g1 * g2 * g2 * x))
              - kk6.S(kk6.principal(g1 * g1 * x)) * kk6.S(kk6.principal(g2 * g2 * x)))
check("B1 Lemma B, mixed-parity case (x odd, g1 even, g2 odd): the gap is exactly x (5 g1^2 - 4)(g2^2 - 1)/16, here 2944/16 = 184",
      gap16 == x * (5 * g1 * g1 - 4) * (g2 * g2 - 1) == 2944)
x, g1, g2 = 24, 2, 3
gap16 = 16 * (kk6.S(kk6.principal(x)) * kk6.S(kk6.principal(g1 * g1 * g2 * g2 * x))
              - kk6.S(kk6.principal(g1 * g1 * x)) * kk6.S(kk6.principal(g2 * g2 * x)))
check("B2 Lemma B, x even: the gap is 4 x (g1^2 - 1)(g2^2 - 1)/16, a different formula from the mixed-parity case",
      gap16 == 4 * x * (g1 * g1 - 1) * (g2 * g2 - 1) != x * (5 * g1 * g1 - 4) * (g2 * g2 - 1))

bad = [n for n, okk in results if not okk]
print(f"{len(results) - len(bad)}/{len(results)} controls behave as required")
sys.exit(1 if bad else 0)
