#!/usr/bin/env python3
"""
test_s10_laurent_weierstrass_controls.py -- controls for checkers/check_s10_laurent_weierstrass.py

  P0  the committed certificate is reproduced without SageMath (legs V0, V2, V3, V4 from the stored V1)
  P1  the extraction formulas return (alpha^3, beta^2) on quartics built from chosen (alpha^3, beta, c)
  N1  witness with one multiplicity of R changed: F1 + R is no longer a D_x + b D_y + c D_z -> refused
  N2  witness with two curves of a fibre exchanged: not an extended E8 diagram -> refused
  N3  eliminant with its constant term changed: the relation c^4 = q0 fails -> refused
  N4  eliminant with its middle coefficient changed: the relation holds, the invariants differ
  N5  the model at x = h and at x = h + 1 instead of x = -h/(h+1): not equal, at every probe
  N6  the forms A, B of the probe h = 3 on the curves of the member h = 5/2: not zero -> refused
  N7  (SageMath, skipped if absent) one more order of vanishing demanded along a curve of F1:
      no form exists (kernel of dimension 0) -> refused
"""
import copy
import json
import shutil
import sys
from fractions import Fraction
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "checkers"))

import check_s10_laurent_weierstrass as W  # noqa: E402

failures = []


def check(name, cond, detail=""):
    print(f"  {'ok   ' if cond else 'FAIL '} {name}" + (f"  ({detail})" if detail else ""))
    if not cond:
        failures.append(name)


def refused(name, fn, needle):
    try:
        fn()
        check(name, False, "not refused")
    except W.Refuse as e:
        check(name, needle in str(e), f"refused for another reason: {e}" if needle not in str(e) else "")


cert = json.loads(W.OUT.read_text())

# P0
fresh = W.run(stored=cert, use_sage=False)
check("P0a verdict reproduced without SageMath", fresh["verdict"] == cert["verdict"] and fresh["V1_clause"] == "sage_leg_not_rerun")
check("P0b invariants and comparisons reproduced", [p["V3"] for p in fresh["probes"]] == [p["V3"] for p in cert["probes"]]
      and [p["V2"] for p in fresh["probes"]] == [p["V2"] for p in cert["probes"]])
check("P0c witness in the certificate is the checker's", cert["witness"] == W.WITNESS)
check("P0d two probes reach the same member", len(cert["members_reached_by_two_probes"]) >= 1, str(cert["members_reached_by_two_probes"]))

# P1: quartic of the normal form scaled by c: u^4 - 4 b c u^3 + (2 + 4 b^2 - 4 a3) c^2 u^2 - 4 b c^3 u + c^4
ok = True
for a3, b, c in ((Fraction(5, 7), Fraction(-3, 2), Fraction(2, 3)), (Fraction(-11, 4), Fraction(1, 5), Fraction(-7, 1))):
    q = [c ** 4, -4 * b * c ** 3, (2 + 4 * b * b - 4 * a3) * c * c, -4 * b * c, Fraction(1)]
    ok &= W.invariants([str(v) for v in q])[:2] == (a3, b * b)
check("P1 extraction formulas on two chosen quartics", ok)

# N1, N2
w1 = copy.deepcopy(W.WITNESS)
w1["R"]["L[y=m1,z=0]"] += 1
refused("N1 R changed by one", lambda: W.leg_V0(w1), "not numerically")
w2 = copy.deepcopy(W.WITNESS)
items = list(w2["F1"].items())
items[1], items[2] = (items[2][0], items[1][1]), (items[1][0], items[2][1])
w2["F1"] = dict(items)
refused("N2 two curves of F1 exchanged", lambda: W.leg_V0(w2), "not an extended E8 diagram")

# N3, N4
e = list(cert["probes"][0]["V1"]["eliminant"])
e3 = list(e)
e3[0] = str(int(e3[0]) + 1)
refused("N3 constant term of the eliminant changed", lambda: W.invariants(e3), "c^4 = q0")
e4 = list(e)
e4[2] = str(int(e4[2]) + 1)
o4 = dict(cert["probes"][0]["V1"])
o4["eliminant"] = e4
check("N4 middle coefficient changed: invariants no longer those of the model", not W.leg_V3(o4)["equal_at_x_deck"])

# N5
bad = []
for p in cert["probes"]:
    h = Fraction(p["h"])
    a3, b2 = Fraction(p["V3"]["alpha^3"]), Fraction(p["V3"]["beta^2"])
    for xv in (h, h + 1):
        if xv != -1 and W.model_invariants(xv) == (a3, b2):
            bad.append((p["h"], str(xv)))
check("N5 x = h and x = h + 1 do not give the invariants", not bad, str(bad))
check("N5b the certificate records 'equal at x = h' as false at every probe", all(not p["V3"]["equal_at_x_h"] for p in cert["probes"]))

# N6
o6 = dict(cert["probes"][0]["V1"])
other = [p for p in cert["probes"] if p["L"] != cert["probes"][0]["L"]][0]
o6["h"] = other["h"]
refused(f"N6 forms of h = {cert['probes'][0]['h']} on the member h = {other['h']}", lambda: W.leg_V2(o6), "is not zero on a curve")

# N7
if shutil.which("sage"):
    w7 = copy.deepcopy(W.WITNESS)
    w7["tamper"] = "L[x=m1,y=0]"
    o7 = W.sage_leg(cert["probes"][0]["h"], w7)
    check("N7a one more order along a curve of F1: no form", o7["kernel_dim_A"] == 0, f"kernel dimension {o7['kernel_dim_A']}")
    refused("N7b and the checker refuses it", lambda: W.check_V1(o7), "not unique")
else:
    print("  skip  N7 (SageMath not installed)")

print("FAILURES:", failures if failures else "none")
sys.exit(1 if failures else 0)
