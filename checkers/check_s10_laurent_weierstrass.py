#!/usr/bin/env python3
"""
check_s10_laurent_weierstrass.py -- the invariants of an elliptic fibration with two
fibres of order 10 on the Laurent pencil of cooper_s10, compared with those of the
Inose model W_x (T0's answer of 2026-12-08, "Oui, calculer l'equation";
briefs/T0_DECISIONS_2026_12_08_STREAM2.md).

STATUS: record, not a gate. Tier B, exact rational arithmetic at each probe value of
h. The statement "for every h" is a PASS(n) over n probes: no degree bound is proved.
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

What is NOT computed: the Weierstrass equation of the fibration by an explicit change
of coordinates on the cubic fibre. Its normal form is determined by the fibre
configurations at u = 0, infinity (Kodaira's classification gives the orders
(4, 5, 10)) and by the positions of the four other singular fibres.

What equality of (alpha^3, beta^2) gives: the two surfaces carry elliptic fibrations
with section and the same normal form, hence are isomorphic over an algebraic closure
(the scalings use a square root and a cube root). Nothing over Q is claimed.

NOT claimed: the identity for every h (n probes, exact at each); an isomorphism over
Q; the Picard-Fuchs operator of W_x; anything at a special member; any Kodaira type
for a locus of the cooper line (ledger item 3 stands); any physical reading.

If SageMath is not installed the checker re-verifies V0, V2, V3, V4 from the stored
outputs of V1 and says so (clause `sage_leg_not_rerun`).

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


# ---------------------------------------------------------------- run
def run(h_probes=H_PROBES, stored=None, use_sage=True):
    out = {"certificate": "S10_LAURENT_WEIERSTRASS", "checker": "checkers/check_s10_laurent_weierstrass.py",
           "date": AUDIT_DATE, "family": "cooper_s10", "tier": "B (exact at each probe); PASS(n) over the probes",
           "status": "record, not a gate",
           "authorisation": "T0 answers of 2026-12-08 (briefs/T0_DECISIONS_2026_12_08_STREAM2.md)",
           "inputs": {"INOSE_MODEL_M10.json": J.sha256(J.MODEL), "S10_LAURENT_JUNCTION.json": J.sha256(J.OUT),
                      "s10_laurent_weierstrass_leg.sage": J.sha256(LEG)},
           "witness": WITNESS, "h_probes": list(h_probes)}
    out["V0_witness"] = leg_V0()
    out["V3_normal_form"] = normal_form_formulas()
    have_sage = use_sage and shutil.which("sage") is not None
    if have_sage:
        with ThreadPoolExecutor(max_workers=len(h_probes)) as ex:
            legs = list(ex.map(sage_leg, h_probes))
        out["V1_clause"] = None
    else:
        chk(stored is not None, "SageMath is not installed and no stored certificate is available")
        legs = [p["V1"] for p in stored["probes"]]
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
    n = len(probes)
    out["finding"] = ("at each probe the exhibited fibration of S_L has the normal-form invariants of W_x at "
                      "x = -h/(h+1); where two probes h, -h/(h+1) give the same member, that member carries two "
                      "such fibrations, with the invariants of W at both points")
    out["verdict"] = f"S10_LAURENT_WEIERSTRASS_EXACT_AT_PROBES_PASS({n})"
    out["not_claimed"] = [
        "the identity for every h: it is exact at each probe, and a PASS(n) over the probes",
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
    ap.add_argument("--no-sage", action="store_true", help="re-verify V0, V2, V3, V4 from the stored outputs of V1")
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
    print("  fibre types:", out["V4_fibre_types"]["type_at_0_and_infinity"], out["V4_fibre_types"]["type_at_the_four_simple_roots"])
    if not args.no_write and out["V1_clause"] is None:
        OUT.write_text(json.dumps(out, indent=1) + "\n")
        print("wrote", OUT.relative_to(REPO))
    return 0


if __name__ == "__main__":
    sys.exit(main())
