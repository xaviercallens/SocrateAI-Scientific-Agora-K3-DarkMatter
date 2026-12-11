#!/usr/bin/env python3
"""
test_SEL_L1_condition2_hard_gates_controls.py -- controls for checkers/check_SEL_L1_condition2_hard_gates.py
(T0's level 1, condition 2, hard-gates reading, D49′).

Standing rule 1: a test that cannot fail is not a test. Every control runs on a FULL sandbox copy of data/certificates,
K3_CRITERIA.md and SELECTOR.md; the real files are never modified.

  P0  unmodified sandbox                 -> réalisée; T0 level 1 fails; fallback activated (not blind: SELECTOR.md §3
                                            discloses that every gate passes on both families)
  N1  C1 cooper_s10 -> FAIL              -> non réalisée; no level-1 failure (condition 1 non réalisée under D47′)
  N2  C3b cooper_s7 -> NOT_SYMMETRIC_SQUARE -> non réalisée
  N3  T3 cooper_s10 -> T3_DISAGREE       -> non réalisée
  N4  C2 cooper_s7 status -> DRAFT       -> non évaluable (never réalisée on a 'neither')
  N5  T3 certificate removed             -> non évaluable
  N6  C1 both -> FAIL                    -> réalisée (same set of passed gates: the declared definition)
  R1  C1 cooper_s10 verdict 'MAYBE'      -> refused (outside the checker's vocabulary)
  R2  pin: K3_CRITERIA.md differing from the tag -> refused
  R3  condition 2's verbatim text removed from SELECTOR.md -> refused
  X1  reachability: four rows, and the attractor pick stands in none
  X2  ruling: D49′, C6 not in the set, exactly the four gates C1, C2, C3, T3
"""
import json
import shutil
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "checkers"))
import check_SEL_L1_condition2_hard_gates as ev  # noqa: E402

failures = []


def check(name, cond, detail=""):
    print(f"  {'ok   ' if cond else 'FAIL '} {name}" + (f"  ({detail})" if detail and not cond else ""))
    if not cond:
        failures.append(name)


class Sandbox:
    def __init__(self):
        self.root = Path(tempfile.mkdtemp(prefix="sel_c2_ctl_"))
        self.certs = self.root / "certificates"
        shutil.copytree(ev.d45.CERTS, self.certs)
        self.criteria = self.root / "K3_CRITERIA.md"
        shutil.copy(ev.d45.CRITERIA, self.criteria)
        self.selector = self.root / "SELECTOR.md"
        shutil.copy(ev.SELECTOR, self.selector)

    def edit(self, name, fn):
        f = self.certs / name
        d = json.loads(f.read_text())
        fn(d)
        f.write_text(json.dumps(d, ensure_ascii=False, indent=1))

    def run(self, pin=False):
        return ev.evaluate(self.criteria, self.certs, self.selector, pin=pin)


def set_c1(fam, v):
    return lambda sb: sb.edit(f"C1_mirror_integrality_{fam}.json", lambda d: d.__setitem__("verdict", v))


def expect(name, sb_fn, want_c2, want_l1=None):
    sb = Sandbox()
    sb_fn(sb)
    try:
        r = sb.run()
        ok = r["condition_2"]["status"] == want_c2 and (want_l1 is None or r["T0_level_1"]["verdict"] == want_l1)
        check(f"{name} -> {want_c2}" + (f" / {want_l1}" if want_l1 else ""), ok,
              f"got {r['condition_2']['status']} / {r['T0_level_1']['verdict']}: {r['condition_2']['reason']}")
    except Exception as e:  # noqa: BLE001
        check(f"{name} -> {want_c2}", False, f"raised {e!r}")


def expect_refused(name, sb_fn, pin=False):
    sb = Sandbox()
    sb_fn(sb)
    try:
        sb.run(pin=pin)
        check(f"{name} -> refused", False, "not refused")
    except ev.Refused:
        check(f"{name} -> refused", True)


def main():
    print("P / N")
    sb = Sandbox()
    r = sb.run()
    check("P0 unmodified -> réalisée / échec au niveau 1 / fallback activated",
          r["condition_2"]["status"] == "réalisée" and r["T0_level_1"]["verdict"] == "échec au niveau 1"
          and r["fallback"]["status"] == "activated", f"{r['condition_2']} {r['T0_level_1']} {r['fallback']['status']}")
    expect("N1 C1 s10 FAIL", set_c1("cooper_s10", "FAIL"), "non réalisée", "aucun échec établi")
    expect("N2 C3b s7 NOT_SYMMETRIC_SQUARE", lambda sb: sb.edit("C3b_symsqrt_cooper_s7.json",
           lambda d: d.__setitem__("verdict", "NOT_SYMMETRIC_SQUARE")), "non réalisée")
    expect("N3 T3 s10 DISAGREE", lambda sb: sb.edit("T3_LEVEL_CONSISTENCY.json",
           lambda d: d["results"]["cooper_s10"].__setitem__("verdict", "T3_DISAGREE")), "non réalisée")
    expect("N4 C2 s7 DRAFT", lambda sb: sb.edit("C2_cooper_s7_v6.json",
           lambda d: d.__setitem__("status", "DRAFT v6 - control")), "non évaluable", "aucun échec établi")
    expect("N5 T3 removed", lambda sb: (sb.certs / "T3_LEVEL_CONSISTENCY.json").unlink(), "non évaluable")
    expect("N6 C1 both FAIL", lambda sb: (set_c1("cooper_s7", "FAIL")(sb), set_c1("cooper_s10", "FAIL")(sb)),
           "réalisée", "échec au niveau 1")

    print("R")
    expect_refused("R1 C1 s10 'MAYBE'", set_c1("cooper_s10", "MAYBE"))
    sb = Sandbox()
    sb.criteria.write_text(sb.criteria.read_text() + "\n<!-- control edit -->\n")
    try:
        ev.evaluate(sb.criteria, sb.certs, sb.selector, pin=True)
        check("R2 pin check -> refused", False, "not refused")
    except ev.Refused:
        check("R2 pin check -> refused", True)
    expect_refused("R3 condition 2 text removed", lambda sb: sb.selector.write_text(
        sb.selector.read_text(encoding="utf-8").replace(ev.CONDITION_2_TEXT, "(removed for a control)"), encoding="utf-8"))

    print("X")
    rows = r["reachability"]["rows"]
    check("X1 reachability: 4 rows, attractor pick stands in none",
          len(rows) == 4 and not r["reachability"]["attractor_pick_stands_in_some_row"]
          and all(not x["attractor_pick_stands"] for x in rows), json.dumps(rows, ensure_ascii=False))
    check("X2 ruling D49′, C6 not in set, gates = C1 C2 C3 T3",
          ev.RULING["decision"] == "D49′" and ev.RULING["C6_in_set"] is False and ev.GATES == ("C1", "C2", "C3", "T3")
          and set(r["gates"]["cooper_s7"]) == {"C1", "C2", "C3", "T3"})

    print(f"\n{len(failures)} failure(s)" + (": " + ", ".join(failures) if failures else ""))
    return 1 if failures else 0


def test_controls():
    assert main() == 0


if __name__ == "__main__":
    sys.exit(main())
