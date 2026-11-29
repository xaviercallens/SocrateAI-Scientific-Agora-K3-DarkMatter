#!/usr/bin/env python3
"""check_KK5_dual_scale_range_scan.py -- WP-KK5 (under D36', 2026-11-29): the range of tr H over the Narain points of a lattice,
for ALL positive definite binary forms T with det T <= W (not only the 34 classes of the flux census).

Three statements are tested; each is reported with the window it was tested in.

  (S1) COMMON DENOMINATOR (exact; follows from Shioda-Mitani Prop. 4.5 as quoted by Laface, f1 f2 = m f0^2).
       For a fixed T, f1 f2 |d_K| takes one value on all products E1 x E2 with T(E1 x E2) = T. Hence on the Narain points of T
           tr H = 4 S1 S2 / (f1 f2 |d_K|),   S = A + C of the reduced form of the curve,
       is proportional to S1 S2. Asserted on every T of the window.

  (S2) STANDARD PRODUCT IS THE MAXIMUM -- PASS(W), a finding, NOT a theorem. The Shioda-Mitani standard product (the point of
       BKW's dictionary) gives the largest tr H among the Narain points of T, for every T of the window. A counterexample makes
       the checker fail. Heuristic reason, not a proof: S ~ |D|/(4A) for small leading coefficient A, and the reduced leading
       coefficient of a product class is at most the product of the leading coefficients.

  (S3) NO GAP ABOVE THE BOUND (exact proposition + a computed lattice identification).
       For k >= 1 let tau_k = i sqrt((k+1)/k), the curve of the form [k, 0, k+1]. Then
           d(tau_k)^2 = (2k+1)^2 / (k(k+1)) = 4 + 1/(k(k+1))      (exact identity, verified for k <= K),
       and T(E_{tau_k} x E_{tau_k}) = (1, 0, k(k+1)) (computed for k <= K; the class [k, 0, k+1] is ambiguous). So the intrinsic
       minimum D*(T) satisfies 4 < D*((1,0,k(k+1))) <= 4 + 1/(k(k+1)): the bound 4 is attained only by (1,0,1) (WP-KK4) but is
       approached arbitrarily closely. In the window the family attains D* exactly (asserted where k(k+1) <= W / 4).

Also recorded: the largest ratio max/min of tr H over the points of one lattice in the window.

Usage: python3 checkers/check_KK5_dual_scale_range_scan.py [--emit] [--w W]
Controls: checkers/test_KK5_dual_scale_range_scan_controls.py
Generated-by: Claude (Fable 5.2), Stream 2, 2026-11-29 | Verified-by: controls | Reviewed-by: N
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import sys
from collections import defaultdict
from fractions import Fraction as Fr
from math import gcd
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
OUT = REPO / "data" / "certificates" / "KK5_DUAL_SCALE_RANGE_SCAN.json"
W_DEFAULT = 300
K_FAMILY = 40

_spec = importlib.util.spec_from_file_location("kk4", HERE / "check_KK4_narain_points_of_a_lattice.py")
kk4 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(kk4)
kk1, kk2, kk3 = kk4.kk1, kk4.kk2, kk4.kk3
Refuse = kk1.Refuse


def curves_by_field(W):
    out = defaultdict(list)
    a = 1
    while 3 * a * a <= W:
        for b in range(-a + 1, a + 1):
            c = a
            while 4 * a * c - b * b <= W:
                q = (a, b, c)
                if not (a == c and b < 0) and gcd(gcd(a, b), c) == 1:
                    out[kk2.squarefree_part(kk1.det(q))].append(q)
                c += 1
        a += 1
    return {n: sorted(v) for n, v in out.items()}


def all_points(W):
    """{T (up to orientation): {pair: (trH, f1 f2 |d_K|, S1 S2)}} for every T with det T <= W. Complete: each curve of a product
    has |disc| <= det T (Laface Prop. 4.3: det T = lcm(f1, f2)^2 |d_K|, asserted inside kk2.decompositions and re-asserted here)."""
    pts = defaultdict(dict)
    for n, forms in sorted(curves_by_field(W).items()):
        for i, q1 in enumerate(forms):
            f1, dk = kk2.field_of(kk1.det(q1))[1:]
            for q2 in forms[i:]:
                T = kk2.transcendental_form(q1, q2, n)
                f2 = kk2.field_of(kk1.det(q2))[1]
                l = f1 * f2 // gcd(f1, f2)
                if kk1.det(T) != l * l * dk:
                    raise Refuse(f"det T != lcm^2 |d_K| on {q1} x {q2}")
                if kk1.det(T) > W:
                    continue
                key = min(T, kk1.conj(T))
                pts[key][kk1.pair_key(q1, q2)] = (kk4.trH_of_product(q1, q2), f1 * f2 * dk, (q1[0] + q1[2]) * (q2[0] + q2[2]))
    return pts


def standard_value(T):
    """tr H at the Shioda-Mitani standard product = the BKW dictionary point (WP-KK3's closed form, re-checked there)."""
    return Fr(kk3.analyse(T)["trH_orbit_minimum"])


def family(K=K_FAMILY):
    rows = []
    for k in range(1, K + 1):
        q = (k, 0, k + 1)
        v = kk4.trH_of_product(q, q)
        if v != Fr((2 * k + 1) ** 2, k * (k + 1)) or v != 4 + Fr(1, k * (k + 1)):
            raise Refuse(f"family identity fails at k = {k}")
        n = kk2.squarefree_part(kk1.det(q))
        T = kk2.transcendental_form(q, q, n)
        if T != (1, 0, k * (k + 1)):
            raise Refuse(f"T(E x E) for [k,0,k+1] is {T}, not (1,0,k(k+1)), at k = {k}")
        rows.append({"k": k, "T": list(T), "trH": str(v), "excess_over_4": str(v - 4)})
    return rows


def run(emit=False, W=W_DEFAULT):
    pts = all_points(W)
    n_multi = 0
    denom_ok, std_in, std_max = True, True, True
    counterexamples, ratios, mins = [], [], []
    for T, p in sorted(pts.items(), key=lambda kv: (kk1.det(kv[0]), kv[0])):
        vals = sorted(v[0] for v in p.values())
        if len({v[1] for v in p.values()}) != 1:
            denom_ok = False
        if any(v[0] != Fr(4 * v[2], v[1]) for v in p.values()):
            raise Refuse(f"tr H != 4 S1 S2 / (f1 f2 |d_K|) on {T}")
        std = standard_value(T)
        if std not in vals:
            std_in = False
        if std != vals[-1]:
            std_max = False
            counterexamples.append({"T": list(T), "standard": str(std), "max": str(vals[-1])})
        n_multi += len(vals) > 1
        ratios.append((vals[-1] / vals[0], T))
        mins.append((vals[0], T))
    fam = family()
    fam_attains = True
    dstar = dict((T, v) for v, T in mins)
    for r in fam:
        T = tuple(r["T"])
        if T in dstar and dstar[T] != Fr(r["trH"]):
            fam_attains = False
    sat = sorted(list(T) for v, T in mins if v == 4)
    ratios.sort(reverse=True)
    mins.sort()
    res = {"window_det_T_max": W, "n_lattices": len(pts), "n_lattices_with_several_points": n_multi,
           "S1_common_denominator_on_every_lattice": denom_ok,
           "standard_value_is_a_point_on_every_lattice": std_in,
           "S2_standard_product_is_max_on_every_lattice": std_max, "S2_status": f"PASS({W}) -- a finding in the window, not a theorem",
           "S2_counterexamples": counterexamples,
           "S3_family": {"k_max": K_FAMILY, "identity": "d(tau_k)^2 = 4 + 1/(k(k+1)), T(E x E) = (1, 0, k(k+1))",
                         "first_rows": fam[:6], "last_row": fam[-1],
                         "family_value_equals_intrinsic_minimum_in_window": fam_attains},
           "lattices_saturating_the_bound": sat,
           "smallest_intrinsic_minima": [[list(T), str(v)] for v, T in mins[:10]],
           "largest_max_over_min": [[list(T), str(r)] for r, T in ratios[:5]]}
    ok = denom_ok and std_in and std_max and sat == [[1, 0, 1]] and fam_attains
    res["verdict"] = (f"S1 EXACT; S2 PASS({W}); S3: NO GAP ABOVE 4 (explicit family), BOUND ATTAINED ONLY BY (1,0,1) IN THE WINDOW"
                      if ok else "FAIL")
    if emit and ok:
        c = {"certificate": "KK5_DUAL_SCALE_RANGE_SCAN",
             "work_package": "WP-KK5 (under D36', 2026-11-29; a record, not a gate; never scored)",
             "checker": "checkers/check_KK5_dual_scale_range_scan.py",
             "checker_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
             "tier": "B. S1 and the identity of S3 are exact; S2 is a finite-window finding and is reported as PASS(W); the lattice "
                     "identification in S3 is computed for k <= k_max",
             "result": res,
             "not_claimed": [
                 "that S2 holds for every lattice: it is tested for det T <= W only, and no proof is given",
                 "any closed formula for the intrinsic minimum of a general lattice",
                 "anything about Narain points with Wilson lines",
                 "any selection, any physical reading, any observable; F5b is not lifted (ledger items 4, 14)",
                 "any ordering of the two C6-selected candidates (ledger items 8, 9, 13)"],
             "generated_by": "Claude (Fable 5.2), Stream 2, 2026-11-29",
             "verified_by": "checkers/test_KK5_dual_scale_range_scan_controls.py", "reviewed_by": "N"}
        OUT.write_text(json.dumps(c, indent=2) + "\n")
        print("wrote", OUT)
    return res, ok


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--emit", action="store_true")
    ap.add_argument("--w", type=int, default=W_DEFAULT)
    a = ap.parse_args(argv)
    res, ok = run(a.emit, a.w)
    print(f"window det T <= {res['window_det_T_max']}: {res['n_lattices']} lattices, {res['n_lattices_with_several_points']} with several points")
    print("S1 common denominator:", res["S1_common_denominator_on_every_lattice"],
          "| S2 standard product is the maximum:", res["S2_standard_product_is_max_on_every_lattice"], res["S2_counterexamples"][:3])
    print("S3 family: last row", res["S3_family"]["last_row"], "| equals D* in window:", res["S3_family"]["family_value_equals_intrinsic_minimum_in_window"])
    print("saturating:", res["lattices_saturating_the_bound"], "| smallest D*:", res["smallest_intrinsic_minima"][:6])
    print("largest max/min:", res["largest_max_over_min"][:3])
    print("verdict:", res["verdict"])
    return 0 if ok else 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Refuse as ex:
        print("REFUSED:", ex)
        sys.exit(2)
