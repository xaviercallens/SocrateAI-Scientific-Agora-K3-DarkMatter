#!/usr/bin/env python3
"""
check_inose_model_M10_fibre_types.py -- Kodaira fibre types of the explicit
Weierstrass model W_x of check_inose_model_M10.py, by vanishing orders.

AUTHORISATION AND SCOPE. Ledger items 3 and 10 forbid attaching a fibre type to
any cooper_s7/s10 locus; item 10 is "reversible by one T0 sentence; a reversal
must name the fibre-type derivation it accepts". T0 gave that sentence on
2026-12-08 (decision D46', briefs/T0_DECISIONS_2026_12_08_STREAM2.md): the
prohibition is lifted FOR THE MODEL W_x ONLY, the accepted derivation being
Tate's algorithm applied to the explicit Weierstrass equation. Nothing here reads
a fibre type from an exponent of L2 or L3 (item 3 stands), nothing concerns the
level-7 model (item 10 stands for it), and the fibres are those of ONE elliptic
fibration on each surface W_x, not "degenerations of the family".

STATUS: record, not a gate. Tier B (exact), on a table that is Tier L. No
physical reading. Nothing about the selector.

Derivation. In characteristic 0 a Weierstrass form y^2 = X^3 + a X + b can be
taken as it is, and Tate's algorithm reduces to the table of vanishing orders
(v(a), v(b), v(Delta)): Schuett-Shioda, arXiv:0907.0298, sec. 4.5, Table 1, read
from refs/kodaira_table_schuett_shioda.json. The algorithm's extra output over a
non-closed field (split or non-split) is not computed: types are geometric.

What is computed (exact; coefficients in Q[x]/(f) for each irreducible f):
  K1  the model is read from data/certificates/INOSE_MODEL_M10.json (N, M) and
      re-checked: a = -3 N t^4, b = t^5 (t^2 - 2 M t + 12^6 (x+1)^7).
  K2  where a or b can vanish at a root of R: Res_t(R, t) and Res_t(R, q) are
      computed and factored; their roots lie in {N = 0} and {x = -1}.
  K3  at t = 0, t = infinity and along each factor of the squarefree
      decomposition of R over Q[x]/(f): (v(a), v(b), v(Delta)), then the table.
      Uniformity of v(a), v(b) along a factor is checked, not assumed.
  K4  minimality at every place (never v(a) >= 4 and v(b) >= 6), and
      sum of v(Delta) = 24.
  K5  generic x: three rational probes, which must agree.

Controls: checkers/test_inose_model_M10_fibre_types_controls.py.

Generated-by: Claude (Fable 5.2), Stream 2 | Verified-by: checkers/test_inose_model_M10_fibre_types_controls.py | Reviewed-by: N
"""
import argparse
import hashlib
import json
import sys
from fractions import Fraction as Fr
from pathlib import Path

import sympy as sp

REPO = Path(__file__).resolve().parent.parent
OUT = REPO / "data" / "certificates" / "INOSE_MODEL_M10_FIBRE_TYPES.json"
MODEL = REPO / "data" / "certificates" / "INOSE_MODEL_M10.json"
TABLE = REPO / "refs" / "kodaira_table_schuett_shioda.json"
AUDIT_DATE = "2026-12-08"
X, T = sp.symbols("x t")
INF = 10 ** 9


class Refuse(Exception):
    pass


def chk(c, msg):
    if not c:
        raise Refuse(msg)


def sha256(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


# ----------------------------------------------------------------------------
# the table
# ----------------------------------------------------------------------------
def _match(cond, v):
    if cond.startswith(">="):
        return v >= int(cond[2:])
    if cond.startswith(">"):
        return v > int(cond[1:])
    if cond.startswith("="):
        return v == int(cond[1:])
    raise Refuse(f"unreadable table condition {cond}")


def fibre_type(va, vb, n, rows):
    """type from (v(a), v(b), v(Delta)); refuses a non-minimal or inconsistent triple."""
    if n == 0:
        chk(va == 0 or vb == 0, f"v(Delta) = 0 with v(a) = {va}, v(b) = {vb}")
        return "I0"
    chk(not (va >= 4 and vb >= 6), f"non-minimal Weierstrass form: v(a) = {va}, v(b) = {vb}")
    chk(n >= min(3 * va, 2 * vb), f"inconsistent orders ({va}, {vb}, {n})")
    chk(3 * va == 2 * vb or n == min(3 * va, 2 * vb), f"inconsistent orders ({va}, {vb}, {n})")
    hits = []
    for r in rows:
        if _match(r["a4"], va) and _match(r["a6"], vb) and ("n" not in r or _match(r["n"], n)):
            hits.append(r["type"])
    hits = sorted(set(hits))
    chk(len(hits) == 1, f"table gives {hits or 'no type'} for orders ({va}, {vb}, {n})")
    t = hits[0]
    if t == "In":
        return f"I{n}"
    if t == "I(n-6)*":
        return f"I{n - 6}*"
    return t


# ----------------------------------------------------------------------------
# polynomials in t over K = Q[x]/(f); a polynomial is a list of sympy Poly in x, low -> high
# ----------------------------------------------------------------------------
class KT:
    def __init__(self, f):
        self.f = sp.Poly(f, X, domain="QQ")
        chk(self.f.is_irreducible, f"{f} is not irreducible over Q")

    def red(self, c):
        return sp.Poly(c, X, domain="QQ").rem(self.f)

    def zero(self, c):
        return self.red(c).is_zero

    def trim(self, p):
        p = [self.red(c) for c in p]
        while p and p[-1].is_zero:
            p.pop()
        return p

    def lift(self, expr):
        P = sp.Poly(sp.expand(expr), T)
        return self.trim([P.coeff_monomial(T ** i) for i in range(P.degree() + 1)]) if not P.is_zero else []

    def deriv(self, p):
        return self.trim([i * p[i] for i in range(1, len(p))])

    def divmod(self, a, b):
        chk(bool(b), "division by the zero polynomial")
        a = list(a)
        ib = sp.invert(b[-1], self.f)
        q = [sp.Poly(0, X, domain="QQ")] * max(len(a) - len(b) + 1, 0)
        while len(a) >= len(b):
            c = self.red(a[-1] * ib)
            sh = len(a) - len(b)
            q[sh] = c
            for i, bc in enumerate(b):
                a[sh + i] = self.red(a[sh + i] - c * bc)
            a = self.trim(a)
        return self.trim(q), a

    def monic(self, p):
        if not p:
            return p
        ib = sp.invert(p[-1], self.f)
        return self.trim([c * ib for c in p])

    def gcd(self, a, b):
        while b:
            a, b = b, self.divmod(a, b)[1]
        return self.monic(a)

    def sqf(self, p):
        """Yun: p = c * prod g_m^m, g_m squarefree and pairwise coprime. Returns [(g_m, m)]."""
        p = self.monic(p)
        out = []
        if len(p) <= 1:
            return out
        d = self.deriv(p)
        g = self.gcd(p, d)
        c = self.divmod(p, g)[0]
        w = self.divmod(d, g)[0]
        w = self.trim([(w[i] if i < len(w) else 0) - (self.deriv(c)[i] if i < len(self.deriv(c)) else 0)
                       for i in range(max(len(w), len(self.deriv(c))))])
        m = 1
        while len(c) > 1:
            y = self.gcd(c, w) if w else c
            if len(y) > 1:
                out.append((y, m))
            c = self.divmod(c, y)[0]
            z = self.divmod(w, y)[0] if w else []
            dc = self.deriv(c)
            w = self.trim([(z[i] if i < len(z) else 0) - (dc[i] if i < len(dc) else 0)
                           for i in range(max(len(z), len(dc)))])
            m += 1
            chk(m < 60, "sqf: no termination")
        return out

    def val_along(self, p, g, name):
        """order of vanishing of p at the roots of the squarefree g; refuses if it is not
        the same at every root of g."""
        if not p:
            return INF
        v = 0
        while True:
            q, r = self.divmod(p, g)
            if r:
                chk(len(self.gcd(g, r)) <= 1, f"{name}: vanishing order is not uniform along a factor")
                return v
            p, v = q, v + 1

    def val_at_zero(self, p):
        return INF if not p else next(i for i, c in enumerate(p) if not c.is_zero)


def places(a_expr, b_expr, f, rows, weight=2):
    """fibres of y^2 = X^3 + a X + b over Q[x]/(f); a, b sections of O(4 weight), O(6 weight)."""
    K = KT(f)
    a, b = K.lift(a_expr), K.lift(b_expr)
    disc = K.lift(4 * a_expr ** 3 + 27 * b_expr ** 2)
    chk(bool(disc), "the discriminant vanishes identically")
    da, db, dd = len(a) - 1, len(b) - 1, len(disc) - 1
    chk(da <= 4 * weight and db <= 6 * weight and dd <= 12 * weight, "degrees exceed the stated weight")
    out = []
    v0 = (K.val_at_zero(a), K.val_at_zero(b), K.val_at_zero(disc))
    if v0[2] > 0:
        out.append({"place": "t = 0", "points": 1, "orders": v0})
    vi = (4 * weight - da if a else INF, 6 * weight - db if b else INF, 12 * weight - dd)
    if vi[2] > 0:
        out.append({"place": "t = infinity", "points": 1, "orders": vi})
    rest = disc[v0[2]:]
    for g, m in K.sqf(rest):
        out.append({"place": f"roots of a factor of degree {len(g) - 1} in t", "points": len(g) - 1,
                    "orders": (K.val_along(a, g, "a"), K.val_along(b, g, "b"), m)})
    total = sum(p["points"] * p["orders"][2] for p in out)
    chk(total == 12 * weight, f"orders of the discriminant sum to {total}, not {12 * weight}")
    for p in out:
        va, vb, n = p["orders"]
        p["type"] = fibre_type(va, vb, n, rows)
        p["orders"] = ["inf" if v >= INF else int(v) for v in p["orders"]]
    return out


def summary(pl):
    s = []
    for p in pl:
        s.extend([p["type"]] * p["points"])
    return sorted(s, key=lambda t: (-{"II*": 10}.get(t, 0), t))


def load_model():
    m = json.loads(MODEL.read_text())
    Np = sp.sympify(m["M3_algebra"]["N"], locals={"x": X})
    Mp = sp.sympify(m["M3_algebra"]["M_factored"], locals={"x": X})
    delta = sp.Integer(12) ** 6 * (X + 1) ** 7
    return m, Np, Mp, delta


def run(tamper=None):
    rows = json.loads(TABLE.read_text())["rows"]
    m, Np, Mp, delta = load_model()
    e5 = 6 if tamper == "nonminimal" else 5
    a = -3 * Np * T ** 4
    q = T ** 2 - 2 * Mp * T + delta
    b = T ** e5 * q
    R = sp.expand(q ** 2 - 4 * Np ** 3 * T ** 2)
    chk(sp.expand(4 * a ** 3 + 27 * (T ** 5 * q) ** 2 - 27 * T ** 10 * R) == 0, "K1: discriminant is not 27 t^10 R")
    # K2
    r_t = sp.factor_list(sp.resultant(sp.Poly(R, T), sp.Poly(T, T), T))
    r_q = sp.factor_list(sp.resultant(sp.Poly(R, T), sp.Poly(q, T), T))
    allowed = {sp.expand(X + 1), sp.expand(Np)}
    chk(all(sp.expand(g) in allowed for g, _ in r_t[1] + r_q[1]),
        "K2: a or b can vanish at a root of R outside {N = 0} and {x = -1}")
    # K5 generic probes
    probes = [sp.Integer(3), sp.Integer(7), sp.Rational(5, 11)]
    gen = [summary(places(a, b, X - p, rows)) for p in probes]
    chk(all(g == gen[0] for g in gen), "K5: the generic probes disagree")
    special = []
    for row in m["M5_orders"]["special_x"]:
        if row["orders"] is None:
            continue
        f = sp.sympify(row["factor"], locals={"x": X})
        pl = places(a, b, f, rows)
        types = summary(pl)
        orders = sorted([int(p["orders"][2]) for p in pl for _ in range(p["points"])], reverse=True)
        chk(orders == row["orders"], f"K3: orders at {row['factor']} differ from INOSE_MODEL_M10.json")
        zrow = next(r for r in m["M6_loci"]["special_points"] if r["x_factor"] == row["factor"])
        special.append({"x_factor": row["factor"], "z": zrow["z"], "divides": row["divides"],
                        "orders": orders, "types": types, "places": pl})
    out = {"certificate": "INOSE_MODEL_M10_FIBRE_TYPES", "checker": "check_inose_model_M10_fibre_types.py",
           "date": AUDIT_DATE, "tier": "B", "status": "record, not a gate",
           "authorisation": {"decision": "D46'", "date": "2026-12-08",
                             "brief": "briefs/T0_DECISIONS_2026_12_08_STREAM2.md",
                             "T0_choice_verbatim": "Lever D14′ pour W_x par l'algorithme de Tate",
                             "scope": "the model W_x of INOSE_MODEL_M10.json only",
                             "ledger_items_still_in_force": [
                                 "item 3: no fibre type from L2 or L3 exponents, at any locus",
                                 "item 10: no fibre type for the level-7 model and its Kuwata-Shioda fibration"],
                             "reversal": "one T0 sentence; this certificate is then withdrawn and "
                                         "INOSE_MODEL_M10.json (orders only) is unaffected"},
           "derivation": "vanishing orders (v(a), v(b), v(Delta)) of the explicit Weierstrass form, read through "
                         "Schuett-Shioda Table 1 (Tate's algorithm in characteristic 0); geometric types only",
           "inputs": {"data/certificates/INOSE_MODEL_M10.json": sha256(MODEL),
                      "refs/kodaira_table_schuett_shioda.json": sha256(TABLE)},
           "model": m["M4_model"]["equation"],
           "K2_where_a_or_b_vanish_on_R": {"Res_t(R, t)": str(sp.factor(sp.resultant(sp.Poly(R, T), sp.Poly(T, T), T))),
                                           "Res_t(R, q)_factor_exponents": [[str(g), int(e)] for g, e in r_q[1]]},
           "generic_x": {"probes": [str(p) for p in probes], "types": gen[0],
                         "places": places(a, b, X - probes[0], rows)},
           "special_x": special,
           "verdict": "INOSE_MODEL_M10_FIBRE_TYPES_COMPUTED",
           "not_claimed": [
               "any fibre type at a cooper_s10 locus read from the operator: these are fibres of one elliptic "
               "fibration on the surface W_x, x being a point of the J10+ line",
               "split or non-split forms over Q(x)",
               "the Mordell-Weil group or the Neron-Severi lattice of W_x",
               "anything about the level-7 model; anything about a candidate surface or the selector; any physical reading"],
           "provenance": ("Generated-by: Claude (Fable 5.2), Stream 2 | Verified-by: "
                          "checkers/test_inose_model_M10_fibre_types_controls.py | Reviewed-by: N")}
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--emit", action="store_true")
    a = ap.parse_args()
    try:
        out = run()
    except Refuse as e:
        print(f"REFUSED: {e}")
        return 1
    print(out["verdict"])
    print("  generic x:", out["generic_x"]["types"])
    for s in out["special_x"]:
        print(f"  {s['x_factor']}  (z = {s['z']}): {s['types']}")
    if a.emit:
        OUT.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
        print(f"wrote {OUT.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
