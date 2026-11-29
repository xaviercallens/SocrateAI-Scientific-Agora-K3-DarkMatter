#!/usr/bin/env python3
"""check_KK1_k3xk3_flux_census.py -- WP-KK1 (opened by D33', 2026-11-29): an exact census of the integral four-form
fluxes of type G1 = Re(gamma Omega_1 ^ conj(Omega_2)) on S1 x S2, S_j attractive K3 surfaces, with (1/2) G^2 <= 24.

THIS IS A STATEMENT ABOUT THE MODEL K3 x K3 OF THE CITED LITERATURE. It is mathematics (Tier B) on top of literature
statements (Tier L). It is NOT the program's compactification, it poses no tadpole for the cooper families (ledger item 4,
F5b stays), it ranks nothing (ledger items 8, 9, 13), and it has no physical reading here.

LITERATURE INPUT (Tier L; PDFs hash-pinned in docs/literature/MANIFEST.md, read as page images 2026-11-29)
  A-K = Aspinwall-Kallosh hep-th/0506014: eq. (2) n_M2 + G^2/2 = 24; eqs. (3)-(4) the G1 flux; Thm 2 (both surfaces
        attractive); eqs. (18)-(22) T_j = <p_j, q_j> with Gram (2a b; b 2c), Omega_j = p_j + tau_j q_j; Thm 3; Table 1.
  BKW = Braun-Kimura-Watari 1401.5908: eq. (28) (1/2) G1.G1 <= 24; Table 2 (66 entries); the identifications of section
        2.1 (S1 <-> S2, and simultaneous complex conjugation of both surfaces).
  Shioda-Inose (via A-K p.6, Moore Thm 4.3.2): attractive K3 surfaces <-> proper classes of positive even binary forms.

WHAT IS COMPUTED HERE (exact integers / Fractions; no floats; nothing copied from the tables)
  Conventions: a form (a, b, c) is a x^2 + b x y + c y^2, Gram ((2a, b), (b, 2c)), D = 4ac - b^2 > 0, tau = (-b + i sqrt D)/(2c),
  reduced: |b| <= a <= c, and b >= 0 when |b| = a or a = c. G = sum N_ij e_i (x) f_j with (e_1, e_2) = (p_1, q_1), (f_1, f_2) =
  (p_2, q_2), N an integer 2x2 matrix (T_1 (x) T_2 is primitive in H^2 (x) H^2 because each T_j is primitive).
  1. METHOD A (type condition). G has no (2,0)(x)(2,0) + c.c. component iff <G, Omega_1 (x) Omega_2> = 0, i.e.
     v_1^T Q_1 N Q_2 v_2 = 0 with v_j = (1, tau_j). Evaluated exactly in Q(sqrt D_1, sqrt D_2).
  2. METHOD B (parametrization). G = Re(gamma Omega_1 (x) conj Omega_2) gives N_11 = Re gamma, N_21 = Re(gamma tau_1),
     N_12 = Re(gamma conj tau_2), N_22 = Re(gamma tau_1 conj tau_2). gamma is recovered from (N_11, N_21); N_12, N_22 follow.
     Both methods must agree on every flux found, and G^2 = tr(N^T Q_1 N Q_2) must equal (1/2)|gamma|^2 (D_1/c_1)(D_2/c_2).
  3. COMPLETENESS BOUND (derived here, same idea as A-K eqs. (26)-(31)). With Omega.conj(Omega) = D/c, |tau|^2 = a/c and
     D >= 3ac for reduced forms:  N_11 != 0 => G^2 >= (9/2) N_11^2 a_1 a_2;  N_21 != 0 => G^2 >= (9/2) N_21^2 c_1 a_2;
     N_12 != 0 => G^2 >= (9/2) N_12^2 a_1 c_2;  N_22 != 0 => G^2 >= (9/2) N_22^2 c_1 c_2.  (N_21, N_22) = (0, 0) is impossible for
     G != 0 (gamma tau_1 = i t forces Re(i t conj tau_2) = t Im tau_2 != 0), likewise (N_12, N_22). Hence c_1, c_2 <= 2 G^2_max / 9
     and |N_ij| <= sqrt(2 G^2_max / 9): for G^2 <= 48, c <= 10 and |N_ij| <= 3. The four inequalities are asserted on every flux
     found, and the controls re-run the search in a strictly larger box.
  4. CENSUS: every (flux, unordered pair of proper classes up to simultaneous conjugation) with a non-zero flux, flux =
     G^2/2 <= 24, and the number of integer matrices N realising it (N and -N both counted; not reduced by automorphisms).
  5. POSITIVE CONTROLS: the flux-24 block must equal A-K Table 1 (13 pairs); the whole census must equal BKW Table 2 as a set
     of (flux, pair); both read from refs/k3xk3_flux_tables_ak_bkw.json after that file's internal consistency checks.
  6. RECORD (no gate, no score): the rows in which a factor is the transcendental form of a C6-selected candidate (read from
     C6_SELECTED_CANDIDATE.json), and the BASE RATE: which reduced classes of small D occur in the census at all.

NOT CLAIMED: see the certificate's not_claimed block.

Usage: python3 checkers/check_KK1_k3xk3_flux_census.py [--emit]
Controls: checkers/test_KK1_k3xk3_flux_census_controls.py
Generated-by: Claude (Fable 5.2), Stream 2, 2026-11-29 | Verified-by: controls + two published tables | Reviewed-by: N
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import sys
from fractions import Fraction as Fr
from math import isqrt
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
CERTS = REPO / "data" / "certificates"
REFS = REPO / "refs" / "k3xk3_flux_tables_ak_bkw.json"
SELECTED = CERTS / "C6_SELECTED_CANDIDATE.json"
OUT = CERTS / "KK1_K3xK3_FLUX_CENSUS.json"

CHI_OVER_24 = 576 // 24          # chi(K3 x K3) = 24^2 (A-K eq. (2); BKW eq. (17))
G2_MAX = 2 * CHI_OVER_24
BASE_RATE_DMAX = 24


class Refuse(RuntimeError):
    pass


# ---------------------------------------------------------------- binary forms
def det(q):
    a, b, c = q
    return 4 * a * c - b * b


def gram(q):
    a, b, c = q
    return ((2 * a, b), (b, 2 * c))


def reduce_form(q):
    """proper (SL(2,Z)) reduction of a positive definite form a x^2 + b x y + c y^2."""
    a, b, c = q
    if a <= 0 or c <= 0 or det(q) <= 0:
        raise Refuse(f"not positive definite: {q}")
    while True:
        if a > c:
            a, b, c = c, -b, a
            continue
        if not (-a < b <= a):
            k = (a - b) // (2 * a)          # b + 2ak in (-a, a]
            a, b, c = a, b + 2 * a * k, c + b * k + a * k * k
            continue
        break
    if a == c and b < 0:
        b = -b
    return (a, b, c)


def conj(q):
    return reduce_form((q[0], -q[1], q[2]))


def reduced_forms(cmax):
    out = []
    for c in range(1, cmax + 1):
        for a in range(1, c + 1):
            for b in range(-a + 1, a + 1):
                if a == c and b < 0:
                    continue
                out.append((a, b, c))
    return sorted(out)


def pair_key(q1, q2):
    """unordered pair of proper classes, up to simultaneous conjugation (BKW section 2.1)."""
    q1, q2 = reduce_form(q1), reduce_form(q2)
    return min(tuple(sorted(p)) for p in ((q1, q2), (conj(q1), conj(q2))))


# ---------------------------------------------------------------- the flux
def g_squared(N, q1, q2):
    Q1, Q2 = gram(q1), gram(q2)
    return sum(N[i][j] * N[k][m] * Q1[i][k] * Q2[j][m] for i, j, k, m in itertools.product(range(2), repeat=4))


def type_ok(N, q1, q2):
    """METHOD A: <G, Omega_1 (x) Omega_2> = 0, exactly."""
    Q1, Q2 = gram(q1), gram(q2)
    M = [[sum(Q1[i][k] * N[k][m] * Q2[m][j] for k in range(2) for m in range(2)) for j in range(2)] for i in range(2)]
    D1, D2 = det(q1), det(q2)
    r1, s1 = Fr(-q1[1], 2 * q1[2]), Fr(1, 2 * q1[2])        # tau_j = r_j + i s_j sqrt(D_j)
    r2, s2 = Fr(-q2[1], 2 * q2[2]), Fr(1, 2 * q2[2])
    A = M[0][0] + M[0][1] * r2 + M[1][0] * r1 + M[1][1] * r1 * r2      # rational part
    E = -M[1][1] * s1 * s2                                              # coefficient of sqrt(D1 D2)
    B = M[1][0] * s1 + M[1][1] * r2 * s1                                # coefficient of i sqrt(D1)
    C = M[0][1] * s2 + M[1][1] * r1 * s2                                # coefficient of i sqrt(D2)
    s = isqrt(D1 * D2)
    if s * s == D1 * D2:                                                # sqrt(D2) = s / sqrt(D1)
        return A + E * s == 0 and B * D1 + C * s == 0
    # D1 D2 is not a square: 1 and sqrt(D1 D2) are independent over Q, and so are sqrt(D1), sqrt(D2)
    # (their ratio is irrational; D > 0 is never a square times -1, and if D1 were a square then D2 is not, and conversely)
    return A == 0 and E == 0 and B == 0 and C == 0


def from_gamma(n11, n21, q1, q2):
    """METHOD B: recover gamma = x + i u sqrt(D1) from (N11, N21); return (N as Fractions, |gamma|^2) or None."""
    D1, D2 = det(q1), det(q2)
    s = isqrt(D1 * D2)
    if s * s != D1 * D2:
        return None
    r1, s1 = Fr(-q1[1], 2 * q1[2]), Fr(1, 2 * q1[2])
    r2, s2 = Fr(-q2[1], 2 * q2[2]), Fr(1, 2 * q2[2])
    x = Fr(n11)
    u = Fr(n11) * r1 - n21                    # N21 = x r1 - u s1 D1
    u = u / (s1 * D1)
    t2 = s2 * Fr(s, D1)                       # conj tau_2 = r2 - i t2 sqrt(D1)
    n12 = x * r2 + u * t2 * D1
    re_gt1 = x * r1 - u * s1 * D1             # gamma tau_1 = re_gt1 + i im_gt1 sqrt(D1)
    im_gt1 = x * s1 + u * r1
    n22 = re_gt1 * r2 + im_gt1 * t2 * D1
    return ((x, n12), (Fr(n21), n22)), x * x + u * u * D1


def fluxes_fast(q1, q2, g2max):
    """all non-zero integral G1 fluxes with G^2 <= g2max, by METHOD B over the bounded (N11, N21) box, each re-checked by A."""
    R = isqrt(2 * g2max // 9)
    out = []
    D1, D2 = det(q1), det(q2)
    for n11 in range(-R, R + 1):
        for n21 in range(-R, R + 1):
            if n11 == 0 and n21 == 0:
                continue
            got = from_gamma(n11, n21, q1, q2)
            if got is None:
                return []
            NF, gam2 = got
            if any(v.denominator != 1 for row in NF for v in row):
                continue
            N = tuple(tuple(int(v) for v in row) for row in NF)
            g = g_squared(N, q1, q2)
            if g > g2max:
                continue
            if not type_ok(N, q1, q2):
                raise Refuse(f"methods A and B disagree on {q1} {q2} {N}")
            if Fr(g) != gam2 * Fr(D1, q1[2]) * Fr(D2, q2[2]) / 2:
                raise Refuse(f"G^2 formula mismatch on {q1} {q2} {N}")
            if g % 2:
                raise Refuse(f"odd G^2 on {q1} {q2} {N}")
            (a1, _, c1), (a2, _, c2) = q1, q2
            lower = [9 * N[0][0] ** 2 * a1 * a2, 9 * N[1][0] ** 2 * c1 * a2, 9 * N[0][1] ** 2 * a1 * c2, 9 * N[1][1] ** 2 * c1 * c2]
            if any(2 * g < lo for lo in lower) or (N[1][0] == 0 and N[1][1] == 0) or (N[0][1] == 0 and N[1][1] == 0):
                raise Refuse(f"completeness bound violated on {q1} {q2} {N}")
            out.append((N, g))
    return out


def fluxes_brute(q1, q2, g2max, R):
    """METHOD A alone over the full 4-dimensional box |N_ij| <= R (used by the controls)."""
    out = []
    for n in itertools.product(range(-R, R + 1), repeat=4):
        if not any(n):
            continue
        N = ((n[0], n[1]), (n[2], n[3]))
        g = g_squared(N, q1, q2)
        if g <= g2max and type_ok(N, q1, q2):
            out.append((N, g))
    return out


def census(g2max=G2_MAX, cmax=None):
    """{(flux, pair_key): number of integer matrices N}, over all ordered-by-index pairs of reduced forms with c <= cmax."""
    if cmax is None:
        cmax = 2 * g2max // 9
    forms = reduced_forms(cmax)
    res = {}
    for i, q1 in enumerate(forms):
        d1 = det(q1)
        for q2 in forms[i:]:
            p = d1 * det(q2)
            if isqrt(p) ** 2 != p:
                continue                    # A-K Thm 3; that nothing is lost is a control (brute force, METHOD A)
            for _N, g in fluxes_fast(q1, q2, g2max):
                k = (g // 2, pair_key(q1, q2))
                res.setdefault(k, {})[(q1, q2)] = res.get(k, {}).get((q1, q2), 0) + 1
    # one representative ordered pair per key: conjugate copies carry the same count
    out = {}
    for k, reps in res.items():
        counts = set(reps.values())
        if len(counts) != 1:
            raise Refuse(f"conjugate representatives disagree on the count for {k}: {reps}")
        out[k] = counts.pop()
    return out


# ---------------------------------------------------------------- the published tables
def load_tables(path=REFS):
    T = json.loads(Path(path).read_text())
    ak = T["AK_table1"]
    if len(ak) != 13 or sum(r[2] for r in ak) != 8:
        raise Refuse("A-K table: expected 13 rows with 8 ticks")
    ak_keys = []
    for m1, m2, _o in ak:
        if any(m[0] % 2 or m[2] % 2 for m in (m1, m2)):
            raise Refuse("A-K table: odd diagonal entry")
        q1, q2 = (m1[0] // 2, m1[1], m1[2] // 2), (m2[0] // 2, m2[1], m2[2] // 2)
        p = det(q1) * det(q2)
        if isqrt(p) ** 2 != p:
            raise Refuse(f"A-K table: det(Q1 Q2) not a square on {m1} {m2}")
        ak_keys.append(pair_key(q1, q2))
    rows = T["BKW_table2_be_nonneg"] + T["BKW_table2_be_neg"]
    if len(rows) != T["BKW_stated_entry_count"]:
        raise Refuse(f"BKW table: {len(rows)} rows transcribed, the paper states {T['BKW_stated_entry_count']}")
    bkw = set()
    for flux, f1, f2 in rows:
        for f in (f1, f2):
            if not (abs(f[1]) <= f[2] <= f[0]):
                raise Refuse(f"BKW row violates the paper's convention |b| <= c <= a: {f}")
        bkw.add((flux, pair_key(tuple(f1), tuple(f2))))
    for flux in T["BKW_printed_empty_flux_rows"]:
        if any(k[0] == flux for k in bkw):
            raise Refuse(f"BKW table: flux {flux} is recorded as an empty row but has entries")
    if sorted(k for f, k in bkw if f == CHI_OVER_24) != sorted(ak_keys):
        raise Refuse("the flux-24 block of BKW Table 2 is not A-K Table 1")
    ak_ticks = {pair_key((m1[0] // 2, m1[1], m1[2] // 2), (m2[0] // 2, m2[1], m2[2] // 2)): bool(o) for m1, m2, o in ak}
    return {"AK": sorted(ak_keys), "AK_ticks": ak_ticks, "BKW": bkw, "sha256": hashlib.sha256(Path(path).read_bytes()).hexdigest()}


def kummer_half(q):
    """A-K eq. (36): an attractive K3 surface with form Q is a Kummer surface iff Q = 2R for an even form R, i.e. iff a, b, c
    are all even; returns R (reduced) or None. The property is a class invariant (gcd of the coefficients)."""
    a, b, c = reduce_form(q)
    if a % 2 or b % 2 or c % 2:
        return None
    return (a // 2, b // 2, c // 2)


def orientifold_reading(k):
    """A-K section 2.3: the row has a type IIB reading on S x (T^2/Z_2) iff one factor is a Kummer surface."""
    return [list(kummer_half(q)) if kummer_half(q) else None for q in k]


def bkw_notation(q):
    """a reduced form (a, b, c), a <= c, in BKW's [a b c] with c <= a: the basis (q, -p) gives (c, -b, a)."""
    a, b, c = q
    return [c, -b, a] if a != c else [a, b, c]


def run(emit=False, tables_path=REFS, g2max=G2_MAX, cmax=None):
    tabs = load_tables(tables_path)
    cen = census(g2max, cmax)
    keys = set(cen)
    ak_ok = sorted(k for f, k in keys if f == CHI_OVER_24) == tabs["AK"]
    bkw_ok = keys == tabs["BKW"]
    per_flux = {}
    for f, _k in keys:
        per_flux[f] = per_flux.get(f, 0) + 1
    rows = [{"flux": f, "n_M2": CHI_OVER_24 - f, "forms": [list(k[0]), list(k[1])], "D": [det(k[0]), det(k[1])],
             "bkw_notation": [bkw_notation(k[0]), bkw_notation(k[1])], "n_integer_matrices": cen[(f, k)],
             "kummer_half_forms": orientifold_reading(k), "orientifold_reading": any(orientifold_reading(k))}
            for f, k in sorted(keys, key=lambda t: (-t[0], t[1]))]
    # control: the A-K 'O?' column (8 ticks of 13) must be reproduced row by row from the Kummer criterion
    ticks_ok = ak_ok and all(any(orientifold_reading(k)) == tabs["AK_ticks"][k] for f, k in keys if f == CHI_OVER_24)

    sel = json.loads(SELECTED.read_text())["selected"]
    selected = {}
    for name, d in sorted(sel.items()):
        T = reduce_form(tuple(d["T_reduced_form"]))
        if conj(T) != T:
            raise Refuse(f"selected form {T} is not self-conjugate; the slice below would need both orientations")
        sl = []
        for f, k in sorted(keys, key=lambda t: (-t[0], t[1])):
            if T in k:
                other = k[1] if k[0] == T else k[0]
                kh = kummer_half(other)
                sl.append({"flux": f, "n_M2": CHI_OVER_24 - f, "partner": list(other), "partner_D": det(other),
                           "n_integer_matrices": cen[(f, k)],
                           "partner_is_kummer": kh is not None, "abelian_surface_form": list(kh) if kh else None})
        selected[name] = {"T": list(T), "D": det(T), "T_is_kummer": kummer_half(T) is not None, "rows": sl, "n_rows": len(sl),
                          "n_rows_partner_kummer": sum(r["partner_is_kummer"] for r in sl),
                          "distinct_partners": sorted({tuple(r["partner"]) for r in sl})}

    small = [q for q in reduced_forms(BASE_RATE_DMAX) if det(q) <= BASE_RATE_DMAX]
    occurring = {q for _f, k in keys for q in k} | {conj(q) for _f, k in keys for q in k}
    base = {"definition": f"reduced proper classes with D <= {BASE_RATE_DMAX}; 'occurs' = is a factor of at least one census row "
                          "(in either orientation)",
            "n_classes": len(small), "n_occurring": sum(q in occurring for q in small),
            "not_occurring": [list(q) for q in small if q not in occurring]}

    res = {"g2_max": g2max, "chi_over_24": CHI_OVER_24, "c_max_searched": cmax if cmax is not None else 2 * g2max // 9,
           "entry_bound": isqrt(2 * g2max // 9),
           "n_flux_pair_rows": len(keys), "rows_per_flux": {str(f): per_flux[f] for f in sorted(per_flux, reverse=True)},
           "flux_values_with_no_row": [f for f in range(1, CHI_OVER_24 + 1) if f not in per_flux],
           "control_AK_table1_reproduced": ak_ok, "control_BKW_table2_reproduced": bkw_ok,
           "control_AK_orientifold_column_reproduced": ticks_ok,
           "n_rows_with_orientifold_reading": sum(r["orientifold_reading"] for r in rows),
           "census": rows, "selected_candidates_slice": selected, "base_rate": base}
    ok = ak_ok and bkw_ok and ticks_ok
    res["verdict"] = "CENSUS_COMPLETE_FOR_G0_EQ_0; BOTH PUBLISHED TABLES REPRODUCED" if ok else "FAIL"
    if emit and ok:
        cert = {
            "certificate": "KK1_K3xK3_FLUX_CENSUS",
            "work_package": "WP-KK1 (opened by D33', 2026-11-29; a record, not a gate; never scored)",
            "checker": "checkers/check_KK1_k3xk3_flux_census.py",
            "checker_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            "tier": "B for the enumeration (exact arithmetic, two methods, a derived completeness bound, two published tables "
                    "reproduced); L for everything that gives the enumeration a meaning (the supersymmetry condition, the tadpole, "
                    "T_X as the classifying datum of an attractive K3 surface)",
            "model": "M-theory on S1 x S2 (K3 x K3) of Aspinwall-Kallosh / Braun-Kimura-Watari, flux of type G1 only (G0 = 0), "
                     "(1/2) G^2 <= chi/24 = 24 with n_M2 = 24 - (1/2) G^2 >= 0",
            "inputs": {"sha256": {"refs/k3xk3_flux_tables_ak_bkw.json": tabs["sha256"],
                                  "data/certificates/C6_SELECTED_CANDIDATE.json": hashlib.sha256(SELECTED.read_bytes()).hexdigest()}},
            "result": res,
            "not_claimed": [
                "that K3 x K3 is the program's compactification: ledger item 4 is unchanged, the tadpole of the cooper families is "
                "not posed, F5b stays (D33' reads the base question Q1 of 2026-09-21 as 'specified for the K3 x K3 model only')",
                "any selection, ranking or score: the census is symmetric in what it lists, the selected-candidates slice is a "
                "record, and the base-rate block shows how little 'occurs in the list' says",
                "that the selected candidates' surfaces are the surfaces of the cited model: A-K assume smooth surfaces, and the "
                "family member at the selected point has not been examined as a smooth surface (CM-points brief section 4)",
                "anything for G0 != 0: BKW section 5 shows the list changes and finiteness of the set of surfaces can be lost",
                "any fibre type, any gauge group, any statement about an elliptic fibration (ledger items 3, 10)",
                "any observable, mass, coupling or vacuum-energy statement; any moduli-stabilization claim for the program",
                "that the partner surface of a selected candidate is specified by anything in the program: it is not"],
            "generated_by": "Claude (Fable 5.2), Stream 2, 2026-11-29",
            "verified_by": "checkers/test_KK1_k3xk3_flux_census_controls.py", "reviewed_by": "N"}
        OUT.write_text(json.dumps(cert, indent=2) + "\n")
        print("wrote", OUT)
    return res, ok


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--emit", action="store_true")
    a = ap.parse_args(argv)
    res, ok = run(a.emit)
    print("rows (flux, pair):", res["n_flux_pair_rows"], "| per flux:", res["rows_per_flux"])
    print("flux values with no row:", res["flux_values_with_no_row"])
    print("A-K Table 1 reproduced:", res["control_AK_table1_reproduced"], "| BKW Table 2 reproduced:", res["control_BKW_table2_reproduced"])
    print("A-K orientifold column reproduced:", res["control_AK_orientifold_column_reproduced"],
          "| rows with an orientifold reading:", res["n_rows_with_orientifold_reading"])
    for name, d in res["selected_candidates_slice"].items():
        print(f"  {name}: T = {d['T']} (D = {d['D']}, Kummer: {d['T_is_kummer']}): {d['n_rows']} rows, "
              f"{d['n_rows_partner_kummer']} with a Kummer partner; partners {d['distinct_partners']}")
        for r in d["rows"]:
            if r["partner_is_kummer"]:
                print(f"      flux {r['flux']}: partner {r['partner']} = 2 x {r['abelian_surface_form']}")
    b = res["base_rate"]
    print(f"base rate: {b['n_occurring']} of {b['n_classes']} classes with D <= {BASE_RATE_DMAX} occur; not occurring: {b['not_occurring']}")
    print("verdict:", res["verdict"])
    return 0 if ok else 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Refuse as ex:
        print("REFUSED:", ex)
        sys.exit(2)
