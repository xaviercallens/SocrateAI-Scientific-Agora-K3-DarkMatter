#!/usr/bin/env python3
"""
test_pid_regression_controls.py -- controls for checkers/check_pid_regression.py (P-ID v2.1).

Standing rule 1: a test that cannot fail is not a test. Every control below carries one line "can fail because ...".
Nothing here reads, parses, counts or evaluates a model of X3 or X4. `--arms` is never passed: the gate is exercised
through its function, and the arm-mode functions are called only with a refusing gate and with the reader and the
counter replaced by functions that raise if they are reached.

No number is typed here. Printed values (S05 Table 1 rows 11, 16, 27; the discriminants d) come from
refs/pid_printed_equations.json with file and line; every other value is computed by the checker.

Groups
  M   the refs file: manifest row, line hashes, table reader
  R   the equation reader: printed lines, refusals, a tampered line
  C   the counter: second counter, mutated counter, closed form, tampered counts
  T   the character tables
  P   the protocol's controls on non-candidates (CP, CB, LOOKUP, CN, CL-H1, DEMO-RC, F1, IDENT, G0, DRY-RUN)
  A   the arm gate, and the refusal to read an arm equation
  X   comparisons with files outside the repository (source text layers; the counts of the two earlier codes).
      These print `skip` when the R2 directory is not mounted; a skip is not a pass.

What stays untestable before the tag is listed at the end of the output and in the certificate.

Generated-by: Claude (Fable 5.2), subagent, 2026-12-08 | Verified-by: this file is the verifier; producer = verifier |
Reviewed-by: T0 N
"""
import copy
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "checkers"))
import check_pid_regression as pid  # noqa: E402

R2_ROOT = Path(os.environ.get("PID_R2_ROOT", "/mnt/disks/disk-socrateai-local-1/k3_sel_litreview_2026_12_08/R2"))
M = pid.MINUS
failures, skips, n_ok = [], [], 0


def check(name, cond, detail=""):
    global n_ok
    print(f"  {'ok   ' if cond else 'FAIL '} {name}" + (f"  ({detail})" if detail and not cond else ""))
    if cond:
        n_ok += 1
    else:
        failures.append(name)


def skip(name, why):
    print(f"  skip  {name}  ({why})")
    skips.append(name)


def refusal(fn, *a, **k):
    """The Refuse message, or None when the call went through."""
    try:
        fn(*a, **k)
    except pid.Refuse as e:
        return str(e) or "refused"
    return None


def sha(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def by_id(report, cid):
    return next(c for c in report["controls"] if c["id"] == cid)


try:
    doc = pid.load_refs()
    report = pid.compute_controls(doc)
except pid.Refuse as e:
    print(f"  FAIL  the checker refused its own registered inputs: {e}")
    sys.exit(1)
raw = report["_raw"]
surf, tables, rows, ev = raw["surf"], raw["tables"], raw["rows"], raw["ev"]
tmp = Path(tempfile.mkdtemp(prefix="pid_ctl_"))

# ------------------------------------------------------------------------------------------------------------- M
print("M. refs file")
# can fail because the refs file was edited after its manifest row was written
check("M1 refs/pid_printed_equations.json has the sha256 of its row in refs/MANIFEST.md",
      pid.manifest_sha(pid.MANIFEST, "pid_printed_equations.json") == pid.sha_file(pid.REFS_FILE))
# can fail because load_refs does not compare with the manifest
bad_manifest = tmp / "MANIFEST.md"
bad_manifest.write_text(pid.MANIFEST.read_text(encoding="utf-8").replace(pid.sha_file(pid.REFS_FILE), "0" * 64),
                        encoding="utf-8")
check("M2 a manifest row with another sha256 -> refused", refusal(pid.load_refs, pid.REFS_FILE, bad_manifest) is not None)
# can fail because load_refs accepts a file that has no manifest row
no_row = tmp / "MANIFEST_norow.md"
no_row.write_text("| file | sha256 |\n|---|---|\n", encoding="utf-8")
check("M3 no manifest row -> refused", refusal(pid.load_refs, pid.REFS_FILE, no_row) is not None)
# can fail because the table reader pads or truncates a row instead of refusing
tb = copy.deepcopy(doc["printed_tables"]["S05_TABLE1"])
tb["rows"]["27"]["text"] = " ".join(tb["rows"]["27"]["text"].split()[:-1])
check("M4 S05 Table 1 row with a missing cell -> refused", refusal(pid.read_table, tb) is not None)
# can fail because the table reader does not check that the first cell is the level it was asked for
tb = copy.deepcopy(doc["printed_tables"]["S05_TABLE1"])
tb["rows"]["27"], tb["rows"]["16"] = tb["rows"]["16"], tb["rows"]["27"]
check("M5 S05 Table 1 rows 16 and 27 swapped -> refused", refusal(pid.read_table, tb) is not None)

# ------------------------------------------------------------------------------------------------------------- R
print("R. equation reader")
d11_text = next(r["text"] for r in doc["printed"]["D11"]["lines"] if r["line"] == doc["printed"]["D11"]["equation_line"])
e1m_text = doc["derived"]["E1m"]["text"]
nc4f_text = doc["derived"]["NC4_FAMILY"]["text"]
# can fail because the reader, the a2 / a4 terms of the counter or the fibre at infinity are wrong (13 printed values)
c = by_id(report, "CP-11")
check("R1 printed d = -11 line (S08 l. 670): the read equation reproduces S05 Table 1 row 11 at every good prime of "
      "the table", c["conform"] and len(c["observed"]["primes"]) >= 10, str(c["observed"]))
# can fail because the reader guesses the lost brackets of the K27 text layer (it would then read another equation)
ref = pid.reader_controls(doc)
check("R2 printed K27 text-layer lines (S08 l. 684-686) are refused, l. 685 for two numbers in a row",
      all(ref.values()) and "two numbers" in (ref.get("S08 l. 685") or ""), str(ref))
# can fail because the transcription, the -p term or the a1 / a3 terms are wrong (14 printed values, 21 split primes)
c = by_id(report, "CP-27")
check("R3 K27 transcribed from the page image: S_p - p reproduces row 27 and label (0,0)", c["conform"], str(c["observed"]))
# can fail because the reader guesses instead of refusing; each string below has two readings or none
AMBIGUOUS = {
    "two-digit exponent": f"y 2 = x3 + t12",
    "exponent 1": f"y 2 = x3 + t1",
    "digit after a bracket and a space": f"y 2 = x3 + t5 (t + 1) 2",
    "digit after a variable and a space, then a factor": f"y 2t = x3 + t",
    "two numbers in a row": f"y 2 = x3 + 3 2t",
    "number after an exponent": f"y 2 = x3 + t5 2",
    "ASCII hyphen": "y 2 = x3 - t5",
    "nested brackets": f"y 2 = x3 + ((t + 1)2 + t)3",
    "two spaces inside": f"y  2 = x3 + t",
    "parameter without a value": f"y 2 = x3 + {pid.DELTA} t",
    "number after the parameter": f"y 2 = x3 + {pid.DELTA} 2t",
    "x^3 with coefficient 2": f"y 2 = 2 x3 + t",
    "y^3": f"y 3 = x3 + t",
    "two equal signs": f"y 2 = x3 + t = t",
    "unbalanced bracket": f"y 2 = x3 + t5 (t + 1",
    "text after the equation": f"y 2 = x3 + t     see below",
    "a letter outside the alphabet": f"y 2 = x3 + s",
    "a leading plus": f"y 2 = + x3",
    "a superscript digit": "y² = x3 + t",
}
not_refused = [k for k, s in AMBIGUOUS.items() if refusal(pid.read_equation, s) is None]
check(f"R4 {len(AMBIGUOUS)} ambiguous or malformed lines -> all refused", not not_refused, f"read without refusal: {not_refused}")
# can fail because the reader refuses everything (R4 would then be empty of content), or mishandles the layout
e1m = pid.model_from_entry(doc, "E1m")
lay = [f"X:   {e1m_text}                           (19)", f"                 {e1m_text}.", f"X:     {e1m_text}"]
check("R5 label 'X:', equation number and final period around a stored line: same equation",
      all(pid.read_equation(s) == e1m for s in lay))
# can fail because the parameter path substitutes wrongly or ignores the declaration field
check("R6 stand-in family line with the parameter (label, declaration of the parameter): value 4 gives NC4 with a4 "
      "times 4; without a value -> refused",
      pid.read_equation(nc4f_text, param=4) == pid.scale_slot(pid.model_from_entry(doc, "NC4"), "a4", 4)
      and nc4f_text.lstrip().startswith("X" + pid.DELTA) and refusal(pid.read_equation, nc4f_text) is not None)
# can fail because Rule E reads `x2` as 2x or `(..)2` as a product by 2: compare with direct evaluation at integers
a = pid.read_equation(f"y 2 + 3 (2t2 + 1) xy = x3 + (t {M} 1)2 x2 + 5 t3 x")
val = [pid._eval(cc, 2, 10 ** 9) for cc in a]
check("R7 Rule E on a synthetic line: a1(2) = 3(2*4+1), a2(2) = (2-1)^2, a4(2) = 5*8, a3 = a6 = 0",
      val == [3 * (2 * 4 + 1), (2 - 1) ** 2, 0, 5 * 8, 0])
# can fail because load_refs does not check the per-line sha256
t1 = copy.deepcopy(doc)
rec = next(r for r in t1["printed"]["D11"]["lines"] if r["line"] == 670)
assert "t5 (t + 1)" in rec["text"]
rec["text"] = rec["text"].replace("t5 (t + 1)", "t4 (t + 1)")
f1 = tmp / "tamper1.json"
f1.write_text(json.dumps(t1, ensure_ascii=False), encoding="utf-8")
check("R8 tampered printed line (an exponent changed, hash left) -> refused at load",
      "sha256" in (refusal(pid.load_refs, f1, None) or ""))
# the hash is now forged too, and K27 loses its Mordell-Weil term (used by R9 and R10)
rec["sha256"] = sha(rec["text"])
t1["transcribed_from_image"]["K27"]["mw_trace"] = 0
f1.write_text(json.dumps(t1, ensure_ascii=False), encoding="utf-8")
# can fail because the manifest comparison would be skipped for a file whose line hashes are consistent
check("R9 the same tamper with a forged hash -> refused by the manifest check",
      refusal(pid.load_refs, f1, pid.MANIFEST) is not None)
# can fail because nothing after the load would notice a wrong exponent or a missing Mordell-Weil term: with the
# manifest check bypassed, the report must say NOT conform, and on the controls that read these two inputs only
rep2 = pid.compute_controls(pid.load_refs(f1, None))
bad_ids = sorted(c["id"] for c in rep2["controls"] if not c["conform"])
check("R10 forged hash, manifest bypassed, K27 without its Mordell-Weil term: the report is NOT conform, on CP-11 and "
      "on the K27 controls only", (not rep2["all_controls_conform"]) and "CP-11" in bad_ids and "CP-27" in bad_ids
      and set(bad_ids) <= {"CP-11", "CP-27", "CP-27-noMW", "CB", "LOOKUP-after-CB"}, str(bad_ids))
# can fail because a registered d that is not on the cited line would be accepted
t2 = copy.deepcopy(doc)
t2["derived"]["K12"]["d"]["value"] = -48
f2 = tmp / "tamper2.json"
f2.write_text(json.dumps(t2, ensure_ascii=False), encoding="utf-8")
check("R11 a registered d that is not on its cited line -> refused at load", refusal(pid.load_refs, f2, None) is not None)

# ------------------------------------------------------------------------------------------------------------- C
print("C. counter")
# can fail because the b-invariants, the completion of the square or the point at infinity of a fibre are wrong
small = [(n, p) for n in ("D11", "K27", "K16", "K12", "NC4") for p in (5, 7, 11, 13) if p in surf[n]["S"]]
bad = [(n, p) for n, p in small if pid.N_W_bruteforce(surf[n]["a"], p) - (p + 1) ** 2 != surf[n]["S"][p]]
check(f"C1 enumeration of (x, y) equals the character sum on {len(small)} (surface, prime) pairs, long forms included",
      len(small) >= 16 and not bad, str(bad))
# can fail because the fibre at infinity would not matter: without it the printed row 11 must be missed
ps = [p for p in rows[11] if p in surf["D11"]["S"]]
miss = [p for p in ps if pid.S_p(surf["D11"]["a"], p, drop_infinity=True) != rows[11][p]]
check("C2 mutated counter (fibre at infinity dropped) on the d = -11 model: misses row 11", len(miss) > 0, str(miss))
# can fail because the loop over the base or the a4 term are wrong
check("C3 S_p(NC4) equals a_p(y^2 = x^3 - x) * a_p(s^2 = t^3 - t - 1) at every good prime", by_id(report, "NC4-CLOSED")["conform"])
# can fail because RA accepts a count that is off by one
S = dict(surf["K16"]["S"])
p_t = [p for p in sorted(S) if pid.is_split(p, 4) and p not in pid.SIDES[4]["calibration"]][0]
S[p_t] += 1
check("C4 tampered count (K16, one split prime, +1) -> RA fails at that prime",
      pid.evaluate(S, 0, 4, tables[4])["RA"]["first_fail"] == p_t)
# can fail because RA would only test divisibility: here (2p - t)/4 = n^2 + 1, a positive integer that is not a square
S = dict(surf["K16"]["S"])
S[p_t] = 2 * p_t - 4 * (pid.rule_RA(S, 4)["n_p"][p_t] ** 2 + 1)
check("C4b tampered count (K16, one split prime, (2p - t)/4 a non-square integer) -> RA fails at that prime",
      pid.evaluate(S, 0, 4, tables[4])["RA"]["first_fail"] == p_t)
# can fail because RB only calibrates and never predicts: the tampered value is RA-admissible, so RA cannot see it
S = dict(surf["K16"]["S"])
n_true = pid.rule_RA(S, 4)["n_p"][p_t]
S[p_t] = 2 * p_t - 4 * (n_true + 1) ** 2
e_t = pid.evaluate(S, 0, 4, tables[4])
check("C5 tampered count (K16, one split prime, another RA-admissible value) -> RA passes, RB fails at that prime",
      e_t["RA"]["pass"] and not e_t["RB"]["pass"] and e_t["RB"]["mismatch_primes"] == [p_t])
# can fail because a surface with no registered Mordell-Weil trace would be read as if the trace were 0
check("C6 a surface without a registered Mordell-Weil trace -> refused",
      refusal(pid.evaluate, surf["K16"]["S"], None, 4, tables[4]) is not None)
# can fail because the prime filter is constant: a4 of K12 loses its leading coefficient modulo 5 (computed below)
lead = surf["K12"]["a"][3][-1]
check("C7 the filter excludes for K12 exactly the primes in range that divide a leading coefficient or change the "
      "signature: 5 is excluded and divides the leading coefficient of a4",
      surf["K12"]["bad"] and all(p in surf["K12"]["bad"] for p in pid.primes_in_range() if lead % p == 0)
      and lead % surf["K12"]["bad"][0] == 0)
# can fail because minimality would not be looked at: a6 = t^6 (t+1)^6 has orders (inf, 6, 12) at t = 0
nonmin = pid.read_equation("y 2 = x3 + t6 (t + 1)6")
check("C9 a non-minimal model -> refused by the prime filter and by G0",
      refusal(pid.good_primes, nonmin, [5]) is not None
      and "not minimal" in pid.gate_G0(nonmin, {"a1": [], "a2": [], "a3": [], "a4": [], "a6": list(nonmin[4])},
                                       pid.sig_json(pid.signature(nonmin)), "a6")["reasons"])
# can fail because the twist operation is wrong (the count identity is exact)
idn = by_id(report, "IDENT")["observed"]
check("C8 quadratic twists: S_p(K16 twisted by 2) = (2/p) S_p(K16), S_p(K12 twisted by -1) = (-1/p) S_p(K12)",
      idn["K16x2 = (2/p) K16"] and idn["K12x-1 = (-1/p) K12"])

# ------------------------------------------------------------------------------------------------------------- T
print("T. character tables")
# can fail because the CM curve y^2 = x^3 + 16, the squaring or the table reader are wrong (6 printed values)
check("T1 label (0,0) equals S05 Table 1 row 27 at its printed split primes", by_id(report, "TAB-27")["conform"])
# can fail because the curve y^2 = x^3 - x, the squaring or the table reader are wrong (7 printed values)
check("T2 label e=1 equals S05 Table 1 row 16 at its printed split primes", by_id(report, "TAB-16")["conform"])
# can fail because any CM curve of the field would reproduce row 27: y^2 = x^3 + 1 must not
alt = pid.character_table(3, pid.primes_in_range(), base_constant=1)["(0,0)"]
pr = [p for p in rows[27] if p >= pid.P_MIN and pid.is_split(p, 3)]
check("T3 the table built from y^2 = x^3 + 1 does NOT reproduce row 27", any(alt[p] != rows[27][p] for p in pr))
# can fail because two labels would give one sequence, or the calibration primes would not separate them
check("T4 nine and four pairwise distinct sequences, already distinct at the calibration primes",
      by_id(report, "TAB-SEP-3")["conform"] and by_id(report, "TAB-SEP-4")["conform"])
# can fail because RB would take the first of two labels that agree at the calibration primes. The real tables never
# produce this case (T4), so the table is made degenerate on purpose: label (0,1) is given the values of (0,0) there
deg = {lab: dict(v) for lab, v in tables[3].items()}
for p_c in pid.SIDES[3]["calibration"]:
    deg["(0,1)"][p_c] = deg["(0,0)"][p_c]
rb_deg = pid.rule_RB(dict(tables[3]["(0,0)"]), 3, deg)
check("T5 two labels equal at the calibration primes (synthetic table) -> RB designates none",
      not rb_deg["pass"] and rb_deg["designated"] is None and len(rb_deg["matching_at_calibration"]) == 2)

# ------------------------------------------------------------------------------------------------------------- P
print("P. protocol controls on non-candidates")
# can fail because a trace without CM satisfies RA at isolated primes; the rule bears on all split primes
check("P1 RA fails on NC1 (Q(sqrt -3) rules) and on NC3 (Q(i) rules)",
      not ev["NC1|3"]["RA"]["pass"] and not ev["NC3|4"]["RA"]["pass"]
      and ev["NC1|3"]["RA"]["n_pass"] < ev["NC1|3"]["RA"]["n_split"])
# can fail because the failure hangs on a sign: E1m, the twist of E1 by -1, passes RA at every split prime
check("P2 RA fails on the exponent error E1, and passes on its twist E1m",
      not ev["E1|3"]["RA"]["pass"] and ev["E1m|3"]["RA"]["pass"])
# can fail because RB would accept any sequence once calibrated
check("P3 RB designates no label for NC1, NC2 (both sides), NC3, NC4, nor for E1 and K12 twisted by -1",
      by_id(report, "CN-B")["conform"] and all(ev[k]["RB"]["designated"] is None
                                               for k in ("NC1|3", "NC2|3", "NC2|4", "NC3|4", "NC4|4")))
# can fail because RA or RB would depend on N, or a derived model would sit in the wrong twist class
check("P4 CB: K12 and K27 pass RA and RB under the Q(sqrt -3) rules, K16 under the Q(i) rules",
      by_id(report, "CB")["conform"])
# can fail because CB failed, and only then: g is a function of the designated label. A lookup, not an independent control
check("P5 LOOKUP after CB: N (from the printed d) divides g for K27, K12, K16", by_id(report, "LOOKUP-after-CB")["conform"])
# can fail because RA would be blind to the Mordell-Weil term
c = by_id(report, "CP-27-noMW")
check("P6 K27 without the -p term: RA passes at 0 of its split primes",
      c["conform"] and c["observed"]["RA_n_pass"] == 0 and c["observed"]["n_split"] == ev["K27|3"]["RA"]["n_split"])
# can fail because the counts or the twists are wrong; if it failed, RC would have been a rule after all
dm = by_id(report, "DEMO-RC")["observed"]
check("P7 RC as a record, pair (K16, K16 twisted by 2), d = -16: RA and RB pass on both, the retired arm form passes",
      all(dm["(K16, K16x2)"]["RA"]) and all(dm["(K16, K16x2)"]["RB"]) and dm["(K16, K16x2)"]["retired_arm_form_RC_would_pass"])
# can fail because the counts or the cubic twist are wrong; same reading as P7, on the Q(sqrt -3) side
check("P8 RC as a record, pair (E1m, E1m3), T = [4,2,4]: RA and RB pass on both, the retired arm form passes",
      all(dm["(E1m, E1m3)"]["RA"]) and all(dm["(E1m, E1m3)"]["RB"]) and dm["(E1m, E1m3)"]["retired_arm_form_RC_would_pass"])
# can fail because the retired rule would be constant: with the twist c = 2 it does not pass on E1m
check("P9 with c = 2 in place of the registered c = 3, the retired arm form does NOT pass on (E1m, E1m4)",
      not dm["(E1m, E1m4)"]["retired_arm_form_RC_would_pass"])
# can fail because the tables or the measured shift are wrong; this is the reason RC is a record and not a rule
check("P10 for 9 of 9 and 4 of 4 labels, the label or its registered twist has g = 1", by_id(report, "F1-TABLE")["conform"])
# can fail because the counts would carry information on d that the protocol says they do not carry
check("P11 CL-H1: E1m3 (|disc NS| = 12) and K16 twisted by 2 (d = -16) pass RA, RB and obtain g = 1",
      by_id(report, "CL-H1")["conform"])
# can fail because the slot comparison or the square test of G0 are wrong
g0 = by_id(report, "G0-EQ")
check("P12 G0 as an equality: accepts the stand-in record and its multiples by 4 and 9; refuses -1, 2, another "
      "signature, another equation (a6 slot and a4 slot)", g0["conform"],
      str({k: v for k, v in g0["observed"].items() if v["pass"] != v["expected"]}))
# can fail because G0 would not look at the signature: same coefficients, registered signature altered
st = doc["registered_pairs"]["stand_ins"]["E1m_as_X3"]
alt_sig = [list(s) for s in st["registered_signature"]]
alt_sig[0][2] += 1
check("P13 G0 with an altered registered signature -> refuses the registered equation itself",
      not pid.gate_G0(e1m, st["registered_coefficients"], alt_sig, "a6")["pass"])
# can fail because the pair code of the arm mode differs from the control code path
check("P14 DRY-RUN of the pair code on the two stand-ins behaves as registered", by_id(report, "DRY-RUN")["conform"])
# can fail because the second twist would be an independent test; the identity says it is a re-reading
check("P15 count identities: E1m3, E1m4, E1m36 lie in the three-element orbit fixed by the counts of E1m",
      all(v for k, v in idn.items() if "orbit" in k))
# can fail because a control of the report that no line above looks at is not conform (R10 shows the flag can be False)
check("P16 every control of the report is conform", report["all_controls_conform"],
      str([c["id"] for c in report["controls"] if not c["conform"]]))

# ------------------------------------------------------------------------------------------------------------- A
print("A. arm gate")
# can fail because the gate would open on today's SELECTOR.md
g = pid.arm_gate(True, pid.SELECTOR, None, REPO_ROOT, [])
check("A1 today, arm mode requested, stored lines taken as verbatim: REFUSED; SELECTOR.md carries its six draft markers",
      (not g.allowed) and len(g.markers) == len(pid.DRAFT_MARKERS), str(g.as_dict()))
print("       gate today:", "; ".join(g.reasons))
# can fail because naming any existing tag would open the gate
tags = subprocess.run(["git", "-C", str(REPO_ROOT), "tag"], capture_output=True, text=True).stdout.split()
if tags:
    g2 = pid.arm_gate(True, pid.SELECTOR, tags[-1], REPO_ROOT, [])
    check(f"A2 today, with an existing tag ({tags[-1]}): REFUSED", not g2.allowed)
else:
    skip("A2 today, with an existing tag", "the repository has no tag")
sel_today = pid.SELECTOR.read_text(encoding="utf-8")
SUBS = (("NOT YET FROZEN (no tag)", "FROZEN", "title_not_yet_frozen"), ("**Status:** draft", "**Status:** text", "status_line_draft"),
        ("Not frozen:", "Frozen:", "not_frozen_sentence"), ("no tag exists", "the tag exists", "no_tag_exists"),
        ("stays a DRAFT", "was a draft", "stays_a_draft"), ("freeze N", "freeze Y", "footer_freeze_N"))
frozen = sel_today
for old, new, _ in SUBS:
    frozen = frozen.replace(old, new)
# can fail because the substitutions above would not remove every marker (the sandbox would then test nothing)
check("A3 sandbox text: no draft marker left, 'freeze Y' present",
      pid.selector_draft_markers(frozen) == [] and pid.FROZEN_MARKER.search(frozen) is not None)
# can fail because one marker alone would not be enough to refuse
one_left = {}
for name, _ in pid.DRAFT_MARKERS:
    t = sel_today
    for old, new, key in SUBS:       # every substitution except the one that removes this marker
        if key != name:
            t = t.replace(old, new)
    f = tmp / f"SEL_{name}.md"
    f.write_text(t, encoding="utf-8")
    one_left[name] = (pid.selector_draft_markers(t), pid.arm_gate(True, f, None, tmp, []).allowed)
check("A4 each of the six draft markers, left alone in the text, is found and refuses",
      all(v[0] == [k] and v[1] is False for k, v in one_left.items()), str(one_left))


def git(repo, *args):
    return subprocess.run(["git", "-C", str(repo), "-c", "user.name=pid-control", "-c", "user.email=pid@control.invalid",
                           "-c", "commit.gpgsign=false", "-c", "tag.gpgsign=false", *args], capture_output=True, text=True)


sb = tmp / "sandbox_repo"
sb.mkdir()
(sb / "SELECTOR.md").write_text(frozen, encoding="utf-8")
ok_git = all(git(sb, *cmd).returncode == 0 for cmd in (("init", "-q"), ("add", "SELECTOR.md"),
                                                       ("commit", "-q", "-m", "sandbox"), ("tag", "sandbox-freeze")))
if ok_git:
    sel = sb / "SELECTOR.md"
    # can fail because the gate can never open: a gate that refuses everything is not tested by A1
    check("A5 sandbox repository, frozen text, committed and tagged, stored lines verbatim, arm mode requested: ALLOWED",
          pid.arm_gate(True, sel, "sandbox-freeze", sb, []).allowed, str(pid.arm_gate(True, sel, "sandbox-freeze", sb, []).reasons))
    # can fail because the comparison of the stored lines with the text layers would not be needed
    check("A5b same sandbox, stored lines not compared with the source / one line differs: REFUSED",
          not pid.arm_gate(True, sel, "sandbox-freeze", sb).allowed
          and not pid.arm_gate(True, sel, "sandbox-freeze", sb, ["one line differs"]).allowed)
    # can fail because the flag would not be needed
    check("A6 same sandbox, --arms not given: REFUSED", not pid.arm_gate(False, sel, "sandbox-freeze", sb, []).allowed)
    # can fail because the tag would not be needed, or any name would do
    check("A7 same sandbox, no tag / a tag that does not exist: REFUSED",
          not pid.arm_gate(True, sel, None, sb, []).allowed and not pid.arm_gate(True, sel, "no-such-tag", sb, []).allowed)
    # can fail because the gate would not compare the tagged file with the file on disk
    sel.write_text(frozen + "\nedited after the tag\n", encoding="utf-8")
    check("A8 same sandbox, SELECTOR.md edited after the tag: REFUSED", not pid.arm_gate(True, sel, "sandbox-freeze", sb, []).allowed)
    # can fail because 'freeze Y' would not be required
    sel.write_text(frozen.replace("freeze Y", "freeze pending"), encoding="utf-8")
    git(sb, "commit", "-q", "-am", "no freeze Y")
    git(sb, "tag", "sandbox-nofreeze")
    check("A9 sandbox, tagged, no marker, but no 'freeze Y': REFUSED", not pid.arm_gate(True, sel, "sandbox-nofreeze", sb, []).allowed)
    # can fail because run_arms (primes common to the four models, pairing fields) has a defect that run_pair alone
    # does not show. The gate is the one the sandbox repository allowed; the records are the two stand-ins
    sel.write_text(frozen, encoding="utf-8")
    sb_gate = pid.arm_gate(True, sel, "sandbox-freeze", sb, [])
    try:
        ra_ = pid.run_arms(doc, sb_gate, "0" * 64, specs=doc["registered_pairs"]["stand_ins"])
        e_, n_ = ra_["arms"]["E1m_as_X3"], ra_["arms"]["NC4_as_X4"]
        check("A9b run_arms on the two stand-ins (sandbox gate): common primes exclude those of NC4; E1m passes G0, RA, "
              "RB; NC4 passes G0 and fails RA, RB; pairing fields are filled; the verdicts are labelled as differing",
              sb_gate.allowed and ra_["excluded"] == surf["NC4"]["bad"]
              and e_["verdicts"] == {"G0": True, "RA": True, "RB": True}
              and n_["verdicts"] == {"G0": True, "RA": False, "RB": False}
              and all(k in e_ and k in n_ for k in ("arm", "pair_key", "checker_sha", "candidate_inputs"))
              and e_["models"]["1"]["pair_key"] == "PID2.1/E1m_as_X3/1"
              and ra_["pairing_labels"]["verdicts G0, RA, RB"].startswith("differs"))
    except (pid.Refuse, KeyError, ValueError) as e:
        check("A9b run_arms on the two stand-ins (sandbox gate)", False, repr(e))
else:
    skip("A5-A9b sandbox git repository", "git could not create a sandbox repository")


def boom(*a, **k):
    raise AssertionError("an arm computation was reached")


real_read, real_S, real_sig = pid.read_equation, pid.S_p, pid.signature
pid.read_equation = pid.S_p = pid.signature = boom
try:
    refused_gate = pid.arm_gate(True, pid.SELECTOR, None, REPO_ROOT, [])
    arm_names = [k for k, v in doc["printed"].items() if v.get("role") == "arm"]
    # can fail because an arm line would be handed to the reader before the tag (the reader is replaced by a function
    # that raises, so a broken guard gives a FAIL and still reads nothing)
    try:
        r_none = [refusal(pid.model_from_entry, doc, n) for n in arm_names]
        r_gate = [refusal(pid.model_from_entry, doc, n, refused_gate) for n in arm_names]
        r_fake = [refusal(pid.model_from_entry, doc, n, True) for n in arm_names]
        check(f"A10 the {len(arm_names)} arm entries are refused without a gate, with a refusing gate, and with a "
              "forged gate (True)", len(arm_names) == 3 and all(r_none) and all(r_gate) and all(r_fake))
    except AssertionError as e:
        check("A10 the arm entries are refused before the tag", False, str(e))
    # can fail because run_arms would start without an allowing gate. The message is checked because the guard of
    # run_arms and the guard of model_from_entry (A10) are redundant: without it, removing the first alone is not seen
    try:
        msgs = [refusal(pid.run_arms, doc, gt, "0" * 64) for gt in (refused_gate, None, True)]
        check("A11 run_arms with today's (refusing) gate, with None, with a forged gate -> refused by its own guard, "
              "before any reading", all(m_ and m_.startswith("arm mode refused") for m_ in msgs), str(msgs))
    except AssertionError as e:
        check("A11 run_arms refuses before any reading", False, str(e))
    # can fail because the default-mode counter would accept an arm entry by name
    try:
        check("A12 count_surfaces on an arm entry -> refused", all(refusal(pid.count_surfaces, doc, [n]) for n in arm_names))
    except AssertionError as e:
        check("A12 count_surfaces on an arm entry -> refused", False, str(e))
finally:
    pid.read_equation, pid.S_p, pid.signature = real_read, real_S, real_sig
# can fail because a default-mode list or a derived operation would name an arm entry
derived_of = [v["operation"]["of"] for v in doc["derived"].values() if isinstance(v, dict) and "operation" in v]
stand_entries = [v[k] for v in doc["registered_pairs"]["stand_ins"].values() for k in ("entry", "family_entry") if k in v]
check("A13 no default-mode list, derived operation or stand-in names an arm entry",
      not (set(arm_names) & (set(pid.COUNTED) | {n for n, _ in pid.ON_SIDE} | set(derived_of) | set(stand_entries))))
# can fail because the certificate would carry something for the arms
cert = pid._jsonable(pid.build_certificate(doc, report, pid.arm_gate(False, pid.SELECTOR, None, REPO_ROOT)))
arm_fields = [cert["arms"][a_][k] for a_ in ("X3", "X4") for k in ("pair_key", "checker_sha", "candidate_inputs", "verdicts", "S_p")]
check("A14 certificate: the pairing fields of X3 and X4 are 'not_run_before_tag', the gate is recorded as refusing",
      all(v == pid.NOT_RUN for v in arm_fields) and cert["arm_gate"]["allowed"] is False
      and set(cert["result"]["surfaces"]) == set(pid.COUNTED))

# ------------------------------------------------------------------------------------------------------------- X
print("X. comparisons with files outside the repository")
if (R2_ROOT / "papers").is_dir():
    # can fail because a stored line is not the line of the text layer, or a source file changed
    pb = pid.verify_source(doc, R2_ROOT)
    check("X1 every stored line is verbatim in the text layers; sha256 of the PDFs, text layers and page image agree",
          pb == [], str(pb[:3]))
    # can fail because verify_source would not compare texts: a stored line is altered together with its hash
    t3 = copy.deepcopy(doc)
    rec = next(r for r in t3["printed"]["D11"]["lines"] if r["line"] == 670)
    rec["text"] = rec["text"].replace("t5 (t + 1)", "t4 (t + 1)")
    rec["sha256"] = sha(rec["text"])
    check("X2 a stored line altered together with its hash -> reported by the source comparison",
          len(pid.verify_source(t3, R2_ROOT)) > 0)
else:
    skip("X1-X2 stored lines against the text layers", f"{R2_ROOT} not mounted")
scratch = R2_ROOT / "pid2_scratch"
if (scratch / "author" / "controls_counts.json").exists() and (scratch / "redteam" / "rt_counts.json").exists():
    A = json.loads((scratch / "author" / "controls_counts.json").read_text())
    A2 = json.loads((scratch / "author" / "controls2_counts.json").read_text())
    RT = json.loads((scratch / "redteam" / "rt_counts.json").read_text())
    earlier = {"author": {k: {int(p): v for p, v in r["S"].items()} for k, r in A.items()},
               "redteam": {k: {int(p): v for p, v in r["S"].items()} for k, r in RT.items()}}
    earlier["author"].update({k: {int(p): v for p, v in r.items()} for k, r in A2.items()})
    diffs, n_cmp, names = [], 0, set()
    for who, tab in earlier.items():
        for name, S_old in tab.items():
            if name not in surf:
                diffs.append((who, name, "not counted here"))
                continue
            names.add(name)
            if set(S_old) != set(surf[name]["S"]):
                diffs.append((who, name, "good primes differ", sorted(set(S_old) ^ set(surf[name]["S"]))))
            for p in set(S_old) & set(surf[name]["S"]):
                n_cmp += 1
                if S_old[p] != surf[name]["S"][p]:
                    diffs.append((who, name, p, S_old[p], surf[name]["S"][p]))
    # can fail because this counter (pure Python) differs from the author's Sage sums or the reviewer's PARI traces
    check(f"X3 counts equal those of the two earlier codes at every common prime ({n_cmp} comparisons, "
          f"{len(names)} surfaces), same good primes", n_cmp > 0 and not diffs, str(diffs[:5]))
else:
    skip("X3 counts against the two earlier codes", f"{scratch} not mounted")

print()
print("Not testable before the tag (stated, not hidden):")
print("  - the arm branch of main has never been executed; run_arms and run_pair have, on two stand-ins;")
print("  - whether the reader accepts the layout of the three stored arm lines is not known: they are not parsed;")
print("  - G0 against the arm records accepts no non-candidate: no positive control outside the arms;")
print("  - H1 (rationality of the Neron-Severi classes) has no control at all.")
print(f"{n_ok} ok, {len(failures)} FAIL, {len(skips)} skip")
if failures:
    print("FAILURES:", failures)
    sys.exit(1)
print("all controls behave as designed")
