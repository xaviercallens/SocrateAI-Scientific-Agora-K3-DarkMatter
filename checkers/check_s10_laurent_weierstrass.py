#!/usr/bin/env python3
"""
check_s10_laurent_weierstrass.py -- the invariants of an elliptic fibration with two
fibres of order 10 on the Laurent pencil of cooper_s10, compared with those of the
Inose model W_x (T0's answer of 2026-12-08, "Oui, calculer l'equation";
briefs/T0_DECISIONS_2026_12_08_STREAM2.md).

STATUS: record, not a gate. Tier B. Two layers:
  - at each probe value of h, exact rational arithmetic, with the eliminant computed by
    saturation and elimination (legs V1-V3);
  - on the generic member, h symbolic: exact identities over Q(h) (legs W0-W3). The
    forms A, B and the four critical points are registered in a witness file and
    verified by substitution; they were found by interpolation, and nothing rests on
    how they were found.
No physical reading, nothing about the selector, nothing about X_3 or X_4.

Objects (as in check_s10_laurent_junction.py). S_L: closure of
(1+x)(1+y)(1+z)(1+xyz) = L xyz, L = h^2/(1+h), h the J_10^+ coordinate.
W_x: y^2 = X^3 - 3 N(x) t^4 X + t^5 (t^2 - 2 M(x) t + 12^6 (x+1)^7).

The registered configuration (WITNESS). Two fibres F1, F2 (nine curves each, in the
extended E8 diagram), a section, a residual divisor R and a tri-degree (a, b, c) with
F1 + R and F2 + R numerically equal to a D_x + b D_y + c D_z. It was found by an
integer programme over the 240 configurations of the junction certificate (an
exploration, not versioned); nothing rests on how it was found: every property is
re-verified here.

Legs.
  V0  (pure Python) the witness against the junction certificate: both fibres are
      extended E8 diagrams, F1 = F2 numerically, F1 + R - (a D_x + b D_y + c D_z) is
      in the radical, the section meets the fibre class once.
  V1  (SageMath, checkers/s10_laurent_weierstrass_leg.sage) per probe h: the forms A
      and B of tri-degree (a, b, c) vanishing along F1 + R, resp. F2 + R, exist and
      are unique (kernels of dimension 1); their orders of vanishing along every curve
      are re-verified with the curve parameter symbolic. Since div(A) - (F1 + R) is
      then effective and numerically trivial, div(A) = F1 + R, div(B) = F2 + R, and
      u = A/B has divisor F1 - F2: an elliptic parameter. u restricted to the section
      has degree 1. The critical values of u on S_L away from A B = 0 are the roots
      of a polynomial in t computed by saturation and elimination (Singular).
  V2  (pure Python, sympy) second system for part of V1: A is identically zero on
      the lines and conics of F1, B on those of F2, read from the forms as strings,
      with the curves rebuilt by the junction checker's own constructors; and neither
      is zero on the section.
  V3  (pure Python) the normal form. A Weierstrass fibration over P^1 of a K3 with
      vanishing orders (4, 5, 10) at t = 0 and t = infinity is, after scaling,
      y^2 = X^3 - 3 alpha t^4 X + t^5 (t^2 - 2 beta t + 1); its other singular fibres
      are at the roots of (t^2 - 2 beta t + 1)^2 - 4 alpha^3 t^2 (expanded here, not
      typed). From the eliminant q of V1, with u = c t: c^2, beta^2 and alpha^3 are
      rational expressions in the coefficients of q, and q must satisfy one relation
      (c^4 = q_0): a test that can fail. Then alpha^3 and beta^2 are compared with
      pi(x) and pi(x) - sigma(x) + 1 of the model certificate at x = -h/(h+1) and at
      x = h.
  V4  (D46' extended to the pencil member by T0 on 2026-12-08) fibre types of the
      exhibited fibration, from the pinned table and the vanishing orders of the
      normal form: (4, 5, 10) at 0 and infinity, (0, 0, 1) at the four simple roots.

Generic member (h symbolic; data/certificates/S10_LAURENT_WEIERSTRASS_QH_WITNESS.json).
  W0  (SageMath, checkers/s10_laurent_weierstrass_generic_leg.sage) with h and the
      curve parameter both symbolic, A and B vanish along every curve of F1 + R, resp.
      F2 + R, to exactly the registered order; u has degree 1 on the section. In
      Q(h)[t]/(Q): the registered points (X(t), Y(t), Z(t)) lie on the surface, on the
      fibre u = t, and are critical points of u; B, x, y, z and a partial derivative
      of F are invertible there; Q is a squarefree quartic with Q(0) != 0. So the four
      roots of Q are four singular fibres other than u = 0, infinity, hence all of
      them (Euler number 24 = 10 + 10 + 4).
  W1  (sympy, second system for the last step) from the registered Q alone: c^4 = q0
      and (alpha^3, beta^2) = (pi, pi - sigma + 1)(-h/(h+1)), as identities in Q(h);
      and not the same at x = h.
  W2  (pure Python, exact fractions; second system for W0's substitution, at numeric h
      only) at each probe and at further values of h, the registered points
      specialised satisfy the same equations in Q[t]/(Q_h).
  W3  (link between the two layers) at each probe, the specialised Q equals the
      eliminant of V1, obtained there by saturation and elimination, and the
      specialised A and B are proportional to the forms V1 found.
What the generic statement is: identities in Q(h), i.e. on the generic member. For a
given value of h they specialise outside a finite set which this module does not
determine (zeros of denominators, values where Q acquires a multiple root, where the
configuration of curves degenerates). The probes are verified on their own.
What W0 does not re-do: the intersection numbers (V0 reads them on the junction
certificate, computed at three values of h; that they are those of the generic member
is the constancy of intersection numbers in a family, an argument, not a computation).

What is NOT computed: the Weierstrass equation of the fibration by an explicit change
of coordinates on the cubic fibre. Its normal form is determined by the fibre
configurations at u = 0, infinity (Kodaira's classification gives the orders
(4, 5, 10)) and by the positions of the four other singular fibres.

What equality of (alpha^3, beta^2) gives: the two surfaces carry elliptic fibrations
with section and the same normal form, hence are isomorphic over an algebraic closure
(the scalings use a square root and a cube root). Nothing over Q is claimed.

NOT claimed: the statement at every individual h (see above); an isomorphism over
Q; the Picard-Fuchs operator of W_x; anything at a special member; any Kodaira type
for a locus of the cooper line (ledger item 3 stands); any physical reading.

If SageMath is not installed the checker re-verifies V0, V2, V3, V4, W1, W2, W3 from
the stored outputs of V1 and W0 and says so (clause `sage_leg_not_rerun`).

Controls: checkers/test_s10_laurent_weierstrass_controls.py.

Generated-by: Claude (Fable 5.2), Stream 2 | Verified-by: checkers/test_s10_laurent_weierstrass_controls.py | Reviewed-by: N
"""
import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
from pathlib import Path

import sympy as sp

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "checkers"))
import check_s10_laurent_junction as J          # noqa: E402
import check_inose_model_M10_fibre_types as FT  # noqa: E402

OUT = REPO / "data" / "certificates" / "S10_LAURENT_WEIERSTRASS.json"
LEG = REPO / "checkers" / "s10_laurent_weierstrass_leg.sage"
GLEG = REPO / "checkers" / "s10_laurent_weierstrass_generic_leg.sage"
QH_WITNESS = REPO / "data" / "certificates" / "S10_LAURENT_WEIERSTRASS_QH_WITNESS.json"
EXTRA_H = ["2", "7", "-3", "11/3"]          # further values of h for the numeric substitution W2
AUDIT_DATE = "2026-12-08"
H_PROBES = ["3", "-3/4", "5/2", "-5"]

WITNESS = {
    "degree": [1, 4, 7],
    "F1": {"L[y=inf,z=0]": 6, "C[yz,0]": 3, "L[x=inf,z=0]": 4, "Einf/m1/0": 2, "Em1/inf/0": 5, "L[x=m1,z=0]": 4,
           "L[x=m1,y=0]": 3, "L[y=0,z=m1]": 2, "Einf/0/m1": 1},
    "F2": {"E0/m1/inf": 6, "L[x=0,y=m1]": 3, "L[x=0,z=inf]": 4, "L[y=0,z=inf]": 2, "L[y=m1,z=inf]": 5,
           "L[x=m1,z=inf]": 4, "C[xy,1]": 3, "E0/inf/m1": 2, "L[y=inf,z=m1]": 1},
    "R": {"L[x=inf,y=m1]": 1, "L[x=m1,z=0]": 1, "L[x=0,z=m1]": 1, "L[y=m1,z=0]": 5, "L[y=0,z=inf]": 2,
          "L[y=inf,z=m1]": 1, "C[xz,3]": 2, "C[yz,1]": 1, "Em1/0/inf": 4, "Em1/inf/0": 1, "E0/inf/m1": 1,
          "Einf/m1/0": 4},
    "section": "L[x=inf,z=m1]",
}

Refuse, chk = J.Refuse, J.chk


# ---------------------------------------------------------------- V0
def leg_V0(w=WITNESS):
    cert = json.loads(J.OUT.read_text())
    names, G = cert["G3_lattice"]["names"], cert["G3_lattice"]["gram"]
    N = {nm: i for i, nm in enumerate(names)}
    n = len(names)
    for key in ("F1", "F2"):
        chk(tuple(w[key].values()) == J.MARKS, f"V0: {key} does not carry the marks of the extended E8 diagram in order")
        chk(all(nm in N for nm in w[key]), f"V0: {key} names an unknown curve")
        chk(J.is_e8_tilde(G, tuple(N[nm] for nm in w[key])), f"V0: {key} is not an extended E8 diagram")

    def vec(d):
        v = [0] * n
        for nm, m in d.items():
            chk(nm in N, f"V0: unknown curve {nm}")
            v[N[nm]] += m
        return v
    F1, F2, R = vec(w["F1"]), vec(w["F2"]), vec(w["R"])
    chk(all(m > 0 for m in w["R"].values()), "V0: R is not effective")
    chk(J.mat_vec(G, F1) == J.mat_vec(G, F2), "V0: the two fibres are not numerically equal")
    D = [0] * n
    D[0], D[1], D[2] = w["degree"]
    diff = [a + b - c for a, b, c in zip(F1, R, D)]
    chk(all(c == 0 for c in J.mat_vec(G, diff)), "V0: F1 + R is not numerically a D_x + b D_y + c D_z")
    FG = J.mat_vec(G, F1)
    chk(FG[N[w["section"]]] == 1 and G[N[w["section"]]][N[w["section"]]] == -2, "V0: the section does not meet F once")
    chk(J.dot(F1, FG) == 0, "V0: F^2 != 0")
    return {"F_dot_D": FG[:3], "junction_certificate": J.sha256(J.OUT)}


# ---------------------------------------------------------------- V1
def sage_leg(h, w=WITNESS, timeout=3000):
    exe = shutil.which("sage")
    if not exe:
        return None
    with tempfile.TemporaryDirectory() as d:
        wf = Path(d) / "witness.json"
        wf.write_text(json.dumps(w))
        script = Path(d) / LEG.name
        script.write_text(LEG.read_text())
        r = subprocess.run([exe, str(script), str(h), str(wf)], capture_output=True, text=True, timeout=timeout, cwd=d)
    line = [ln for ln in r.stdout.splitlines() if ln.startswith("JSON")]
    chk(r.returncode == 0 and line, f"V1: SageMath leg failed at h = {h}: {(r.stderr or r.stdout)[-400:]}")
    return json.loads(line[0][4:])


def check_V1(o):
    h = o["h"]
    chk(o["kernel_dim_A"] == 1 and o["kernel_dim_B"] == 1,
        f"V1: forms not unique at h = {h}: kernel dimensions {o['kernel_dim_A']}, {o['kernel_dim_B']}")
    chk(o["orders_A_ok"] and o["orders_B_ok"], f"V1: an order of vanishing is too small at h = {h}")
    chk(o["u_on_section_degree"] == 1, f"V1: u has degree {o['u_on_section_degree']} on the section at h = {h}")
    chk(o["critical_locus_dimension"] == 0, f"V1: critical locus not finite at h = {h}")
    chk(len(o["eliminant"]) == 5 and o["eliminant_squarefree"], f"V1: the eliminant is not a squarefree quartic at h = {h}")


# ---------------------------------------------------------------- V2
def labelled_curves(h):
    """lines and conics with the junction certificate's names; a conic is named by the node it passes through."""
    curves = {nm: par for nm, (par, _) in J.make_lines().items()}
    tpl = J.conics_template(h)
    out = {}
    for pos, (par, gens) in enumerate(tpl):
        which = pos // 2
        a, b = par[2]                                   # (z0 : z1), z = b/a
        z0v = None if a.eval(0) == 0 else b.eval(0) / a.eval(0)
        zinf = None
        if a.degree() == b.degree():
            zinf = b.LC() / a.LC()
        if zinf == -1 and z0v != -1:
            idx = 0 if which == 0 else 3
        elif z0v == -1 and zinf != -1:
            idx = 1 if which == 0 else 2
        else:
            raise Refuse("V2: a conic is not identified by its node")
        chk(idx not in out, "V2: two conics with the same label")
        out[idx] = (par, gens)
    for pr in J.PAIRS:
        for q, (par, gens) in out.items():
            curves["C[%s,%d]" % (pr, q)] = J.permute(par, gens, J.PERM[pr])[0]
    return curves


def parse_form(txt):
    loc = {str(v): v for v in (J.X0, J.X1, J.Y0, J.Y1, J.Z0, J.Z1)}
    return sp.sympify(txt.replace("^", "**"), locals=loc)


def leg_V2(o, w=WITNESS):
    h = sp.Rational(o["h"])
    curves = labelled_curves(h)
    A, B = parse_form(o["A"]), parse_form(o["B"])
    PA, PB = sp.Poly(A, J.X0, J.X1, J.Y0, J.Y1, J.Z0, J.Z1), sp.Poly(B, J.X0, J.X1, J.Y0, J.Y1, J.Z0, J.Z1)
    for nm, Pf in (("A", PA), ("B", PB)):
        chk(all(m[2 * k] + m[2 * k + 1] == w["degree"][k] for m in Pf.monoms() for k in range(3)),
            f"V2: {nm} is not of tri-degree {w['degree']}")
    nA = [nm for nm in w["F1"] if not nm.startswith("E")]
    nB = [nm for nm in w["F2"] if not nm.startswith("E")]
    chk(all(J.ev(A, curves[nm]).is_zero for nm in nA), f"V2: A is not zero on a curve of F1 at h = {o['h']}")
    chk(all(J.ev(B, curves[nm]).is_zero for nm in nB), f"V2: B is not zero on a curve of F2 at h = {o['h']}")
    sec = curves[w["section"]]
    a, b = J.ev(A, sec), J.ev(B, sec)
    chk(not a.is_zero and not b.is_zero, "V2: A or B vanishes identically on the section")
    g = sp.gcd(a, b)
    da, db = sp.quo(a, g).degree(), sp.quo(b, g).degree()
    chk(max(da, db) == 1, f"V2: u has degree {max(da, db)} on the section")
    return {"curves_of_F1_checked": len(nA), "curves_of_F2_checked": len(nB), "u_on_section_degree": max(da, db)}


# ---------------------------------------------------------------- V3
def normal_form_formulas():
    """the quartic of the normal form after u = c t, and the extraction formulas, verified symbolically."""
    t, u, al3, be, c = sp.symbols("t u alpha3 beta c")
    quartic = sp.expand((t ** 2 - 2 * be * t + 1) ** 2 - 4 * al3 * t ** 2)
    qu = sp.Poly(sp.expand(c ** 4 * quartic.subs(t, u / c)), u)
    chk(qu.LC() == 1, "V3: the scaled quartic is not monic")
    q0, q1, q2, q3 = [qu.coeff_monomial(u ** k) for k in range(4)]
    c2 = sp.simplify(q1 / q3)
    b2 = sp.simplify(q3 ** 2 / (16 * c2))
    a3 = sp.simplify((2 + 4 * b2 - q2 / c2) / 4)
    chk(sp.simplify(c2 - c ** 2) == 0 and sp.simplify(b2 - be ** 2) == 0 and sp.simplify(a3 - al3) == 0
        and sp.simplify(q0 - c2 ** 2) == 0, "V3: extraction formulas are wrong")
    a4, a6 = -3 * sp.Symbol("alpha") * t ** 4, t ** 5 * (t ** 2 - 2 * be * t + 1)
    disc = sp.expand(4 * a4 ** 3 + 27 * a6 ** 2)
    chk(sp.expand(disc - 27 * t ** 10 * quartic.subs(al3, sp.Symbol("alpha") ** 3)) == 0, "V3: discriminant of the normal form")
    return {"quartic_in_t": str(quartic), "relation": "c^4 = q0 with c^2 = q1/q3",
            "beta^2": "q3^2/(16 c^2)", "alpha^3": "(2 + 4 beta^2 - q2/c^2)/4"}


def invariants(elim):
    """(alpha^3, beta^2, c^2) from the eliminant, low -> high coefficients; refuses if the relation fails."""
    co = [Fraction(v) for v in elim]
    chk(len(co) == 5 and co[4] != 0, "V3: the eliminant is not a quartic")
    q0, q1, q2, q3 = [v / co[4] for v in co[:4]]
    chk(q1 != 0 and q3 != 0, "V3: beta = 0, the formulas do not apply")
    c2 = q1 / q3
    chk(c2 * c2 == q0, "V3: the eliminant does not satisfy c^4 = q0: it is not the quartic of a normal form")
    b2 = q3 * q3 / (16 * c2)
    a3 = (2 + 4 * b2 - q2 / c2) / 4
    return a3, b2, c2


def model_invariants(xv):
    x = sp.Symbol("x")
    m = json.loads(J.MODEL.read_text())
    Np = sp.sympify(m["M3_algebra"]["N"], locals={"x": x})
    Mp = sp.sympify(m["M3_algebra"]["M_factored"], locals={"x": x})
    den = sp.Integer(12) ** 6 * (x + 1) ** 7
    xv = sp.Rational(xv)
    chk(den.subs(x, xv) != 0, "V3: x = -1")
    pi_, pms = (Np ** 3 / den).subs(x, xv), (Mp ** 2 / den).subs(x, xv)
    return Fraction(int(pi_.p), int(pi_.q)), Fraction(int(pms.p), int(pms.q))


def leg_V3(o):
    h = Fraction(o["h"])
    a3, b2, c2 = invariants(o["eliminant"])
    deck = -h / (h + 1)
    at_deck, at_h = model_invariants(deck), model_invariants(h)
    return {"alpha^3": str(a3), "beta^2": str(b2), "c^2": str(c2),
            "x_deck": str(deck), "equal_at_x_deck": (a3, b2) == at_deck, "equal_at_x_h": (a3, b2) == at_h,
            "model_pi_at_x_deck": str(at_deck[0]), "model_pi_minus_sigma_plus_1_at_x_deck": str(at_deck[1])}


# ---------------------------------------------------------------- V4
def leg_V4():
    rows = json.loads(FT.TABLE.read_text())["rows"]
    return {"authorisation": "D46' extended to the pencil member, T0, 2026-12-08 (AskUserQuestion: 'Etendre D46' au pinceau')",
            "scope": "the exhibited fibration on S_L only; no type is attached to a locus of the cooper line",
            "orders_at_0_and_infinity": [4, 5, 10], "type_at_0_and_infinity": FT.fibre_type(4, 5, 10, rows),
            "orders_at_the_four_simple_roots": [0, 0, 1], "type_at_the_four_simple_roots": FT.fibre_type(0, 0, 1, rows),
            "table": J.sha256(FT.TABLE)}


# ---------------------------------------------------------------- generic member
H = sp.Symbol("h")


def load_qh(path=QH_WITNESS):
    return json.loads(Path(path).read_text())


def sage_generic_leg(w=WITNESS, qw=None, timeout=3000):
    exe = shutil.which("sage")
    if not exe:
        return None
    qw = load_qh() if qw is None else qw
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / "witness.json").write_text(json.dumps(w))
        (Path(d) / "qh.json").write_text(json.dumps(qw))
        script = Path(d) / GLEG.name
        script.write_text(GLEG.read_text())
        r = subprocess.run([exe, str(script), "witness.json", "qh.json", str(J.MODEL)], capture_output=True, text=True,
                           timeout=timeout, cwd=d)
    line = [ln for ln in r.stdout.splitlines() if ln.startswith("JSON")]
    chk(r.returncode == 0 and line, f"W0: SageMath generic leg failed: {(r.stderr or r.stdout)[-400:]}")
    return json.loads(line[0][4:])


def check_W0(o):
    chk(o["tri_degree_ok"], "W0: A or B is not of the registered tri-degree")
    chk(o["orders_A_exact"] and o["orders_B_exact"], "W0: an order of vanishing is not the registered one (h symbolic)")
    chk(o["u_on_section_degree"] == 1, "W0: u is not of degree 1 on the section")
    bad = [k for k, v in o["substitution"].items() if v is not True]
    chk(not bad, f"W0: substitution over Q(h) fails: {bad}")
    inv = o["invariants"]
    chk(inv["c^4_eq_q0"] and inv["equal_at_x_deck"], "W0: the invariants are not those of W at x = -h/(h+1)")


def _rf(txt):
    return sp.sympify(txt.replace("^", "**"), locals={"h": H})


def leg_W1(qw):
    """from the registered quartic alone: identities in Q(h), by sympy."""
    q0, q1, q2, q3 = [_rf(c) for c in qw["Q"]]
    c2 = sp.cancel(q1 / q3)
    chk(sp.cancel(c2 ** 2 - q0) == 0, "W1: the registered quartic does not satisfy c^4 = q0")
    b2 = sp.cancel(q3 ** 2 / (16 * c2))
    a3 = sp.cancel((2 + 4 * b2 - q2 / c2) / 4)
    x = sp.Symbol("x")
    m = json.loads(J.MODEL.read_text())
    Np = sp.sympify(m["M3_algebra"]["N"], locals={"x": x})
    Mp = sp.sympify(m["M3_algebra"]["M_factored"], locals={"x": x})
    den = sp.Integer(12) ** 6 * (x + 1) ** 7
    pi_, pms = Np ** 3 / den, Mp ** 2 / den
    eq = {}
    for name, xv in (("x_deck", -H / (H + 1)), ("x_h", H)):
        eq[name] = bool(sp.cancel(a3 - pi_.subs(x, xv)) == 0 and sp.cancel(b2 - pms.subs(x, xv)) == 0)
    return {"c^2": str(sp.factor(c2)), "alpha^3": str(sp.factor(a3)), "beta^2": str(sp.factor(b2)),
            "L_times_c^2": str(sp.cancel(c2 * H ** 2 / (1 + H))),
            "equal_at_x_deck": eq["x_deck"], "equal_at_x_h": eq["x_h"]}


def _tmul(a, b, q):
    """product in Q[t]/(t^4 + q3 t^3 + q2 t^2 + q1 t + q0); a, b, q lists of 4 Fractions."""
    r = [Fraction(0)] * 7
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                r[i + j] += ai * bj
    for k in (6, 5, 4):
        c = r[k]
        if c:
            for j in range(4):
                r[k - 4 + j] -= c * q[j]
    return r[:4]


def _affine(form_txt, hv):
    """the form at h = hv in the chart x0 = y0 = z0 = 1, as a sympy Poly in (x, y, z)."""
    loc = {str(v): v for v in (J.X0, J.X1, J.Y0, J.Y1, J.Z0, J.Z1)}
    loc["h"] = H
    e = sp.sympify(form_txt.replace("^", "**"), locals=loc).subs(H, hv).subs({J.X0: 1, J.Y0: 1, J.Z0: 1})
    return sp.Poly(sp.expand(e), J.X1, J.Y1, J.Z1)


def numeric_substitution(qw, hv):
    """W2 at one value of h: the registered points, specialised, in Q[t]/(Q_h). Returns the list of failed tests."""
    hv = sp.Rational(hv)
    fr = lambda e: Fraction(int(sp.Rational(e).p), int(sp.Rational(e).q))
    spec = {}
    for k in ("X", "Y", "Z", "Q"):
        vals = []
        for c in qw[k]:
            n, d = sp.fraction(sp.together(_rf(c)))
            dv = d.subs(H, hv)
            chk(dv != 0, f"W2: a denominator vanishes at h = {hv}")
            vals.append(fr(n.subs(H, hv) / dv))
        spec[k] = vals
    q = spec["Q"]
    one, tb = [Fraction(1), 0, 0, 0], [Fraction(0), Fraction(1), 0, 0]
    pw = {}
    for name, n in (("X", 3), ("Y", 12), ("Z", 12)):
        lst = [one]
        for _ in range(n):
            lst.append(_tmul(lst[-1], spec[name], q))
        pw[name] = lst

    def ev(P):
        acc = [Fraction(0)] * 4
        for (i, j, k), c in P.terms():
            term = _tmul(_tmul(pw["X"][i], pw["Y"][j], q), pw["Z"][k], q)
            cf = fr(c)
            acc = [a + cf * b for a, b in zip(acc, term)]
        return acc
    sub = lambda u, v: [a - b for a, b in zip(u, v)]
    zero = lambda u: all(c == 0 for c in u)
    x, y, z = J.X1, J.Y1, J.Z1
    F = sp.Poly(sp.expand((1 + hv) * (1 + x) * (1 + y) * (1 + z) * (1 + x * y * z) - hv ** 2 * x * y * z), x, y, z)
    A, B = _affine(qw["A"], hv), _affine(qw["B"], hv)
    a, b = ev(A), ev(B)
    gF = [ev(F.diff(v)) for v in (x, y, z)]
    gU = [sub(_tmul(b, ev(A.diff(v)), q), _tmul(a, ev(B.diff(v)), q)) for v in (x, y, z)]
    failed = []
    if not zero(ev(F)):
        failed.append("on_the_surface")
    if not zero(sub(a, _tmul(tb, b, q))):
        failed.append("on_the_fibre_u_eq_t")
    if not all(zero(sub(_tmul(gF[i], gU[j], q), _tmul(gF[j], gU[i], q))) for i, j in ((0, 1), (0, 2), (1, 2))):
        failed.append("critical_point_of_u")
    if zero(b):
        failed.append("B_not_zero")
    return failed, [str(c) for c in q]


def leg_W2(qw, hs):
    res = {}
    for hv in hs:
        failed, _ = numeric_substitution(qw, hv)
        chk(not failed, f"W2: at h = {hv} the registered points fail: {failed}")
        res[str(hv)] = "ok"
    return {"values_of_h": list(res), "tests_per_value": ["on_the_surface", "on_the_fibre_u_eq_t", "critical_point_of_u",
                                                         "B_not_zero"], "n": len(res)}


def _proportional(P1, P2):
    d1, d2 = dict(P1.terms()), dict(P2.terms())
    if set(d1) != set(d2) or not d1:
        return False
    m0 = next(iter(d1))
    return all(sp.Rational(d1[m]) * sp.Rational(d2[m0]) == sp.Rational(d2[m]) * sp.Rational(d1[m0]) for m in d1)


def leg_W3(qw, probes):
    """the specialised generic data against what V1 computed at each probe by another method."""
    for p in probes:
        hv = sp.Rational(p["h"])
        el = [Fraction(v) for v in p["V1"]["eliminant"]]
        qs = [Fraction(int(v.p), int(v.q)) for v in (sp.Rational(sp.cancel(_rf(c).subs(H, hv))) for c in qw["Q"])]
        chk([v / el[4] for v in el[:4]] == qs, f"W3: the registered quartic at h = {p['h']} is not the eliminant of V1")
        for nm in ("A", "B"):
            loc = {str(v): v for v in (J.X0, J.X1, J.Y0, J.Y1, J.Z0, J.Z1)}
            mine = sp.Poly(sp.expand(sp.sympify(p["V1"][nm].replace("^", "**"), locals=loc).subs({J.X0: 1, J.Y0: 1, J.Z0: 1})),
                           J.X1, J.Y1, J.Z1)
            chk(_proportional(_affine(qw[nm], hv), mine),
                f"W3: the registered form {nm} at h = {p['h']} is not proportional to the form V1 found")
    return {"probes": [p["h"] for p in probes], "quartic_equals_eliminant": True, "forms_proportional": True}


# ---------------------------------------------------------------- run
def run(h_probes=H_PROBES, stored=None, use_sage=True):
    out = {"certificate": "S10_LAURENT_WEIERSTRASS", "checker": "checkers/check_s10_laurent_weierstrass.py",
           "date": AUDIT_DATE, "family": "cooper_s10",
           "tier": "B (exact identities over Q(h) on the generic member; exact at each probe by a second method)",
           "status": "record, not a gate",
           "authorisation": "T0 answers of 2026-12-08 (briefs/T0_DECISIONS_2026_12_08_STREAM2.md)",
           "inputs": {"INOSE_MODEL_M10.json": J.sha256(J.MODEL), "S10_LAURENT_JUNCTION.json": J.sha256(J.OUT),
                      "s10_laurent_weierstrass_leg.sage": J.sha256(LEG),
                      "s10_laurent_weierstrass_generic_leg.sage": J.sha256(GLEG),
                      "S10_LAURENT_WEIERSTRASS_QH_WITNESS.json": J.sha256(QH_WITNESS)},
           "witness": WITNESS, "h_probes": list(h_probes)}
    out["V0_witness"] = leg_V0()
    out["V3_normal_form"] = normal_form_formulas()
    have_sage = use_sage and shutil.which("sage") is not None
    if have_sage:
        with ThreadPoolExecutor(max_workers=len(h_probes) + 1) as ex:
            fut = ex.submit(sage_generic_leg)
            legs = list(ex.map(sage_leg, h_probes))
            w0 = fut.result()
        out["V1_clause"] = None
    else:
        chk(stored is not None, "SageMath is not installed and no stored certificate is available")
        legs = [p["V1"] for p in stored["probes"]]
        chk("generic_member" in stored, "the stored certificate has no generic-member block")
        w0 = stored["generic_member"]["W0"]
        chk([p["h"] for p in legs] == [str(sp.Rational(h)) for h in h_probes], "stored probes do not match")
        out["V1_clause"] = "sage_leg_not_rerun"
    probes = []
    for o in legs:
        check_V1(o)
        v2 = leg_V2(o)
        v3 = leg_V3(o)
        chk(v3["equal_at_x_deck"], f"V3: the invariants at h = {o['h']} are not those of W at x = -h/(h+1)")
        probes.append({"h": o["h"], "L": o["L"], "V1": o, "V2": v2, "V3": v3})
    out["probes"] = probes
    same = {}
    for p in probes:
        same.setdefault(p["L"], []).append(p["h"])
    out["members_reached_by_two_probes"] = {L: hs for L, hs in same.items() if len(hs) > 1}
    out["V4_fibre_types"] = leg_V4()
    qw = load_qh()
    check_W0(w0)
    w1 = leg_W1(qw)
    chk(w1["equal_at_x_deck"] and not w1["equal_at_x_h"], "W1: the identity in h does not hold at x = -h/(h+1), or holds at x = h")
    chk(w1["L_times_c^2"] == "1", "W1: c^2 is not 1/L")
    out["generic_member"] = {
        "witness_file": "data/certificates/S10_LAURENT_WEIERSTRASS_QH_WITNESS.json",
        "W0": w0, "W1_identity_in_h": w1,
        "W2_numeric_substitution": leg_W2(qw, list(h_probes) + EXTRA_H),
        "W3_link_with_the_probes": leg_W3(qw, probes),
        "statement": ("over Q(h): u = A/B has divisor F1 - F2, the other singular fibres are at the four roots of Q, "
                      "and the normal-form invariants are (pi, pi - sigma + 1) of W_x at x = -h/(h+1); c^2 = 1/L"),
        "limits": ["identities on the generic member; they specialise to a given h outside a finite set not "
                   "determined here",
                   "the intersection numbers used to conclude div(A) = F1 + R are read at three values of h; that "
                   "they are those of the generic member is an argument (constancy in a family), not a computation",
                   "the orders of vanishing and the substitution over Q(h) are computed by SageMath only; sympy "
                   "re-derives the invariants from Q, and exact fractions re-do the substitution at numeric h",
                   "producer = verifier"],
    }
    n = len(probes)
    out["finding"] = ("on the generic member (identities over Q(h)) and at each probe (by elimination), the exhibited "
                      "fibration of S_L has the normal-form invariants of W_x at x = -h/(h+1); since h and -h/(h+1) "
                      "give the same member, that member carries two such fibrations, with the invariants of W at "
                      "both points")
    out["verdict"] = f"S10_LAURENT_WEIERSTRASS_GENERIC_MEMBER_EXACT+PROBES_PASS({n})"
    out["not_claimed"] = [
        "the statement at every individual h: the identities are over Q(h); the exceptional set is not determined",
        "an isomorphism over Q: equality of (alpha^3, beta^2) gives one over an algebraic closure",
        "the Picard-Fuchs operator of W_x computed from W_x",
        "any Kodaira type for a locus of the cooper line, any statement at a special member",
        "any physical reading, anything about the selector",
    ]
    out["provenance"] = ("Generated-by: Claude (Fable 5.2), Stream 2 | Verified-by: "
                         "checkers/test_s10_laurent_weierstrass_controls.py | Reviewed-by: N")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-write", action="store_true")
    ap.add_argument("--no-sage", action="store_true", help="re-verify the pure-Python legs from the stored outputs of the SageMath legs")
    args = ap.parse_args()
    stored = json.loads(OUT.read_text()) if OUT.exists() else None
    try:
        out = run(stored=stored, use_sage=not args.no_sage)
    except Refuse as e:
        print("REFUSED:", e)
        return 1
    print(out["verdict"], "" if out["V1_clause"] is None else f"[{out['V1_clause']}]")
    for p in out["probes"]:
        print(f"  h = {p['h']}: alpha^3 = {p['V3']['alpha^3']}, beta^2 = {p['V3']['beta^2']}, "
              f"equal at x = {p['V3']['x_deck']}: {p['V3']['equal_at_x_deck']}, at x = h: {p['V3']['equal_at_x_h']}")
    g = out["generic_member"]
    print("  generic member, over Q(h): orders exact:", g["W0"]["orders_A_exact"] and g["W0"]["orders_B_exact"],
          "| substitution:", all(g["W0"]["substitution"].values()), "| invariants at x = -h/(h+1):",
          g["W1_identity_in_h"]["equal_at_x_deck"], "| at x = h:", g["W1_identity_in_h"]["equal_at_x_h"],
          "| c^2 =", g["W1_identity_in_h"]["c^2"])
    print("  fibre types:", out["V4_fibre_types"]["type_at_0_and_infinity"], out["V4_fibre_types"]["type_at_the_four_simple_roots"])
    if not args.no_write and out["V1_clause"] is None:
        OUT.write_text(json.dumps(out, indent=1) + "\n")
        print("wrote", OUT.relative_to(REPO))
    return 0


if __name__ == "__main__":
    sys.exit(main())
