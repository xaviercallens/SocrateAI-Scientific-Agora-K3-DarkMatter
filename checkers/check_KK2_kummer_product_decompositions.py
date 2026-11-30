#!/usr/bin/env python3
"""check_KK2_kummer_product_decompositions.py -- WP-KK2 (under D36', 2026-11-29): for every Kummer factor of the KK1 census,
the pairs of CM elliptic curves {C, C'} with T(C x C') isometric to the abelian-surface form R (Kummer form Q = 2R).

MODEL STATEMENT (Tier L, Aspinwall-Kallosh hep-th/0506014 section 2.3, pp.10-12, pinned): an attractive Kummer surface is
Km(A), A = C x C' with C, C' isogenous CM curves, Q = 2R (eq. (36)); F-theory on S1 x Km(C x C') is the type IIB orientifold on
S1 x (C/Z_2) with axio-dilaton the tau-parameter of C'; a given A may factor in several inequivalent ways; printed example:
R = (12 6; 6 12) factors as (omega, 6 omega) or (2 omega, 3 omega); "In our cases, listed in table 1, such an ambiguity never
occurs."

WHAT IS COMPUTED HERE (Tier B; exact integers and Fractions; no formula for the factorization is cited -- it is searched)
  1. For lattices <1, tau_1>, <1, tau_2> with tau_j = (-B_j + sqrt(B_j^2 - 4 A_j C_j)) / (2 A_j), [A, B, C] primitive reduced,
     the holomorphic 2-form dz_1 ^ dz_2 has periods (on e_i ^ e_j, e = (1, tau_1 | 1, tau_2)):
     w_13 = 1, w_14 = tau_2, w_23 = tau_1, w_24 = tau_1 tau_2, w_12 = w_34 = 0.
     When both curves have CM by the same field K = Q(sqrt(-n)), w = u + sqrt(-n) v with u, v in Q^6, and
     T(C x C') = Z^6 intersected with span(u, v) (saturated), with the wedge pairing of Lambda^2 Z^4. Its Gram is reduced.
  2. SEARCH: all unordered pairs of primitive reduced forms (both orientations) of discriminant -f^2 |d_K| with |disc| <= W,
     W = window_factor * det R, in the field of R. A pair is a decomposition of R when the reduced Gram equals R up to
     orientation (the orientation of T is not tracked; pairs are reported up to simultaneous conjugation).
  3. OBSERVED INVARIANT, asserted on every pair computed: det T(C x C') = lcm(f_1, f_2)^2 |d_K|. Hence every curve of a
     decomposition has |disc| <= det R, and window_factor = 1 is complete IF that identity holds in general (it is checked on
     all pairs in the window, and the controls repeat the search with window_factor = 4).
  4. POSITIVE CONTROLS from the pinned paper: (a) the printed example; (b) uniqueness for every Kummer factor of the 8 ticked
     rows of A-K Table 1.

NOT CLAIMED: see the certificate's not_claimed block.

Usage: python3 checkers/check_KK2_kummer_product_decompositions.py [--emit]
Controls: checkers/test_KK2_kummer_product_decompositions_controls.py
Generated-by: Claude (Fable 5.2), Stream 2, 2026-11-29 | Verified-by: controls + the A-K example | Reviewed-by: N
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
CERTS = REPO / "data" / "certificates"
KK1_CERT = CERTS / "KK1_K3xK3_FLUX_CENSUS.json"
OUT = CERTS / "KK2_KUMMER_PRODUCT_DECOMPOSITIONS.json"

_spec = importlib.util.spec_from_file_location("kk1", HERE / "check_KK1_k3xk3_flux_census.py")
kk1 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(kk1)
Refuse = kk1.Refuse

# Lambda^2 Z^4 basis order: e12, e13, e14, e23, e24, e34; wedge pairing x.y = coefficient of e1234 in x ^ y
IDX = {(1, 2): 0, (1, 3): 1, (1, 4): 2, (2, 3): 3, (2, 4): 4, (3, 4): 5}


def wedge(x, y):
    return x[0] * y[5] + x[5] * y[0] - x[1] * y[4] - x[4] * y[1] + x[2] * y[3] + x[3] * y[2]


def squarefree_part(m):
    n, d = m, 2
    while d * d <= n:
        while n % (d * d) == 0:
            n //= d * d
        d += 1
    return n


def field_of(disc_abs):
    """(n, f, d_K): disc = -f^2 |d_K|, K = Q(sqrt(-n)), n squarefree."""
    n = squarefree_part(disc_abs)
    dk = n if n % 4 == 3 else 4 * n
    if disc_abs % dk:
        raise Refuse(f"-{disc_abs} is not a discriminant")
    f2 = disc_abs // dk
    f = isqrt(f2)
    if f * f != f2:
        raise Refuse(f"-{disc_abs} is not f^2 d_K")
    return n, f, dk


def curve_forms(n, window):
    """primitive reduced forms [A, B, C] (both orientations) of discriminant -f^2 |d_K(n)| with |disc| <= window."""
    out = []
    a = 1
    while 3 * a * a <= window:                   # reduced: |b| <= a <= c, so 3 a^2 <= 3ac <= 4ac - b^2 <= window
        for b in range(-a + 1, a + 1):
            c = a
            while 4 * a * c - b * b <= window:
                q = (a, b, c)
                if not (a == c and b < 0) and gcd(gcd(a, b), c) == 1 and squarefree_part(kk1.det(q)) == n:
                    out.append(q)
                c += 1
        a += 1
    return sorted(out)


def tau(q, n):
    """tau = (-B + sqrt(-D)) / (2A) as (x, y) meaning x + y sqrt(-n)."""
    A, B, _C = q
    D = kk1.det(q)
    m2 = D // n
    m = isqrt(m2)
    if m * m * n != D:
        raise Refuse(f"form {q} is not in Q(sqrt(-{n}))")
    return (Fr(-B, 2 * A), Fr(m, 2 * A))


def mul(a, b, n):
    return (a[0] * b[0] - n * a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def saturate(u, v):
    """Z-basis of Z^6 intersected with span_Q(u, v), u, v integer vectors, independent."""
    g = 0
    for x in u:
        g = gcd(g, x)
    u = [x // g for x in u]
    minors = 0
    for i in range(6):
        for j in range(i + 1, 6):
            minors = gcd(minors, u[i] * v[j] - u[j] * v[i])
    if minors == 0:
        raise Refuse("dependent period vectors")
    for t in range(minors):
        w = [v[i] + t * u[i] for i in range(6)]
        if all(x % minors == 0 for x in w):
            return u, [x // minors for x in w]
    raise Refuse("saturation failed")


def transcendental_form(q1, q2, n):
    """reduced Gram form (a, b, c) of T(E_1 x E_2), E_j = C / <1, tau_j>."""
    t1, t2 = tau(q1, n), tau(q2, n)
    t12 = mul(t1, t2, n)
    w = [(Fr(0), Fr(0)), (Fr(1), Fr(0)), t2, t1, t12, (Fr(0), Fr(0))]
    den = 1
    for x in w:
        for c in x:
            den = den * c.denominator // gcd(den, c.denominator)
    u = [int(x[0] * den) for x in w]
    v = [int(x[1] * den) for x in w]
    b1, b2 = saturate(u, v)
    g11, g12, g22 = wedge(b1, b1), wedge(b1, b2), wedge(b2, b2)
    if g11 < 0:
        g11, g12, g22 = -g11, -g12, -g22
    if g11 % 2 or g22 % 2 or g11 <= 0 or g11 * g22 - g12 * g12 <= 0:
        raise Refuse(f"T({q1} x {q2}) is not an even positive definite lattice: {(g11, g12, g22)}")
    return kk1.reduce_form((g11 // 2, g12, g22 // 2))


def hom_degree_form(q1, q2, n, box=40):
    """SECOND METHOD (no periods of a 2-form): the degree form on Hom(E_1, E_2) = {x in K : x <1, tau_1> inside <1, tau_2>},
    deg x = N(x) covol(L_1) / covol(L_2). Observed (and asserted by the controls on every pair of their windows):
    T(E_1 x E_2) = (Hom(conj E_1, E_2), deg) up to orientation -- a product of ideal classes, not a quotient."""
    t1, t2 = tau(q1, n), tau(q2, n)
    sols = []
    for m in range(-box, box + 1):
        for k in range(-box, box + 1):
            if m == 0 and k == 0:
                continue
            x = (Fr(m) + k * t2[0], k * t2[1])
            if in_lattice(mul(x, t1, n), t2):
                sols.append((m * m + k * k, m, k, x))
    if not sols:
        raise Refuse(f"no homomorphism found in the box for {q1} -> {q2}")
    sols.sort(key=lambda s: s[:3])
    v1 = sols[0]
    best = None
    for s in sols[1:]:
        d = abs(v1[1] * s[2] - v1[2] * s[1])
        if d and (best is None or d < best[0]):
            best = (d, s)
    if best is None:
        raise Refuse("Hom has rank < 2 in the box")
    v2 = best[1]
    ratio = t1[1] / t2[1]

    def deg(x):
        return (x[0] ** 2 + n * x[1] ** 2) * ratio

    a, c = deg(v1[3]), deg(v2[3])
    b = deg((v1[3][0] + v2[3][0], v1[3][1] + v2[3][1])) - a - c
    if a.denominator != 1 or b.denominator != 1 or c.denominator != 1:
        raise Refuse(f"non-integral degree form on Hom({q1}, {q2})")
    return kk1.reduce_form((int(a), int(b), int(c)))


def same_up_to_orientation(a, b):
    a, b = kk1.reduce_form(a), kk1.reduce_form(b)
    return a == b or kk1.conj(a) == b


def decompositions(R, window_factor=1):
    """unordered pairs {q1, q2} of CM curves with T(E1 x E2) = R up to orientation, reported up to simultaneous conjugation."""
    R = kk1.reduce_form(R)
    detR = kk1.det(R)
    n = squarefree_part(detR)
    forms = curve_forms(n, window_factor * detR)
    dk = field_of(kk1.det(forms[0]))[2] if forms else None
    found, n_pairs = set(), 0
    for i, q1 in enumerate(forms):
        f1 = field_of(kk1.det(q1))[1]
        for q2 in forms[i:]:
            f2 = field_of(kk1.det(q2))[1]
            T = transcendental_form(q1, q2, n)
            n_pairs += 1
            l = f1 * f2 // gcd(f1, f2)
            if kk1.det(T) != l * l * dk:
                raise Refuse(f"det T != lcm(f1, f2)^2 |d_K| on {q1} x {q2}: {kk1.det(T)} vs {l * l * dk}")
            if same_up_to_orientation(T, R):
                found.add(kk1.pair_key(q1, q2))
    return sorted(found), n_pairs


# ---------------------------------------------------------------- explicit isomorphisms (independent of the lattice T)
def in_lattice(z, t):
    """z in <1, t> for z, t in K as (x, y) = x + y sqrt(-n), Im t != 0."""
    y = z[1] / t[1]
    x = z[0] - y * t[0]
    return x.denominator == 1 and y.denominator == 1


def find_isomorphism(pair1, pair2, n, dens=(1, 2, 3, 4, 6), R=3):
    """M in GL_2(K) with M (<1,t_a> + <1,t_b>) = <1,t_c> + <1,t_d>: M maps the four generators into the target lattice and
    N(det M) equals the ratio of covolumes, so the image has index 1. Returns M as strings, or None (not found in the box)."""
    (qa, qb), (qc, qd) = pair1, pair2
    ta, tb, tc, td = (tau(q, n) for q in (qa, qb, qc, qd))
    target = (tc[1] * td[1]) / (ta[1] * tb[1])
    one = (Fr(1), Fr(0))
    for den in dens:
        vals = [(Fr(x, den), Fr(y, den)) for x in range(-R * den, R * den + 1) for y in range(-R * den, R * den + 1)
                if abs(Fr(x, den)) <= R and abs(Fr(y, den)) <= R]
        # the four entries are constrained independently: x maps <1, t_src> into <1, t_dst>
        def hom(t_src, t_dst):
            return [x for x in vals if in_lattice(x, t_dst) and in_lattice(mul(x, t_src, n), t_dst)]

        As, Cs, Bs, Ds = hom(ta, tc), hom(ta, td), hom(tb, tc), hom(tb, td)
        ads = [(a, d, mul(a, d, n)) for a in As for d in Ds]
        bcs = [(b, c, mul(b, c, n)) for b in Bs for c in Cs]
        for a, d, ad in ads:
            for b, c, bc in bcs:
                dt = (ad[0] - bc[0], ad[1] - bc[1])
                if dt[0] ** 2 + n * dt[1] ** 2 == target:
                    return [[f"{z[0]} + {z[1]} sqrt(-{n})" for z in row] for row in ((a, b), (c, d))]
    return None


def describe(q, n):
    A, B, C = q
    D = kk1.det(q)
    _n, f, dk = field_of(D)
    return {"form": [A, B, C], "disc": -D, "conductor": f, "tau": f"({-B} + sqrt(-{D})) / {2 * A}",
            "self_conjugate": kk1.conj(q) == q}


def run(emit=False):
    cert = json.loads(KK1_CERT.read_text())["result"]
    if not cert["control_AK_orientifold_column_reproduced"]:
        raise Refuse("the KK1 certificate does not carry a reproduced orientifold column")
    Rs = sorted({tuple(h) for r in cert["census"] for h in r["kummer_half_forms"] if h})
    table = {}
    def entry(R):
        decs, n_pairs = decompositions(R)
        n = squarefree_part(kk1.det(R))
        isos = []
        for (p1, p2) in zip(decs, decs[1:]):          # a chain of explicit isomorphisms links all decompositions
            M = find_isomorphism(p1, p2, n)
            isos.append({"from": [list(q) for q in p1], "to": [list(q) for q in p2], "M": M})
        return {"R": list(R), "det_R": kk1.det(R), "field": f"Q(sqrt(-{n}))", "pairs_examined": n_pairs,
                "n_decompositions": len(decs), "decompositions": [[describe(a, n), describe(b, n)] for a, b in decs],
                "explicit_isomorphisms": isos, "all_isomorphisms_exhibited": all(i["M"] is not None for i in isos)}, decs

    for R in Rs:
        table[R], _ = entry(R)
    # control (a): the printed example R = (12 6; 6 12), i.e. the form (6, 6, 6): both printed factorizations must be found
    ex_entry, ex = entry((6, 6, 6))
    ex_printed = [kk1.pair_key((1, 1, 1), (1, 0, 27)), kk1.pair_key((1, 0, 3), (1, 1, 7))]
    ex_ok = all(p in ex for p in ex_printed)
    ex_extra = [[list(a), list(b)] for a, b in ex if (a, b) not in ex_printed]
    # comparison (b), NOT a pass/fail control: A-K's remark that no ambiguity occurs for Table 1
    ak_R = sorted({tuple(h) for r in cert["census"] if r["flux"] == cert["chi_over_24"] for h in r["kummer_half_forms"] if h})
    uniq = {str(list(R)): table[R]["n_decompositions"] for R in ak_R}
    uniq_ok = all(v == 1 for v in uniq.values())
    multi = [list(R) for R in Rs if table[R]["n_decompositions"] > 1]
    none = [list(R) for R in Rs if table[R]["n_decompositions"] == 0]
    isos_ok = all(t["all_isomorphisms_exhibited"] for t in table.values()) and ex_entry["all_isomorphisms_exhibited"]

    sel = {}
    for name, d in sorted(cert["selected_candidates_slice"].items()):
        sel[name] = [{"flux": r["flux"], "n_M2": r["n_M2"], "kummer_partner": r["partner"], "R": r["abelian_surface_form"],
                      "decompositions": table[tuple(r["abelian_surface_form"])]["decompositions"]}
                     for r in d["rows"] if r["partner_is_kummer"]]

    res = {"n_abelian_forms": len(Rs), "abelian_forms": [table[R] for R in Rs],
           "control_AK_example_reproduced": ex_ok, "AK_example": ex_entry, "AK_example_factorizations_not_printed": ex_extra,
           "AK_table1_uniqueness_remark_holds": uniq_ok, "AK_table1_decomposition_counts": uniq,
           "discrepancy_with_literature_remark": None if uniq_ok else {
               "remark": "A-K p.12: 'In our cases, listed in table 1, such an ambiguity never occurs.'",
               "finding": "for the abelian-surface forms listed under forms_with_several_decompositions that are Kummer halves of "
                          "Table 1 entries, two products C x C' with non-isomorphic C' have the same transcendental lattice, and an "
                          "explicit isomorphism between them is exhibited (explicit_isomorphisms)",
               "status": "RECORDED, not adjudicated: the remark may intend a narrower notion of factorization than 'unordered pair "
                         "of isomorphism classes of elliptic curves'; neither the certificate nor the paper is edited"},
           "forms_with_several_decompositions": multi, "forms_with_no_decomposition": none,
           "all_isomorphisms_exhibited": isos_ok,
           "selected_candidates_slice": sel}
    ok = ex_ok and not none and isos_ok
    res["verdict"] = ("DECOMPOSITIONS_FOUND_FOR_EVERY_KUMMER_FACTOR; A-K EXAMPLE FOUND; EVERY MULTIPLE DECOMPOSITION CERTIFIED BY AN "
                      "EXPLICIT ISOMORPHISM" + ("" if uniq_ok else "; A-K UNIQUENESS REMARK NOT REPRODUCED (recorded)")) if ok else "FAIL"
    if emit and ok:
        c = {"certificate": "KK2_KUMMER_PRODUCT_DECOMPOSITIONS",
             "work_package": "WP-KK2 (under D36', 2026-11-29; a record, not a gate; never scored)",
             "checker": "checkers/check_KK2_kummer_product_decompositions.py",
             "checker_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
             "tier": "B for the lattice computation and the search inside the stated window (complete if det T = lcm(f1, f2)^2 |d_K| "
                     "holds in general; that identity is asserted on every pair examined and is not proved here); L for the model "
                     "statement that gives the pairs a meaning (A-K section 2.3)",
             "inputs": {"sha256": {"data/certificates/KK1_K3xK3_FLUX_CENSUS.json": hashlib.sha256(KK1_CERT.read_bytes()).hexdigest()}},
             "result": res,
             "not_claimed": [
                 "which of C, C' is the torus and which gives the axio-dilaton: A-K's reading allows both, and several decompositions "
                 "of one surface are several orientifold limits",
                 "the orientation of T: pairs are reported up to simultaneous complex conjugation",
                 "any Kaehler modulus, radius or metric of a torus: only complex structures appear, so nothing here evaluates the "
                 "dual-scale bound tr G + tr G^-1 >= 2d, which is a statement about metrics",
                 "that a torus of this model is the E or E' of Reading S (D29' stands)",
                 "any selection or ranking, any observable, any lifting of F5b (ledger items 4, 8, 9, 13, 14)"],
             "generated_by": "Claude (Fable 5.2), Stream 2, 2026-11-29",
             "verified_by": "checkers/test_KK2_kummer_product_decompositions_controls.py", "reviewed_by": "N"}
        OUT.write_text(json.dumps(c, indent=2) + "\n")
        print("wrote", OUT)
    return res, ok


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--emit", action="store_true")
    a = ap.parse_args(argv)
    res, ok = run(a.emit)
    for t in res["abelian_forms"]:
        ds = "; ".join(f"{d[0]['form']} x {d[1]['form']}" for d in t["decompositions"])
        print(f"R = {t['R']} (det {t['det_R']}, {t['field']}): {t['n_decompositions']} decomposition(s) of {t['pairs_examined']} pairs: {ds}")
    print("A-K example (6,6,6): both printed factorizations found:", res["control_AK_example_reproduced"],
          "| further ones:", res["AK_example_factorizations_not_printed"])
    print("A-K Table 1 counts:", res["AK_table1_decomposition_counts"], "| uniqueness remark holds:", res["AK_table1_uniqueness_remark_holds"])
    print("several decompositions:", res["forms_with_several_decompositions"], "| none:", res["forms_with_no_decomposition"],
          "| all explicit isomorphisms exhibited:", res["all_isomorphisms_exhibited"])
    print("verdict:", res["verdict"])
    return 0 if ok else 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Refuse as ex:
        print("REFUSED:", ex)
        sys.exit(2)
