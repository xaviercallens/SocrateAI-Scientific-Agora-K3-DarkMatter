#!/usr/bin/env python3
"""
check_s10_dps_bridge.py -- arithmetic bridge between the cooper_s10 sequence
(OEIS A005260, s10(n) = sum_k C(n,k)^4) and the level-10 data printed in
arXiv:2408.02994v1 (Doran, Pioline, Schimannek; "DPS"), Appendix A (A.8) and
Appendix C.9 (C.66)-(C.69).

STATUS: record, not a gate. Tier B. No physical reading. No Kodaira reading
(ledger items 3, 10). Nothing here is about the selector or about any
candidate surface: the objects are q-series, a recurrence and a Laurent
polynomial.

Inputs (all read, none typed in this file):
  refs/recurrences_v1.json                 the frozen cooper_s10 recurrence;
  refs/dps_2408_02994_level10.json         DPS formulas and printed coefficients,
                                           transcribed from page images, with pages;
  refs/zeilberger_certificate_A005260.json a creative-telescoping certificate
                                           produced by Maxima (untrusted input);
  data/certificates/CM_POINTS_RHO20.json   the certified relation 1/z = 16 t + 8 + 1/t
                                           and the eta exponents of t for cooper_s10.

What is computed (exact: integers and Fractions; sympy only for one polynomial
identity):
  B1  CT((1+x)(1+y)(1+z)(1+1/(xyz)))^n = sum_k C(n,k)^4 for n <= CT_ORDER, by
      explicit expansion of the Laurent polynomial. PASS(CT_ORDER): a finite
      order. (The identity for all n is the coefficient extraction stated in
      check_nodality_explicit_models.py, model s10_a.)
  B2  The recurrence of refs equals, as polynomials in n, the one returned with
      the certificate; the certificate is then VERIFIED as a polynomial identity
      in (n, k) after division by C(n+2,k)^4, and the telescoping boundary terms
      vanish (G(n,0) = 0, G(n,k) = 0 for k >= n+3). This proves the recurrence
      of refs for the closed form, for every n >= 0, modulo the correctness of
      sympy's polynomial expansion. It is not a kernel proof.
  B3  DPS (A.8): c10(d) recomputed from the printed formula reproduces the
      printed terms; c10(d) = sum_j C(j, 2j-d) s10(j) for d < N; and
      sum_d c10(d) w^d = F(w (1+w)) mod w^N with F(t) = sum_n s10(n) t^n.
      So c10 is NOT s10: it is s10 after the substitution t = w(1+w).
  B4  The eta quotients of (C.66) and (C.68) reproduce the printed
      q-coefficients, and the printed relation J10+ = J10 + 20/(J10-3) + 5 holds
      to order N.
  B5  u := 1/J10+. The cooper_s10 mirror-map coordinate z(q), obtained two ways
      (certified eta relation; mirror map recomputed from refs), satisfies
      z = u (1 + u) to order N. The map u -> z has degree 2.
  B6  f10(q) := sum_d c10(d) u(q)^d reproduces the printed q-coefficients of
      (C.69), equals sum_n s10(n) z(q)^n (the cooper_s10 holomorphic period in
      its own coordinate), and equals sum_d a_d E2(q^d) with the a_d of (C.69)
      read under DPS's convention (C.3); the combination named E2^(10,+) in
      (C.64) is evaluated too and its agreement or not is recorded.

  B7  Two further printed statements (refs/level10_printed_cooper_gorodetsky.json):
      Gorodetsky Prop. 3.3 prints the Laurent polynomial of B1 for s10 and the
      template tuple of B2; Cooper (2302.00757) Thm 4.2 prints w, 1/X = 1/w + 8 + 16w,
      the recurrence and Z^4 X^3 = (eta1 eta2 eta5 eta10)^4. Checked: the printed
      polynomial expands to the 15 monomials of B1; the printed tuple and the
      printed recurrence are the recurrence of refs; the printed w, X are the
      certified relation; sum s10(n) X^n satisfies the printed eta identity to
      order N.

Verdict S10_DPS_BRIDGE_PASS(N) requires B1-B7. What is NOT claimed: that the
family of DPS "M_10-polarized K3 surfaces" is constructed anywhere (their
Table 6 has no m = 10 row); any lattice statement; that the pencil s10_a is
M_10-polarized; anything beyond the stated orders for the q-series identities.

Controls: checkers/test_s10_dps_bridge_controls.py.

Generated-by: Claude (Fable 5.2), Stream 2 | Verified-by: checkers/test_s10_dps_bridge_controls.py | Reviewed-by: N
"""
import argparse
import hashlib
import json
import sys
from fractions import Fraction as Fr
from math import comb
from pathlib import Path

import sympy as sp

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "checkers"))
import check_inose_model_M7 as M7  # noqa: E402  (exact q-series helpers)
import check_U1_lattice as u1  # noqa: E402

smul, sinv, spow, eta_holo = M7.smul, M7.sinv, M7.spow, M7.eta_product_holo
Refuse, chk = M7.Refuse, M7.chk

N_ORDER = 80
CT_ORDER = 20
AUDIT_DATE = "2026-12-08"
FAMILY = "cooper_s10"
OUT = REPO / "data" / "certificates" / "S10_DPS_BRIDGE.json"
REFS_DPS = REPO / "refs" / "dps_2408_02994_level10.json"
REFS_ZEIL = REPO / "refs" / "zeilberger_certificate_A005260.json"
REFS_REC = REPO / "refs" / "recurrences_v1.json"
REFS_PRINTED = REPO / "refs" / "level10_printed_cooper_gorodetsky.json"
CM_CERT = REPO / "data" / "certificates" / "CM_POINTS_RHO20.json"


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def binom(n, k):
    return comb(n, k) if 0 <= k <= n else 0


def s10(n):
    return sum(comb(n, k) ** 4 for k in range(n + 1))


# ----------------------------------------------------------------------------
# exact series helpers
# ----------------------------------------------------------------------------
def eta_quotient_holo(exps, n):
    """prod_d prod_m (1 - q^{d m})^{e_d}: the eta quotient without its power of q."""
    r = [Fr(1)] + [Fr(0)] * (n - 1)
    for d, e in sorted(exps.items()):
        r = smul(r, eta_holo(n, d, e), n)
    return r


def eta_q_power(exps):
    num = sum(d * e for d, e in exps.items())
    chk(num % 24 == 0, f"eta quotient {exps} has a fractional power of q")
    return num // 24


def poly_of_series(coeffs, x, n):
    """sum_k coeffs[k] x^k for a series x with zero constant term."""
    r = [Fr(0)] * n
    p = [Fr(1)] + [Fr(0)] * (n - 1)
    for c in coeffs[:n]:
        if c:
            r = [r[i] + c * p[i] for i in range(n)]
        p = smul(p, x, n)
    return r


def first_mismatch(a, b, n):
    for i in range(n):
        if a[i] != b[i]:
            return i
    return None


def E2_series(n, step=1):
    r = [Fr(0)] * n
    r[0] = Fr(1)
    for m in range(1, n):
        if step * m < n:
            r[step * m] = Fr(-24 * sum(d for d in range(1, m + 1) if m % d == 0))
    return r


# ----------------------------------------------------------------------------
# the legs
# ----------------------------------------------------------------------------
def leg_B1(ct_order, exponent_bug=False):
    """constant term of P^n by explicit expansion; P = (1+x)(1+y)(1+z)(1+1/(xyz))."""
    P = {}
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1):
                for k in (0, 1):
                    e = (a - k, b - k, c - k) if not exponent_bug else (a - k, b - k, c)
                    P[e] = P.get(e, 0) + 1
    cur = {(0, 0, 0): 1}
    got = [1]
    for _ in range(ct_order):
        nxt = {}
        for (i, j, l), v in cur.items():
            for (a, b, c), w in P.items():
                key = (i + a, j + b, l + c)
                nxt[key] = nxt.get(key, 0) + v * w
        cur = nxt
        got.append(cur.get((0, 0, 0), 0))
    want = [s10(n) for n in range(ct_order + 1)]
    bad = first_mismatch(got, want, ct_order + 1)
    chk(bad is None, f"B1: constant term differs from sum_k C(n,k)^4 at n = {bad}")
    return {"order": ct_order, "terms_checked": ct_order + 1, "last_term": str(got[-1]),
            "monomials_of_P": len(P), "verdict": f"PASS({ct_order})"}


def leg_B2(tamper_certificate=False):
    rec = json.loads(REFS_REC.read_text())["sequences"][FAMILY]
    zc = json.loads(REFS_ZEIL.read_text())
    n, k = sp.symbols("n k")
    loc = {"n": n, "k": k}
    c = [sp.sympify(s, locals=loc) for s in zc["c"]]
    Rn = sp.sympify(zc["R_numerator"], locals=loc)
    Rd = sp.sympify(zc["R_denominator"], locals=loc)
    if tamper_certificate:
        Rn = Rn + k ** 4
    # refs recurrence P0 a(n) + P1 a(n+1) + P2 a(n+2) = 0, coefficient lists low -> high
    P = [sum(int(a) * n ** i for i, a in enumerate(rec["recurrence_coefficients"][key]))
         for key in ("P0", "P1", "P2")]
    same = all(sp.expand(P[i] - c[i]) == 0 for i in range(3))
    chk(same, "B2: the certificate's recurrence is not the recurrence of refs")
    # refs closed form really is s10 on the pinned initial terms
    init = [int(v) for v in rec["initial_terms"]]
    chk(init == [s10(i) for i in range(len(init))], "B2: refs initial terms are not sum_k C(n,k)^4")
    # G(n,k) = R F = Q(n,k) C(n+2,k)^4 / ((n+1)(n+2))^4 with Q := R_numerator (polynomial),
    # because C(n,k) / ((n-k+1)(n-k+2)) = C(n+2,k) / ((n+1)(n+2)).
    chk(sp.expand(Rd - ((n - k + 1) * (n - k + 2)) ** 4) == 0, "B2: unexpected certificate denominator")
    Q = Rn
    chk(sp.expand(Q).is_polynomial(n, k), "B2: certificate numerator is not a polynomial")
    # divide the telescoping relation by C(n+2,k)^4 and clear ((n+1)(n+2))^4:
    #   c0 ((n-k+2)(n-k+1))^4 + c1 ((n+1)(n+2-k))^4 + c2 ((n+1)(n+2))^4
    #     = Q(n,k+1) ((n+2-k)/(k+1))^4 - Q(n,k)
    # Q carries the factor k^4, so Q(n,k+1)/(k+1)^4 is a polynomial.
    Qk1 = sp.expand(Q.subs(k, k + 1))
    quo, rem = sp.div(sp.Poly(Qk1, k, n), sp.Poly(sp.expand((k + 1) ** 4), k, n))
    chk(rem.is_zero, "B2: Q(n,k+1) is not divisible by (k+1)^4")
    lhs = (c[0] * ((n - k + 2) * (n - k + 1)) ** 4 + c[1] * ((n + 1) * (n + 2 - k)) ** 4
           + c[2] * ((n + 1) * (n + 2)) ** 4)
    rhs = quo.as_expr() * (n + 2 - k) ** 4 - Q
    diff = sp.expand(lhs - rhs)
    chk(diff == 0, "B2: the creative-telescoping identity fails as a polynomial identity")
    # boundary: G(n,0) = 0 because Q(n,0) = 0; G(n,k) = 0 for k >= n+3 because C(n+2,k) = 0.
    chk(sp.expand(Q.subs(k, 0)) == 0, "B2: G(n,0) does not vanish")
    # numeric re-check of the recurrence itself on 60 terms (independent of the certificate)
    for m in range(60):
        v = sum(int(P[i].subs(n, m)) * s10(m + i) for i in range(3))
        chk(v == 0, f"B2: recurrence of refs fails on the closed form at n = {m}")
    return {"refs_recurrence_equals_certificate_recurrence": True,
            "telescoping_identity_degree_in_k": int(sp.Poly(lhs, k).degree()),
            "telescoping_identity_holds": True, "boundary_terms_vanish": True,
            "recurrence_rechecked_on_terms": 60,
            "proof_status": "recurrence of refs proved for the closed form for all n >= 0, modulo sympy's "
                            "polynomial arithmetic; not a kernel proof",
            "cooper_template": {"statement": "(n+1)^3 u(n+1) = (2n+1)(a n^2 + a n + b) u(n) - n (c n^2 + d) u(n-1)",
                                "a_b_c_d": cooper_template(P, n)}}


def cooper_template(P, n):
    """read (a, b, c, d) off the refs recurrence shifted to (n+1)^3 u(n+1) = ... form."""
    m = sp.Symbol("m")
    # P0(m) a(m) + P1(m) a(m+1) + P2(m) a(m+2) = 0, put m = n-1
    p0, p1, p2 = (sp.expand(p.subs(n, m - 1)) for p in P)
    chk(sp.expand(p2 - m ** 3 - 3 * m ** 2 - 3 * m - 1) == 0, "template: leading coefficient is not (n+1)^3")
    q1 = sp.Poly(sp.expand(-p1), m)
    quo, rem = sp.div(q1, sp.Poly(2 * m + 1, m))
    chk(rem.is_zero, "template: middle coefficient not divisible by (2n+1)")
    a2, a1, a0 = [quo.coeff_monomial(m ** i) for i in (2, 1, 0)]
    chk(a2 == a1, "template: middle factor is not a n^2 + a n + b")
    q0 = sp.Poly(sp.expand(p0), m)                      # u(n+1) = ... - p0 u(n-1): want -n(c n^2 + d)
    quo0, rem0 = sp.div(q0, sp.Poly(m, m))
    chk(rem0.is_zero and quo0.coeff_monomial(m) == 0, "template: last coefficient is not n (c n^2 + d)")
    return [int(a2), int(a0), int(quo0.coeff_monomial(m ** 2)), int(quo0.coeff_monomial(1))]


def c10_from_A8(d):
    return sum(binom(j, l) ** 4 * binom(j, 2 * j - d) for j in range(d + 1) for l in range(j + 1))


def leg_B3(n, dps, sequence="c10", corrupt=False, wrong_substitution=None):
    if sequence == "c10":
        c = [c10_from_A8(d) for d in range(n)]
        printed = dps["A8"]["printed_terms"]
    else:                                   # negative control: the M_5 list, padded with zeros
        printed = dps["A1_m5"]["printed_terms"]
        c = list(printed) + [0] * (n - len(printed))
    if corrupt:
        c[4] += 1
    m = len(printed)
    chk(c[:m] == printed, "B3: the formula does not reproduce the printed terms")
    s = [s10(j) for j in range(n)]
    lim = n if sequence == "c10" else len(printed)
    for d in range(lim):
        chk(c[d] == sum(binom(j, 2 * j - d) * s[j] for j in range(d + 1)),
            f"B3: c(d) != sum_j C(j,2j-d) s10(j) at d = {d}")
    w = [Fr(0), Fr(1)] + [Fr(0)] * (n - 2)
    if wrong_substitution == "w(1-w)":
        sub = [w[i] - smul(w, w, n)[i] for i in range(n)]
    elif wrong_substitution == "w/(1+w)":
        sub = smul(w, sinv([Fr(1), Fr(1)] + [Fr(0)] * (n - 2), n), n)
    else:
        sub = [w[i] + smul(w, w, n)[i] for i in range(n)]
    F = poly_of_series([Fr(x) for x in s], sub, n)
    bad = first_mismatch(F, [Fr(x) for x in c], lim)
    chk(bad is None, f"B3: sum c(d) w^d != F(substitution) at order {bad}")
    equal_terms = sum(1 for d in range(min(n, 12)) if c[d] == s[d])
    return {"printed_terms_reproduced": m, "transform_checked_to": lim, "substitution": "t = w(1+w)",
            "c10_first_terms": c[:8], "s10_first_terms": s[:8],
            "terms_where_c10_equals_s10_among_first_12": equal_terms,
            "first_index_where_they_differ": next(d for d in range(n) if c[d] != s[d])}


def dps_series(n, dps, tamper_eta=False):
    e66 = {int(k): int(v) for k, v in dps["C66"]["eta_exponents_of_J10_plus_1"].items()}
    e68 = {int(k): int(v) for k, v in dps["C68"]["eta_exponents_of_J10plus_plus_1"].items()}
    if tamper_eta:
        e68 = dict(e68)
        e68[2], e68[5] = e68[2] - 1, e68[5] + 1      # still weight 0, wrong function
    chk(eta_q_power(e66) == -1 and (tamper_eta or eta_q_power(e68) == -1), "B4: eta quotient is not q^-1 * holomorphic")
    H66 = eta_quotient_holo(e66, n)                  # q (J10 + 1)
    H68 = eta_quotient_holo(e68, n)                  # q (J10+ + 1)
    q = [Fr(0), Fr(1)] + [Fr(0)] * (n - 2)
    qJ10 = [H66[i] - q[i] for i in range(n)]         # q J10
    qJp = [H68[i] - q[i] for i in range(n)]          # q J10+
    return qJ10, qJp


def leg_B4(n, dps, tamper_eta=False):
    qJ10, qJp = dps_series(n, dps, tamper_eta)
    for name, ser, key in (("C66", qJ10, "C66"), ("C68", qJp, "C68")):
        for e, v in dps[key]["printed_q_coefficients"].items():
            chk(ser[int(e) + 1] == Fr(int(v)), f"B4: ({name}) printed coefficient of q^{e} not reproduced")
    # printed relation J+ = J + 20/(J - 3) + 5  <=>  (q J+ - q J - 5q)(q J - 3q) = 20 q^2
    q = [Fr(0), Fr(1)] + [Fr(0)] * (n - 2)
    a = [qJp[i] - qJ10[i] - 5 * q[i] for i in range(n)]
    b = [qJ10[i] - 3 * q[i] for i in range(n)]
    prod = smul(a, b, n)
    want = [Fr(20) if i == 2 else Fr(0) for i in range(n)]
    bad = first_mismatch(prod, want, n)
    chk(bad is None, f"B4: printed relation between J10+ and J10 fails at order {bad}")
    return {"C66_printed_coefficients_reproduced": len(dps["C66"]["printed_q_coefficients"]),
            "C68_printed_coefficients_reproduced": len(dps["C68"]["printed_q_coefficients"]),
            "relation_J10plus_J10_verified_to": n, "qJ10plus_first_terms": [str(x) for x in qJp[:8]]}


def cooper_z_from_cert(n, family=FAMILY):
    cm = json.loads(CM_CERT.read_text())
    fam = cm["families"][family]
    rel = fam["relation_1_over_z"]
    alpha, beta, gamma = (Fr(rel[k]) for k in ("alpha", "beta", "gamma"))
    eta = {int(k): int(v) for k, v in fam["eta_exponents_t"].items()}
    chk(eta_q_power(eta) == 1, "B5: t is not q * holomorphic")
    T = eta_quotient_holo(eta, n)
    q = [Fr(0), Fr(1)] + [Fr(0)] * (n - 2)
    qT = smul(q, T, n)
    q2T2 = smul(qT, qT, n)
    den = [gamma * (1 if i == 0 else 0) + beta * qT[i] + alpha * q2T2[i] for i in range(n)]
    return smul(qT, sinv(den, n), n), {"alpha": str(alpha), "beta": str(beta), "gamma": str(gamma),
                                       "eta_exponents_t": eta}


def cooper_z_from_refs(n, family=FAMILY):
    L2, _ = u1.load_operators(family)
    A = u1.holo_series(L2, n)
    h = u1.log_partner(L2, A, n)
    zser = [Fr(0), Fr(1)] + [Fr(0)] * (n - 2)
    qz = u1.smul(zser, u1.sexp(u1.smul(h, u1.sinv(A, n), n), n), n)
    return u1.srevert(qz, n)


def u_series(n, dps, tamper_eta=False):
    _, qJp = dps_series(n, dps, tamper_eta)
    inv = sinv(qJp, n)                               # 1 / (q J+)
    return [Fr(0)] + inv[:n - 1]                     # u = q / (q J+)


def leg_B5(n, dps, family=FAMILY, candidate="u(1+u)", tamper_eta=False, mirror_order=36):
    u = u_series(n, dps, tamper_eta)
    z_cert, rel = cooper_z_from_cert(n, family)
    z_refs = cooper_z_from_refs(mirror_order, family)
    chk(first_mismatch(z_cert, z_refs, mirror_order) is None,
        "B5: z(q) from the certified eta relation disagrees with the mirror map from refs")
    uu = smul(u, u, n)
    if candidate == "u(1+u)":
        w = [u[i] + uu[i] for i in range(n)]
    elif candidate == "u(1-u)":
        w = [u[i] - uu[i] for i in range(n)]
    elif candidate == "u/(1+u)":
        w = smul(u, sinv([(1 if i == 0 else 0) + u[i] for i in range(n)], n), n)
    elif candidate == "u":
        w = list(u)
    else:
        raise Refuse(f"unknown candidate {candidate}")
    bad = first_mismatch(w, z_cert, n)
    chk(bad is None, f"B5: z(q) != {candidate} at order {bad}")
    return {"relation": "z = u (1 + u), u = 1/J10+", "verified_to": n, "degree_of_u_to_z": 2,
            "deck_involution": "u -> -1 - u, i.e. J10+ -> -J10+/(J10+ + 1)",
            "branch_points_in_z": ["-1/4 (u = -1/2)", "infinity (u = infinity)"],
            "z_first_terms": [str(x) for x in z_cert[:8]], "u_first_terms": [str(x) for x in u[:8]],
            "mirror_map_from_refs_agrees_to": mirror_order, "certified_relation": rel}


def leg_B6(n, dps):
    u = u_series(n, dps)
    z_cert, _ = cooper_z_from_cert(n)
    c = [Fr(c10_from_A8(d)) for d in range(n)]
    f = poly_of_series(c, u, n)
    for e, v in dps["C69"]["printed_q_coefficients"].items():
        chk(f[int(e)] == Fr(int(v)), f"B6: (C.69) printed coefficient of q^{e} not reproduced")
    g = poly_of_series([Fr(s10(j)) for j in range(n)], z_cert, n)
    bad = first_mismatch(f, g, n)
    chk(bad is None, f"B6: sum c10(d) u^d != sum s10(n) z^n at order {bad}")
    E = {d: E2_series(n, d) for d in (1, 2, 5, 10)}

    def combo(coeffs, scale=Fr(1)):
        return [scale * sum(Fr(coeffs[str(d)]) * E[d][i] for d in (1, 2, 5, 10)) for i in range(n)]

    c69 = combo(dps["C69"]["as_E2_dtau_coefficients_under_C3"])
    bad69 = first_mismatch(f, c69, n)
    chk(bad69 is None, f"B6: f10 != the (C.69) Eisenstein combination under (C.3) at order {bad69}")
    c64 = combo(dps["C64"]["as_E2_dtau_coefficients_under_C3"], Fr(-1, 12))
    bad64 = first_mismatch(f, c64, n)
    return {"C69_printed_coefficients_reproduced": len(dps["C69"]["printed_q_coefficients"]),
            "f10_first_terms": [str(x) for x in f[:10]],
            "equals_cooper_s10_period_in_z_to": n,
            "equals_C69_eisenstein_combination_under_C3_to": n,
            "f10_as_sum_a_d_E2_q^d": dps["C69"]["as_E2_dtau_coefficients_under_C3"],
            "minus_one_twelfth_of_C64_E2_10_plus_agrees": bad64 is None,
            "minus_one_twelfth_of_C64_first_mismatch_order": bad64,
            "note": "(C.64) and the combination inside (C.69) differ by the sign of the E2^(5)(2 tau) term, as printed"}


def leg_B7(n, b2_template, tamper=False):
    pr = json.loads(REFS_PRINTED.read_text())
    go, co = pr["gorodetsky_2102_11839"], pr["cooper_2302_00757"]["theorem_4_2"]
    x, y, z, nn = sp.symbols("x y z n")
    Lp = sp.sympify(go["proposition_3_3"]["s10_laurent_polynomial"], locals={"x": x, "y": y, "z": z})
    ours = (1 + x) * (1 + y) * (1 + z) * (1 + 1 / (x * y * z))
    chk(sp.simplify(Lp - ours) == 0, "B7: Gorodetsky's printed polynomial is not the polynomial of B1")
    chk(list(go["table_p3"]["a_b_c_d"]) == list(b2_template), "B7: Gorodetsky's tuple is not the recurrence of refs")
    a, b, c, d = b2_template
    mid = sp.sympify(co["recurrence_middle"], locals={"n": nn})
    last = sp.sympify(co["recurrence_last"], locals={"n": nn})
    chk(sp.expand(mid - (2 * nn + 1) * (a * nn ** 2 + a * nn + b)) == 0
        and sp.expand(last + nn * (c * nn ** 2 + d)) == 0, "B7: Cooper's printed recurrence is not the recurrence of refs")
    cm = json.loads(CM_CERT.read_text())["families"][FAMILY]
    chk({int(k): int(v) for k, v in cm["eta_exponents_t"].items()} == {int(k): int(v) for k, v in co["w_eta_exponents"].items()}
        and all(Fr(cm["relation_1_over_z"][k]) == Fr(co["relation_alpha_beta_gamma"][k]) for k in ("alpha", "beta", "gamma")),
        "B7: Cooper's w, X are not the certified relation")
    zq, _ = cooper_z_from_cert(n)
    Z = poly_of_series([Fr(s10(j)) for j in range(n)], zq, n)
    lhs = smul(spow(Z, 4, n), spow(zq, 3, n), n)                       # Z^4 X^3 = q^3 * ...
    e = {int(k): int(v) for k, v in co["Z4_X3_eta_exponents"].items()}
    if tamper:
        e[1] += 24
    chk(sum(k * v for k, v in e.items()) % 24 == 0, "B7: fractional power of q")
    sh = sum(k * v for k, v in e.items()) // 24
    H = eta_quotient_holo(e, n)
    rhs = [Fr(0)] * sh + H[:n - sh]
    bad = first_mismatch(lhs, rhs, n)
    chk(bad is None, f"B7: Z^4 X^3 != (eta1 eta2 eta5 eta10)^4 at order {bad}")
    return {"gorodetsky_polynomial_is_B1": True, "gorodetsky_tuple_is_refs": True,
            "cooper_recurrence_is_refs": True, "cooper_w_X_is_certified_relation": True,
            "cooper_eta_identity_verified_to": n}


def run(n=N_ORDER, ct_order=CT_ORDER, **t):
    dps = json.loads(REFS_DPS.read_text())
    out = {"certificate": "S10_DPS_BRIDGE", "checker": "check_s10_dps_bridge.py", "date": AUDIT_DATE,
           "family": FAMILY, "tier": "B", "status": "record, not a gate",
           "order": n,
           "inputs": {"refs/recurrences_v1.json": sha256(REFS_REC),
                      "refs/dps_2408_02994_level10.json": sha256(REFS_DPS),
                      "refs/zeilberger_certificate_A005260.json": sha256(REFS_ZEIL),
                      "data/certificates/CM_POINTS_RHO20.json": sha256(CM_CERT),
                      "source_pdf_sha256": dps["source"]["pdf_sha256"]}}
    out["B1_constant_term"] = leg_B1(ct_order, exponent_bug=t.get("exponent_bug", False))
    out["B2_recurrence_proof"] = leg_B2(tamper_certificate=t.get("tamper_certificate", False))
    out["B3_A8_transform"] = leg_B3(n, dps, sequence=t.get("sequence", "c10"), corrupt=t.get("corrupt_c10", False),
                                    wrong_substitution=t.get("wrong_substitution"))
    out["B4_eta_quotients"] = leg_B4(n, dps, tamper_eta=t.get("tamper_eta", False))
    out["B5_coordinate"] = leg_B5(n, dps, family=t.get("family", FAMILY), candidate=t.get("candidate", "u(1+u)"))
    out["B6_period"] = leg_B6(n, dps)
    out["B7_printed_level10"] = leg_B7(n, out["B2_recurrence_proof"]["cooper_template"]["a_b_c_d"])
    out["inputs"]["refs/level10_printed_cooper_gorodetsky.json"] = sha256(REFS_PRINTED)
    out["verdict"] = f"S10_DPS_BRIDGE_PASS({n})"
    out["not_claimed"] = [
        "that a family of M_10-polarized K3 surfaces is constructed in the source (its Table 6 has no m = 10 row)",
        "any lattice statement; any statement about a candidate surface or about the selector",
        "that the pencil s10_a of check_nodality_explicit_models.py is M_10-polarized",
        "q-series identities beyond the stated order; the recurrence proof is by sympy, not by a kernel",
        "any Kodaira reading; any physical reading"]
    out["provenance"] = ("Generated-by: Claude (Fable 5.2), Stream 2 | Verified-by: "
                         "checkers/test_s10_dps_bridge_controls.py | Reviewed-by: N")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--order", type=int, default=N_ORDER)
    ap.add_argument("--emit", action="store_true")
    a = ap.parse_args()
    try:
        out = run(a.order)
    except Refuse as e:
        print(f"REFUSED: {e}")
        return 1
    print(out["verdict"])
    for key in ("B1_constant_term", "B2_recurrence_proof", "B3_A8_transform", "B4_eta_quotients",
                "B5_coordinate", "B6_period", "B7_printed_level10"):
        print(f"  {key}: {json.dumps(out[key])[:230]}")
    if a.emit:
        OUT.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
        print(f"wrote {OUT.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
