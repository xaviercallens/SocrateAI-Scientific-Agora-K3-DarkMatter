#!/usr/bin/env python3
"""check_KK3_heterotic_narain_dual_scale.py -- WP-KK3 (under D36', 2026-11-29): the dual-scale quantity at the Narain point
that the published F-theory/heterotic dictionary attaches to each attractive K3 surface of the KK1 census.

LITERATURE INPUT (Tier L; Braun-Kimura-Watari 1401.5908v1, pinned, pp.33-36 read as page images 2026-11-29)
  p.33  F-theory on K3 x K3 = X x S WITHOUT a four-form background is dual to the heterotic string on T^2 x K3.
  p.35  for X = X_[a b c] with T_X = (2a b; b 2c) and the elliptic fibration whose frame lattice is E8 + E8 + T_X[-1] (both E8
        unbroken), T_X + T_X[-1] is embedded in U + U by eq. (92).
  p.36  eq. (94): tau_H = complex structure of the heterotic T^2, rho_H = (B + iJ)/l_s^2 its complexified Kaehler modulus.
        eq. (95): tau_H <-> tau_X, rho_H <-> c tau_X, tau_H rho_H <-> -(a + b tau_X), tau_X = (-b + i sqrt Q)/(2c), Q = 4ac - b^2.
        eq. (96): vol(T^2)/l_s^2 = Im rho_H = sqrt(Q)/2, |rho_H| = sqrt(ac).
  BKW convention: 0 <= |b| <= c <= a (b >= 0 if c = a). This checker's forms (a, b, c) have a <= c; the conversion is explicit.

PROGRAM INPUT (Tier A, LeanMaster DualScaleStream2.DualScale, cited by name, not re-proved): tr G + tr G^-1 >= 2d, equality iff
G = 1. Here d = 2 and the B-field is included through the O(2,2) generalized metric H(G, B) (Hull-Zwiebach form), whose trace is
tr G + tr G^-1 - tr(B G^-1 B).

WHAT IS COMPUTED (Tier B; exact arithmetic in Q(sqrt Q); no floats)
  1. From (tau, rho): G = (Im rho / Im tau) ((1, Re tau), (Re tau, |tau|^2)), B = Re rho ((0, 1), (-1, 0)), in units where the
     self-dual point is tau = rho = i (BKW appendix A eq. (175): tau_H = i R9/R8, rho_H = i R8 R9/alpha' for B = 0).
     tr H is computed from the matrices and compared with the closed form  D(tau, rho) = d(tau) d(rho),
     d(z) = (1 + |z|^2)/Im z = 2 cosh(dist(z, i)).  d(z) >= 2 with equality iff z = i; hence tr H >= 4, equality iff tau = rho = i.
  2. T-DUALITY ORBIT MINIMUM. tr H is not invariant under SL(2,Z)_tau x SL(2,Z)_rho (a change of basis / of duality frame).
     Its minimum over both orbits is attained at the reduced representatives (the Dirichlet region of i is F union S.F and S
     fixes i). Reduced tau: the reduced form. Reduced rho: rho = c tau_X = (-b + i sqrt Q)/2, translated to Re in (-1/2, 1/2].
     The controls search the orbits by brute force.
  3. Closed form in the form's coefficients, VERIFIED against 1-2 on every class:  D_min = (a + c)(4 + beta^2 + Q)/Q, beta = b mod 2.
  4. The paper's eq. (96) and the third identification of eq. (95) are checked on every class (they are consequences of the
     first two; the check guards the transcription and the convention conversion).
  5. RECORD: D_min for every class of the census; the classes with D_min = 4; the rows of the C6-selected forms.

NOT CLAIMED: see the certificate's not_claimed block. In particular the dictionary is the FLUXLESS one, in ONE duality frame.

Usage: python3 checkers/check_KK3_heterotic_narain_dual_scale.py [--emit]
Controls: checkers/test_KK3_heterotic_narain_dual_scale_controls.py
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
OUT = CERTS / "KK3_HETEROTIC_NARAIN_DUAL_SCALE.json"

_spec = importlib.util.spec_from_file_location("kk1", HERE / "check_KK1_k3xk3_flux_census.py")
kk1 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(kk1)
Refuse = kk1.Refuse


# numbers x + y s with s = sqrt(Q) (real), and points z = (re, im) with im = (rational) * s stored as its rational coefficient
class P:
    """a point of the upper half plane with Re z rational and Im z = v sqrt(Q), v > 0 rational."""

    def __init__(self, re, v, Q):
        self.re, self.v, self.Q = Fr(re), Fr(v), Q
        if self.v <= 0:
            raise Refuse("not in the upper half plane")

    def abs2(self):
        return self.re ** 2 + self.v ** 2 * self.Q

    def d_times_sqrtQ(self):
        """d(z) sqrt(Q) = (1 + |z|^2) / v, rational."""
        return (1 + self.abs2()) / self.v

    def translate(self, k):
        return P(self.re + k, self.v, self.Q)

    def invert(self):                      # z -> -1/z
        n = self.abs2()
        return P(-self.re / n, self.v / n, self.Q)

    def key(self):
        return (self.re, self.v)


def reduce_point(z):
    """the representative in the standard fundamental domain (|z| >= 1, -1/2 < Re z <= 1/2; Re z >= 0 on |z| = 1)."""
    for _ in range(10000):
        k = -int((z.re + Fr(1, 2)).__floor__()) if not (Fr(-1, 2) < z.re <= Fr(1, 2)) else 0
        if not (Fr(-1, 2) < z.re <= Fr(1, 2)):
            z = z.translate(-(z.re - Fr(1, 2)).__ceil__())
            continue
        if z.abs2() < 1:
            z = z.invert()
            continue
        if z.abs2() == 1 and z.re < 0:
            z = z.invert()
        return z
    raise Refuse("reduction did not terminate")


def bkw(q):
    """this checker's reduced (a, b, c), a <= c  ->  BKW's [a b c] with c <= a."""
    return tuple(kk1.bkw_notation(kk1.reduce_form(q)))


def narain_point(q):
    """(tau_H, rho_H) of BKW eq. (95) for the attractive K3 surface with reduced form q."""
    a, b, c = bkw(q)
    Q = 4 * a * c - b * b
    tau = P(Fr(-b, 2 * c), Fr(1, 2 * c), Q)
    rho = P(Fr(-b, 2), Fr(1, 2), Q)            # c tau
    return tau, rho, (a, b, c), Q


def trace_generalized_metric(tau, rho):
    """tr H(G, B) from the matrices; returns the rational number tr H (the sqrt(Q) factors cancel pairwise)."""
    Q = tau.Q
    # G = (Im rho / Im tau) [[1, Re tau], [Re tau, |tau|^2]]; Im rho / Im tau = rho.v / tau.v (rational)
    r = rho.v / tau.v
    G = [[r, r * tau.re], [r * tau.re, r * tau.abs2()]]
    detG = G[0][0] * G[1][1] - G[0][1] * G[1][0]          # = (Im rho)^2 = rho.v^2 Q
    if detG != rho.v ** 2 * Q:
        raise Refuse("det G != (Im rho)^2")
    Ginv = [[G[1][1] / detG, -G[0][1] / detG], [-G[1][0] / detG, G[0][0] / detG]]
    bb = rho.re
    B = [[0, bb], [-bb, 0]]
    BGB = [[sum(B[i][k] * Ginv[k][m] * B[m][j] for k in range(2) for m in range(2)) for j in range(2)] for i in range(2)]
    return G[0][0] + G[1][1] + Ginv[0][0] + Ginv[1][1] - (BGB[0][0] + BGB[1][1])


def D(tau, rho):
    """closed form d(tau) d(rho) = [(1 + |tau|^2)/Im tau] [(1 + |rho|^2)/Im rho], rational."""
    return tau.d_times_sqrtQ() * rho.d_times_sqrtQ() / tau.Q


def orbit_min(z, depth=6):
    """min of d(z') sqrt(Q) over the SL(2,Z)-orbit, by brute force over words in T^{+-1}, S up to the given depth."""
    seen, frontier, best = {z.key()}, [z], z.d_times_sqrtQ()
    for _ in range(depth):
        nxt = []
        for w in frontier:
            for u in (w.translate(1), w.translate(-1), w.invert()):
                if u.key() not in seen:
                    seen.add(u.key())
                    nxt.append(u)
                    best = min(best, u.d_times_sqrtQ())
        frontier = nxt
    return best


def analyse(q):
    tau, rho, (a, b, c), Q = narain_point(q)
    # the paper's own consequences
    if rho.v ** 2 * Q != Fr(Q, 4) or rho.abs2() != a * c:
        raise Refuse(f"BKW eq. (96) fails on {q}")
    # tau_H rho_H = c tau^2 must equal -(a + b tau): c tau^2 + b tau + a = 0
    re2 = tau.re ** 2 - tau.v ** 2 * Q
    im2 = 2 * tau.re * tau.v
    if c * re2 + b * tau.re + a != 0 or c * im2 + b * tau.v != 0:
        raise Refuse(f"BKW eq. (95), third identification, fails on {q}")
    raw = trace_generalized_metric(tau, rho)
    if raw != D(tau, rho):
        raise Refuse(f"tr H from matrices != d(tau) d(rho) on {q}")
    tr, rr = reduce_point(tau), reduce_point(rho)
    dmin = D(tr, rr)
    if trace_generalized_metric(tr, rr) != dmin:
        raise Refuse(f"tr H != closed form at the reduced point on {q}")
    beta = b % 2
    closed = Fr((a + c) * (4 + beta * beta + Q), Q)
    if closed != dmin:
        raise Refuse(f"closed form (a+c)(4+beta^2+Q)/Q disagrees on {q}: {closed} vs {dmin}")
    if dmin < 4:
        raise Refuse(f"dual-scale bound violated on {q}: {dmin}")
    saturates = dmin == 4
    if saturates != (tr.key() == (Fr(0), Fr(1, 2)) and rr.key() == (Fr(0), Fr(1, 2)) and Q == 4):
        raise Refuse(f"equality case is not tau = rho = i on {q}")

    def show(z):
        return f"({z.re} + {z.v} sqrt(-{Q}))"

    return {"form": list(kk1.reduce_form(q)), "bkw_notation": [a, b, c], "Q": Q,
            "tau_H": show(tau), "rho_H": show(rho), "tau_H_reduced": show(tr), "rho_H_reduced": show(rr),
            "vol_T2_over_ls2_squared": str(Fr(Q, 4)), "trH_in_BKW_frame": str(raw), "trH_orbit_minimum": str(dmin),
            "excess_over_bound": str(dmin - 4), "saturates_bound": saturates,
            "tau_at_orbifold_point": tr.key() in ((Fr(0), Fr(1, 2)), (Fr(1, 2), Fr(1, 2))) and Q in (3, 4),
            "rho_at_orbifold_point": rr.key() in ((Fr(0), Fr(1, 2)), (Fr(1, 2), Fr(1, 2))) and Q in (3, 4)}


def run(emit=False):
    cert = json.loads(KK1_CERT.read_text())["result"]
    classes = sorted({tuple(f) for r in cert["census"] for f in r["forms"]})
    table = [analyse(q) for q in classes]
    sat = [t["form"] for t in table if t["saturates_bound"]]
    by_form = {tuple(t["form"]): t for t in table}
    sel = {name: by_form[tuple(d["T"])] for name, d in sorted(cert["selected_candidates_slice"].items())}
    ordered = sorted(table, key=lambda t: (Fr(t["trH_orbit_minimum"]), t["form"]))
    res = {"n_classes": len(table), "bound": 4, "classes_saturating_the_bound": sat,
           "smallest_values": [[t["form"], t["trH_orbit_minimum"]] for t in ordered[:6]],
           "table": table, "selected_candidates": sel}
    ok = sat == [[1, 0, 1]] and len(table) > 0
    res["verdict"] = ("BOUND HOLDS ON EVERY CLASS; SATURATED EXACTLY AT T_X = (1, 0, 1), tau_H = rho_H = i" if ok else "FAIL")
    if emit and ok:
        c = {"certificate": "KK3_HETEROTIC_NARAIN_DUAL_SCALE",
             "work_package": "WP-KK3 (under D36', 2026-11-29; a record, not a gate; never scored)",
             "checker": "checkers/check_KK3_heterotic_narain_dual_scale.py",
             "checker_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
             "tier": "B for the arithmetic (exact; matrices vs closed form; orbit minimum controlled by brute force); L for the "
                     "dictionary (BKW eqs. (92)-(96)); A, cited, for the bound itself (LeanMaster DualScaleStream2.DualScale); the "
                     "physical reading of any number here is C",
             "inputs": {"sha256": {"data/certificates/KK1_K3xK3_FLUX_CENSUS.json": hashlib.sha256(KK1_CERT.read_bytes()).hexdigest()}},
             "result": res,
             "not_claimed": [
                 "that the flux vacuum has this heterotic dual: BKW state the dictionary for F-theory on K3 x K3 WITHOUT a four-form "
                 "background; with flux the heterotic duals are not of this form",
                 "frame independence: the dictionary is for one elliptic fibration (both E8 unbroken); another frame gives another "
                 "(tau, rho) for the same surface -- only T_X is frame independent",
                 "that the flux selects the saturating class: the census contains every class of small discriminant, and the "
                 "saturating class is one of them",
                 "any ordering of the two C6-selected candidates: their two numbers are recorded side by side and not compared "
                 "(ledger items 8, 9, 13)",
                 "any identification of the heterotic T^2 with E or E' of Reading S (D29' stands)",
                 "any dynamical statement: nothing here is a potential, a minimum of an energy, or a stabilization",
                 "any observable; F5b is not lifted (ledger items 4, 14)"],
             "generated_by": "Claude (Fable 5.2), Stream 2, 2026-11-29",
             "verified_by": "checkers/test_KK3_heterotic_narain_dual_scale_controls.py", "reviewed_by": "N"}
        OUT.write_text(json.dumps(c, indent=2) + "\n")
        print("wrote", OUT)
    return res, ok


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--emit", action="store_true")
    a = ap.parse_args(argv)
    res, ok = run(a.emit)
    print("classes:", res["n_classes"], "| saturating:", res["classes_saturating_the_bound"])
    print("smallest tr H (orbit minimum):", res["smallest_values"])
    for name, t in res["selected_candidates"].items():
        print(f"  {name}: T = {t['form']}, tau_H = {t['tau_H_reduced']}, rho_H = {t['rho_H_reduced']}, tr H min = {t['trH_orbit_minimum']}")
    print("verdict:", res["verdict"])
    return 0 if ok else 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Refuse as ex:
        print("REFUSED:", ex)
        sys.exit(2)
