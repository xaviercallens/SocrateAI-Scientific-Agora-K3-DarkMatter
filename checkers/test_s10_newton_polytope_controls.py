#!/usr/bin/env python3
"""
test_s10_newton_polytope_controls.py -- controls for checkers/check_s10_newton_polytope.py

  P0  real run: reflexive, f-vector satisfies Euler, polar of polar is Delta
  P1  positive control with a count that is computed, not typed: the simplex with
      vertices e1, e2, e3, -(e1+e2+e3) is reflexive and its polar has C(7,3) lattice
      points (the quartic monomials in four variables)
  N1  2 * Delta: facets at lattice distance 2 -> refused
  N2  the cube [0,1]^3 (P without its last factor): origin is a vertex -> refused
  N3  Delta with one vertex pushed out, (1,1,1) -> (2,2,1): a facet at distance 2,
      refused. (The first choice, (1,1,1) -> (2,1,1), turned out to be reflexive
      itself and was therefore no control; it is kept below as an observation.)
  N4  coplanar input: refused as not full-dimensional
"""
import sys
from itertools import product
from math import comb
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "checkers"))

import check_s10_newton_polytope as np_  # noqa: E402

failures = []


def check(name, cond, detail=""):
    print(f"  {'ok   ' if cond else 'FAIL '} {name}" + (f"  ({detail})" if detail and not cond else ""))
    if not cond:
        failures.append(name)


def refused(name, pts, needle):
    try:
        np_.run(pts, with_sage=False)
        check(name, False, "not refused")
    except np_.Refuse as e:
        check(name, needle in str(e), f"refused for another reason: {e}")


res = np_.run(with_sage=False)
V, E, F = res["delta"]["f_vector"]
check("P0 reflexive, Euler relation, polar of polar", res["verdict"].endswith("REFLEXIVE") and V - E + F == 2
      and res["polar"]["polar_of_polar_is_delta"] and res["polar"]["f_vector"] == [F, E, V])

simplex = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (-1, -1, -1)]
r = np_.run(simplex, with_sage=False)
check("P1 simplex of P^3: reflexive, polar has C(7,3) lattice points",
      r["delta"]["f_vector"] == [4, 6, 4] and r["polar"]["lattice_points"] == comb(7, 3))

P = np_.exponents_of_P()
refused("N1 2 * Delta refused", [tuple(2 * c for c in p) for p in P], "facet distances")
refused("N2 cube [0,1]^3 refused", list(product((0, 1), repeat=3)), "origin interior = False")
refused("N3 one vertex pushed out refused", [p if p != (1, 1, 1) else (2, 2, 1) for p in P], "not reflexive")
other = np_.analyse([p if p != (1, 1, 1) else (2, 1, 1) for p in P])
check("N3b the (2,1,1) variant is a different reflexive polytope (so reflexivity alone does not single Delta out)",
      other["reflexive"] and other["f_vector"] != res["delta"]["f_vector"])
refused("N4 coplanar input refused", [(1, 0, 0), (0, 1, 0), (-1, -1, 0), (1, 1, 0)], "full-dimensional")

print(f"\n{len(failures)} failure(s)" if failures else "\nall controls behave as designed")
sys.exit(1 if failures else 0)
