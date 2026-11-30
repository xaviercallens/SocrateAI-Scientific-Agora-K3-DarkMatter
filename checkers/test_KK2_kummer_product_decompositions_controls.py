#!/usr/bin/env python3
"""Controls for check_KK2_kummer_product_decompositions.py (standing rule 1).

Positive anchors, then: lattices that must NOT match; products that must NOT be isomorphic; curves from different fields must be
refused; a four times larger discriminant window must add no decomposition; the explicit isomorphism must be a genuine one
(checked here by re-multiplying, independently of the search).
"""
import importlib.util
import sys
from fractions import Fraction as Fr
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("kk2", HERE / "check_KK2_kummer_product_decompositions.py")
kk2 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(kk2)
kk1 = kk2.kk1

results = []


def check(name, cond):
    results.append((name, bool(cond)))
    print(("PASS " if cond else "FAIL ") + name)


def refused(fn):
    try:
        fn()
    except kk2.Refuse:
        return True
    return False


Ei, E3i, Eodd, Ew = (1, 0, 1), (1, 0, 9), (2, 2, 5), (1, 1, 1)

# ---- positive anchors
res, ok = kk2.run()
check("P0 the checker's verdict is positive on the real inputs", ok)
check("P1 T(E_i x E_i) = (1, 0, 1) and T(E_omega x E_omega) = (1, 1, 1): the norm forms",
      kk2.transcendental_form(Ei, Ei, 1) == (1, 0, 1) and kk2.transcendental_form(Ew, Ew, 3) == (1, 1, 1))
check("P2 both factorizations printed by A-K for (6, 6, 6) are found", res["control_AK_example_reproduced"])
check("P3 T(E_i x E_3i) = T(E_i x E_(-1+3i)/2) = (3, 0, 3)",
      kk2.transcendental_form(Ei, E3i, 1) == kk2.transcendental_form(Ei, Eodd, 1) == (3, 0, 3))

# ---- lattices that must not match
check("N1 T(E_3i x E_3i) is not (3, 0, 3) (it is the norm form of Z[3i])", kk2.transcendental_form(E3i, E3i, 1) == (1, 0, 9))
check("N2 E_3i and E_(-1+3i)/2 are different curves (distinct reduced classes of discriminant -36)",
      kk1.reduce_form(E3i) != kk1.reduce_form(Eodd) and kk1.det(E3i) == kk1.det(Eodd) == 36)
check("N3 curves from different fields are refused", refused(lambda: kk2.transcendental_form(Ei, Ew, 1)))
check("N4 the wedge pairing is the hyperbolic one: e13.e24 = -1, e12.e34 = 1, e14.e23 = 1",
      kk2.wedge([0, 1, 0, 0, 0, 0], [0, 0, 0, 0, 1, 0]) == -1 and kk2.wedge([1, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 1]) == 1
      and kk2.wedge([0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0]) == 1)

# ---- explicit isomorphisms
M = kk2.find_isomorphism((Ei, E3i), (Ei, Eodd), 1)
check("I1 an explicit isomorphism E_i x E_3i -> E_i x E_(-1+3i)/2 is found", M is not None)
BOX = dict(dens=(1, 2), R=2)          # the box in which I1's matrix lies; the negatives are searched in the same box
check("I1b the isomorphism of I1 is found already in the small box", kk2.find_isomorphism((Ei, E3i), (Ei, Eodd), 1, **BOX) is not None)
check("I2 no isomorphism E_i x E_3i -> E_i x E_i in that box", kk2.find_isomorphism((Ei, E3i), (Ei, Ei), 1, **BOX) is None)
check("I3 no isomorphism E_i x E_3i -> E_3i x E_3i in that box", kk2.find_isomorphism((Ei, E3i), (E3i, E3i), 1, **BOX) is None)
# independent verification of one hand-checkable matrix: M = [[-1-i, -1], [-(3+3i)/2, -1]], det = -(1+i)/2, N(det) = 1/2
i_ = (Fr(0), Fr(1))
a, b, c, d = (Fr(-1), Fr(-1)), (Fr(-1), Fr(0)), (Fr(-3, 2), Fr(-3, 2)), (Fr(-1), Fr(0))
t_odd = kk2.tau(Eodd, 1)
gens1 = [((Fr(1), Fr(0)), None), (i_, None)]
img_ok = all(kk2.in_lattice(kk2.mul(a, g, 1), i_) and kk2.in_lattice(kk2.mul(c, g, 1), t_odd) for g, _ in gens1) and \
    all(kk2.in_lattice(kk2.mul(b, g, 1), i_) and kk2.in_lattice(kk2.mul(d, g, 1), t_odd) for g in ((Fr(1), Fr(0)), kk2.tau(E3i, 1)))
ad, bc = kk2.mul(a, d, 1), kk2.mul(b, c, 1)
dt = (ad[0] - bc[0], ad[1] - bc[1])
check("I4 the matrix [[-1-i, -1], [-(3+3i)/2, -1]] maps the lattice of E_i x E_3i into that of E_i x E_(-1+3i)/2 with N(det) = 1/2 "
      "= ratio of covolumes (index 1)", img_ok and dt[0] ** 2 + dt[1] ** 2 == Fr(1, 2))

# ---- second method: the degree form on Hom(conj E1, E2)
tot = agree = plain_differs = 0
for n, W in ((1, 144), (3, 147), (2, 72), (7, 112), (11, 99), (5, 80), (23, 92)):
    forms = kk2.curve_forms(n, W)
    for k, q1 in enumerate(forms):
        for q2 in forms[k:]:
            T = kk2.transcendental_form(q1, q2, n)
            tot += 1
            agree += kk2.same_up_to_orientation(T, kk2.hom_degree_form(kk1.conj(q1), q2, n))
            plain_differs += not kk2.same_up_to_orientation(T, kk2.hom_degree_form(q1, q2, n))
check(f"H1 T(E1 x E2) equals the degree form on Hom(conj E1, E2) on all {tot} pairs of seven fields (two unrelated computations)",
      agree == tot and tot > 200)
check(f"H2 the control can fail: without the conjugation, Hom(E1, E2) gives a different class on {plain_differs} of those pairs",
      plain_differs > 0)
check("H3 a concrete instance of H2: T(E x E) for E = [4, -2, 7] (disc -108) is not the principal form, while End(E) is",
      kk2.transcendental_form((4, -2, 7), (4, -2, 7), 3) != (1, 0, 27) and kk2.hom_degree_form((4, -2, 7), (4, -2, 7), 3) == (1, 0, 27))

# ---- the discriminant window
for R in ((3, 0, 3), (2, 2, 2), (6, 6, 6)):
    d1, _ = kk2.decompositions(R, 1)
    d4, _ = kk2.decompositions(R, 4)
    check(f"W a four times larger discriminant window adds no decomposition of {R}", d1 == d4)
check("W2 the identity det T = lcm(f1, f2)^2 |d_K| is asserted on every pair: a run over the wide window of (6, 6, 6) did not refuse",
      not refused(lambda: kk2.decompositions((6, 6, 6), 4)))

bad = [n for n, okk in results if not okk]
print(f"{len(results) - len(bad)}/{len(results)} controls behave as required")
sys.exit(1 if bad else 0)
