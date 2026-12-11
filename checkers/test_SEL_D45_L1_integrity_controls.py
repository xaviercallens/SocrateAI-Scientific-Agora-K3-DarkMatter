#!/usr/bin/env python3
"""
test_SEL_D45_L1_integrity_controls.py -- controls for checkers/check_SEL_D45_L1_integrity.py (D45' level 1).

Standing rule 1: a test that cannot fail is not a test. Every control runs on a FULL sandbox copy of data/certificates
and K3_CRITERIA.md (the C6 checker scans the whole directory); the real files are never modified. (S) is the real C6
checker run as a subprocess on the sandbox, never with --emit.

  P0  unmodified sandbox -> 'passed' (the hand reading disclosed in SELECTOR.md §3 gave 'passed'; not blind)
  H1  C1 cooper_s7 -> FAIL                          -> failed      (H fails for s7 while it passes for s10)
  H2  C1 cooper_s10 -> FAIL                         -> inconclusive (control lost)
  H3  C1 both -> FAIL                               -> inconclusive
  H4  C2 cooper_s7 status -> DRAFT                  -> inconclusive (neither pass nor failure)
  H5  C3b cooper_s7 -> NOT_SYMMETRIC_SQUARE         -> failed
  H6  T3 cooper_s7 -> T3_DISAGREE                   -> failed
  H7  T3 certificate removed                        -> inconclusive
  H8  C2 cooper_s10 status -> RETRACTED             -> inconclusive (not a source of record)
  R1  C1 cooper_s7 verdict 'MAYBE'                  -> refused (outside the checker's vocabulary)
  R2  C1 cooper_s7 candidate field -> cooper_s10    -> refused (renderer validation)
  R3  pin: a K3_CRITERIA.md differing from the tag  -> refused
  S1  CM_COMPLETENESS: s7 points_on_X0n_star -> 2   -> failed, end to end through the real C6 checker (template not_unique)
  S2  AM-10 text removed from K3_CRITERIA.md        -> inconclusive (reason does not single out cooper_s7)
  S3  C6 certificate names selected cooper_s10 / -4 -> failed (exit-0 path)
  S4  C6 certificate names another control arm      -> inconclusive
  S5  every refusal template's literal text occurs in check_C6_selector_crossfamily.py (wording drift breaks a control)
  S6  classifier on the template strings: tie -> failed; s7 window -> failed; s10 not unique -> inconclusive;
      selected mismatch to cooper_s10 -> failed; control mismatch -> inconclusive; unknown text -> inconclusive
  E1  C6 checker crash (empty certificate directory) -> evaluator error, not a refusal
"""
import json
import shutil
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "checkers"))
import check_SEL_D45_L1_integrity as ev  # noqa: E402

failures = []


def check(name, cond, detail=""):
    print(f"  {'ok   ' if cond else 'FAIL '} {name}" + (f"  ({detail})" if detail and not cond else ""))
    if not cond:
        failures.append(name)


class Sandbox:
    def __init__(self):
        self.root = Path(tempfile.mkdtemp(prefix="sel_d45_ctl_"))
        self.certs = self.root / "certificates"
        shutil.copytree(ev.CERTS, self.certs)
        self.criteria = self.root / "K3_CRITERIA.md"
        shutil.copy(ev.CRITERIA, self.criteria)

    def edit(self, name, fn):
        f = self.certs / name
        d = json.loads(f.read_text())
        fn(d)
        f.write_text(json.dumps(d, ensure_ascii=False, indent=1))

    def run(self, pin=False):
        return ev.evaluate(self.criteria, self.certs, pin=pin)


def expect(name, sb_fn, want):
    sb = Sandbox()
    sb_fn(sb)
    try:
        r = sb.run()
        check(f"{name} -> {want}", r["verdict"] == want, f"got {r['verdict']}: {r['reason']}")
    except Exception as e:  # noqa: BLE001
        check(f"{name} -> {want}", False, f"raised {e!r}")


def expect_refused(name, sb_fn, pin=False):
    sb = Sandbox()
    sb_fn(sb)
    try:
        sb.run(pin=pin)
        check(f"{name} -> refused", False, "not refused")
    except ev.Refused:
        check(f"{name} -> refused", True)


def set_c1(fam, v):
    return lambda sb: sb.edit(f"C1_mirror_integrality_{fam}.json", lambda d: d.__setitem__("verdict", v))


def main():
    print("P0 / H")
    expect("P0 unmodified sandbox", lambda sb: None, "passed")
    expect("H1 C1 s7 FAIL", set_c1("cooper_s7", "FAIL"), "failed")
    expect("H2 C1 s10 FAIL", set_c1("cooper_s10", "FAIL"), "inconclusive")
    expect("H3 C1 both FAIL", lambda sb: (set_c1("cooper_s7", "FAIL")(sb), set_c1("cooper_s10", "FAIL")(sb)), "inconclusive")
    expect("H4 C2 s7 DRAFT", lambda sb: sb.edit("C2_cooper_s7_v6.json",
                                                lambda d: d.__setitem__("status", "DRAFT v6 - control")), "inconclusive")
    expect("H5 C3b s7 NOT_SYMMETRIC_SQUARE", lambda sb: sb.edit("C3b_symsqrt_cooper_s7.json",
                                                lambda d: d.__setitem__("verdict", "NOT_SYMMETRIC_SQUARE")), "failed")
    expect("H6 T3 s7 DISAGREE", lambda sb: sb.edit("T3_LEVEL_CONSISTENCY.json",
                                                lambda d: d["results"]["cooper_s7"].__setitem__("verdict", "T3_DISAGREE")), "failed")
    expect("H7 T3 removed", lambda sb: (sb.certs / "T3_LEVEL_CONSISTENCY.json").unlink(), "inconclusive")
    expect("H8 C2 s10 RETRACTED", lambda sb: sb.edit("C2_cooper_s10_v5.json",
                                                lambda d: d.__setitem__("status", "RETRACTED - control")), "inconclusive")

    print("R")
    expect_refused("R1 C1 s7 'MAYBE'", set_c1("cooper_s7", "MAYBE"))
    expect_refused("R2 C1 s7 candidate field", lambda sb: sb.edit("C1_mirror_integrality_cooper_s7.json",
                                                                  lambda d: d.__setitem__("candidate", "cooper_s10")))
    sb = Sandbox()
    sb.criteria.write_text(sb.criteria.read_text() + "\n<!-- control edit -->\n")
    try:
        ev.evaluate(sb.criteria, sb.certs, pin=True)
        check("R3 pin check -> refused", False, "not refused")
    except ev.Refused:
        check("R3 pin check -> refused", True)

    print("S")
    def s7_not_unique(sb):
        def f(d):
            for row in d["families"]["cooper_s7"]["per_D"]:
                if row["D"] == -3:
                    row["points_on_X0n_star"] = 2
        sb.edit("CM_COMPLETENESS.json", f)
    sb = Sandbox(); s7_not_unique(sb); r = sb.run()
    check("S1 s7 not unique, end to end -> failed (template not_unique)",
          r["verdict"] == "failed" and r["S"]["template"] == "not_unique" and r["S"]["exit"] == 2, str(r["S"]))
    def drop_am10(sb):
        sb.criteria.write_text(sb.criteria.read_text().replace("AM-10", "AM-X"))
    sb = Sandbox(); drop_am10(sb); r = sb.run()
    check("S2 AM-10 text removed -> inconclusive", r["verdict"] == "inconclusive" and r["S"]["template"] == "other", str(r["S"]))
    expect("S3 certificate names selected cooper_s10", lambda sb: sb.edit("C6_CROSSFAMILY_SELECTOR.json",
           lambda d: d["selected"].update({"family": "cooper_s10", "D": -4})), "failed")
    expect("S4 certificate names another control arm", lambda sb: sb.edit("C6_CROSSFAMILY_SELECTOR.json",
           lambda d: d["control_arm"].update({"family": "cooper_s18", "D": -7})), "inconclusive")
    src = ev.C6_CHECKER.read_text()
    frags = ["the certificate window does not realise the global minimum",
             "is not unique on the modular curve (unique_on_curve=False)",
             "AM-10 names one surface or none", "recomputation gives ", "(matches_claim=False)", "tie at |D| = "]
    check("S5 template fragments present in the C6 checker", all(f in src for f in frags),
          str([f for f in frags if f not in src]))
    cases = [("tie at |D| = 3 between cooper_s7 and cooper_s10: AM-10 names one surface or none", "failed"),
             ("cooper_s7: the certificate window does not realise the global minimum", "failed"),
             ("cooper_s10: D = -4 is not unique on the modular curve (unique_on_curve=False)", "inconclusive"),
             ("selected: AM-10 text says {'family': 'cooper_s7'}, recomputation gives {family: cooper_s10, D: -4, "
              "T: [1, 0, 1], z: infinity} (matches_claim=False)", "failed"),
             ("control: AM-10 text says {'family': 'cooper_s10'}, recomputation gives {family: cooper_s18, D: -7, "
              "T: [1, 1, 2], z: None} (matches_claim=False)", "inconclusive"),
             ("audit clause F8 is not CONFIRMED", "inconclusive")]
    for msg, want in cases:
        got, kind = ev.classify_refusal(msg)
        check(f"S6 classify [{kind}] -> {want}", got == want, f"got {got} for {msg[:60]}")

    print("E")
    sb = Sandbox()
    empty = sb.root / "empty"; empty.mkdir()
    try:
        ev.evaluate(sb.criteria, empty, pin=False)
        check("E1 crash -> evaluator error", False, "no exception")
    except ev.EvaluatorError:
        check("E1 crash -> evaluator error", True)
    except ev.Refused as e:
        check("E1 crash -> evaluator error", False, f"refused instead: {e}")

    print()
    if failures:
        print(f"FAILED: {len(failures)} control(s): {failures}")
        return 1
    print("all D45' level-1 integrity controls passed")
    return 0


def test_controls():
    assert main() == 0


if __name__ == "__main__":
    sys.exit(main())
