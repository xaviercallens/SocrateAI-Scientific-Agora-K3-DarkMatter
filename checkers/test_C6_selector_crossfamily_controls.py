#!/usr/bin/env python3
"""
test_C6_selector_crossfamily_controls.py -- controls for checkers/check_C6_selector_crossfamily.py (AM-10, D44').

Standing rule 1: a test that cannot fail is not a test.

  P0  real K3_CRITERIA.md + real certificates: selected cooper_s7 (D=-3), control cooper_s10 (D=-4)
  N1  AM-10 text removed from K3_CRITERIA.md -> refused
  N2  a tie at the smallest |D| -> refused (cross_family_pick on tied input)
  N3  the rule inverted (maximal |D|) -> picks cooper_s10, refused against the prose
  N4  the prose claim edited to select cooper_s10 -> refused
  N5  CM_COMPLETENESS.json: the s7 point count at D=-3 tampered to 2 -> refused (not unique on the curve)
  N6  TIER_A_POOL reduced to {K-s7} -> refused (no control arm)
  N7  TIER_A_POOL widened to include the quarantined K-s18 -> refused (no rho = 20 data, not in the register)
  N8  audit clause F8 tampered to NOT_CONFIRMED -> refused (other selectors must come from confirmed clauses)
  N9  in-band list names C6_SELECTED_CANDIDATE.json (a not_claimed entry) and C2_cooper_s10_v5.json (a status entry)
"""
import copy
import json
import shutil
import sys
import tempfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "checkers"))
import check_C6_selector_crossfamily as cf  # noqa: E402

failures = []


def check(name, cond, detail=""):
    print(f"  {'ok   ' if cond else 'FAIL '} {name}" + (f"  ({detail})" if detail and not cond else ""))
    if not cond:
        failures.append(name)


class Sandbox:
    def __init__(self):
        self.root = Path(tempfile.mkdtemp(prefix="c6cross_ctl_"))
        self.certs = self.root / "certs"
        shutil.copytree(REPO_ROOT / "data" / "certificates", self.certs)
        self.criteria = self.root / "K3_CRITERIA.md"
        shutil.copy(REPO_ROOT / "K3_CRITERIA.md", self.criteria)

    def edit_cert(self, name, fn):
        f = self.certs / name
        d = json.loads(f.read_text())
        fn(d)
        f.write_text(json.dumps(d))

    def edit_text(self, old, new):
        t = self.criteria.read_text()
        assert old in t, old
        self.criteria.write_text(t.replace(old, new))


def refused(name, fn, needle):
    try:
        fn()
        check(name, False, "not refused")
    except cf.Refuse as e:
        check(name, needle in str(e), f"refused for another reason: {e}")


sb = Sandbox()
r = cf.verify(sb.criteria, sb.certs)
check("P0 selected cooper_s7 D=-3, control cooper_s10 D=-4",
      (r["selected"]["family"], r["selected"]["D"], r["control"]["family"], r["control"]["D"])
      == ("cooper_s7", -3, "cooper_s10", -4))

sb = Sandbox()
sb.criteria.write_text(sb.criteria.read_text().replace("AM-10", "AM-X"))
refused("N1 AM-10 text missing", lambda: cf.verify(sb.criteria, sb.certs), "AM-10")

refused("N2 tie refused", lambda: cf.cross_family_pick([{"family": "a", "D": -3}, {"family": "b", "D": -3}]), "tie")

sb = Sandbox()
refused("N3 inverted rule (max |D|) refused", lambda: cf.verify(sb.criteria, sb.certs, extremum="max"), "matches_claim=False")

orig = cf.CLAIMED
cf.CLAIMED = copy.deepcopy(orig)
cf.CLAIMED["selected"] = dict(orig["control"])
sb = Sandbox()
try:
    refused("N4 prose claiming cooper_s10 refused", lambda: cf.verify(sb.criteria, sb.certs), "matches_claim=False")
finally:
    cf.CLAIMED = orig

sb = Sandbox()
def two_points(d):
    for row in d["families"]["cooper_s7"]["per_D"]:
        if row["D"] == -3:
            row["points_on_X0n_star"] = 2
sb.edit_cert("CM_COMPLETENESS.json", two_points)
refused("N5 not unique on the curve refused", lambda: cf.verify(sb.criteria, sb.certs), "unique_on_curve=False")

sb = Sandbox()
sb.edit_text("`TIER_A_POOL` = {K-s7, K-s10}", "`TIER_A_POOL` = {K-s7}")
refused("N6 one-family register refused", lambda: cf.verify(sb.criteria, sb.certs), "at least two")

sb = Sandbox()
sb.edit_text("`TIER_A_POOL` = {K-s7, K-s10}", "`TIER_A_POOL` = {K-s7, K-s10, K-s18}")
refused("N7 quarantined s18 refused", lambda: cf.verify(sb.criteria, sb.certs), "cooper_s18")

sb = Sandbox()
def unconfirm(d):
    for c in d["clauses"]:
        if c["id"] == "F8":
            c["verdict"] = "NOT_CONFIRMED"
sb.edit_cert("EXTERNAL_REVIEW_FABLE_2026_09_21_AUDIT.json", unconfirm)
refused("N8 unconfirmed F8 refused", lambda: cf.verify(sb.criteria, sb.certs), "F8")

names = [s["certificate"] for s in r["supersedes_no_ranking_entries"]]
check("N9 in-band list covers not_claimed and status entries",
      "C6_SELECTED_CANDIDATE.json" in names and "C2_cooper_s10_v5.json" in names, str(names))

print()
if failures:
    print(f"FAILED: {len(failures)} control(s): {failures}")
    sys.exit(1)
print("all C6 cross-family selector controls passed")
