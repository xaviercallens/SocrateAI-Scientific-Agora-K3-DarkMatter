#!/usr/bin/env python3
"""check_KK8_intrinsic_minimum_bounds.py -- WP-KK8 (under D36', 2026-11-29): bounds on the intrinsic minimum
D*(T) = min of tr H over the Narain points of T. Proofs: briefs/WP_KK8_INTRINSIC_MINIMUM_BOUNDS_2026_11_29.md.

Every statement below has a written proof (refereed) and is TESTED here on all lattices with det T <= W, with the points
computed from period lattices (an implementation independent of the proving agent's).

Notation: for a curve with reduced form (A, B, C) of determinant D: S = A + C, e = S^2 - D = (C - A)^2 + B^2, d^2 = 4 + 4e/D.

  A   For T != (1,0,1):  D*(T) >= 4 + 4/det T, with equality iff T = (1, 0, k(k+1)) or T = (1, 1, k^2), k >= 1.
  B   eps(N) := min{ p^2+q^2+r^2+s^2 : ps - qr = N, gcd(p,q,r,s) = 1 } - 2N.  If T represents N primitively, every point of T
      has tr H >= 4 + eps(N)/N.  (eps(N) = 0 iff N is a sum of two coprime squares.)
      Lemma: tr(G) tr(GP) >= 2 + tr(P) for symmetric positive definite G, P of determinant 1.
  C   For T primitive of determinant D:  D*(T) >= 4 S_min(D)^2 / D, S_min(D) = min S over primitive forms of determinant D;
      equality for the principal form.
  C'  closed forms for principal families:  (1,0,k(k+1)): 4 + 1/(k(k+1));  (1,1,k^2): 4 + 4/(4k^2-1);  (1,0,k^2-1): 4 + 4/(k^2-1);
      (1,1,k(k+1)): 4 + 8/(4k(k+1)-1);  (1,1,k^2-1): 4 + 20/(4k^2-5).
  D   If Q0 has class number one (conductor f0, determinant D0):
      D*(m Q0) = min over coprime g1 g2 = m of 4 S_min(g1^2 D0) S_min(g2^2 D0) / (m D0).
      Consequence: D*(p (1,1,41)) > 168/sqrt(163) for every prime p, so D* does not tend to 4 (limsup >= 13.158...).
  DATA (not a theorem): the largest D* in the window and where it occurs.

Usage: python3 checkers/check_KK8_intrinsic_minimum_bounds.py [--emit] [--w W]
Controls: checkers/test_KK8_intrinsic_minimum_bounds_controls.py
Generated-by: Claude (Fable 5.2), Stream 2, 2026-11-29 | Verified-by: controls | Reviewed-by: N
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
OUT = REPO / "data" / "certificates" / "KK8_INTRINSIC_MINIMUM_BOUNDS.json"
W_DEFAULT = 200

_spec = importlib.util.spec_from_file_location("kk6", HERE / "check_KK6_s2_theorem.py")
kk6 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(kk6)
kk5, kk1, kk2 = kk6.kk5, kk6.kk1, kk6.kk2
Refuse = kk1.Refuse
CLASS_NUMBER_ONE = [(1, 0, 1), (1, 1, 1), (1, 0, 2), (1, 1, 2), (1, 1, 3), (1, 1, 5), (1, 1, 11), (1, 1, 17), (1, 1, 41),
                    (1, 0, 3), (1, 0, 4), (1, 1, 7), (1, 0, 7)]


def eps(N):
    """min ||M||^2 - 2N over primitive integer 2x2 matrices of determinant N (exhaustive in a box that provably contains it)."""
    if N < 1:
        raise Refuse("eps is defined for N >= 1")
    # A box that contains a minimizer: M0 = ((a, b), (-1, c)) with a = floor(sqrt N), c = floor(N/a), b = N - a c is primitive
    # of determinant N, so the minimum is at most ||M0||^2 and every entry of a minimizer is at most sqrt(||M0||^2).
    a0 = isqrt(N)
    c0 = N // a0
    b0 = N - a0 * c0
    upper = a0 * a0 + b0 * b0 + 1 + c0 * c0
    R = isqrt(upper)
    best = None
    for p in range(-R, R + 1):
        for q in range(-R, R + 1):
            for r in range(-R, R + 1):
                # s from ps - qr = N
                if p == 0:
                    if q * r != -N:
                        continue
                    cand = [0, 1, -1]              # s is free; |s| >= 2 is never better than |s| <= 1
                else:
                    if (N + q * r) % p:
                        continue
                    cand = [(N + q * r) // p]
                for s in cand:
                    if gcd(gcd(abs(p), abs(q)), gcd(abs(r), abs(s))) != 1:
                        continue
                    n2 = p * p + q * q + r * r + s * s
                    if best is None or n2 < best:
                        best = n2
    if best is None:
        raise Refuse(f"no primitive matrix of determinant {N} found")
    return best - 2 * N


def is_sum_of_two_coprime_squares(N):
    return any(gcd(a, b) == 1 and a * a + b * b == N for a in range(0, isqrt(N) + 1) for b in range(a, isqrt(N) + 1))


def s_min(D):
    forms = kk6.prim_forms(D)
    if not forms:
        raise Refuse(f"no primitive form of determinant {D}")
    return min(kk6.S(q) for q in forms)


def class_number(D):
    return len(kk6.prim_forms(D))


def dstar_table(W):
    pts = kk5.all_points(W)
    return {T: sorted(v[0] for v in p.values()) for T, p in pts.items()}


def check_A(tab):
    eq = []
    for T, vals in tab.items():
        d = kk1.det(T)
        if T == (1, 0, 1):
            if vals[0] != 4:
                raise Refuse("D*((1,0,1)) != 4")
            continue
        lower = 4 + Fr(4, d)
        if vals[0] < lower:
            raise Refuse(f"Theorem A VIOLATED on {T}: {vals[0]} < {lower}")
        if vals[0] == lower:
            eq.append(T)
    fam = set()
    k = 1
    while 4 * k * (k + 1) <= max(kk1.det(T) for T in tab):
        fam.add((1, 0, k * (k + 1)))
        k += 1
    k = 1
    while 4 * k * k - 1 <= max(kk1.det(T) for T in tab):
        fam.add((1, 1, k * k))
        k += 1
    fam = {T for T in fam if T in tab}
    if set(eq) != fam:
        raise Refuse(f"Theorem A equality set is not the two families: {sorted(set(eq) ^ fam)}")
    return len(eq)


def check_B(tab, eps_cache):
    n = n_sharp = 0
    vectors = [(1, 0), (0, 1), (1, 1), (1, -1), (2, 1), (1, 2)]
    for T, vals in tab.items():
        a, b, c = T
        for x, y in vectors:
            N = a * x * x + b * x * y + c * y * y
            if N not in eps_cache:
                eps_cache[N] = eps(N)
            lower = 4 + Fr(eps_cache[N], N)
            if vals[0] < lower:
                raise Refuse(f"Theorem B VIOLATED on {T} at N = {N}: {vals[0]} < {lower}")
            n += 1
            n_sharp += vals[0] == lower and eps_cache[N] > 0
    return n, n_sharp


def check_lemma():
    """tr(G) tr(GP) >= 2 + tr(P) on a grid of rational symmetric positive definite matrices of determinant 1."""
    def spd(x, y):
        return (x, y, (1 + y * y) / x)                      # ((x, y), (y, z)) with xz - y^2 = 1

    grid = [Fr(n, d) for n in range(1, 8) for d in (1, 2, 3)]
    offs = [Fr(n, 2) for n in range(-4, 5)]
    n = 0
    for x in grid:
        for y in offs:
            G = spd(x, y)
            for u in grid:
                for v in offs:
                    Pm = spd(u, v)
                    trG, trP = G[0] + G[2], Pm[0] + Pm[2]
                    trGP = G[0] * Pm[0] + 2 * G[1] * Pm[1] + G[2] * Pm[2]
                    if trG * trGP < 2 + trP:
                        raise Refuse(f"lemma VIOLATED at G = {G}, P = {Pm}")
                    n += 1
    return n


def check_C(tab, W):
    n = n_principal = 0
    for T, vals in tab.items():
        if gcd(gcd(T[0], abs(T[1])), T[2]) != 1:
            continue
        D = kk1.det(T)
        lower = Fr(4 * s_min(D) ** 2, D)
        if vals[0] < lower:
            raise Refuse(f"Theorem C VIOLATED on {T}")
        if T == kk6.principal(D):
            if vals[0] != lower:
                raise Refuse(f"Theorem C(ii) fails on the principal form {T}: {vals[0]} != {lower}")
            n_principal += 1
        n += 1
    fam = 0
    k = 1
    while True:
        rows = [((1, 0, k * (k + 1)), 4 + Fr(1, k * (k + 1))), ((1, 1, k * k), 4 + Fr(4, 4 * k * k - 1)),
                ((1, 1, k * (k + 1)), 4 + Fr(8, 4 * k * (k + 1) - 1))]
        if k >= 2:
            rows += [((1, 0, k * k - 1), 4 + Fr(4, k * k - 1)), ((1, 1, k * k - 1), 4 + Fr(20, 4 * k * k - 5))]
        live = [(T, v) for T, v in rows if kk1.det(T) <= W]
        if not live and 4 * k * k - 5 > W:
            break
        for T, v in live:
            if tab[T][0] != v:
                raise Refuse(f"closed form fails on {T}: {tab[T][0]} != {v}")
            fam += 1
        k += 1
    return n, n_principal, fam


def check_D(tab, W):
    n = 0
    for Q0 in CLASS_NUMBER_ONE:
        D0 = kk1.det(Q0)
        if class_number(D0) != 1:
            raise Refuse(f"{Q0} does not have class number one")
        m = 1
        while m * m * D0 <= W:
            T = (m * Q0[0], m * Q0[1], m * Q0[2])
            best = min(Fr(4 * s_min(g1 * g1 * D0) * s_min((m // g1) ** 2 * D0), m * D0)
                       for g1 in range(1, m + 1) if m % g1 == 0 and gcd(g1, m // g1) == 1)
            if tab[T][0] != best:
                raise Refuse(f"Theorem D fails on {T}: {tab[T][0]} != {best}")
            n += 1
            m += 1
    # the consequence for p (1,1,41): 168 S_min(163 p^2)/(163 p) > 168/sqrt(163), compared after squaring
    fam = []
    for p in (2, 3, 5, 7, 11, 13):
        v = Fr(168 * s_min(163 * p * p), 163 * p)
        if not v * v * 163 > 168 * 168:
            raise Refuse(f"p (1,1,41) bound fails at p = {p}")
        fam.append([p, str(v)])
    return n, fam


def run(emit=False, W=W_DEFAULT):
    tab = dstar_table(W)
    eps_cache = {}
    n_eq = check_A(tab)
    n_b, n_b_sharp = check_B(tab, eps_cache)
    eps_ok = all((e == 0) == is_sum_of_two_coprime_squares(N) for N, e in eps_cache.items())
    n_lemma = check_lemma()
    n_c, n_cp, n_fam = check_C(tab, W)
    n_d, p_fam = check_D(tab, W)
    top = sorted(((v[0], T) for T, v in tab.items()), reverse=True)[:5]
    res = {"window_det_T_max": W, "n_lattices": len(tab),
           "A_lower_bound_4_plus_4_over_det_holds": True, "A_equalities": n_eq, "A_equality_set_is_the_two_families": True,
           "B_checks": n_b, "B_sharp_cases_with_positive_eps": n_b_sharp,
           "eps_values": {str(N): e for N, e in sorted(eps_cache.items())[:25]},
           "eps_zero_iff_sum_of_two_coprime_squares_on_all_N_met": eps_ok,
           "lemma_grid_checks": n_lemma,
           "C_primitive_lattices": n_c, "C_principal_forms_with_equality": n_cp, "C_prime_closed_forms_checked": n_fam,
           "D_class_number_one_multiples_checked": n_d, "D_family_p_times_1_1_41": p_fam,
           "D_limsup_lower_bound": "168/sqrt(163) = 13.158...",
           "DATA_largest_Dstar_in_window": [[list(T), str(v)] for v, T in top]}
    ok = eps_ok
    res["verdict"] = "A, B, C, C', D HOLD ON THE WINDOW; D* IS BOUNDED BELOW BY 4 + 4/det T AND DOES NOT TEND TO 4" if ok else "FAIL"
    if emit and ok:
        c = {"certificate": "KK8_INTRINSIC_MINIMUM_BOUNDS",
             "work_package": "WP-KK8 (under D36', 2026-11-29; a record, not a gate; never scored)",
             "checker": "checkers/check_KK8_intrinsic_minimum_bounds.py",
             "checker_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
             "proof": "briefs/WP_KK8_INTRINSIC_MINIMUM_BOUNDS_2026_11_29.md",
             "tier": "B with written proofs (not kernel-checked) for A, B, C, C', D, on the Tier L description of the points; the "
                     "statement about the largest D* is DATA in a window, not a theorem",
             "result": res,
             "not_claimed": ["that D* is bounded above, or that its supremum is 7056/163: observed, not proved",
                             "a closed formula for D*(T) in general", "anything about Wilson lines",
                             "any selection, physical reading or observable; F5b is not lifted"],
             "generated_by": "Claude (Fable 5.2), Stream 2, 2026-11-29",
             "verified_by": "checkers/test_KK8_intrinsic_minimum_bounds_controls.py", "reviewed_by": "N"}
        OUT.write_text(json.dumps(c, indent=2) + "\n")
        print("wrote", OUT)
    return res, ok


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--emit", action="store_true")
    ap.add_argument("--w", type=int, default=W_DEFAULT)
    a = ap.parse_args(argv)
    res, ok = run(a.emit, a.w)
    for k in ("n_lattices", "A_equalities", "B_checks", "B_sharp_cases_with_positive_eps", "lemma_grid_checks",
              "C_primitive_lattices", "C_principal_forms_with_equality", "C_prime_closed_forms_checked",
              "D_class_number_one_multiples_checked"):
        print(f"  {k}: {res[k]}")
    print("  eps:", res["eps_values"])
    print("  p (1,1,41):", res["D_family_p_times_1_1_41"])
    print("  largest D* in window:", res["DATA_largest_Dstar_in_window"])
    print("verdict:", res["verdict"])
    return 0 if ok else 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Refuse as ex:
        print("REFUSED:", ex)
        sys.exit(2)
