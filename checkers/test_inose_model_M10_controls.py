#!/usr/bin/env python3
"""
test_inose_model_M10_controls.py -- controls for checkers/check_inose_model_M10.py

Standing rule 1: a test that cannot fail is not a test.

  P0  real run: INOSE_MODEL_M10_PASS(N)
  P1  POSITIVE CONTROL, level 7: the same fitter, run on (J(tau), J(7 tau)) in the
      coordinate 1/z of cooper_s7, reproduces the Laurent polynomials sigma(z), pi(z)
      recorded in data/certificates/INOSE_MODEL_M7.json, coefficient by coefficient
  N1  wrong pair: (J(tau), J(5 tau)) is not the stated kind of rational function of J10+
  N2  wrong pair on the level-7 coordinate: (J(tau), J(10 tau)) fails there
  N3  denominator exponent of pi lowered by one: the fit fails on the held-out orders
  N4  scrambled x(q) (one coefficient + 1): the fit fails
  N5  period identity with x^5 in place of x^6: refused
  N6  numeric control is discriminating: sigma shifted by 1e-10 is refused
  N7  the multiplicity machinery over a number field returns the right pattern on
      four synthetic quartics over Q(sqrt 2)
  N8  a non-special irreducible factor (x^2 - 2) gives four simple roots, a factor
      of D gives [2, 1, 1]
  N9  exact_root refuses a polynomial that is not a perfect cube
  N10 the M_5 pair is not 10-isogenous data: sigma, pi of (J(tau), J(5 tau)) differ
      from those of (J(tau), J(10 tau)) already at the leading orders
"""
import json
import sys
from pathlib import Path

import sympy as sp

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "checkers"))

import check_inose_model_M10 as im  # noqa: E402
import check_inose_model_M7 as M7  # noqa: E402

failures = []
N = 60
DPS = json.loads(im.br.REFS_DPS.read_text())
X, T = im.X, im.T


def check(name, cond, detail=""):
    print(f"  {'ok   ' if cond else 'FAIL '} {name}" + (f"  ({detail})" if detail and not cond else ""))
    if not cond:
        failures.append(name)


def refused(name, fn, needle):
    try:
        fn()
        check(name, False, "not refused")
    except im.Refuse as e:
        check(name, needle in str(e), f"refused for another reason: {e}")


res = im.run(N)
check("P0 real run passes", res["verdict"] == f"INOSE_MODEL_M10_PASS({N})")
m3 = res["_internal"]["m3"]
R = res["_internal"]["m4"]["R"]

# P1: level 7 against the certified M7 model
m7 = im.leg_M2(N, level=7)
cert = json.loads((REPO_ROOT / "data" / "certificates" / "INOSE_MODEL_M7.json").read_text())["result"]["S3"]
check("P1 level-7 fit verified on held-out orders", m7["pi_ok"] and m7["sigma_ok"])
check("P1 level-7 sigma equals INOSE_MODEL_M7.json", M7.laurent_str(m7["sigma_num"]) == cert["sigma_laurent"],
      M7.laurent_str(m7["sigma_num"])[:120])
check("P1 level-7 pi equals INOSE_MODEL_M7.json", M7.laurent_str(m7["pi_num"]) == cert["pi_laurent"])

bad = im.leg_M2(N, level=10, pair_level=5, dps=DPS)
check("N1 (J(tau), J(5 tau)) is not a function of the stated kind on the J10+ line",
      not (bad["pi_ok"] or bad["sigma_ok"]))
bad = im.leg_M2(N, level=7, pair_level=10)
check("N2 (J(tau), J(10 tau)) fails on the level-7 coordinate", not (bad["pi_ok"] or bad["sigma_ok"]))
bad = im.leg_M2(N, level=10, dps=DPS, den_shift=-1)
check("N3 pi with denominator (x+1)^6 fails", not bad["pi_ok"])
bad = im.leg_M2(N, level=10, dps=DPS, scramble=True)
check("N4 scrambled x(q) fails", not (bad["pi_ok"] or bad["sigma_ok"]))
refused("N5 period identity with x^5 refused", lambda: im.leg_M7(N, m3, DPS, wrong_power=5), "M7:")
refused("N6 shifted sigma refused by the numeric control", lambda: im.leg_M8(m3, shift=1e-10), "M8:")

f2 = X ** 2 - 2
synthetic = {(0,): (T - X) * (T + 1) * (T - 3) * (T + 5 * X),
             (1, 0): (T - X) ** 2 * (T + 1) * (T - 3),
             (2, 0): (T - X) ** 2 * (T + X) ** 2,
             (2, 1, 0): (T - X) ** 3 * (T + 1)}
ok = all(tuple(im.nf_poly_gcd_degree_chain(sp.expand(Rs), f2)) == chain for chain, Rs in synthetic.items())
check("N7 multiplicity patterns over Q(sqrt 2) on four synthetic quartics", ok)

check("N8 non-special factor x^2 - 2: four simple roots", tuple(im.nf_poly_gcd_degree_chain(R, f2)) == (0,))
check("N8 factor x^2 - 12 x - 12 of D: pattern [2, 1, 1]",
      im.PATTERN[tuple(im.nf_poly_gcd_degree_chain(R, X ** 2 - 12 * X - 12))] == [2, 1, 1])
refused("N9 exact_root refuses a non-cube", lambda: im.exact_root(sp.expand(m3["N"] ** 3 * (X + 1)), 3, "ctl"),
        "not a perfect power")

_, _, qpi10, qsig10 = im.sigma_pi(30, 10, 10, DPS)
_, _, qpi5, qsig5 = im.sigma_pi(30, 10, 5, DPS)
check("N10 the level-5 pair has different sigma and pi", qpi5[:12] != qpi10[:12] and qsig5[:12] != qsig10[:12])

print(f"\n{len(failures)} failure(s)" if failures else "\nall controls behave as designed")
sys.exit(1 if failures else 0)
