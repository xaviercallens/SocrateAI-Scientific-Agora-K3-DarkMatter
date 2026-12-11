#!/usr/bin/env python3
"""
test_s10_laurent_junction_controls.py -- controls for checkers/check_s10_laurent_junction.py

  P0  the committed certificate equals a fresh run (legs G1, G3, G4, G5)
  P1  the point count of the torus part agrees with a brute-force triple loop (p = 7, 11)
  P2  the Legendre sum of W_x agrees with a brute-force count of affine points (p = 7, 11)
  N1  without the conics the lattice has rank 18, not 19 (the rank-19 statement can fail)
  N2  L not of the form h^2/(1+h) (L = 3): the fibre does not split over Q -> refused
  N3  one intersection number changed (conic . line): a plane or conic relation, or the
      lattice test, must fail
  N4  one curve of the exhibited fibre replaced by another: not an extended E8 diagram
  N5  wrong parameter x = h + 1 in the trace comparison: the rule fails on most pairs
  N6  wrong twist chi(h) instead of chi(-3h): the rule fails
  N7  wrong rank (18 classes subtracted instead of 19): the rule fails on every pair
  N8  the pencil member of another parameter (L -> L + 1) against W_h: the rule fails
"""
import json
import sys
from pathlib import Path

import sympy as sp

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "checkers"))

import check_s10_laurent_junction as J  # noqa: E402

failures = []


def check(name, cond, detail=""):
    print(f"  {'ok   ' if cond else 'FAIL '} {name}" + (f"  ({detail})" if detail else ""))
    if not cond:
        failures.append(name)


cert = json.loads(J.OUT.read_text())
H = sp.Rational(J.H_PROBES[0])
names, G = J.gram(H)
lat = J.lattice_invariants(G)

# P0
check("P0a certificate Gram matrix equals a fresh computation", cert["G3_lattice"]["gram"] == G and cert["G3_lattice"]["names"] == names)
check("P0b lattice invariants", [lat["rank"], lat["det"], lat["discriminant_group"]] ==
      [cert["G3_lattice"]["rank"], cert["G3_lattice"]["det"], cert["G3_lattice"]["discriminant_group"]])
g4 = J.leg_G4(names, G, lat)
check("P0c exhibited fibres and counts", g4 == cert["G4_two_fibres_of_order_10"])
small = [7, 11, 13, 17, 19]
g5 = J.leg_G5(small)
check("P0d trace rule on the first primes", g5["per_prime_ok_of_total"] == cert["G5_frobenius"]["per_prime_ok_of_total"][:len(small)]
      and g5["pairs_ok"] == g5["pairs_total"])

# P1, P2
Nc, Mc, Dev, Dodd = J.load_model()
for p in (7, 11):
    chi = J.chi_table(p)
    okS = okW = True
    for h in range(1, p):
        if (h * (h + 1)) % p == 0:
            continue
        L = h * h * pow(1 + h, -1, p) % p
        brute = sum(1 for x in range(1, p) for y in range(1, p) for z in range(1, p)
                    if ((1 + x) * (1 + y) * (1 + z) * (1 + x * y * z) - L * x * y * z) % p == 0)
        okS &= brute == J.torus_count(L, p, chi)
        Nv, Mv, c0 = J.pev(Nc, h, p), J.pev(Mc, h, p), pow(12, 6, p) * pow(h + 1, 7, p) % p
        aff = sum(1 for t in range(p) for X in range(p) for y in range(p)
                  if (y * y - (X ** 3 - 3 * Nv * t ** 4 * X + t ** 5 * (t * t - 2 * Mv * t + c0))) % p == 0)
        okW &= aff - p * p == J.W_trace(h, p, chi, Nc, Mc)
    check(f"P1 torus count = brute force, p = {p}", okS)
    check(f"P2 Legendre sum of W_x = affine count - p^2, p = {p}", okW)

# N1
n0, G0 = J.gram(H, pairs=())
l0 = J.lattice_invariants(G0)
check("N1 without conics: rank 18", l0["rank"] == 18 and l0["discriminant_group"] != [20], f"rank {l0['rank']}, group {l0['discriminant_group']}")

# N2
x, z = sp.symbols("x z")
lam, t = sp.Integer(3), sp.Symbol("t")
roots = sp.roots(sp.Poly(t ** 2 - (lam + 2) * t + 1, t), filter="Q")
check("N2a L = 3: the two special fibres are not over Q", not roots)
try:
    orig = J.sp.Rational
    # h = 3 gives L = 9/4; feed the conic construction a fibre value that is not 1+h
    Gt = sp.expand((1 + x) * (x + 5) * (1 + z) * (1 + 5 * z) - sp.Rational(9, 4) * 5 * x * z)
    fs = [f for f, _ in sp.factor_list(Gt)[1]]
    check("N2b a fibre xy = t0 with t0 not in {1+h, 1/(1+h)} does not split", len(fs) == 1)
except Exception as e:  # pragma: no cover
    check("N2b", False, str(e))

# N3
bad_seen = 0
for a, b, v in (("C[xy,0]", "L[x=0,y=inf]", 0), ("C[xy,0]", "C[xy,1]", 1), ("L[x=m1,y=0]", "Em1/0/inf", 0)):
    nt, Gt = J.gram(H, tamper=(a, b, v))
    nrel, bad = J.relations(nt, Gt)
    lt = J.lattice_invariants(Gt)
    broken = bool(bad) or [lt["rank"], lt["det"], lt["even"], lt["discriminant_group"]] != [19, 20, True, [20]]
    bad_seen += broken
    check(f"N3 tampered {a}.{b} = {v} is detected", broken, f"relations broken: {len(bad)}, rank {lt['rank']}, det {lt['det']}")

# N4
ex = cert["G4_two_fibres_of_order_10"]["exhibited"]
N = {nm: i for i, nm in enumerate(names)}
conf = tuple(N[nm] for nm, _ in ex["fibre_1"])
check("N4a exhibited fibre 1 is an extended E8 diagram", J.is_e8_tilde(G, conf))
swap = [i for i in range(len(names)) if G[i][i] == -2 and i not in conf][0]
check("N4b with one curve replaced it is not", not J.is_e8_tilde(G, conf[:8] + (swap,)))
check("N4c with two arms exchanged it is not", not J.is_e8_tilde(G, (conf[0], conf[2], conf[1]) + conf[3:]))

# N5 - N8
primes = [29, 31, 37, 41]
ref = J.leg_G5(primes)
check("P3 reference on the control primes", ref["pairs_ok"] == ref["pairs_total"], f"{ref['pairs_ok']}/{ref['pairs_total']}")
n5 = J.leg_G5(primes, x_of_h=lambda h, p: h + 1, twist=lambda h, p: -3 * (h + 1), agnostic=True)
check("N5 x = h + 1 (sign-agnostic): fails on most pairs", n5["pairs_ok"] * 4 < n5["pairs_total"], f"{n5['pairs_ok']}/{n5['pairs_total']}")
n6 = J.leg_G5(primes, twist=lambda h, p: h)
check("N6 twist chi(h): the rule fails", n6["pairs_ok"] < n6["pairs_total"] * 3 // 4, f"{n6['pairs_ok']}/{n6['pairs_total']}")
n7 = J.leg_G5(primes, rank=18)
check("N7 18 classes subtracted: the rule fails on every generic pair", n7["generic"][0] == 0, f"{n7['generic']}")
_pt = J.pencil_trace


def shifted(h, p, chi, rank=19):
    L = (h * h * pow(1 + h, -1, p) + 1) % p
    return J.torus_count(L, p, chi) + J.boundary_count(p) + 6 * p - 1 - p * p - rank * p


J.pencil_trace = shifted
n8 = J.leg_G5(primes, agnostic=True)
J.pencil_trace = _pt
check("N8 member L + 1 against W_h (sign-agnostic): fails on most pairs", n8["pairs_ok"] * 4 < n8["pairs_total"], f"{n8['pairs_ok']}/{n8['pairs_total']}")

print("FAILURES:", failures if failures else "none")
sys.exit(1 if failures else 0)
