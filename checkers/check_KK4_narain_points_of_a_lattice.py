#!/usr/bin/env python3
"""check_KK4_narain_points_of_a_lattice.py -- WP-KK4 (under D36', 2026-11-29): all Narain points of T^2 (no Wilson lines) whose
positive-plane lattice is a given binary form T, and the range of the dual-scale quantity tr H over them.

THE OBSERVATION (Tier B, computed; it joins WP-KK2 and WP-KK3)
  A point (tau, rho) of the Narain moduli space of T^2 is the positive 2-plane spanned by the real and imaginary parts of
  (1, rho, tau, tau rho) in U + U = <e13, e14, e23, e24> inside Lambda^2 Z^4 (wedge pairing). That vector is the period of
  dz_1 ^ dz_2 on E_tau x E_rho. So the lattice of integral points of the positive plane is T(E_tau x E_rho), the object of
  WP-KK2, and
      { Narain points with positive-plane lattice T }  =  { products E_tau x E_rho with T(E_tau x E_rho) = T }.
  BKW's dictionary point (tau_X, c tau_X) is one element of this set (the Shioda-Mitani standard product). The other elements
  are the other duality frames in which the same lattice T_X is the positive-plane lattice.

WHAT IS COMPUTED (exact)
  For every class T of the KK1 census: all products (WP-KK2's search, window |disc| <= det T, pairs up to exchange and
  simultaneous conjugation), and on each  tr H = d(tau) d(rho) = 4 (A1 + C1)(A2 + C2) / (f1 f2 |d_K|)  for curves given by
  reduced forms [A, B, C] (tau reduced, so this is already the minimum over the T-duality group of that point; WP-KK3).
  Cross-checks: (i) the closed form is compared with WP-KK3's matrix computation of tr H on every product; (ii) WP-KK3's value
  at the BKW point must be the value of one of the products found here; (iii) tr H >= 4 on every product.
  Reported per class: the number of points, min and max of tr H, the BKW-frame value, and whether BKW's frame attains the min.
  INTRINSIC MINIMUM  D*(T) := min over all Narain points with positive-plane lattice T of tr H. It depends on T only.

  For the Kummer classes T = 2R, a second record: the same quantity over the products of R (the curve pairs {C, C'} of WP-KK2).
  In the orientifold frame of Sen (hep-th/9605150 p.15) the type IIB axio-dilaton, tau_{C'} by A-K p.11, maps to the heterotic
  Kaehler modulus; that tau_C is the heterotic complex structure, and the alpha' normalization with the SO(8)^4 Wilson lines,
  were NOT read from a source. This record is therefore labelled UNNORMALIZED and is not used in any verdict.

NOT CLAIMED: see the certificate.

Usage: python3 checkers/check_KK4_narain_points_of_a_lattice.py [--emit]
Controls: checkers/test_KK4_narain_points_of_a_lattice_controls.py
Generated-by: Claude (Fable 5.2), Stream 2, 2026-11-29 | Verified-by: controls | Reviewed-by: N
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import sys
from fractions import Fraction as Fr
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
CERTS = REPO / "data" / "certificates"
KK1_CERT = CERTS / "KK1_K3xK3_FLUX_CENSUS.json"
KK3_CERT = CERTS / "KK3_HETEROTIC_NARAIN_DUAL_SCALE.json"
OUT = CERTS / "KK4_NARAIN_POINTS_OF_A_LATTICE.json"


def _load(name, fname):
    spec = importlib.util.spec_from_file_location(name, HERE / fname)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


kk2 = _load("kk2", "check_KK2_kummer_product_decompositions.py")
kk3 = _load("kk3", "check_KK3_heterotic_narain_dual_scale.py")
kk1 = kk2.kk1
Refuse = kk1.Refuse


def point_of_curve(q):
    """the reduced point tau = (-B + sqrt(-D)) / (2A) of the curve with reduced form q, as a kk3.P."""
    A, B, _C = q
    D = kk1.det(q)
    return kk3.P(Fr(-B, 2 * A), Fr(1, 2 * A), D)


def trH_of_product(q1, q2):
    """tr H at the Narain point (tau_1, tau_2), closed form, exact rational."""
    D1, D2 = kk1.det(q1), kk1.det(q2)
    n1, f1, dk = kk2.field_of(D1)
    n2, f2, dk2 = kk2.field_of(D2)
    if n1 != n2 or dk != dk2:
        raise Refuse("curves in different fields")
    val = Fr(4 * (q1[0] + q1[2]) * (q2[0] + q2[2]), f1 * f2 * dk)
    # cross-check (i): the generalized-metric matrices of WP-KK3. Both points are rewritten over the common sqrt(d_K).
    p1 = kk3.P(Fr(-q1[1], 2 * q1[0]), Fr(f1, 2 * q1[0]), dk)
    p2 = kk3.P(Fr(-q2[1], 2 * q2[0]), Fr(f2, 2 * q2[0]), dk)
    if kk3.trace_generalized_metric(p1, p2) != val:
        raise Refuse(f"closed form != matrix computation on {q1} x {q2}")
    # the point of a reduced form is reduced up to the boundary convention (Re = -1/2 vs +1/2), which does not change d
    if kk3.D(kk3.reduce_point(p1), kk3.reduce_point(p2)) != val:
        raise Refuse(f"a curve's point is not at its orbit minimum: {q1} {q2}")
    if val < 4:
        raise Refuse(f"bound violated on {q1} x {q2}")
    return val


def narain_points(T):
    """all products {q1, q2} with T(E1 x E2) = T (up to exchange and simultaneous conjugation), each with its tr H."""
    decs, n_pairs = kk2.decompositions(T)
    pts = sorted(((trH_of_product(a, b), a, b) for a, b in decs), key=lambda t: (t[0], t[1], t[2]))
    return pts, n_pairs


def analyse(T, bkw_value=None):
    T = kk1.reduce_form(T)
    pts, n_pairs = narain_points(T)
    if not pts:
        raise Refuse(f"no Narain point found for {T}")
    vals = [p[0] for p in pts]
    out = {"T": list(T), "det_T": kk1.det(T), "pairs_examined": n_pairs, "n_points": len(pts),
           "points": [{"curves": [list(a), list(b)], "trH": str(v)} for v, a, b in pts],
           "intrinsic_min": str(min(vals)), "max": str(max(vals)),
           "min_attained_by": [[list(a), list(b)] for v, a, b in pts if v == min(vals)],
           "saturates_bound": min(vals) == 4}
    if bkw_value is not None:
        bv = Fr(bkw_value)
        if bv not in vals:
            raise Refuse(f"WP-KK3's BKW-frame value {bv} is not the value of any product of {T}: {vals}")
        out["bkw_frame_value"] = str(bv)
        out["bkw_frame_attains_min"] = bv == min(vals)
        out["bkw_frame_is_max"] = bv == max(vals)
    return out


def run(emit=False):
    k1 = json.loads(KK1_CERT.read_text())["result"]
    k3 = json.loads(KK3_CERT.read_text())["result"]
    bkw = {tuple(t["form"]): t["trH_orbit_minimum"] for t in k3["table"]}
    classes = sorted({tuple(f) for r in k1["census"] for f in r["forms"]})
    if set(classes) != set(bkw):
        raise Refuse("the KK1 and KK3 certificates do not cover the same classes")
    table = [analyse(T, bkw[T]) for T in classes]
    sat = [t["T"] for t in table if t["saturates_bound"]]
    frame_matters = [t["T"] for t in table if not t["bkw_frame_attains_min"]]
    multi = [t["T"] for t in table if t["n_points"] > 1]
    by = {tuple(t["T"]): t for t in table}
    sel = {name: by[tuple(d["T"])] for name, d in sorted(k1["selected_candidates_slice"].items())}

    # the UNNORMALIZED orientifold-frame record: products of R for Kummer classes T = 2R
    kummer = []
    for T in classes:
        R = kk1.kummer_half(T)
        if R is None:
            continue
        a = analyse(R)
        kummer.append({"T": list(T), "R": list(R), "n_points": a["n_points"], "points": a["points"],
                       "min_over_products_of_R": a["intrinsic_min"]})

    ordered = sorted(table, key=lambda t: (Fr(t["intrinsic_min"]), t["T"]))
    res = {"n_classes": len(table), "bound": 4,
           "classes_saturating_the_bound": sat,
           "classes_with_several_narain_points": multi, "n_classes_with_several_narain_points": len(multi),
           "classes_where_bkw_frame_is_not_minimal": frame_matters, "n_classes_where_bkw_frame_is_not_minimal": len(frame_matters),
           "bkw_frame_is_the_maximum_on_every_class": all(t["bkw_frame_is_max"] for t in table),
           "smallest_intrinsic_minima": [[t["T"], t["intrinsic_min"]] for t in ordered[:8]],
           "table": table, "selected_candidates": sel,
           "orientifold_frame_record_UNNORMALIZED": kummer}
    ok = sat == [[1, 0, 1]]
    res["verdict"] = ("EVERY BKW-FRAME VALUE IS THE VALUE OF A PRODUCT; INTRINSIC MINIMUM COMPUTED; BOUND SATURATED ONLY FOR T = (1, 0, 1)"
                      if ok else "FAIL")
    if emit and ok:
        c = {"certificate": "KK4_NARAIN_POINTS_OF_A_LATTICE",
             "work_package": "WP-KK4 (under D36', 2026-11-29; a record, not a gate; never scored)",
             "checker": "checkers/check_KK4_narain_points_of_a_lattice.py",
             "checker_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
             "tier": "B (exact; the set of points is WP-KK2's search, complete in its window by Laface Prop. 4.3; tr H checked against "
                     "WP-KK3's matrices on every product; WP-KK3's BKW-frame value recovered as one product on every class). The "
                     "orientifold-frame record is UNNORMALIZED and carries no tier above a computation on stated inputs.",
             "inputs": {"sha256": {"data/certificates/KK1_K3xK3_FLUX_CENSUS.json": hashlib.sha256(KK1_CERT.read_bytes()).hexdigest(),
                                   "data/certificates/KK3_HETEROTIC_NARAIN_DUAL_SCALE.json": hashlib.sha256(KK3_CERT.read_bytes()).hexdigest()}},
             "result": res,
             "not_claimed": [
                 "anything about Narain points with Wilson lines: only the T^2 factor U + U is treated, i.e. frames in which the "
                 "positive-plane lattice of the torus is the whole of T",
                 "that the heterotic dual of a K3 surface X is one of these points rather than another: the dictionary of BKW names "
                 "one of them; which frame is physical is not decided here",
                 "that the intrinsic minimum is selected by anything: it is the minimum of a function over a finite set",
                 "any ordering of the two C6-selected candidates (ledger items 8, 9, 13)",
                 "any statement about flux vacua, stabilization or observables; F5b is not lifted (ledger items 4, 14)",
                 "the normalization of the orientifold-frame record"],
             "generated_by": "Claude (Fable 5.2), Stream 2, 2026-11-29",
             "verified_by": "checkers/test_KK4_narain_points_of_a_lattice_controls.py", "reviewed_by": "N"}
        OUT.write_text(json.dumps(c, indent=2) + "\n")
        print("wrote", OUT)
    return res, ok


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--emit", action="store_true")
    a = ap.parse_args(argv)
    res, ok = run(a.emit)
    print("classes:", res["n_classes"], "| saturating:", res["classes_saturating_the_bound"])
    print("classes with several Narain points:", res["n_classes_with_several_narain_points"],
          "| BKW frame not minimal on:", res["n_classes_where_bkw_frame_is_not_minimal"])
    for t in res["table"]:
        if not t["bkw_frame_attains_min"]:
            print(f"  T = {t['T']}: {t['n_points']} points, BKW frame {t['bkw_frame_value']}, intrinsic min {t['intrinsic_min']} at {t['min_attained_by']}")
    print("BKW frame is the maximum on every class:", res["bkw_frame_is_the_maximum_on_every_class"])
    print("smallest intrinsic minima:", res["smallest_intrinsic_minima"])
    for name, t in res["selected_candidates"].items():
        print(f"  {name}: T = {t['T']}: {t['n_points']} point(s), intrinsic min {t['intrinsic_min']}")
    print("verdict:", res["verdict"])
    return 0 if ok else 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Refuse as ex:
        print("REFUSED:", ex)
        sys.exit(2)
