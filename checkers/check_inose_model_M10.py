#!/usr/bin/env python3
"""
check_inose_model_M10.py -- an explicit Weierstrass model, over the J10+ line, of the
Inose surfaces of the pairs (E_tau, E_10tau), and its relation to cooper_s10.

STATUS: record, not a gate. Tier B. No physical reading. No Kodaira label: only
discriminant-root ORDERS are reported (ledger items 3 and 10). Nothing here is
about the selector.

Why. The repository has an explicit model for level 7 (check_inose_model_M7.py)
and none for level 10. The same construction is run at level 10:
  * Shioda, MPIM 2007-137 (pinned, docs/literature), (1.2)-(1.4): the Inose surface
    F(1) of C1 x C2 is y^2 = x^3 - 3 alpha x + (t + 1/t - 2 beta) with
    alpha^3 = j1 j2, beta^2 = (1 - j1)(1 - j2), j normalised by j(i) = 1.
    Multiplying by t^6: y^2 = x^3 - 3 alpha t^4 x + t^5 (t^2 - 2 beta t + 1).
  * Clingher-Doran math/0602146 and CDLW 0712.1880 (pinned, read for the M7 model):
    the surface is M_n-polarized iff the two curves are cyclically n-isogenous.
For tau in H the pair (J(tau), J(10 tau)) is 10-isogenous, and sigma = J(tau) + J(10 tau),
pi = J(tau) J(10 tau) are functions on X_0(10)+ (Fricke quotient). Its Hauptmodul
x = J10+ is read from refs/dps_2408_02994_level10.json (DPS (C.68)).

What is computed (exact rational arithmetic unless stated):
  M1  x(q) from the eta quotient of refs; the tie to cooper_s10: z = u(1+u), u = 1/x
      (leg B5 of check_s10_dps_bridge.py, re-run here).
  M2  sigma (x+1)^5 and pi (x+1)^7 are polynomials in x of degrees 15 and 18: solved
      on the leading orders, VERIFIED on every remaining order to q^N. PASS(N).
      The exponents and degrees come from the cusp widths of Gamma_0(10).
  M3  exact algebra: 12^6 (x+1)^7 pi = N(x)^3 and 12^6 (x+1)^7 (pi - sigma + 1) = M(x)^2
      with N, M in Z[x] (cube and square roots extracted from the factorisation, then
      re-multiplied); D := sigma^2 - 4 pi factored, odd and even factors separated.
  M4  the model  W_x : y^2 = X^3 - 3 N(x) t^4 X + t^5 (t^2 - 2 M(x) t + 12^6 (x+1)^7),
      integral over Z[x]. Its normal-form invariants are alpha^3 = N^3/(12^6 (x+1)^7) = pi
      and beta^2 = M^2/(12^6 (x+1)^7) = pi - sigma + 1 (scaling t -> lambda t, X -> mu X
      checked symbolically). Weierstrass degrees (4, 7) <= (8, 12): a K3 surface for
      x != -1. Discriminant = const * t^10 * R(t), deg R = 4, so orders 10 at t = 0,
      10 at t = infinity, and the roots of R.
  M5  disc_t(R) factored in Z[x]: the x where roots of R collide. At each irreducible
      factor f the multiplicity pattern of R is computed EXACTLY over Q[x]/(f).
      Orders only.
  M6  each special x is mapped to the cooper coordinate z = (1+x)/x^2 (minimal
      polynomial by resultant) and looked up in CM_POINTS_RHO20.json (cooper_s10
      rows). The three loci of that certificate (z = infinity, 1/16, -1/4) are
      located on the x-line.
  M7  the cooper_s10 period on the x-line: f10^4 = x^6 E4(tau) E4(10 tau) / N(x),
      equivalently f10^4 = x^6 (eta1 eta10)^22 / (eta2 eta5)^14, verified to q^N,
      with f10 = sum s10(n) z^n. PASS(N).
  M8  numeric control (mpmath, 30 digits, Tier B): at the certificate's tau for the
      three loci and at one generic tau, kleinj(tau) + kleinj(10 tau) and the product
      equal sigma(x), pi(x) with x evaluated from the eta quotient.

What is NOT claimed: see `not_claimed` in the certificate and docs/COOPER_S10_K3_AUDIT.md.

Controls: checkers/test_inose_model_M10_controls.py (includes the level-7 positive
control against INOSE_MODEL_M7.json).

Generated-by: Claude (Fable 5.2), Stream 2 | Verified-by: checkers/test_inose_model_M10_controls.py | Reviewed-by: N
"""
import argparse
import json
import sys
from fractions import Fraction as Fr
from pathlib import Path

import mpmath as mp
import sympy as sp

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "checkers"))
import check_inose_model_M7 as M7  # noqa: E402
import check_s10_dps_bridge as br  # noqa: E402

smul, sinv, spow = M7.smul, M7.sinv, M7.spow
Refuse, chk = M7.Refuse, M7.chk

N_ORDER = 90
AUDIT_DATE = "2026-12-08"
FAMILY = "cooper_s10"
LEVEL = 10
OUT = REPO / "data" / "certificates" / "INOSE_MODEL_M10.json"
X, T, XX = sp.symbols("x t X")


def rat(c):
    return sp.Rational(c.numerator, c.denominator)


def dilate(a, k, n):
    r = [Fr(0)] * n
    for i, c in enumerate(a):
        if k * i < n:
            r[k * i] = c
    return r


# ----------------------------------------------------------------------------
# generic fit: (q^a f) * (q (x + c))^b = sum_k p_k q^(a+b-k) (q x)^k
# ----------------------------------------------------------------------------
def fit_polynomial(shifted, a, b, qx, qxc, n):
    """shifted = q^a f(q), holomorphic. Find p_0..p_deg, deg = a + b, with
    f (x + c)^b = sum p_k x^k. The system is triangular because q x = 1 + O(q).
    Returns (coefficients, all remaining orders vanish)."""
    deg = a + b
    lhs = smul(shifted, spow(qxc, b, n), n)
    pw = [[Fr(1)] + [Fr(0)] * (n - 1)]
    for _ in range(deg):
        pw.append(smul(pw[-1], qx, n))
    cols = [[Fr(0)] * (deg - k) + pw[k][:n - (deg - k)] for k in range(deg + 1)]
    p = [Fr(0)] * (deg + 1)
    res = list(lhs)
    for k in range(deg, -1, -1):
        c = res[deg - k]
        p[k] = c
        if c:
            res = [res[j] - c * cols[k][j] for j in range(n)]
    held_out = n - (deg + 1)
    return p, all(r == 0 for r in res), held_out


def series_inputs(n, level=LEVEL, dps=None):
    """q x, q (x + c) for the level's Hauptmodul; q J(q), q^level J(q^level)."""
    if level == 10:
        _, qx = br.dps_series(n, dps)
        q = [Fr(0), Fr(1)] + [Fr(0)] * (n - 2)
        qxc = [qx[i] + q[i] for i in range(n)]
    elif level == 7:                               # positive control: x7 = 1 / z7
        z, _ = br.cooper_z_from_cert(n + 1, "cooper_s7")
        qx = sinv(z[1:n + 1], n)                   # q / z
        qxc = list(qx)
    else:
        raise Refuse(f"no Hauptmodul wired for level {level}")
    qJ = M7.klein_J_times_q(n)
    return qx, qxc, qJ


def sigma_pi(n, level, pair_level=None, dps=None, scramble=False):
    pair_level = pair_level or level
    qx, qxc, qJ = series_inputs(n, level, dps)
    if scramble:
        qx = list(qx)
        qx[5] += 1
    qJL = dilate(qJ, pair_level, n)                # q^L J(q^L)
    q_pi = smul(qJ, qJL, n)                        # q^(L+1) pi
    q_sig = [(qJ[i - (pair_level - 1)] if i >= pair_level - 1 else Fr(0)) + qJL[i] for i in range(n)]
    return qx, qxc, q_pi, q_sig


def cusp_data(level):
    """pole orders of sigma, pi at the cusps of X_0(level)+, from the widths of the cusps
    1/d of Gamma_0(level), level squarefree: width(1/d) = level/d; J(tau) has a pole of
    order width(c), J(level tau) of order width(W c)."""
    chk(all(level % (p * p) for p in range(2, level)), "level not squarefree")
    divs = [d for d in range(1, level + 1) if level % d == 0]
    orbits = {}
    for d in divs:
        orbits.setdefault(frozenset((d, level // d)), (level // d, d))
    out = []
    for key, (w1, w2) in sorted(orbits.items(), key=lambda kv: -max(kv[1])):
        out.append({"cusps_1_over_d": sorted(key), "sigma_pole": max(w1, w2), "pi_pole": w1 + w2})
    return out


def leg_M2(n, level=LEVEL, pair_level=None, dps=None, scramble=False, den_shift=0):
    cd = cusp_data(level)
    chk(len(cd) in (1, 2), "this checker handles one or two cusps on the quotient")
    a_sig, a_pi = cd[0]["sigma_pole"], cd[0]["pi_pole"]
    b_sig, b_pi = (cd[1]["sigma_pole"], cd[1]["pi_pole"]) if len(cd) == 2 else (0, 0)
    if pair_level and pair_level != level:         # wrong-level control: degrees of the offered pair
        a_sig, a_pi = pair_level, pair_level + 1
    b_pi += den_shift
    qx, qxc, q_pi, q_sig = sigma_pi(n, level, pair_level, dps, scramble)
    p_pi, ok_pi, held_pi = fit_polynomial(q_pi, a_pi, b_pi, qx, qxc, n)
    p_sig, ok_sig, held_sig = fit_polynomial(q_sig, a_sig, b_sig, qx, qxc, n)
    return {"cusps": cd, "den_exponents": {"sigma": b_sig, "pi": b_pi},
            "pi_num": p_pi, "sigma_num": p_sig, "pi_ok": ok_pi, "sigma_ok": ok_sig,
            "held_out_orders": {"pi": held_pi, "sigma": held_sig}}


# ----------------------------------------------------------------------------
# exact algebra
# ----------------------------------------------------------------------------
def exact_root(poly, k, name):
    """poly = c * prod f_i^(e_i) with k | e_i and c a k-th power: return its k-th root."""
    c, fl = sp.factor_list(sp.expand(poly))
    chk(all(e % k == 0 for _, e in fl), f"{name}: not a perfect power of order {k}")
    r = sp.Integer(1)
    for g, e in fl:
        r *= g ** (e // k)
    cr = sp.root(c, k)
    chk(cr.is_rational, f"{name}: constant {c} is not a perfect power of order {k}")
    r = sp.expand(cr * r)
    chk(sp.expand(r ** k - poly) == 0, f"{name}: root does not multiply back")
    return r


def leg_M3(m2):
    P = sum(rat(c) * X ** k for k, c in enumerate(m2["pi_num"]))
    S = sum(rat(c) * X ** k for k, c in enumerate(m2["sigma_num"]))
    bs, bp = m2["den_exponents"]["sigma"], m2["den_exponents"]["pi"]
    pi = P / (X + 1) ** bp
    sigma = S / (X + 1) ** bs
    K = sp.Integer(12) ** 6
    Npoly = exact_root(K * P, 3, "12^6 (x+1)^7 pi")
    W2num = sp.expand(sp.cancel(K * (X + 1) ** bp * (pi - sigma + 1)))
    Mpoly = exact_root(W2num, 2, "12^6 (x+1)^7 (pi - sigma + 1)")
    Dnum = sp.expand(sp.cancel((sigma ** 2 - 4 * pi) * K * (X + 1) ** (2 * bs)))
    c, fl = sp.factor_list(Dnum)
    odd = [(g, e) for g, e in fl if e % 2]
    even = [(g, e) for g, e in fl if e % 2 == 0]
    return {"pi": pi, "sigma": sigma, "N": Npoly, "M": Mpoly, "K": K, "bp": bp, "bs": bs,
            "D_num": Dnum, "D_const": c, "D_factors": fl, "D_odd": odd, "D_even": even}


def leg_M4(m3):
    Np, Mp, K, bp = m3["N"], m3["M"], m3["K"], m3["bp"]
    delta = K * (X + 1) ** bp
    a = -3 * Np * T ** 4
    b = T ** 5 * (T ** 2 - 2 * Mp * T + delta)
    # scaling check: t -> lam t, X -> mu X, divide by mu^3; then impose lam^7 = mu^3 (t^7 coefficient 1)
    # and delta lam^5 = mu^3 (t^5 coefficient 1), i.e. lam^2 = delta. alpha = N lam^4/mu^2, beta = M lam^6/mu^3.
    al, be, de, lam = sp.symbols("alpha beta delta lam", positive=True)
    mu3 = lam ** 7
    alpha_nf_cubed = (al * lam ** 4) ** 3 / mu3 ** 2          # (alpha lam^4 / mu^2)^3
    beta_nf_sq = (be * lam ** 6) ** 2 / mu3 ** 2
    chk(sp.simplify(alpha_nf_cubed.subs(lam, sp.sqrt(de)) - al ** 3 / de) == 0, "M4: scaling of alpha")
    chk(sp.simplify(beta_nf_sq.subs(lam, sp.sqrt(de)) - be ** 2 / de) == 0, "M4: scaling of beta")
    chk(sp.simplify(sp.sqrt(de) ** 5 * de / sp.sqrt(de) ** 7 - 1) == 0, "M4: t^5 coefficient")
    chk(sp.cancel(Np ** 3 / delta - m3["pi"]) == 0, "M4: alpha^3 is not pi")
    chk(sp.cancel(Mp ** 2 / delta - (m3["pi"] - m3["sigma"] + 1)) == 0, "M4: beta^2 is not pi - sigma + 1")
    disc = sp.expand(4 * a ** 3 + 27 * b ** 2)
    R = sp.expand((T ** 2 - 2 * Mp * T + delta) ** 2 - 4 * Np ** 3 * T ** 2)
    chk(sp.expand(disc - 27 * T ** 10 * R) == 0, "M4: discriminant is not 27 t^10 R(t)")
    dR = sp.Poly(R, T).degree()
    chk(dR == 4 and sp.Poly(R, T).LC() == 1, "M4: R is not monic of degree 4 in t")
    deg_a, deg_b = sp.Poly(a, T).degree(), sp.Poly(b, T).degree()
    chk(deg_a <= 8 and deg_b <= 12 and not (deg_a <= 4 and deg_b <= 6), "M4: not K3 Weierstrass degrees")
    # minimality at 0 and infinity: not (ord a >= 4 and ord b >= 6)
    chk(not (4 >= 4 and 5 >= 6) and not (8 - deg_a >= 4 and 12 - deg_b >= 6), "M4: not minimal")
    return {"a": a, "b": b, "R": R, "delta": delta,
            "order_at_t_0": 10, "order_at_t_infinity": 24 - 10 - dR,
            "weierstrass_degrees": [int(deg_a), int(deg_b)]}


# ----------------------------------------------------------------------------
# multiplicity pattern of R(t) over Q[x]/(f), f irreducible
# ----------------------------------------------------------------------------
class NF:
    """arithmetic in Q[x]/(f); elements are sympy Poly in x."""

    def __init__(self, f):
        self.f = sp.Poly(f, X, domain="QQ")

    def red(self, a):
        return sp.Poly(a, X, domain="QQ").rem(self.f)

    def inv(self, a):
        return sp.invert(a, self.f)

    def is_zero(self, a):
        return self.red(a).is_zero


def nf_poly_gcd_degree_chain(R, f):
    """degrees of g1 = gcd(R, R'), g2 = gcd(g1, g1'), ... over the field Q[x]/(f).
    Polynomials in t are lists of field elements, low -> high."""
    K = NF(f)

    def trim(p):
        while p and K.is_zero(p[-1]):
            p = p[:-1]
        return p

    def to_list(expr):
        P = sp.Poly(expr, T)
        return trim([K.red(P.coeff_monomial(T ** i)) for i in range(P.degree() + 1)])

    def deriv(p):
        return trim([K.red(i * p[i]) for i in range(1, len(p))])

    def rem(a, b):
        a = list(a)
        ib = K.inv(b[-1])
        while len(a) >= len(b):
            c = K.red(a[-1] * ib)
            sh = len(a) - len(b)
            for i, bc in enumerate(b):
                a[sh + i] = K.red(a[sh + i] - c * bc)
            a = trim(a[:-1]) if K.is_zero(a[-1]) else trim(a)
        return trim(a)

    def gcd(a, b):
        while b:
            a, b = b, rem(a, b)
        return a

    g = to_list(R)
    chain = []
    while len(g) > 1:
        d = deriv(g)
        if not d:
            break
        g = gcd(g, d)
        chain.append(len(g) - 1)
        if len(g) == 1:
            break
    return chain


PATTERN = {(0,): [1, 1, 1, 1], (1, 0): [2, 1, 1], (2, 0): [2, 2], (2, 1, 0): [3, 1], (3, 2, 1, 0): [4]}


def leg_M5(m3, m4, probes=(3, 7, Fr(5, 11))):
    R = m4["R"]
    dR = sp.discriminant(sp.Poly(R, T), T)
    c, fl = sp.factor_list(sp.expand(dR))
    gen = []
    for xv in probes:
        Rv = sp.Poly(R.subs(X, rat(Fr(xv))), T)
        gen.append(sorted([e for _, e in Rv.sqf_list()[1] for _ in range(_.degree())], reverse=True))
    chk(all(g == [1, 1, 1, 1] for g in gen), "M5: generic probes do not give four simple roots")
    rows = []
    for f, e in fl:
        if sp.Poly(f, X).degree() == 0:
            continue
        cusp = sp.expand(f - (X + 1)) == 0
        row = {"factor": str(f), "degree": int(sp.Poly(f, X).degree()), "multiplicity_in_disc_R": int(e),
               "divides": [nm for nm, g in (("N", m3["N"]), ("M", m3["M"]), ("D", m3["D_num"]))
                           if sp.rem(sp.Poly(g, X), sp.Poly(f, X)).is_zero]}
        if cusp:
            row["note"] = "x = -1 is the second cusp of X_0(10)+: the model degenerates, not a K3 member"
            row["orders"] = None
        else:
            chain = tuple(nf_poly_gcd_degree_chain(R, f))
            chk(chain in PATTERN, f"M5: unexpected gcd chain {chain} at {f}")
            row["root_pattern_of_R"] = PATTERN[chain]
            row["orders"] = sorted([10, 10] + PATTERN[chain], reverse=True)
        rows.append(row)
    return {"disc_R_constant": str(c), "generic_orders": [10, 10, 1, 1, 1, 1],
            "generic_probes": [str(p) for p in probes], "special_x": rows}


def z_minpoly(f):
    """minimal polynomial over Q of z = (1+x)/x^2 at a root x of f (f irreducible, f != x)."""
    Z = sp.Symbol("z")
    res = sp.resultant(sp.Poly(f, X), sp.Poly(Z * X ** 2 - X - 1, X), X)
    _, fl = sp.factor_list(sp.expand(res))
    chk(len(fl) == 1, f"z_minpoly: resultant of {f} is not a prime power")
    g = sp.Poly(fl[0][0], Z)
    co = [int(c) for c in g.all_coeffs()[::-1]]
    if co[-1] < 0:
        co = [-c for c in co]
    return co, int(sp.Poly(f, X).degree() // g.degree())


def squarefree_part(r):
    """squarefree integer d with r = d * (rational)^2, r a nonzero rational."""
    r = sp.Rational(r)
    d = 1 if r > 0 else -1
    for p, e in sp.factorint(abs(r.p) * r.q).items():
        if e % 2:
            d *= p
    return int(d)


def leg_M6(m3, m5):
    cm = json.loads(br.CM_CERT.read_text())["families"][FAMILY]
    table = {}
    for r in cm["rows"]:
        if r.get("z_value_if_rational") == "infinity":
            continue
        if r.get("z_minpoly_coeffs_ascending"):
            co = [int(c) for c in r["z_minpoly_coeffs_ascending"]]
        else:
            v = Fr(r["z_value_if_rational"])
            co = [-v.numerator, v.denominator]
        if co[-1] < 0:
            co = [-c for c in co]
        table.setdefault(tuple(co), set()).add((r["D"], tuple(r["T_X_reduced_form_abc"])))
    rows = []
    for row in m5["special_x"]:
        f = sp.sympify(row["factor"], locals={"x": X})
        if row["orders"] is None:
            continue
        if sp.expand(f - X) == 0:
            zc, fib, zs = None, 1, "infinity"
            hit = {(h["D"], tuple(h["T_X_reduced_form_abc"])) for h in cm["locus_hits"]["infinity"]}
        else:
            zc, fib = z_minpoly(f)
            zs = str(Fr(-zc[0], zc[1])) if len(zc) == 2 else f"root of {zc} (ascending)"
            hit = table.get(tuple(zc))
        rows.append({"x_factor": row["factor"], "z": zs, "x_points_per_z_point": fib,
                     "orders": row["orders"], "divides": row["divides"],
                     "in_CM_table": hit is not None,
                     "CM_table_D_and_form": sorted([list(map(lambda v: list(v) if isinstance(v, tuple) else v, h))
                                                    for h in hit]) if hit else None})
    # the three loci of the certificate, on the x-line
    loci = {}
    for zname, xfac in (("infinity", X), ("1/16", None), ("-1/4", None)):
        if xfac is None:
            zv = sp.Rational(zname)
            num = sp.factor_list(sp.expand(zv * X ** 2 - X - 1))[1]
            fs = [str(g) for g, _ in num]
        else:
            fs = ["x"]
        Dzero = all(sp.rem(sp.Poly(m3["D_num"], X), sp.Poly(sp.sympify(s, locals={"x": X}), X)).is_zero for s in fs)
        loci[zname] = {"x_factors": fs, "J1_equals_J2_there": bool(Dzero),
                       "certificate_D": [h["D"] for h in cm["locus_hits"][zname]],
                       "certificate_form": [h["T_X_reduced_form_abc"] for h in cm["locus_hits"][zname]]}
    v0 = {k: str(sp.cancel(m3[k]).subs(X, 0)) for k in ("sigma", "pi")}
    vm2 = {k: str(sp.cancel(m3[k]).subs(X, -2)) for k in ("sigma", "pi")}
    dm2 = sp.cancel(m3["sigma"] ** 2 - 4 * m3["pi"]).subs(X, -2)
    return {"special_points": rows, "certificate_loci_on_x_line": loci,
            "sigma_pi_at_x_0": v0, "sigma_pi_at_x_minus_2": vm2,
            "D_at_x_minus_2": str(dm2), "D_at_x_minus_2_squarefree_part": squarefree_part(dm2),
            "branch_points_of_x_to_z": {"x = 0": "z = infinity", "x = -2": "z = -1/4"}}


def leg_M7(n, m3, dps, wrong_power=None):
    u = br.u_series(n, dps)
    z, _ = br.cooper_z_from_cert(n)
    f = br.poly_of_series([Fr(br.s10(j)) for j in range(n)], z, n)
    f4 = spow(f, 4, n)
    _, qx = br.dps_series(n, dps)
    e = 6 if wrong_power is None else wrong_power
    etaq = br.eta_quotient_holo({1: 22, 10: 22, 2: -14, 5: -14}, n)     # q^-6 (eta1 eta10)^22/(eta2 eta5)^14
    rhs_eta = smul(spow(qx, e, n), etaq, n) if e == 6 else None
    # E4 E4' route: f^4 N(x) = x^6 E4(q) E4(q^10); multiply by q^6
    E4 = M7.eisenstein(n, 3, 240)
    EE = smul(E4, dilate(E4, 10, n), n)
    nc = [Fr(int(c)) for c in sp.Poly(m3["N"], X).all_coeffs()[::-1]]
    pw = [[Fr(1)] + [Fr(0)] * (n - 1)]
    for _ in range(6):
        pw.append(smul(pw[-1], qx, n))
    q6N = [Fr(0)] * n
    for k, c in enumerate(nc):
        for i in range(n - (6 - k)):
            q6N[i + 6 - k] += c * pw[k][i]
    lhs = smul(f4, q6N, n)                                             # q^6 f^4 N
    xe = spow(qx, e, n)
    rhs = smul([Fr(0)] * (6 - e) + xe[:n - (6 - e)] if e <= 6 else xe, EE, n)
    bad = br.first_mismatch(lhs, rhs, n)
    chk(bad is None, f"M7: f10^4 N(x) != x^{e} E4(q) E4(q^10) at order {bad}")
    if rhs_eta is not None:
        chk(br.first_mismatch(f4, rhs_eta, n) is None, "M7: f10^4 != x^6 (eta1 eta10)^22/(eta2 eta5)^14")
    chk(u[1] == 1, "M7: u is not q + ...")
    return {"identity": "f10^4 = x^6 E4(tau) E4(10 tau) / N(x) = x^6 (eta1 eta10)^22 / (eta2 eta5)^14",
            "verified_to": n, "verdict": f"PASS({n})",
            "reading": "f10 equals (E4(tau) E4(10 tau) / (144 N(x)))^(1/4) times (144 x^6)^(1/4); the first factor "
                       "is the weight-2 normalisation attached to the model W_x IF the period of an Inose surface "
                       "is the product of the periods of its two curves (not established here, not pinned)"}


def leg_M8(m3, shift=0):
    mp.mp.dps = 30
    cm = json.loads(br.CM_CERT.read_text())["families"][FAMILY]
    dps = json.loads(br.REFS_DPS.read_text())
    exps = {int(k): int(v) for k, v in dps["C68"]["eta_exponents_of_J10plus_plus_1"].items()}

    def eta(tau):
        q = mp.exp(2j * mp.pi * tau)
        return mp.exp(2j * mp.pi * tau / 24) * mp.qp(q)

    def xval(tau):
        v = mp.mpf(1)
        for d, e in exps.items():
            v *= eta(d * tau) ** e
        return v - 1

    sig = sp.lambdify(X, m3["sigma"], "mpmath")
    pi_ = sp.lambdify(X, m3["pi"], "mpmath")
    pts = {name: mp.mpf(sp.Rational(h[0]["tau"]["re"])) + 1j * mp.sqrt(mp.mpf(sp.Rational(h[0]["tau"]["im_squared"])))
           for name, h in cm["locus_hits"].items()}
    pts["generic"] = mp.mpf("0.137") + 1j * mp.mpf("0.61")
    out = {}
    for name, tau in pts.items():
        xv = xval(tau)
        j1, j2 = mp.kleinj(tau), mp.kleinj(LEVEL * tau)
        if abs(xv + 1) < mp.mpf(10) ** -12:
            raise Refuse(f"M8: {name} sits on the cusp x = -1")
        es = abs(sig(xv) - (j1 + j2) - shift) / (1 + abs(j1 + j2))
        ep = abs(pi_(xv) - j1 * j2) / (1 + abs(j1 * j2))
        chk(es < mp.mpf(10) ** -20 and ep < mp.mpf(10) ** -20, f"M8: numeric control fails at {name}")
        out[name] = {"tau": mp.nstr(tau, 12), "x": mp.nstr(xv, 15), "z_from_x": mp.nstr((1 + xv) / xv ** 2, 12)
                     if abs(xv) > mp.mpf(10) ** -12 else "infinity",
                     "relative_error_sigma": mp.nstr(es, 3), "relative_error_pi": mp.nstr(ep, 3)}
    return out


def run(n=N_ORDER, verbose=False):
    dps = json.loads(br.REFS_DPS.read_text())
    b5 = br.leg_B5(n, dps, mirror_order=30)
    m2 = leg_M2(n, LEVEL, dps=dps)
    chk(m2["pi_ok"] and m2["sigma_ok"], "M2: sigma or pi is not the stated rational function of x")
    m3 = leg_M3(m2)
    m4 = leg_M4(m3)
    m5 = leg_M5(m3, m4)
    m6 = leg_M6(m3, m5)
    m7 = leg_M7(n, m3, dps)
    m8 = leg_M8(m3)
    fs = lambda e: str(sp.factor(e))  # noqa: E731
    out = {"certificate": "INOSE_MODEL_M10", "checker": "check_inose_model_M10.py", "date": AUDIT_DATE,
           "family": FAMILY, "level": LEVEL, "tier": "B", "status": "record, not a gate", "order": n,
           "inputs": {"refs/dps_2408_02994_level10.json": br.sha256(br.REFS_DPS),
                      "refs/recurrences_v1.json": br.sha256(br.REFS_REC),
                      "data/certificates/CM_POINTS_RHO20.json": br.sha256(br.CM_CERT)},
           "sources_read": ["docs/literature/shioda_2007_mpim_137_k3_sphere_packings.txt (1.2)-(1.4)",
                            "docs/literature/arxiv_math_0602146.txt Thm 1.2",
                            "docs/literature/arxiv_0712.1880.txt sec. 3.2",
                            "arXiv:2408.02994v1 (C.68), pinned in LeanMaster papers/foundations"],
           "M1_coordinate": {"x": "J10+ (DPS (C.68))", "relation_to_cooper_z": b5["relation"],
                             "verified_to": b5["verified_to"]},
           "M2_invariants": {"cusps": m2["cusps"], "sigma": f"({fs(sum(rat(c) * X ** k for k, c in enumerate(m2['sigma_num'])))}) / (x + 1)^{m2['den_exponents']['sigma']}",
                             "pi": f"({fs(sum(rat(c) * X ** k for k, c in enumerate(m2['pi_num'])))}) / (x + 1)^{m2['den_exponents']['pi']}",
                             "held_out_orders": m2["held_out_orders"], "verdict": f"PASS({n})"},
           "M3_algebra": {"N": str(m3["N"]), "M_factored": fs(m3["M"]), "constant": "12^6 = " + str(m3["K"]),
                          "D_numerator_factored": fs(m3["D_num"]),
                          "D_odd_factors": [[str(g), int(e)] for g, e in m3["D_odd"]],
                          "D_even_factors": [[str(g), int(e)] for g, e in m3["D_even"]]},
           "M4_model": {"equation": "y^2 = X^3 - 3 N(x) t^4 X + t^5 (t^2 - 2 M(x) t + 12^6 (x+1)^7)",
                        "normal_form_invariants": "alpha^3 = pi, beta^2 = pi - sigma + 1 (Shioda (1.4))",
                        "discriminant": "27 t^10 R(t), R = (t^2 - 2 M t + 12^6 (x+1)^7)^2 - 4 N^3 t^2",
                        "weierstrass_degrees": m4["weierstrass_degrees"],
                        "order_at_t_0": m4["order_at_t_0"], "order_at_t_infinity": m4["order_at_t_infinity"]},
           "M5_orders": m5, "M6_loci": m6, "M7_period": m7, "M8_numeric_control": m8,
           "verdict": f"INOSE_MODEL_M10_PASS({n})",
           "not_claimed": [
               "any Kodaira fibre type (ledger items 3, 10): orders only",
               "that W_x is M_10-polarized as a proved statement: it is the reading of the pinned sources (Tier L) "
               "applied to a 10-isogenous pair; no lattice is computed from W_x here",
               "that the Picard-Fuchs operator of W_x was computed from W_x: M7 is an identity between modular "
               "forms; the step from W_x to its period is not established here",
               "that the pencil 1 - t P = 0 of the Laurent polynomial is birational to W_x or to a quotient of it",
               "that the family over the cooper line z is M_10-polarized: the model lives over the x-line, "
               "which is a double cover of the z-line",
               "anything about a candidate surface or the selector; any physical reading"],
           "provenance": ("Generated-by: Claude (Fable 5.2), Stream 2 | Verified-by: "
                          "checkers/test_inose_model_M10_controls.py | Reviewed-by: N")}
    out["_internal"] = {"m2": m2, "m3": m3, "m4": m4}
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
    out.pop("_internal")
    print(out["verdict"])
    for k in ("M2_invariants", "M3_algebra", "M4_model", "M7_period"):
        print(f"  {k}: {json.dumps(out[k])[:600]}")
    for r in out["M6_loci"]["special_points"]:
        print("  special:", json.dumps(r))
    print("  loci:", json.dumps(out["M6_loci"]["certificate_loci_on_x_line"]))
    print("  numeric:", json.dumps(out["M8_numeric_control"]))
    if a.emit:
        OUT.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
        print(f"wrote {OUT.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
