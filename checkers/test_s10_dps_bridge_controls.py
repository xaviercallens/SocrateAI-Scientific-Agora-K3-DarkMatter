#!/usr/bin/env python3
"""
test_s10_dps_bridge_controls.py -- controls for checkers/check_s10_dps_bridge.py

Standing rule 1: a test that cannot fail is not a test.

  P0  real run: S10_DPS_BRIDGE_PASS(N)
  N1  exponent bug in the Laurent polynomial (1/(xy) in place of 1/(xyz)): B1 refuses
  N2  tampered creative-telescoping certificate (numerator + k^4): B2 refuses
  N3  corrupted c10 (one term + 1): B3 refuses on the printed terms
  N4  the M_5 list of the same source (A.1), offered in place of c10: B3 refuses
      -- "degree 10" is not "level 10"
  N5  wrong substitutions t = w(1-w) and t = w/(1+w): B3 refuses
  N6  wrong coordinate maps z = u, z = u(1-u), z = u/(1+u): B5 refuses
  N7  eta quotient with two exponents moved (weight still 0): B4 refuses on the
      printed coefficients of (C.68)
  N8  wrong family: the cooper_s7 coordinate is not u(1+u) of the level-10 u: B5 refuses
  N9  the identity c10 = s10 is FALSE: they agree on exactly two of the first twelve terms
  N10 Cooper's eta identity with one exponent moved (eta1^4 -> eta1^28): B7 refuses
  P1  the template (a, b, c, d) read off refs is computed, and equals the tuple that
      reproduces the sequence from its first two terms
"""
import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "checkers"))

import check_s10_dps_bridge as br  # noqa: E402

failures = []
N = 40
DPS = json.loads(br.REFS_DPS.read_text())


def check(name, cond, detail=""):
    print(f"  {'ok   ' if cond else 'FAIL '} {name}" + (f"  ({detail})" if detail and not cond else ""))
    if not cond:
        failures.append(name)


def refused(name, fn, needle):
    try:
        fn()
        check(name, False, "not refused")
    except br.Refuse as e:
        check(name, needle in str(e), f"refused for another reason: {e}")


res = br.run(N, ct_order=12)
check("P0 real run passes", res["verdict"] == f"S10_DPS_BRIDGE_PASS({N})")

refused("N1 exponent bug refused at B1", lambda: br.leg_B1(8, exponent_bug=True), "B1:")
refused("N2 tampered telescoping certificate refused at B2", lambda: br.leg_B2(tamper_certificate=True), "B2:")
refused("N3 corrupted c10 refused at B3", lambda: br.leg_B3(N, DPS, corrupt=True), "printed terms")
refused("N4 M_5 sequence refused at B3", lambda: br.leg_B3(N, DPS, sequence="c5"), "B3:")
for sub in ("w(1-w)", "w/(1+w)"):
    refused(f"N5 substitution t = {sub} refused at B3",
            lambda sub=sub: br.leg_B3(N, DPS, wrong_substitution=sub), "B3: sum c(d)")
for cand in ("u", "u(1-u)", "u/(1+u)"):
    refused(f"N6 map z = {cand} refused at B5",
            lambda cand=cand: br.leg_B5(N, DPS, candidate=cand, mirror_order=20), "B5: z(q) !=")
refused("N7 moved eta exponents refused at B4", lambda: br.leg_B4(N, DPS, tamper_eta=True), "B4:")
refused("N8 cooper_s7 coordinate refused at B5",
        lambda: br.leg_B5(N, DPS, family="cooper_s7", mirror_order=20), "B5: z(q) !=")

refused("N10 tampered eta identity refused at B7",
        lambda: br.leg_B7(N, res["B2_recurrence_proof"]["cooper_template"]["a_b_c_d"], tamper=True), "B7: Z^4 X^3")

b3 = res["B3_A8_transform"]
check("N9 c10 and s10 agree on exactly two of the first twelve terms",
      b3["terms_where_c10_equals_s10_among_first_12"] == 2 and b3["first_index_where_they_differ"] == 2)

a, b, c, d = res["B2_recurrence_proof"]["cooper_template"]["a_b_c_d"]
u = [1, 2]
for n in range(1, 12):
    num = (2 * n + 1) * (a * n * n + a * n + b) * u[n] - n * (c * n * n + d) * u[n - 1]
    assert num % (n + 1) ** 3 == 0
    u.append(num // (n + 1) ** 3)
check("P1 template tuple regenerates sum_k C(n,k)^4", u == [br.s10(n) for n in range(13)])

print(f"\n{len(failures)} failure(s)" if failures else "\nall controls behave as designed")
sys.exit(1 if failures else 0)
