#!/usr/bin/env python3
"""
test_D3_fricke_fallback_controls.py -- controls for checkers/check_D3_fricke_fallback.py.

Standing rule 1: a test that cannot fail is not a test.

  P0  real certificates: s7 W_7-fixed D0 = [-28, -7] (ambiguous), s10 W_10-fixed D0 = [-40] (unique), Gamma_0(10)+10 fails
  N1  s10's z=1/16 stabiliser determinant 10 -> 5: no W_10-fixed point, refused against the brief
  N2  s10 read as Gamma_0(10)+10 (quotient order 2): Gauss-Bonnet fails, refused
  N3  s7's elliptic orders tampered (2,2,3) -> (2,3,3): Gauss-Bonnet fails, refused
  N4  a determinant-7 stabiliser element given trace 1: not an involution, refused
  N5  s7's z=-1 stabiliser determinant 7 -> 1: one W_7 point only, refused (the ambiguity is computed, not assumed)
  N6  the brief's claim edited (s10 ambiguous): refused
  N7  CM_COMPLETENESS: points_on_X0n_star at s10 D=-40 tampered to 2: refused
"""
import copy
import json
import shutil
import sys
import tempfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "checkers"))
import check_D3_fricke_fallback as d3  # noqa: E402

failures = []


def check(name, cond, detail=""):
    print(f"  {'ok   ' if cond else 'FAIL '} {name}" + (f"  ({detail})" if detail and not cond else ""))
    if not cond:
        failures.append(name)


def sandbox():
    root = Path(tempfile.mkdtemp(prefix="d3_ctl_"))
    for n in ("ELLIPTIC_POINTS_ARE_CM.json", "CM_COMPLETENESS.json"):
        shutil.copy(REPO_ROOT / "data" / "certificates" / n, root / n)
    return root


def edit(root, name, fn):
    f = root / name
    d = json.loads(f.read_text())
    fn(d)
    f.write_text(json.dumps(d))


def refused(name, fn, needle):
    try:
        fn()
        check(name, False, "not refused")
    except d3.Refuse as e:
        check(name, needle in str(e), f"refused for another reason: {e}")


def locus(d, fam, z):
    return next(L for L in d["families"][fam]["loci"] if L["locus_z"] == z)


r = d3.verify(sandbox())
check("P0 s7 [-28,-7] ambiguous; s10 [-40] unique; Gamma_0(10)+10 fails",
      [p["D0"] for p in r["cooper_s7"]["fricke_fixed_elliptic_points"]] == [-28, -7] and r["cooper_s7"]["ambiguous"]
      and [p["D0"] for p in r["cooper_s10"]["fricke_fixed_elliptic_points"]] == [-40] and not r["cooper_s10"]["ambiguous"]
      and r["gamma0_10_plus_10"]["fails"])

s = sandbox()
def det10to5(d):
    for e in locus(d, "cooper_s10", "1/16")["elements_up_to_sign"]:
        if e["det"] == 10:
            e["det"] = 5
edit(s, "ELLIPTIC_POINTS_ARE_CM.json", det10to5)
refused("N1 no W_10 point refused", lambda: d3.verify(s), "matches_claim=False")

s = sandbox()
fams = copy.deepcopy(d3.FAMILIES)
fams["cooper_s10"]["quotient_order"] = 2
refused("N2 Gamma_0(10)+10 as the s10 group refused", lambda: d3.verify(s, fams), "Gauss-Bonnet fails")

s = sandbox()
edit(s, "ELLIPTIC_POINTS_ARE_CM.json", lambda d: d["families"]["cooper_s7"].__setitem__("orders_found", [2, 3, 3]))
refused("N3 wrong s7 orders refused", lambda: d3.verify(s), "Gauss-Bonnet fails")

s = sandbox()
def trace1(d):
    for e in locus(d, "cooper_s7", "-1")["elements_up_to_sign"]:
        if e["det"] == 7:
            e["trace"] = 1
edit(s, "ELLIPTIC_POINTS_ARE_CM.json", trace1)
refused("N4 non-involution refused", lambda: d3.verify(s), "not an involution")

s = sandbox()
def det7to1(d):
    for e in locus(d, "cooper_s7", "-1")["elements_up_to_sign"]:
        if e["det"] == 7:
            e["det"] = 1
edit(s, "ELLIPTIC_POINTS_ARE_CM.json", det7to1)
refused("N5 single W_7 point refused", lambda: d3.verify(s), "matches_claim=False")

orig = d3.CLAIMED
d3.CLAIMED = copy.deepcopy(orig)
d3.CLAIMED["cooper_s10"]["ambiguous"] = True
try:
    refused("N6 edited claim refused", lambda: d3.verify(sandbox()), "matches_claim=False")
finally:
    d3.CLAIMED = orig

s = sandbox()
def two_points(d):
    for row in d["families"]["cooper_s10"]["per_D"]:
        if row["D"] == -40:
            row["points_on_X0n_star"] = 2
edit(s, "CM_COMPLETENESS.json", two_points)
refused("N7 two points at D=-40 refused", lambda: d3.verify(s), "not a single")

print()
if failures:
    print(f"FAILED: {len(failures)} control(s): {failures}")
    sys.exit(1)
print("all D3 Fricke-fallback controls passed")
