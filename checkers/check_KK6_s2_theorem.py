#!/usr/bin/env python3
"""check_KK6_s2_theorem.py -- WP-KK6 (under D36', 2026-11-29): THEOREM S2 -- among the Narain points of a lattice T (products of
CM curves with T(E1 x E2) = T), the Shioda-Mitani standard product is the unique maximizer of tr H.

The proof is written out in briefs/WP_KK6_S2_THEOREM_2026_11_29.md. This checker does three things, all in exact arithmetic and
with an implementation INDEPENDENT of the provers' (product classes are computed from period lattices, not by Dirichlet
composition):

  (1) the FINITE REMAINDER of the proof: the primitive statement for every discriminant with D < 256 (the analytic argument
      covers D >= 256), by exhaustive enumeration -- this is a part of the proof, not a sanity check;
  (2) every lemma and every inequality the proof uses, tested as stated on a window (a guard against an algebra slip);
  (3) the theorem itself on all lattices with det T <= W_FULL, including uniqueness of the maximizer and the shape of the
      admissible set (the Tier L input of the theorem).

Notation. A form (A, B, C) is A x^2 + B x y + C y^2, D = 4AC - B^2 > 0, reduced: |B| <= A <= C. S = A + C of the reduced form.
P_D = the principal form of determinant D. f(t) = t + D/(4t), g(t) = 5t/4 + D/(4t).

  L1  reduced forms: 4A^2 + D <= 4AS <= 5A^2 + D;  3A^2 <= D;  S^2 >= D;  A = 1 iff the form is principal;  4 S(P_D) = 4 + D + beta.
  L2  the least value of a product class is at most the product of the least values: A_{ab} <= A_a A_b.
  PRIM  S(a) S(b) <= S(ab) S(P), with equality iff a = P or b = P.            [analytic for D >= 256; exhaustive for D < 256]
        Case 1 (alpha beta <= sqrt(D)/2):  g(alpha) g(beta) <  f(alpha beta) (D + 4)/4       for alpha, beta >= 2
        Case 2 (alpha beta >  sqrt(D)/2):  g(alpha) g(beta) <  sqrt(D) (D + 4)/4            for D >= 256, 2 <= alpha, beta <= sqrt(D/3)
        closing inequality of Case 2: q(x) = x^2 (1/8 - 5/(32 sqrt 3)) - 25 x/48 - (5 sqrt 3/8 - 1) > 0 for x >= 16
  LA  for g >= 2, a reduced primitive of determinant g^2 D, abar reduced primitive of determinant D, A_abar <= A_a:
        S(a) S(P_D) <= S(abar) S(P_{g^2 D}), with equality iff A_a = A_abar = 1.
  LB  for coprime g1, g2:  S(P_{g1^2 x}) S(P_{g2^2 x}) <= S(P_x) S(P_{(g1 g2)^2 x}), with equality iff g1 = 1 or g2 = 1.
  S2  for T = m Q0: every point has conductors f0 g1, f0 g2 with g1 g2 = m, gcd(g1, g2) = 1 (Tier L description, confirmed), and
        S1 S2 <= S(Q0) S(P_{m^2 D0}), with equality exactly at the standard point {Q0, P_{m^2 D0}}.
  SHARP for D = 15 mod 16, a = b = (2, 1, (D+1)/8): ratio = (D + 17)^2 / ((D + 65)(D + 5)) < 1, tending to 1.

Usage: python3 checkers/check_KK6_s2_theorem.py [--emit] [--quick]
Controls: checkers/test_KK6_s2_theorem_controls.py
Generated-by: Claude (Fable 5.2), Stream 2, 2026-11-29 | Verified-by: controls; proof refereed separately | Reviewed-by: N
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import sys
from fractions import Fraction as Fr
from math import gcd, isqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
OUT = REPO / "data" / "certificates" / "KK6_S2_THEOREM.json"

_spec = importlib.util.spec_from_file_location("kk5", HERE / "check_KK5_dual_scale_range_scan.py")
kk5 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(kk5)
kk1, kk2 = kk5.kk1, kk5.kk2
Refuse = kk1.Refuse

ANALYTIC_FROM = 256            # the analytic argument of PRIM covers D >= 256
W = {"prim": 400, "l1": 6000, "cases": 3000, "la": 2500, "lb_x": 400, "lb_g": 12, "full": 200, "sharp": 6000}
W_QUICK = {"prim": 260, "l1": 1500, "cases": 800, "la": 700, "lb_x": 120, "lb_g": 8, "full": 100, "sharp": 1500}


def S(q):
    return q[0] + q[2]


def is_disc(D):
    return D > 0 and D % 4 in (0, 3)


def principal(D):
    if not is_disc(D):
        raise Refuse(f"{D} is not a determinant of an even form")
    return (1, 0, D // 4) if D % 4 == 0 else (1, 1, (D + 1) // 4)


def prim_forms(D):
    """reduced primitive forms of determinant D, both orientations."""
    out = []
    a = 1
    while 3 * a * a <= D:
        for b in range(-a + 1, a + 1):
            if (D + b * b) % (4 * a):
                continue
            c = (D + b * b) // (4 * a)
            if c < a or (a == c and b < 0) or gcd(gcd(a, b), c) != 1:
                continue
            out.append((a, b, c))
        a += 1
    return out


def product_class(q1, q2):
    """the class [q1][q2] up to orientation, from the period lattice of E1 x E2 (primitive forms of one determinant)."""
    D = kk1.det(q1)
    T = kk2.transcendental_form(q1, q2, kk2.squarefree_part(D))
    if kk1.det(T) != D or gcd(gcd(T[0], T[1]), T[2]) != 1:
        raise Refuse(f"product of {q1}, {q2} is not a primitive form of determinant {D}: {T}")
    return T


# ---------------------------------------------------------------- L1
def check_L1(wmax):
    n = 0
    for D in range(3, wmax + 1):
        if not is_disc(D):
            continue
        P = principal(D)
        if 4 * S(P) != 4 + D + (D % 2):
            raise Refuse(f"S(P) formula fails at D = {D}")
        for (A, B, C) in prim_forms(D):
            s = A + C
            if not (4 * A * A + D <= 4 * A * s <= 5 * A * A + D and 3 * A * A <= D and s * s >= D):
                raise Refuse(f"L1 bound fails on {(A, B, C)}")
            if (A == 1) != ((A, B, C) == P):
                raise Refuse(f"L1(e) fails on {(A, B, C)}")
            n += 1
    return n


# ---------------------------------------------------------------- PRIM (exhaustive) and L2
def check_prim(wmax):
    if wmax < ANALYTIC_FROM - 1:
        raise Refuse("the exhaustive window does not cover the finite remainder D < 256")
    pairs = eq_nonprincipal = 0
    tightest = (Fr(0), None)
    for D in range(3, wmax + 1):
        if not is_disc(D):
            continue
        forms = prim_forms(D)
        P = principal(D)
        sp = S(P)
        for i, a in enumerate(forms):
            for b in forms[i:]:
                c = product_class(a, b)
                pairs += 1
                if c[0] > a[0] * b[0]:
                    raise Refuse(f"L2 fails: min of [{a}][{b}] = {c[0]} > {a[0] * b[0]}")
                lhs, rhs = S(a) * S(b), S(c) * sp
                if lhs > rhs:
                    raise Refuse(f"PRIM VIOLATED at D = {D}: a = {a}, b = {b}, ab = {c}: {lhs} > {rhs}")
                trivial = a == P or b == P
                if (lhs == rhs) != trivial:
                    if lhs == rhs:
                        eq_nonprincipal += 1
                    else:
                        raise Refuse(f"equality expected with a principal factor at {a}, {b}")
                if not trivial and Fr(lhs, rhs) > tightest[0]:
                    tightest = (Fr(lhs, rhs), (D, a, b, c))
    if eq_nonprincipal:
        raise Refuse(f"{eq_nonprincipal} equalities with both classes non-principal")
    return pairs, tightest


# ---------------------------------------------------------------- the two case inequalities, as used in the proof
def check_cases(wmax):
    n1 = n2 = 0
    for D in range(12, wmax + 1):
        if not is_disc(D):
            continue
        top = isqrt(D // 3)
        while 3 * (top + 1) ** 2 <= D:
            top += 1
        for al in range(2, top + 1):
            for be in range(al, top + 1):
                gg = (Fr(5 * al, 4) + Fr(D, 4 * al)) * (Fr(5 * be, 4) + Fr(D, 4 * be))
                ab = al * be
                if 4 * ab * ab <= D:                       # Case 1
                    if not gg < (ab + Fr(D, 4 * ab)) * Fr(D + 4, 4):
                        raise Refuse(f"Case 1 inequality fails at D = {D}, alpha = {al}, beta = {be}")
                    n1 += 1
                elif D >= ANALYTIC_FROM:                   # Case 2: compare squares, sqrt(D) (D+4)/4
                    if not gg * gg < Fr(D * (D + 4) ** 2, 16):
                        raise Refuse(f"Case 2 inequality fails at D = {D}, alpha = {al}, beta = {be}")
                    n2 += 1
    # closing inequality of Case 2 with rational bounds on sqrt 3
    lo, hi = Fr(1732, 1000), Fr(17321, 10000)
    if not (lo * lo < 3 < hi * hi):
        raise Refuse("bad bounds on sqrt 3")
    lead = Fr(1, 8) - Fr(5, 32) / lo            # lower bound of 1/8 - 5/(32 sqrt 3)
    const = Fr(5, 8) * hi - 1                   # upper bound of 5 sqrt 3/8 - 1
    q16 = 256 * lead - Fr(25 * 16, 48) - const
    increasing_from_16 = 2 * 16 * lead - Fr(25, 48) > 0
    if not (q16 > 0 and increasing_from_16 and lead > 0):
        raise Refuse("closing inequality q(16) > 0 / monotonicity fails")
    return n1, n2, str(q16)


# ---------------------------------------------------------------- LA, LB
def check_LA(wmax, require_hypothesis=True):
    n = eq = viol = 0
    g = 2
    while 3 * g * g <= wmax:
        for D in range(3, wmax // (g * g) + 1):
            if not is_disc(D):
                continue
            small, big = prim_forms(D), prim_forms(g * g * D)
            X, Y = S(principal(D)), S(principal(g * g * D))
            for abar in small:
                for a in big:
                    if require_hypothesis and abar[0] > a[0]:
                        continue
                    n += 1
                    lhs, rhs = S(a) * X, S(abar) * Y
                    if lhs > rhs:
                        viol += 1
                        if require_hypothesis:
                            raise Refuse(f"LA VIOLATED: g = {g}, D = {D}, a = {a}, abar = {abar}")
                    if lhs == rhs:
                        eq += 1
                        if not (a[0] == 1 and abar[0] == 1):
                            raise Refuse(f"LA equality without A = Abar = 1: g = {g}, D = {D}, a = {a}, abar = {abar}")
                    elif require_hypothesis and a[0] == 1 and abar[0] == 1:
                        raise Refuse(f"LA strict with A = Abar = 1: g = {g}, D = {D}")
        g += 1
    return n, eq, viol


def check_LB(xmax, gmax):
    n = 0
    for x in range(3, xmax + 1):
        if not is_disc(x):
            continue
        sx = S(principal(x))
        for g1 in range(1, gmax + 1):
            for g2 in range(g1, gmax + 1):
                if gcd(g1, g2) != 1:
                    continue
                lhs = S(principal(g1 * g1 * x)) * S(principal(g2 * g2 * x))
                rhs = sx * S(principal(g1 * g1 * g2 * g2 * x))
                if lhs > rhs or ((lhs == rhs) != (g1 == 1 or g2 == 1)):
                    raise Refuse(f"LB fails at x = {x}, g = ({g1}, {g2})")
                n += 1
    return n


# ---------------------------------------------------------------- the theorem on all lattices of a window
def check_full(wmax):
    pts = kk5.all_points(wmax)
    n_lat = n_pts = n_nonprim = 0
    for T, p in sorted(pts.items(), key=lambda kv: (kk1.det(kv[0]), kv[0])):
        m = gcd(gcd(T[0], T[1]), T[2])
        Q0 = (T[0] // m, T[1] // m, T[2] // m)
        D0 = kk1.det(Q0)
        f0 = kk2.field_of(D0)[1]
        Pm = principal(m * m * D0)
        bound = S(Q0) * S(Pm)
        std_key = kk1.pair_key(Q0, Pm)
        if std_key not in p:
            raise Refuse(f"the standard point {std_key} is not a point of {T}")
        at_max = []
        for pair, (_trh, _den, s1s2) in p.items():
            f1, f2 = kk2.field_of(kk1.det(pair[0]))[1], kk2.field_of(kk1.det(pair[1]))[1]
            if gcd(f1, f2) != f0 or f1 * f2 != m * f0 * f0 or gcd(f1 // f0, f2 // f0) != 1:
                raise Refuse(f"admissible-set description fails on {T}: point {pair}, conductors {f1}, {f2}")
            if S(pair[0]) * S(pair[1]) != s1s2:
                raise Refuse("S1 S2 mismatch")
            if s1s2 > bound:
                raise Refuse(f"S2 VIOLATED on {T}: point {pair} has {s1s2} > {bound}")
            if s1s2 == bound:
                at_max.append(pair)
            n_pts += 1
        if at_max != [std_key]:
            raise Refuse(f"the maximizer of {T} is not exactly the standard point: {at_max}")
        n_lat += 1
        n_nonprim += m > 1
    return n_lat, n_nonprim, n_pts


# ---------------------------------------------------------------- sharpness
def check_sharp(wmax):
    rows, last = 0, None
    for D in range(31, wmax + 1, 16):
        a = (2, 1, (D + 1) // 8)
        if kk1.det(a) != D:
            raise Refuse("family form has the wrong determinant")
        sq = kk1.reduce_form((4, 1, (D + 1) // 16))
        ratio = Fr(S(a) * S(a), S(sq) * S(principal(D)))
        if D >= 63:                       # (4, 1, (D+1)/16) is reduced from D = 63 on
            if ratio != Fr((D + 17) ** 2, (D + 65) * (D + 5)):
                raise Refuse(f"sharpness formula fails at D = {D}")
        if not ratio < 1:
            raise Refuse(f"family ratio is not < 1 at D = {D}")
        rows += 1
        last = (D, ratio)
    # the square class, from the period lattice, at a few D (the largest is the tightest case of the window)
    for D in (63, 495, last[0]):
        a = (2, 1, (D + 1) // 8)
        c = product_class(a, a)
        want = kk1.reduce_form((4, 1, (D + 1) // 16))
        if c != want and kk1.conj(c) != want:
            raise Refuse(f"a^2 is not (4, 1, (D+1)/16) at D = {D}: {c}")
    return rows, last


def run(emit=False, quick=False):
    w = W_QUICK if quick else W
    n_l1 = check_L1(w["l1"])
    pairs, tight = check_prim(w["prim"])
    n1, n2, q16 = check_cases(w["cases"])
    n_la, eq_la, _ = check_LA(w["la"])
    n_lb = check_LB(w["lb_x"], w["lb_g"])
    n_lat, n_nonprim, n_pts = check_full(w["full"])
    n_sharp, last = check_sharp(w["sharp"])
    res = {"windows": w, "analytic_part_of_PRIM_covers_D_from": ANALYTIC_FROM,
           "finite_remainder_D_below_256_covered_exhaustively": w["prim"] >= ANALYTIC_FROM - 1,
           "L1_forms_checked": n_l1,
           "PRIM_pairs_checked": pairs, "PRIM_violations": 0, "PRIM_equalities_with_both_classes_non_principal": 0,
           "PRIM_tightest_non_trivial": {"D": tight[1][0], "a": list(tight[1][1]), "b": list(tight[1][2]), "ab": list(tight[1][3]),
                                         "ratio": str(tight[0])},
           "L2_checked_on_the_same_pairs": True,
           "case1_inequalities_checked": n1, "case2_inequalities_checked": n2, "q_at_16_lower_bound": q16,
           "LA_pairs_checked": n_la, "LA_equalities_all_with_A_equal_Abar_equal_1": eq_la,
           "LB_triples_checked": n_lb,
           "S2_lattices_checked": n_lat, "S2_non_primitive_lattices": n_nonprim, "S2_points_checked": n_pts,
           "S2_standard_point_is_the_unique_maximizer_on_every_lattice": True,
           "admissible_set_description_confirmed_on_every_point": True,
           "sharpness_family_rows": n_sharp, "sharpness_last": {"D": last[0], "ratio": str(last[1])}}
    ok = res["finite_remainder_D_below_256_covered_exhaustively"]
    res["verdict"] = ("THEOREM S2: FINITE REMAINDER CLOSED; EVERY LEMMA HOLDS ON ITS WINDOW; STANDARD POINT IS THE UNIQUE MAXIMIZER"
                      if ok else "FAIL")
    if emit and ok and not quick:
        c = {"certificate": "KK6_S2_THEOREM",
             "work_package": "WP-KK6 (under D36', 2026-11-29; a record, not a gate; never scored)",
             "checker": "checkers/check_KK6_s2_theorem.py",
             "checker_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
             "proof": "briefs/WP_KK6_S2_THEOREM_2026_11_29.md",
             "tier": "the inequality S(a1) S(a2) <= S(Q0) S(P_{m f0}) on the admissible set is PROVED (written proof; its finite "
                     "remainder D < 256 is closed by this checker); it is not kernel-checked, so it is Tier B with a written "
                     "proof, not Tier A. That the admissible set is the set of Narain points of T is Tier L (Shioda-Mitani "
                     "Prop. 4.5 and Laface Prop. 4.3), confirmed here on every lattice of the window.",
             "result": res,
             "not_claimed": [
                 "a kernel-checked proof: the proof is written and refereed, not formalized",
                 "a proof of the description of the admissible set (literature; confirmed on a window)",
                 "anything about the minimum D*(T), or about Narain points with Wilson lines",
                 "any selection, physical reading or observable; F5b is not lifted (ledger items 4, 14)"],
             "generated_by": "Claude (Fable 5.2), Stream 2, 2026-11-29",
             "verified_by": "checkers/test_KK6_s2_theorem_controls.py", "reviewed_by": "N"}
        OUT.write_text(json.dumps(c, indent=2) + "\n")
        print("wrote", OUT)
    return res, ok


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--emit", action="store_true")
    ap.add_argument("--quick", action="store_true")
    a = ap.parse_args(argv)
    res, ok = run(a.emit, a.quick)
    for k in ("L1_forms_checked", "PRIM_pairs_checked", "case1_inequalities_checked", "case2_inequalities_checked",
              "LA_pairs_checked", "LB_triples_checked", "S2_lattices_checked", "S2_points_checked", "sharpness_family_rows"):
        print(f"  {k}: {res[k]}")
    print("  tightest non-trivial PRIM case:", res["PRIM_tightest_non_trivial"])
    print("  sharpness, last row:", res["sharpness_last"])
    print("verdict:", res["verdict"])
    return 0 if ok else 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Refuse as ex:
        print("REFUSED:", ex)
        sys.exit(2)
