#!/usr/bin/env python3
"""
test_pid_regression_controls.py -- controls for checkers/check_pid_regression.py (P-ID v2.1).

Standing rule 1: a test that cannot fail is not a test. Every control below is declared with one sentence "can fail
because ...". A control that raises a Python exception is reported as a FAIL line with the exception named, and the
run goes on: no control stops the file (code review R10).

Nothing here reads, parses, counts or evaluates a model of X3 or X4.
- `--arms` is never passed to the checker of this repository.
- In this process the arm code runs through `run_standins` only, which takes no gate and refuses every entry of role
  'arm'. Where an arm entry is named (groups A), it is to observe a refusal, with the reader, the counter and the
  signature replaced by functions that raise if they are reached.
- Group S runs the command line of the checker, arm branch included, as a subprocess in SANITIZED SANDBOX COPIES made
  in a temporary directory: there the three stored arm lines are overwritten by index, without being looked at, by
  lines of stand-ins that are not candidates, the two arm records are replaced by stand-in records, and the source
  root is a copy whose three lines are overwritten in the same way. `--arms` is passed there, to the copy.

No number is typed here. Printed values (S05 Table 1 rows 11, 16, 27; the discriminants d) come from
refs/pid_printed_equations.json with file and line; every other value is computed by the checker.

Groups
  M   the refs file: manifest row, line hashes, table reader, registered records against the checker's constants
  R   the equation reader: printed lines, refusals (each for its stated reason), a tampered line
  C   the counter and the rules: second counter, mutated counter, tampered counts, floors, guards
  T   the character tables
  P   the protocol's controls on non-candidates (CP, CB, LOOKUP, CN, CL-H1, DEMO-RC, F1, IDENT, G0, DRY-RUN, FLOORS)
  V   the verdict of an arm, the pairing labels and the exit code, on stand-in records
  A   the arm gate, and the refusal to read an arm equation
  X   comparisons with files outside the repository (source text layers; the counts of the two earlier codes)
  S   the command line, arm branch included, in sanitized sandbox copies (stand-ins only)

Skips. X and S need the R2 directory (PID_R2_ROOT), A and S need git. A skip is not a pass: it is listed, and with
`--require-all` (the way the arm mode runs this file) any skip gives exit code 1.
PID_SANDBOX_NESTED=1 is set by group S for the sandbox copies it launches: there this file runs without group S
(the sandbox would otherwise build a sandbox of itself), and says so.

Generated-by: Claude (Fable 5.2), subagent, 2026-12-08 | Verified-by: this file is the verifier; producer = verifier |
Reviewed-by: T0 N
"""
import copy
import hashlib
import inspect
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "checkers"))
import check_pid_regression as pid  # noqa: E402

R2_ROOT = Path(os.environ.get("PID_R2_ROOT", "/mnt/disks/disk-socrateai-local-1/k3_sel_litreview_2026_12_08/R2"))
REQUIRE_ALL = "--require-all" in sys.argv[1:]
NESTED = os.environ.get("PID_SANDBOX_NESTED") == "1"
M = pid.MINUS
D = pid.DELTA
FREEZE_TAG = "selector-freeze-2000-01-01"
failures, skips, n_ok = [], [], 0


class Skip(Exception):
    pass


def check(name, cond, detail=""):
    global n_ok
    print(f"  {'ok   ' if cond else 'FAIL '} {name}" + (f"  ({detail})" if detail and not cond else ""))
    if cond:
        n_ok += 1
    else:
        failures.append(name)


def control(name, can_fail_because):
    """Runs the decorated function as one control. It returns a truth value, or (truth value, detail). An exception
    is a FAIL line, never a stop. `can_fail_because` is the declaration standing rule 1 asks for."""
    assert can_fail_because
    def deco(fn):
        try:
            res = fn()
        except Skip as e:
            print(f"  skip  {name}  ({e})")
            skips.append(name)
        except Exception as e:  # noqa: BLE001 -- on purpose: a control never stops the file
            check(name, False, f"stopped by {type(e).__name__}: {e}")
        else:
            cond, detail = res if isinstance(res, tuple) else (res, "")
            check(name, bool(cond), str(detail))
        return fn
    return deco


def refusal(fn, *a, **k):
    """The Refuse message, or None when the call went through."""
    try:
        fn(*a, **k)
    except pid.Refuse as e:
        return str(e) or "refused"
    return None


def sha(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def by_id(rep, cid):
    return next(c for c in rep["controls"] if c["id"] == cid)


def load_tampered(change, name):
    """A copy of the refs document, changed by `change`, written to a file and loaded WITHOUT the manifest check."""
    t = copy.deepcopy(doc)
    change(t)
    f = tmp / name
    f.write_text(json.dumps(t, ensure_ascii=False), encoding="utf-8")
    return pid.load_refs(f, None)


try:
    doc = pid.load_refs()
    report = pid.compute_controls(doc)
    raw = report["_raw"]
    surf, tables, rows, ev = raw["surf"], raw["tables"], raw["rows"], raw["ev"]
except Exception as e:  # noqa: BLE001
    print(f"  FAIL  the checker refused or raised on its own registered inputs: {type(e).__name__}: {e}")
    print("0 ok, 1 FAIL, 0 skip")
    sys.exit(1)
tmp = Path(tempfile.mkdtemp(prefix="pid_ctl_"))
st = doc["registered_pairs"]["stand_ins"]
split3 = [p for p in pid.primes_in_range() if pid.is_split(p, 3)]
split4 = [p for p in pid.primes_in_range() if pid.is_split(p, 4)]

# ------------------------------------------------------------------------------------------------------------- M
print("M. refs file")


@control("M1 refs/pid_printed_equations.json has the sha256 of its row in refs/MANIFEST.md",
         "the refs file was edited after its manifest row was written")
def _():
    return pid.manifest_sha(pid.MANIFEST, "pid_printed_equations.json") == pid.sha_file(pid.REFS_FILE)


@control("M2 a manifest row with another sha256 -> refused", "load_refs does not compare with the manifest")
def _():
    bad = tmp / "MANIFEST.md"
    bad.write_text(pid.MANIFEST.read_text(encoding="utf-8").replace(pid.sha_file(pid.REFS_FILE), "0" * 64), encoding="utf-8")
    return "manifest" in (refusal(pid.load_refs, pid.REFS_FILE, bad) or "")


@control("M3 no manifest row -> refused", "load_refs accepts a file that has no manifest row")
def _():
    no_row = tmp / "MANIFEST_norow.md"
    no_row.write_text("| file | sha256 |\n|---|---|\n", encoding="utf-8")
    return "no row" in (refusal(pid.load_refs, pid.REFS_FILE, no_row) or "")


@control("M4 S05 Table 1 row with a missing cell -> refused", "the table reader pads or truncates a row instead of refusing")
def _():
    tb = copy.deepcopy(doc["printed_tables"]["S05_TABLE1"])
    tb["rows"]["27"]["text"] = " ".join(tb["rows"]["27"]["text"].split()[:-1])
    return refusal(pid.read_table, tb) is not None


@control("M5 S05 Table 1 rows 16 and 27 swapped -> refused",
         "the table reader does not check that the first cell is the level it was asked for")
def _():
    tb = copy.deepcopy(doc["printed_tables"]["S05_TABLE1"])
    tb["rows"]["27"], tb["rows"]["16"] = tb["rows"]["16"], tb["rows"]["27"]
    return refusal(pid.read_table, tb) is not None


@control("M6 registered calibration primes that are not the checker's -> refused at load (stand-in record)",
         "a typed constant of the checker silently replaces the registered value (code review R9)")
def _():
    def ch(t):
        t["registered_pairs"]["stand_ins"]["E1m_as_X3"]["calibration_primes"] = [19, 31]
    return "calibration" in (refusal(load_tampered, ch, "cal.json") or "")


@control("M7 a registered floor that is not the checker's -> refused at load",
         "the floor of the rules could differ from the registered one without notice")
def _():
    def ch(t):
        t["registered_pairs"]["floors"]["max_split_primes_lost"] += 1
    return "floor" in (refusal(load_tampered, ch, "floor.json") or "")


@control("M8 a printed equation whose neighbouring lines are not registered as empty -> refused at load (line 670)",
         "the reader sees one line: an exponent on the line above or a continuation below would be lost unseen (R8)")
def _():
    def ch1(t):
        t["printed"]["D11"]["neighbours"][0]["sha256"] = sha("3")
    def ch2(t):
        del t["printed"]["D11"]["neighbours"]
    return all("above and below" in (refusal(load_tampered, ch, f"nb{k}.json") or "") for k, ch in enumerate((ch1, ch2)))


@control("M9 a record without a family line and without a stated NOT APPLICABLE reason -> refused at load (stand-in)",
         "a record could drop its two arm-level controls without saying why (SELECTOR.md section 2)")
def _():
    def ch(t):
        del t["registered_pairs"]["stand_ins"]["E1m_as_X3"]["not_applicable"]["refused_twist"]
    return "NOT APPLICABLE" in (refusal(load_tampered, ch, "na.json") or "")


@control("M10 a record that lacks a field the arm code uses (T_gram; twist_reading) -> refused at load (stand-in)",
         "the arm code would meet the missing field in the middle of a run, as a Python exception")
def _():
    def ch1(t):
        del t["registered_pairs"]["stand_ins"]["NC4_as_X4"]["T_gram"]
    def ch2(t):
        del t["registered_pairs"]["stand_ins"]["E1m_as_X3"]["twist_reading"]
    msgs = [refusal(load_tampered, ch, f"field{k}.json") for k, ch in enumerate((ch1, ch2))]
    return all(m_ and "has no field" in m_ for m_ in msgs), msgs


# ------------------------------------------------------------------------------------------------------------- R
print("R. equation reader")
d11_text = next(r["text"] for r in doc["printed"]["D11"]["lines"] if r["line"] == doc["printed"]["D11"]["equation_line"])
e1m_text = doc["derived"]["E1m"]["text"]
nc4f_text = doc["derived"]["NC4_FAMILY"]["text"]
e1m = pid.model_from_entry(doc, "E1m")


@control("R1 printed d = -11 line (S08 l. 670): the read equation reproduces S05 Table 1 row 11 at every good prime of "
         "the table", "the reader, the a2 / a4 terms of the counter or the fibre at infinity are wrong (13 printed values)")
def _():
    c = by_id(report, "CP-11")
    return c["conform"] and len(c["observed"]["primes"]) >= 10, c["observed"]


@control("R2 printed K27 text-layer lines (S08 l. 684-686) are refused, l. 685 for two numbers in a row",
         "the reader guesses the lost brackets of the K27 text layer (it would then read another equation)")
def _():
    ref = pid.reader_controls(doc)
    return all(ref.values()) and "two numbers" in (ref.get("S08 l. 685") or ""), ref


@control("R3 K27 transcribed from the page image: S_p - p reproduces row 27 and label (0,0)",
         "the transcription, the -p term or the a1 / a3 terms are wrong (14 printed values, 21 split primes)")
def _():
    c = by_id(report, "CP-27")
    return c["conform"], c["observed"]


# each line has two readings or none; the second item is a fragment of the reason the reader must give
AMBIGUOUS = {
    "two-digit exponent": ("y 2 = x3 + t12", "exponent of more than one digit"),
    "exponent 1": ("y 2 = x3 + t1", "exponent '1'"),
    "digit after a bracket and a space": ("y 2 = x3 + t5 (t + 1) 2", "separated by a space from a closing bracket"),
    "digit after a variable and a space, then a factor": ("y 2 = x3 + t 2x", "followed by another factor"),
    "two numbers in a row": ("y 2 = x3 + 3 2t", "two numbers in a row"),
    "number after an exponent": ("y 2 = x3 + t5 2", "a number after an exponent"),
    "ASCII hyphen": ("y 2 = x3 - t5", "U+002D"),
    "nested brackets": ("y 2 = x3 + ((t + 1)2 + t)3", "nested brackets"),
    "two spaces inside": ("y  2 = x3 + t", "two spaces inside"),
    "parameter without a value": (f"y 2 = x3 + {D} t", "no value was given"),
    "number after the parameter": (f"y 2 = x3 + {D} 2t", "a number after the parameter"),
    "x^3 with coefficient 2": ("y 2 = 2 x3 + t", "must have coefficient 1"),
    "y^3": ("y 3 = x3 + t", "unexpected monomial"),
    "two equal signs": ("y 2 = x3 + t = t", "exactly one '='"),
    "unbalanced bracket": ("y 2 = x3 + t5 (t + 1", "unbalanced bracket"),
    "words after the equation": ("y 2 = x3 + t     see below", "unreadable text after the equation"),
    "a bracketed factor after three spaces": ("y 2 = x3 + t5     (t + 1)", "unreadable text after the equation"),
    "a bracketed number that is not a registered equation number": ("y 2 = x3 + t5   (2)", "not the registered equation number"),
    "a number of more than one digit": ("y 2 = x3 + 33 t", "more than one digit"),
    "a declaration of the parameter on a line without it": (f"y 2 = x3 + t     ({D} ∈ Q∗ ).", "declaration of the parameter"),
    "a letter outside the alphabet": ("y 2 = x3 + s", "U+0073"),
    "a leading plus": ("y 2 = + x3", "a leading '+'"),
    "a superscript digit": ("y² = x3 + t", "U+00B2"),
}


@control(f"R4 {len(AMBIGUOUS)} ambiguous or malformed lines -> each refused, and for its stated reason",
         "the reader guesses instead of refusing, or refuses a line for another reason than the rule it is listed for")
def _():
    got = {k: refusal(pid.read_equation, s) for k, (s, _) in AMBIGUOUS.items()}
    wrong = {k: got[k] for k, (_, frag) in AMBIGUOUS.items() if got[k] is None or frag not in got[k]}
    return not wrong, f"read, or refused for another reason: {wrong}"


@control("R5 label 'X:', final period, and the REGISTERED equation number around a stored line: same equation; the same "
         "number, unregistered, is refused",
         "the reader refuses everything (R4 would then be empty of content), mishandles the layout, or takes any "
         "bracketed number for an equation number")
def _():
    with_tag = f"X:   {e1m_text}                           (19)"
    return (pid.read_equation(with_tag, tag="(19)") == e1m and pid.read_equation(f"                 {e1m_text}.") == e1m
            and pid.read_equation(f"X:     {e1m_text}") == e1m and refusal(pid.read_equation, with_tag) is not None
            and refusal(pid.read_equation, with_tag, tag="(18)") is not None)


@control("R6 stand-in family line with the parameter (label, declaration of the parameter): value 4 gives NC4 with a4 "
         "times 4; without a value -> refused", "the parameter path substitutes wrongly or ignores the declaration field")
def _():
    return (pid.read_equation(nc4f_text, param=4) == pid.scale_slot(pid.model_from_entry(doc, "NC4"), "a4", 4)
            and nc4f_text.lstrip().startswith("X" + D) and refusal(pid.read_equation, nc4f_text) is not None)


@control("R7 Rule E on a synthetic line: a1(2) = 3(2*4+1), a2(2) = (2-1)^2, a4(2) = 5*8, a3 = a6 = 0",
         "Rule E reads `x2` as 2x or `(..)2` as a product by 2 (compared with direct evaluation at an integer)")
def _():
    a = pid.read_equation(f"y 2 + 3 (2t2 + 1) xy = x3 + (t {M} 1)2 x2 + 5 t3 x")
    return [pid._eval(cc, 2, 10 ** 9) for cc in a] == [3 * (2 * 4 + 1), (2 - 1) ** 2, 0, 5 * 8, 0]


@control("R7b a minus sign at the start of a bracket and at the start of a side: a4 = (1 - t)^2, resp. a4 = -t",
         "a leading minus would be read as a plus (no other control line starts a bracket or a side with a minus)")
def _():
    a = pid.read_equation(f"y 2 = x3 + ({M} t + 1)2 x")[3]
    b = pid.read_equation(f"y 2 = {M} t x + x3")[3]
    return ([pid._eval(a, v, 10 ** 9) for v in (2, 3, 5)] == [(1 - v) ** 2 for v in (2, 3, 5)]
            and [pid._eval(b, v, 10 ** 9) for v in (2, 3)] == [10 ** 9 - 2, 10 ** 9 - 3])


@control("R7c K12 is read only because its entry registers its number of two digits; the same text alone is refused",
         "a number of several digits would be read without being registered (R8: 33 for 3^3)")
def _():
    k12 = doc["derived"]["K12"]
    return (k12.get("multi_digit_numbers") is True and "more than one digit" in (refusal(pid.read_equation, k12["text"]) or "")
            and pid.model_from_entry(doc, "K12") == pid.read_equation(k12["text"], multi_digit=True))


def _tamper_d11(with_hash):
    t1 = copy.deepcopy(doc)
    rec = next(r for r in t1["printed"]["D11"]["lines"] if r["line"] == 670)
    assert "t5 (t + 1)" in rec["text"]
    rec["text"] = rec["text"].replace("t5 (t + 1)", "t4 (t + 1)")
    if with_hash:
        rec["sha256"] = sha(rec["text"])
        t1["transcribed_from_image"]["K27"]["mw_trace"] = 0
    f1 = tmp / f"tamper1_{int(with_hash)}.json"
    f1.write_text(json.dumps(t1, ensure_ascii=False), encoding="utf-8")
    return f1


@control("R8 tampered printed line (an exponent changed, hash left) -> refused at load",
         "load_refs does not check the per-line sha256")
def _():
    return "sha256" in (refusal(pid.load_refs, _tamper_d11(False), None) or "")


@control("R9 the same tamper with a forged hash -> refused by the manifest check",
         "the manifest comparison would be skipped for a file whose line hashes are consistent")
def _():
    return refusal(pid.load_refs, _tamper_d11(True), pid.MANIFEST) is not None


@control("R10 forged hash, manifest bypassed, K27 without its Mordell-Weil term: the report is NOT conform, on CP-11 and "
         "on the K27 controls only",
         "nothing after the load would notice a wrong exponent or a missing Mordell-Weil term")
def _():
    rep2 = pid.compute_controls(pid.load_refs(_tamper_d11(True), None))
    bad_ids = sorted(c["id"] for c in rep2["controls"] if not c["conform"])
    return ((not rep2["all_controls_conform"]) and "CP-11" in bad_ids and "CP-27" in bad_ids
            and set(bad_ids) <= {"CP-11", "CP-27", "CP-27-noMW", "CB", "LOOKUP-after-CB"}), bad_ids


@control("R11 a registered d that is not on its cited line -> refused at load",
         "a registered d that is not on the cited line would be accepted")
def _():
    def ch(t):
        t["derived"]["K12"]["d"]["value"] = -48
    return "registered d" in (refusal(load_tampered, ch, "tamper2.json") or "")


# ------------------------------------------------------------------------------------------------------------- C
print("C. counter and rules")
K16 = surf["K16"]["S"]
cal4 = pid.SIDES[4]["calibration"]
pred4 = [p for p in sorted(K16) if pid.is_split(p, 4) and p not in cal4]
p_t = pred4[0]


@control("C1 enumeration of (x, y) equals the character sum on 16 or more (surface, prime) pairs, long forms included",
         "the b-invariants, the completion of the square or the point at infinity of a fibre are wrong")
def _():
    small = [(n, p) for n in ("D11", "K27", "K16", "K12", "NC4") for p in (5, 7, 11, 13) if p in surf[n]["S"]]
    bad = [(n, p) for n, p in small if pid.N_W_bruteforce(surf[n]["a"], p) - (p + 1) ** 2 != surf[n]["S"][p]]
    return len(small) >= 16 and not bad, bad


@control("C2 mutated counter (fibre at infinity dropped) on the d = -11 model: misses row 11",
         "the fibre at infinity would not matter")
def _():
    ps = [p for p in rows[11] if p in surf["D11"]["S"]]
    return any(pid.S_p(surf["D11"]["a"], p, drop_infinity=True) != rows[11][p] for p in ps)


@control("C3 S_p(NC4) equals a_p(y^2 = x^3 - x) * a_p(s^2 = t^3 - t - 1) at every good prime",
         "the loop over the base or the a4 term are wrong")
def _():
    return by_id(report, "NC4-CLOSED")["conform"]


@control("C4 tampered count (K16, one split prime, +1) -> RA fails at that prime", "RA accepts a count that is off by one")
def _():
    S = dict(K16)
    S[p_t] += 1
    r = pid.evaluate(S, 0, 4, tables[4])["RA"]
    return r["first_fail"] == p_t and r["status"] == "fail"


@control("C4b tampered count (K16, one split prime, (2p - t)/4 a non-square integer) -> RA fails at that prime",
         "RA would only test divisibility: here (2p - t)/4 = n^2 + 1, a positive integer that is not a square")
def _():
    S = dict(K16)
    n = pid.rule_RA(K16, 4)["n_p"][p_t]
    if n is None:
        return False, "RA already fails on K16 at this prime: the tamper cannot be built"
    S[p_t] = 2 * p_t - 4 * (n * n + 1)
    return pid.evaluate(S, 0, 4, tables[4])["RA"]["first_fail"] == p_t


@control("C5 tampered count (K16, another RA-admissible value) at the first, at a middle and at the last predicted "
         "prime, one at a time -> RA passes, RB fails at exactly that prime",
         "RB only calibrates, or predicts only the first primes (code review R4: nothing reached beyond the first)")
def _():
    n_p = pid.rule_RA(K16, 4)["n_p"]
    out = {}
    for q in (pred4[0], pred4[len(pred4) // 2], pred4[-1]):
        if n_p[q] is None:
            return False, f"RA already fails on K16 at {q}"
        S = dict(K16)
        S[q] = 2 * q - 4 * (n_p[q] + 1) ** 2
        e_t = pid.evaluate(S, 0, 4, tables[4])
        out[q] = (e_t["RA"]["pass"], e_t["RB"]["status"], e_t["RB"]["mismatch_primes"])
    return len(set(out)) == 3 and all(v == (True, "fail", [q]) for q, v in out.items()), out


@control("C5b synthetic sequence: label (0,0) below 100, label (0,1) from 100 on -> RA passes, RB fails at exactly the "
         "split primes above 100 where the two labels differ",
         "RB would stop predicting after a few primes or below a bound")
def _():
    a, b = tables[3]["(0,0)"], tables[3]["(0,1)"]
    tp = {p: (a[p] if p < 100 else b[p]) for p in a}
    want = [p for p in sorted(a) if p >= 100 and a[p] != b[p]]
    rb = pid.rule_RB(tp, 3, tables[3])
    return (pid.rule_RA(tp, 3)["pass"] and rb["status"] == "fail" and rb["designated"] == "(0,0)"
            and rb["mismatch_primes"] == want and len(want) >= 3), (want, rb)


@control("C6 a surface without a registered Mordell-Weil trace -> refused",
         "a surface with no registered Mordell-Weil trace would be read as if the trace were 0")
def _():
    return refusal(pid.evaluate, K16, None, 4, tables[4]) is not None


@control("C7 the filter excludes for K12 the primes in range that divide the leading coefficient of a4",
         "the prime filter is constant")
def _():
    lead = surf["K12"]["a"][3][-1]
    return (surf["K12"]["bad"] and all(p in surf["K12"]["bad"] for p in pid.primes_in_range() if lead % p == 0)
            and lead % surf["K12"]["bad"][0] == 0)


@control("C7b synthetic model NC5: a prime is excluded although no order of Delta changes there",
         "the filter would compare the orders of Delta only (code review R12, mutant m12)")
def _():
    c = by_id(report, "FILTER-C4C6")
    return c["conform"] and len(c["observed"]["excluded_by_c4_or_c6_only"]) >= 1, c["observed"]


@control("C8 quadratic twists: S_p(K16 twisted by 2) = (2/p) S_p(K16), S_p(K12 twisted by -1) = (-1/p) S_p(K12)",
         "the twist operation is wrong (the count identity is exact)")
def _():
    idn = by_id(report, "IDENT")["observed"]
    return idn["K16x2 = (2/p) K16"] and idn["K12x-1 = (-1/p) K12"]


@control("C9 a non-minimal model -> refused by the prime filter and by G0", "minimality would not be looked at")
def _():
    nonmin = pid.read_equation("y 2 = x3 + t6 (t + 1)6")
    g = pid.gate_G0(nonmin, {"a1": [], "a2": [], "a3": [], "a4": [], "a6": list(nonmin[4])},
                    pid.sig_json(pid.signature(nonmin)), "a6")
    return "not minimal" in (refusal(pid.good_primes, nonmin, [5]) or "") and g["reasons"] == ["not minimal"]


@control("C10 RA on the sequence t_p = 2p (n_p = 0) -> fails at the first split prime, passes at none",
         "RA would accept n_p = 0 (the rule says n_p >= 1; code review R4, mutant m15)")
def _():
    r = pid.rule_RA({p: 2 * p for p in pid.primes_in_range()}, 4)
    return r["status"] == "fail" and r["n_pass"] == 0 and r["first_fail"] == split4[0], r


@control("C11 RA floor: no split prime, one split prime, one fewer than the floor -> inconclusive, not pass; exactly "
         "the floor -> pass (true counts of K16)",
         "RA would pass on a handful of primes, or on none (code review R3, mutant m16)")
def _():
    fl = pid.RA_FLOOR[4]
    sp = [p for p in sorted(K16) if pid.is_split(p, 4)]
    inert = {p: K16[p] for p in K16 if not pid.is_split(p, 4)}
    got = [pid.rule_RA({**inert, **{p: K16[p] for p in sp[:k]}}, 4) for k in (0, 1, fl - 1, fl)]
    return ([g["status"] for g in got] == ["inconclusive"] * 3 + ["pass"] and [g["pass"] for g in got] == [False] * 3 + [True]
            and pid.record_RC(got[2]) is None and fl == len(split4) - pid.TOLERANCE), [g["status"] for g in got]


@control("C12 RB floor: nothing to predict, one fewer than the floor -> inconclusive, not pass; exactly the floor -> "
         "pass; a mismatch below the floor is still a failure (true counts of K16)",
         "RB would pass without predicting anything (code review R3: n_predicted = 0 passed)")
def _():
    fl = pid.RB_FLOOR[4]
    base = {p: K16[p] for p in cal4}
    got = [pid.rule_RB({**base, **{p: K16[p] for p in pred4[:k]}}, 4, tables[4]) for k in (0, fl - 1, fl)]
    few = {**base, **{p: K16[p] for p in pred4[:3]}}
    few[pred4[1]] = 2 * pred4[1] - 4 * (pid.rule_RA(K16, 4)["n_p"][pred4[1]] + 1) ** 2
    bad = pid.rule_RB(few, 4, tables[4])
    return ([g["status"] for g in got] == ["inconclusive", "inconclusive", "pass"] and got[0]["n_predicted"] == 0
            and not got[0]["pass"] and not got[1]["pass"] and got[0]["designated"] == "e=1"
            and bad["status"] == "fail" and bad["mismatch_primes"] == [pred4[1]]), ([g["status"] for g in got], bad)


@control("C13 RB when a calibration prime is not good for the model (K12 under the Q(i) rules: 5 is excluded) -> "
         "inconclusive, never pass", "RB would pass, or fail, when it could not be evaluated (mutant m20)")
def _():
    rb = pid.evaluate(surf["K12"]["S"], 0, 4, tables[4])["RB"]
    return (5 in surf["K12"]["bad"] and 5 in cal4 and rb["status"] == "inconclusive" and not rb["pass"]
            and "calibration prime" in rb.get("note", "")), rb


@control("C14 the record g is the gcd of ALL the n_p: five even values then one odd value -> 1",
         "the gcd would be taken over the first values only (mutant m21)")
def _():
    n_p = {p: 6 for p in split3[:5]}
    n_p[split3[5]] = 1
    return pid.record_RC({"pass": True, "n_p": n_p}) == 1 and pid.record_RC({"pass": True, "n_p": {p: 6 for p in split3[:5]}}) == 6


@control("C15 RB with a character table that has no value at a calibration prime -> refused, not a Python exception",
         "the rule would stop on a KeyError, which the arm branch could not tell from a verdict")
def _():
    short = {lab: {p: v for p, v in seq.items() if p != cal4[0]} for lab, seq in tables[4].items()}
    try:
        msg = refusal(pid.rule_RB, surf["K16"]["S"], 4, short)
    except KeyError as e:
        return False, f"KeyError: {e}"
    return bool(msg) and "character table" in msg, msg


# ------------------------------------------------------------------------------------------------------------- T
print("T. character tables")


@control("T1 label (0,0) equals S05 Table 1 row 27 at its printed split primes",
         "the CM curve y^2 = x^3 + 16, the squaring or the table reader are wrong (6 printed values)")
def _():
    return by_id(report, "TAB-27")["conform"]


@control("T2 label e=1 equals S05 Table 1 row 16 at its printed split primes",
         "the curve y^2 = x^3 - x, the squaring or the table reader are wrong (7 printed values)")
def _():
    return by_id(report, "TAB-16")["conform"]


@control("T3 the table built from y^2 = x^3 + 1 does NOT reproduce row 27",
         "any CM curve of the field would reproduce row 27")
def _():
    alt = pid.character_table(3, pid.primes_in_range(), base_constant=1)["(0,0)"]
    pr = [p for p in rows[27] if p >= pid.P_MIN and pid.is_split(p, 3)]
    return any(alt[p] != rows[27][p] for p in pr)


@control("T4 nine and four pairwise distinct sequences, already distinct at the calibration primes",
         "two labels would give one sequence, or the calibration primes would not separate them")
def _():
    return by_id(report, "TAB-SEP-3")["conform"] and by_id(report, "TAB-SEP-4")["conform"]


@control("T5 two labels equal at the calibration primes (synthetic table) -> RB designates none",
         "RB would take the first of two labels that agree at the calibration primes (the real tables never do, T4)")
def _():
    deg = {lab: dict(v) for lab, v in tables[3].items()}
    for p_c in pid.SIDES[3]["calibration"]:
        deg["(0,1)"][p_c] = deg["(0,0)"][p_c]
    rb = pid.rule_RB(dict(tables[3]["(0,0)"]), 3, deg)
    return rb["status"] == "fail" and rb["designated"] is None and len(rb["matching_at_calibration"]) == 2


@control("T6 labels (1,0), (0,1) and (2,1) are the sequences of y^2 = x^3 + 16*2, + 16*3 and + 16*4*3, computed apart",
         "the roles of 2 and 3 would be exchanged in the labels (mutant m34: only the certificate would change)")
def _():
    want = {"(1,0)": 16 * 2, "(0,1)": 16 * 3, "(2,1)": 16 * 2 * 2 * 3}
    bad = [(lab, p) for lab, B in want.items() for p in split3 if pid.curve_trace(0, B, p) ** 2 - 2 * p != tables[3][lab][p]]
    return not bad and tables[3]["(1,0)"] != tables[3]["(0,1)"], bad[:5]


# ------------------------------------------------------------------------------------------------------------- P
print("P. protocol controls on non-candidates")


@control("P1 RA fails on NC1 (Q(sqrt -3) rules) and on NC3 (Q(i) rules)",
         "a trace without CM satisfies RA at isolated primes; the rule bears on all split primes")
def _():
    return (ev["NC1|3"]["RA"]["status"] == "fail" and ev["NC3|4"]["RA"]["status"] == "fail"
            and ev["NC1|3"]["RA"]["n_pass"] < ev["NC1|3"]["RA"]["n_split"])


@control("P2 RA fails on the exponent error E1, and passes on its twist E1m",
         "the failure hangs on a sign: E1m, the twist of E1 by -1, passes RA at every split prime")
def _():
    return ev["E1|3"]["RA"]["status"] == "fail" and ev["E1m|3"]["RA"]["pass"]


@control("P3 RB designates no label for NC1, NC2 (both sides), NC3, NC4, nor for E1 and K12 twisted by -1",
         "RB would accept any sequence once calibrated")
def _():
    return by_id(report, "CN-B")["conform"] and all(ev[k]["RB"]["designated"] is None and ev[k]["RB"]["status"] == "fail"
                                                    for k in ("NC1|3", "NC2|3", "NC2|4", "NC3|4", "NC4|4"))


@control("P4 CB: K12 and K27 pass RA and RB under the Q(sqrt -3) rules, K16 under the Q(i) rules",
         "RA or RB would depend on N, or a derived model would sit in the wrong twist class")
def _():
    return by_id(report, "CB")["conform"]


@control("P5 LOOKUP after CB: N (from the printed d) divides g for K27, K12, K16",
         "CB failed, and only then: g is a function of the designated label. A lookup, not an independent control")
def _():
    return by_id(report, "LOOKUP-after-CB")["conform"]


@control("P6 K27 without the -p term: RA passes at 0 of its split primes", "RA would be blind to the Mordell-Weil term")
def _():
    c = by_id(report, "CP-27-noMW")
    return c["conform"] and c["observed"]["RA_n_pass"] == 0 and c["observed"]["n_split"] == ev["K27|3"]["RA"]["n_split"]


dm = by_id(report, "DEMO-RC")["observed"]


@control("P7 RC as a record, pair (K16, K16 twisted by 2), d = -16: RA and RB pass on both, the retired arm form passes",
         "the counts or the twists are wrong; if it failed, RC would have been a rule after all")
def _():
    v = dm["(K16, K16x2)"]
    return all(v["RA"]) and all(v["RB"]) and v["retired_arm_form_RC_would_pass"]


@control("P8 RC as a record, pair (E1m, E1m3), T = [4,2,4]: RA and RB pass on both, the retired arm form passes",
         "the counts or the cubic twist are wrong; same reading as P7, on the Q(sqrt -3) side")
def _():
    v = dm["(E1m, E1m3)"]
    return all(v["RA"]) and all(v["RB"]) and v["retired_arm_form_RC_would_pass"]


@control("P9 with c = 2 in place of the registered c = 3, the retired arm form does NOT pass on (E1m, E1m4)",
         "the retired rule would be constant")
def _():
    return not dm["(E1m, E1m4)"]["retired_arm_form_RC_would_pass"]


@control("P10 for 9 of 9 and 4 of 4 labels, the label or its registered twist has g = 1",
         "the tables or the measured shift are wrong; this is the reason RC is a record and not a rule")
def _():
    return by_id(report, "F1-TABLE")["conform"]


@control("P11 CL-H1: E1m3 (|disc NS| = 12) and K16 twisted by 2 (d = -16) pass RA, RB and obtain g = 1",
         "the counts would carry information on d that the protocol says they do not carry")
def _():
    return by_id(report, "CL-H1")["conform"]


@control("P12 G0, square form: accepts the stand-in record and its multiples by 4 and 9; refuses -1, 2, another "
         "signature, another equation (a6 slot and a4 slot)", "the slot comparison or the square test of G0 are wrong")
def _():
    g0 = by_id(report, "G0-EQ")
    return g0["conform"], {k: v for k, v in g0["observed"].items() if v["pass"] != v["expected"]}


@control("P12b G0, each clause alone: a model with the registered a4 and orders but other a1, a2; a model with the "
         "registered orders and degree whose a6 is not proportional; a ratio 4/3 -> each refused for that one reason",
         "a clause of G0 would never be the only one to refuse (code review R11, mutants m22, m23, m24)")
def _():
    obs = by_id(report, "G0-EQ")["observed"]
    one = {k: v for k, v in obs.items() if "expected_reasons" in v and not k.startswith("exact")}
    return (len(one) == 3 and all(v["reasons"] == v["expected_reasons"] and not v["pass"] for v in one.values())
            and sorted(len(v["reasons"]) for v in one.values()) == [1, 1, 2]), one


@control("P12c G0, exact form (the one the arm code uses): ratio 1 required -> the square multiple E1m4 is refused; "
         "ratio 9 required -> E1m3 accepted, E1m36 refused",
         "G0 would accept, for the line itself, any square multiple of the registered equation (code review R6)")
def _():
    obs = {k: v for k, v in by_id(report, "G0-EQ")["observed"].items() if k.startswith("exact")}
    return (len(obs) == 4 and [v["pass"] for v in obs.values()] == [True, False, True, False]
            and all(v.get("expected_reasons", v["reasons"]) == v["reasons"] for v in obs.values())), obs


@control("P13 G0 with an altered registered signature -> refuses the registered equation itself, for that reason alone",
         "G0 would not look at the signature")
def _():
    rec = st["E1m_as_X3"]
    alt_sig = [list(s) for s in rec["registered_signature"]]
    alt_sig[0][2] += 1
    return pid.gate_G0(e1m, rec["registered_coefficients"], alt_sig, "a6")["reasons"] == ["signature differs from the registered one"]


@control("P14 DRY-RUN of the arm code on the two stand-ins behaves as registered",
         "the arm code differs from the control code path")
def _():
    c = by_id(report, "DRY-RUN")
    return c["conform"], c["observed"]["verdict"]


@control("P15 count identities: E1m3, E1m4, E1m36 lie in the three-element orbit fixed by the counts of E1m",
         "the second twist would be an independent test; the identity says it is a re-reading")
def _():
    idn = by_id(report, "IDENT")["observed"]
    return all(v for k, v in idn.items() if "orbit" in k) and sum(1 for k in idn if "orbit" in k) == 3


@control("P16 every control of the report is conform",
         "a control of the report that no line above looks at is not conform (R10 shows the flag can be False)")
def _():
    return report["all_controls_conform"], [c["id"] for c in report["controls"] if not c["conform"]]


@control("P17 FLOORS: any two labels of a side differ at more predicted primes than the tolerance; no control surface "
         "loses more split primes than the tolerance",
         "the tolerated loss of primes could hide the difference between two labels")
def _():
    c = by_id(report, "FLOORS")
    return c["conform"] and c["observed"]["tolerance"] == pid.TOLERANCE, c["observed"]["tables"]


# ------------------------------------------------------------------------------------------------------------- V
print("V. verdict of an arm, pairing labels, exit code (stand-in records only)")
PASSING = ("E1m_as_X3", "E1m4_as_X4")
VERDICT_LABELS = ("verdict of G0", "verdict of RA", "verdict of RB", "verdict of the arm")


def standins(change=None, names=pid.STANDIN_PAIR, p_max=pid.P_MAX):
    return pid.run_standins(doc if change is None else load_tampered(change, "v.json"), names, p_max)


@control("V1 stand-ins E1m and NC4: verdicts passed and failed, exit code 1; G0 is 'shared', RA, RB and the arm verdict "
         "are labelled as differing; no S_p is missing",
         "the arm code would return no verdict per arm, or an exit code that ignores the rules (code review R1)")
def _():
    r = standins()
    a, b = r["arms"]["E1m_as_X3"], r["arms"]["NC4_as_X4"]
    lab = r["pairing_labels"]
    return ((a["verdict"], b["verdict"], r["exit_code"]) == (pid.PASSED, pid.FAILED, pid.EXIT_FAILED)
            and b["verdict_reasons"] == ["RA fails", "RB fails"] and lab["verdict of G0"] == "shared"
            and all(lab[k].startswith("differs") for k in VERDICT_LABELS[1:])
            and all(k in a and k in b for k in ("arm", "pair_key", "checker_sha", "candidate_inputs"))
            and a["models"]["1"]["pair_key"] == "PID2.1/STANDIN/E1m_as_X3/1"
            and set(a["models"]["0"]["S_p"]) == {str(p) for p in r["primes"]}), (a["verdict"], b["verdict"], r["exit_code"], lab)


@control("V2 stand-ins E1m and E1m4 (with its family line): both passed, exit code 0, every verdict label 'shared'; the "
         "family line re-read is the built twist; delta = 3 is refused by the square clause",
         "exit code 0 could not be reached, or would be reached whatever the rules")
def _():
    r = standins(names=PASSING)
    b = r["arms"]["E1m4_as_X4"]
    return ([x["verdict"] for x in r["arms"].values()] == [pid.PASSED] * 2 and r["exit_code"] == pid.EXIT_PASSED
            and all(r["pairing_labels"][k] == "shared" for k in VERDICT_LABELS)
            and b["family_line_reread"]["conform"] and b["refused_twist"]["conform"]
            and b["refused_twist"]["G0"]["reasons"] == ["the ratio 3 in a6 is not a non-zero rational square"]
            and b["models"]["0"]["RB"]["designated"] != b["models"]["1"]["RB"]["designated"]), r["pairing_labels"]


@control("V3 the registered refused parameter replaced by a square (4): G0 accepts it -> that record is INCONCLUSIVE "
         "although G0, RA and RB pass; exit code 4",
         "the registered refusal N4' would be recorded and never evaluated (code review R1)")
def _():
    def ch(t):
        t["registered_pairs"]["stand_ins"]["E1m4_as_X4"]["refused_twist"]["delta"] = 4
    r = standins(ch, PASSING)
    b = r["arms"]["E1m4_as_X4"]
    return (b["verdicts"] == {"G0": "pass", "RA": "pass", "RB": "pass"} and b["refused_twist"]["conform"] is False
            and b["verdict"] == pid.INCONCLUSIVE and r["exit_code"] == pid.EXIT_INCONCLUSIVE
            and r["arms"]["E1m_as_X3"]["verdict"] == pid.PASSED and "no result on E1m4_as_X4" in r["pairing_labels"]["verdict of the arm"])


@control("V4 a family line that is another family ((t + 2) in place of (t + 1)): the re-reading is not the built twist "
         "-> INCONCLUSIVE, exit code 4",
         "the equality of the family line with the built twist would be a constant flag (mutant m33)")
def _():
    def ch(t):
        e = t["derived"]["E1m4_FAMILY"]
        assert "(t + 1)3" in e["text"]
        e["text"] = e["text"].replace("(t + 1)3", "(t + 2)3")
    r = standins(ch, PASSING)
    b = r["arms"]["E1m4_as_X4"]
    return (b["family_line_reread"]["equal_to_built_twist"] is False and b["verdict"] == pid.INCONCLUSIVE
            and "family_line_reread" in b["verdict_reasons"][0] and r["exit_code"] == pid.EXIT_INCONCLUSIVE)


@control("V4b same family line of another family: G0 refuses the registered refused parameter too, but NOT by its square "
         "clause -> that arm-level control is not conform either, and the verdict says so",
         "any refusal by G0 would count as the registered refusal (it must be the square clause, and nothing else)")
def _():
    def ch(t):
        e = t["derived"]["E1m4_FAMILY"]
        e["text"] = e["text"].replace("(t + 1)3", "(t + 2)3")
    b = standins(ch, PASSING)["arms"]["E1m4_as_X4"]
    rt = b["refused_twist"]
    return (rt["G0"]["pass"] is False and not any("rational square" in x for x in rt["G0"]["reasons"]) and rt["conform"] is False
            and any("refused_twist" in x for x in b["verdict_reasons"]) and b["verdict"] == pid.INCONCLUSIVE), (rt, b["verdict_reasons"])


@control("V5 the line read is a square multiple of the registered equation (entry E1m4 for the record of E1m): G0 "
         "fails with ratio 4, nothing is counted, verdict failed; RA and RB are labelled UNPAIRED",
         "G0 would accept any square multiple for the line itself and the labels would shift (code review R6)")
def _():
    def ch(t):
        t["registered_pairs"]["stand_ins"]["E1m_as_X3"]["entry"] = "E1m4"
    r = standins(ch)
    a = r["arms"]["E1m_as_X3"]
    return (a["G0"]["0"]["reasons"] == ["the ratio 4 in a6 is not the registered 1"] and a["verdicts"] == {"G0": "fail", "RA": None, "RB": None}
            and a["counted"] is False and "models" not in a and a["verdict"] == pid.FAILED and a["verdict_reasons"] == ["G0 fails"]
            and r["pairing_labels"]["verdict of RA"].startswith("UNPAIRED: not evaluated on E1m_as_X3")
            and r["exit_code"] == pid.EXIT_FAILED), r["pairing_labels"]


@control("V6 G0 fails on BOTH records: no verdict label is 'shared'; the G0 label says so; exit code 1",
         "two failures of G0 would be labelled 'shared' (None == None; code review R1)")
def _():
    def ch(t):
        s_ = t["registered_pairs"]["stand_ins"]
        s_["E1m_as_X3"]["entry"] = "E1m4"
        s4 = s_["NC4_as_X4"]                # its line becomes a4 times 4; its two arm-level controls are set aside,
        s4["entry"] = "NC4x4"               # so that G0 is the only thing that fails on this record
        del s4["family_entry"], s4["refused_twist"]
        s4["not_applicable"] = {k: "set aside for control V6" for k in pid.ARM_CONTROLS}
    r = standins(ch)
    lab = r["pairing_labels"]
    return ([x["verdict"] for x in r["arms"].values()] == [pid.FAILED] * 2 and "FAILED ON BOTH ARMS" in lab["verdict of G0"]
            and all(lab[k] != "shared" and "shared" not in lab[k].split(":")[0] for k in VERDICT_LABELS)
            and lab["verdict of RA"].startswith("not evaluated on either arm") and r["exit_code"] == pid.EXIT_FAILED), lab


@control("V7 the passing pair with the range cut at 97: no rule fails, the floors are not met -> both INCONCLUSIVE, "
         "exit code 4; with the full range the same pair passes (V2)",
         "a verdict 'passed' would be given on too few primes (code review R3)")
def _():
    r = standins(names=PASSING, p_max=97)
    n_split = sum(1 for p in r["primes"] if pid.is_split(p, 3))
    return (n_split < pid.RA_FLOOR[3] and all(x["verdicts"] == {"G0": "pass", "RA": "inconclusive", "RB": "inconclusive"}
                                              and x["verdict"] == pid.INCONCLUSIVE for x in r["arms"].values())
            and r["exit_code"] == pid.EXIT_INCONCLUSIVE), n_split


@control("V8 the record of NC4 declares both the line of its equation and its family line in candidate_inputs; the "
         "record of E1m declares one; the floors and the Mordell-Weil trace are declared",
         "an input that is read would not be declared (code review R1: the family line was not)")
def _():
    r = standins()
    ci = {k: v["candidate_inputs"] for k, v in r["arms"].items()}
    return ([x["entry"] for x in ci["NC4_as_X4"]["equation"]] == ["NC4", "NC4_FAMILY"] and len(ci["E1m_as_X3"]["equation"]) == 1
            and ci["E1m_as_X3"]["floors"] == {"RA": pid.RA_FLOOR[3], "RB": pid.RB_FLOOR[3]} and ci["NC4_as_X4"]["mw_trace"] == 0)


@control("V9 exit code as a function of the verdicts: 0 only for (passed, passed); 1 for a failure without "
         "inconclusive; 4 as soon as one is inconclusive, or the list is empty",
         "the exit code would be 0 whatever the verdicts (code review R1, blocking)")
def _():
    P, F, I = pid.PASSED, pid.FAILED, pid.INCONCLUSIVE
    got = [pid.arm_exit_code(v) for v in ([P, P], [P, F], [F, P], [F, F], [P, I], [I, F], [I, I], [], ["?", P])]
    return got == [0, 1, 1, 1, 4, 4, 4, 4, 4], got


@control("V10 arm_verdict: a control of section 5 not conform -> inconclusive whatever the rules; an arm-level control "
         "not conform takes precedence over a failed rule",
         "'failed' would be written while a control is not conform (the protocol reserves it for conform controls)")
def _():
    r = standins()["arms"]
    nc4 = copy.deepcopy(r["NC4_as_X4"])
    nc4["refused_twist"]["conform"] = False
    return (pid.arm_verdict(r["E1m_as_X3"], controls_conform=False)[0] == pid.INCONCLUSIVE
            and pid.arm_verdict(r["NC4_as_X4"])[0] == pid.FAILED and pid.arm_verdict(nc4)[0] == pid.INCONCLUSIVE)


@control("V11 the registered Mordell-Weil trace of the record is the one used: with 1 in place of 0, the record of E1m "
         "fails RA", "the arm code would use a typed trace in place of the registered one (mutant m35)")
def _():
    def ch(t):
        t["registered_pairs"]["stand_ins"]["E1m_as_X3"]["mw_trace"] = 1
    a = standins(ch)["arms"]["E1m_as_X3"]
    return a["verdicts"]["RA"] == "fail" and a["verdict"] == pid.FAILED


@control("V12 the primes of a run are those good for the four models at once: the run of E1m with NC4 excludes the "
         "primes NC4 loses, for E1m too", "the primes would be taken per record (mutant m32)")
def _():
    r = standins()
    return (r["excluded"] == surf["NC4"]["bad"] and surf["NC4"]["bad"] and not surf["E1m"]["bad"]
            and all(str(p) not in r["arms"]["E1m_as_X3"]["models"]["0"]["S_p"] for p in surf["NC4"]["bad"]))


# ------------------------------------------------------------------------------------------------------------- A
print("A. arm gate")
sel_now = pid.SELECTOR.read_text(encoding="utf-8")
markers_now = pid.selector_draft_markers(sel_now)
print(f"       SELECTOR.md of this repository: {'draft, ' + str(len(markers_now)) + ' marker(s)' if markers_now else 'no draft marker'}")
SUBS = (("NOT YET FROZEN (no tag)", "FROZEN"), ("**Status:** draft", "**Status:** text"), ("Not frozen:", "Frozen:"),
        ("no tag exists", "the tag exists"), ("stays a DRAFT", "was a draft"), ("freeze N", "freeze Y"),
        ("reading of this text N", "reading of this text Y"), ("**Still open:**", "**Closed:**"))
frozen = sel_now
for old, new in SUBS:
    frozen = frozen.replace(old, new)
TRIGGER = {"title_not_frozen": None, "status_line_draft": "**Status:** draft", "not_frozen": "Not frozen: x",
           "no_tag": "no tag exists", "stays_a_draft": "this file stays a DRAFT", "freeze_N": "freeze N",
           "reading_of_this_text_N": "reading of this text N", "still_open_item": "- **Still open:** x"}


def with_line(text, line):
    head, _, rest = text.partition("\n")
    return head + "\n\n" + line + "\n" + rest


def with_title(text, title):
    return title + "\n" + text.partition("\n")[2]


def git(repo, *args):
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    return subprocess.run(["git", "-C", str(repo), "-c", "user.name=pid-control", "-c", "user.email=pid@control.invalid",
                           "-c", "commit.gpgsign=false", "-c", "tag.gpgsign=false", *args], capture_output=True, text=True, env=env)


def make_repo(path, text, tag=FREEZE_TAG, annotated=True):
    """A sandbox git repository holding one SELECTOR.md, committed, and tagged if `tag`."""
    path.mkdir(parents=True)
    (path / "SELECTOR.md").write_text(text, encoding="utf-8")
    cmds = [("init", "-q"), ("add", "SELECTOR.md"), ("commit", "-q", "-m", "sandbox")]
    if tag:
        cmds.append(("tag", "-a", "-m", "sandbox freeze", tag) if annotated else ("tag", tag))
    if not all(git(path, *c).returncode == 0 for c in cmds):
        raise Skip("git could not create a sandbox repository")
    return path / "SELECTOR.md"


def gate_on(text, name, tag=FREEZE_TAG, annotated=True):
    sel = make_repo(tmp / "gates" / name, text, tag, annotated)
    return pid.arm_gate(True, sel, tag, sel.parent, [])


@control("A1 this repository, arm mode requested, stored lines taken as verbatim, no tag: REFUSED; the markers the gate "
         "reports are those found in SELECTOR.md",
         "the gate would open without a tag, on today's SELECTOR.md or on a frozen one")
def _():
    g = pid.arm_gate(True, pid.SELECTOR, None, REPO_ROOT, [])
    print("       gate today:", "; ".join(g.reasons))
    return (not g.allowed) and g.markers == markers_now and any("--selector-tag" in r for r in g.reasons), g.as_dict()


@control("A2 this repository, with every existing tag in turn: REFUSED whenever SELECTOR.md carries a draft marker or "
         "the tag does not have the form of a freeze tag",
         "naming an existing tag (a release tag set for another purpose) would open the gate")
def _():
    tags = subprocess.run(["git", "-C", str(REPO_ROOT), "tag"], capture_output=True, text=True).stdout.split()
    if not tags:
        raise Skip("the repository has no tag")
    opened = [t for t in tags if pid.arm_gate(True, pid.SELECTOR, t, REPO_ROOT, []).allowed]
    return all(pid.TAG_NAME_RE.fullmatch(t) for t in opened) and (not markers_now or not opened), opened


@control("A3 sandbox text: no draft marker left, the four positive statements present",
         "the sandbox text would still be a draft (the sandbox would then test nothing)")
def _():
    return pid.selector_draft_markers(frozen) == [] and all(found(frozen) for _, found in pid.FROZEN_REQUIRED)


@control(f"A4 each of the {len(pid.DRAFT_MARKERS)} draft markers, inserted alone into the frozen text, is found alone and refuses",
         "one marker alone would not be enough to refuse")
def _():
    out = {}
    for k, (name, _) in enumerate(pid.DRAFT_MARKERS):
        t = with_title(frozen, frozen.partition("\n")[0] + " (DRAFT)") if TRIGGER[name] is None else with_line(frozen, TRIGGER[name])
        out[name] = (pid.selector_draft_markers(t), gate_on(t, f"m{k}").allowed)
    return set(out) == set(TRIGGER) and all(v == ([k], False) for k, v in out.items()), out


@control("A4b the twelve draft wordings that the gate of version 1.0.0 let through next to 'freeze Y' (code review "
         "R7), and two more with the footer left intact: each REFUSED",
         "a draft worded slightly otherwise (case, punctuation, a line wrap, a quoted 'freeze Y') would pass")
def _():
    later = "\n\n(the footer will read freeze Y after the tag)\n"
    all_triggers = frozen
    for line in TRIGGER.values():
        if line:
            all_triggers = with_line(all_triggers, line)
    V = {
        "title 'DRAFT, not frozen'": with_title(frozen, "# SELECTOR — DRAFT, not frozen"),
        "'**Status:** DRAFT'": with_line(frozen, "**Status:** DRAFT"),
        "'**Status**: draft'": with_line(frozen, "**Status**: draft"),
        "'Not frozen.'": with_line(frozen, "Not frozen."),
        "'this file stays a draft'": with_line(frozen, "this file stays a draft"),
        "'no tag yet'": with_line(frozen, "no tag yet"),
        "'freeze: N', 'freeze Y' quoted below": frozen.replace("freeze Y", "freeze: N") + later,
        "'freeze' and 'N' on two lines, 'freeze Y' quoted below": frozen.replace("freeze Y", "freeze\nN") + later,
        "'reading of this text N' kept": frozen.replace("reading of this text Y", "reading of this text N"),
        "title 'NOT FROZEN'": with_title(frozen, "# SELECTOR — NOT FROZEN"),
        "every marker kept, 'freeze Y' added": all_triggers + "\n\nfreeze Y\n",
        "'freeze Y' only in a sentence about the future": frozen.replace("freeze Y", "freeze pending") + "\n\nWhen T0 tags, the footer will say 'freeze Y'.\n",
        "'freeze: N' in the body, footer intact": with_line(frozen, "status of the freeze: N"),
        "'reading of this text' and 'N' on two lines in the body, footer intact": with_line(frozen, "reading of this text\nN"),
    }
    opened = [k for n, (k, t) in enumerate(V.items()) if t == frozen or gate_on(t, f"w{n}").allowed]
    return len(V) == 14 and not opened, opened


@control("A4c each positive statement removed alone from the frozen text (title without FROZEN; footer without "
         "'Reviewed-by: T0 Y', without 'reading of this text Y', without 'freeze Y'): REFUSED",
         "the absence of a draft marker would be enough to open")
def _():
    V = {"title": with_title(frozen, "# SELECTOR"), "T0 Y": frozen.replace("Reviewed-by: T0 Y", "Reviewed-by: T0"),
         "reading Y": frozen.replace("reading of this text Y", "reading of this text"), "freeze Y": frozen.replace("freeze Y", "freeze")}
    got = {k: (t != frozen, gate_on(t, f"q{n}")) for n, (k, t) in enumerate(V.items())}
    return all(changed and not g.allowed and not g.markers for changed, g in got.values()), {k: g.reasons for k, (_, g) in got.items()}


sb = tmp / "sandbox_repo"
sel = None
try:
    sel = make_repo(sb, frozen)
except Exception as e:  # noqa: BLE001
    print(f"       sandbox repository not created: {e}")


def need_sb():
    if sel is None:
        raise Skip("git could not create a sandbox repository")


@control("A5 sandbox repository, frozen text committed, annotated tag of the registered form, stored lines verbatim, "
         "arm mode requested: ALLOWED; the decision records the file's sha256 and the tag's commit",
         "the gate can never open: a gate that refuses everything is not tested by A1")
def _():
    need_sb()
    g = pid.arm_gate(True, sel, FREEZE_TAG, sb, [])
    head = git(sb, "rev-parse", "HEAD").stdout.strip()
    return g.allowed and g.tag_commit == head and g.selector_sha256 == pid.sha_file(sel) and "pid-control" in (g.tagger or ""), g.reasons


@control("A5b same sandbox, stored lines not compared / one line differs / an empty tuple or an empty string in place "
         "of the empty list: REFUSED", "the comparison of the stored lines with the text layers would not be needed")
def _():
    need_sb()
    return not any(pid.arm_gate(True, sel, FREEZE_TAG, sb, x).allowed for x in (None, ["one line differs"], (), "", 0))


@control("A6 same sandbox, --arms not given (False, or a truthy value that is not True): REFUSED", "the flag would not be needed")
def _():
    need_sb()
    return not any(pid.arm_gate(x, sel, FREEZE_TAG, sb, []).allowed for x in (False, None, "", 1, "yes"))


@control("A7 same sandbox: no tag; a tag that does not exist; HEAD; a reference outside refs/tags that has the name "
         "of a freeze tag and points at the annotated tag object itself: REFUSED",
         "the tag would not be needed, or any revision name would do (mutant m26)")
def _():
    need_sb()
    branch = "selector-freeze-2000-01-03"
    tag_object = git(sb, "rev-parse", f"refs/tags/{FREEZE_TAG}").stdout.strip()
    assert git(sb, "update-ref", f"refs/{branch}", tag_object).returncode == 0      # a ref that is not under refs/tags
    assert git(sb, "cat-file", "-t", branch).stdout.strip() == "tag"
    got = {t: pid.arm_gate(True, sel, t, sb, []).allowed for t in (None, "selector-freeze-1999-01-01", "HEAD", branch)}
    return not any(got.values()), got


@control("A7b same sandbox: a lightweight tag of the right form; an annotated tag of another name; an annotated tag of "
         "the right form on a tree, not on a commit: REFUSED",
         "a release tag, an unsigned-off lightweight tag or a tag on a bare tree would open the gate (code review R7)")
def _():
    need_sb()
    tree = git(sb, "write-tree").stdout.strip()
    ok = (git(sb, "tag", "selector-freeze-2000-01-02").returncode == 0
          and git(sb, "tag", "-a", "-m", "release", "v9.9.9").returncode == 0
          and git(sb, "tag", "-a", "-m", "tree", "selector-freeze-2000-01-04", tree).returncode == 0)
    got = {t: pid.arm_gate(True, sel, t, sb, []) for t in ("selector-freeze-2000-01-02", "v9.9.9", "selector-freeze-2000-01-04")}
    return ok and not any(g.allowed for g in got.values()) and "annotated" in got["selector-freeze-2000-01-02"].reasons[0], {
        t: g.reasons for t, g in got.items()}


@control("A8 same sandbox, SELECTOR.md edited after the tag (a sentence added; one trailing newline added; CRLF line "
         "ends): REFUSED each time, ALLOWED again once restored",
         "the gate would not compare the tagged file with the file on disk, or would compare up to white space (m27)")
def _():
    need_sb()
    got = []
    for t in (frozen + "\nedited after the tag\n", frozen + "\n", frozen.replace("\n", "\r\n")):
        sel.write_bytes(t.encode("utf-8"))
        got.append(pid.arm_gate(True, sel, FREEZE_TAG, sb, []).allowed)
    sel.write_bytes(frozen.encode("utf-8"))
    return got == [False] * 3 and pid.arm_gate(True, sel, FREEZE_TAG, sb, []).allowed, got


@control("A9 a second repository with the frozen text on disk, never committed, no tag; GIT_DIR pointing at the first: "
         "REFUSED", "git variables inherited from the environment would answer for another repository (code review R7)")
def _():
    need_sb()
    other = tmp / "untagged_repo"
    other.mkdir()
    (other / "SELECTOR.md").write_text(frozen, encoding="utf-8")
    assert git(other, "init", "-q").returncode == 0
    old = os.environ.get("GIT_DIR")
    os.environ["GIT_DIR"] = str(sb / ".git")
    try:
        g = pid.arm_gate(True, other / "SELECTOR.md", FREEZE_TAG, other, [])
    finally:
        if old is None:
            del os.environ["GIT_DIR"]
        else:
            os.environ["GIT_DIR"] = old
    return not g.allowed, g.reasons


@control("A9b a symbolic link to the frozen, tagged SELECTOR.md, and a SELECTOR.md below the top level of the "
         "repository: REFUSED", "the file read would not be the file of the repository that carries the tag")
def _():
    need_sb()
    lnk = tmp / "link_dir"
    lnk.mkdir()
    os.symlink(sel, lnk / "SELECTOR.md")
    sub = sb / "sub"
    sub.mkdir(exist_ok=True)
    (sub / "SELECTOR.md").write_text(frozen, encoding="utf-8")
    return not pid.arm_gate(True, lnk / "SELECTOR.md", FREEZE_TAG, sb, []).allowed and not pid.arm_gate(True, sub / "SELECTOR.md", FREEZE_TAG, sb, []).allowed


class ArmReached(Exception):
    """Raised by the functions that stand for the reader, the counter and the signature in controls A10 to A12."""


def boom(*a, **k):
    raise ArmReached("an arm computation was reached")


def refused_unread(fn, *a, **k):
    """The Refuse message; None when the call went through OR when it reached the replaced reader, counter or
    signature (the control then fails by its own condition, with the reason in the detail, not by an exception)."""
    try:
        return refusal(fn, *a, **k)
    except ArmReached:
        REACHED.append(getattr(fn, "__name__", str(fn)))
        return None


REACHED = []


arm_names = [k for k, v in doc["printed"].items() if v.get("role") == "arm"]
real = (pid.read_equation, pid.S_p, pid.signature)
pid.read_equation = pid.S_p = pid.signature = boom
try:
    foreign = pid.arm_gate(True, sel, FREEZE_TAG, sb, [], R2_ROOT) if sel is not None else None
    forged = pid.GateDecision(True, [], selector_path=str(pid.SELECTOR.resolve()), selector_sha256=pid.sha_file(pid.SELECTOR),
                              tag=FREEZE_TAG, tag_commit="0" * 40, r2_root=str(R2_ROOT))
    refusing = pid.arm_gate(True, pid.SELECTOR, None, REPO_ROOT, [])
    GATES = {"none": None, "refusing": refusing, "True": True, "forged GateDecision": forged,
             "bare GateDecision(True, [])": pid.GateDecision(True, [])}
    if foreign is not None and foreign.allowed:
        GATES["an ALLOWING decision obtained on another repository"] = foreign

    @control(f"A10 the {len(arm_names)} arm entries are refused without a gate, with a refusing gate, with forged gates, "
             "and with an allowing decision obtained on another repository (the reader is replaced: nothing is read)",
             "an arm line would be handed to the reader on the strength of a gate object (code review R2)")
    def _():
        got = {g: [refused_unread(pid.model_from_entry, doc, n, gate) for n in arm_names] for g, gate in GATES.items()}
        return (len(arm_names) == 3 and len(GATES) >= 5 + (sel is not None) and all(all(v) for v in got.values())
                and not REACHED), ("reader, counter or signature reached by: " + str(REACHED) if REACHED else got)

    @control("A11 the arm code on the arm records, with each of these gates -> refused by its own guard ('arm mode "
             "refused'), before any reading; run_arms without a tag, with a tag that does not exist, without a source "
             "root -> refused", "the arm code would start on a gate object, or without its own check (mutant m31)")
    def _():
        n0 = len(REACHED)
        msgs = [refused_unread(pid._run_records, doc, doc["registered_pairs"]["arms"], gate, "0" * 64, "CONTROL") for gate in GATES.values()]
        msgs += [refused_unread(pid.run_arms, None, R2_ROOT, "0" * 64), refused_unread(pid.run_arms, "selector-freeze-1999-01-01", R2_ROOT, "0" * 64),
                 refused_unread(pid.run_arms, FREEZE_TAG, None, "0" * 64)]
        return (all(m_ and m_.startswith("arm mode refused") for m_ in msgs) and len(REACHED) == n0), \
            ("reader, counter or signature reached by: " + str(REACHED[n0:]) if len(REACHED) > n0 else msgs)

    @control("A11b run_arms refuses by its OWN gate check, even when no record of the document it loads names an entry "
             "of role 'arm' (the two records are replaced by stand-in records): no tag; a tag that does not exist",
             "run_arms would rely on the roles written in the refs file alone: records whose entries were relabelled "
             "would be run without a gate (mutant m31b)")
    def _():
        t_doc = copy.deepcopy(doc)
        t_doc["registered_pairs"]["arms"] = {n: t_doc["registered_pairs"]["stand_ins"][n] for n in pid.STANDIN_PAIR}
        real_load, n0 = pid.load_refs, len(REACHED)
        pid.load_refs = lambda *a, **k: t_doc
        try:
            msgs = [refused_unread(pid.run_arms, None, R2_ROOT, "0" * 64),
                    refused_unread(pid.run_arms, "selector-freeze-1999-01-01", R2_ROOT, "0" * 64)]
        finally:
            pid.load_refs = real_load
        return (all(m_ and m_.startswith("arm mode refused") for m_ in msgs) and len(REACHED) == n0), \
            ("the stand-in records were run without a gate: " + str(REACHED[n0:]) if len(REACHED) > n0 else msgs)

    @control("A12 count_surfaces on an arm entry -> refused; a stand-in record made to name an arm entry -> the stand-in "
             "run is refused", "the default mode or the stand-in path would accept an arm entry by name")
    def _():
        def ch(t):
            t["registered_pairs"]["stand_ins"]["E1m_as_X3"]["entry"] = arm_names[-1]
        t_doc = load_tampered(ch, "standin_arm.json")
        n0 = len(REACHED)
        got = ([refused_unread(pid.count_surfaces, doc, [n]) for n in arm_names],
               refused_unread(pid.run_standins, t_doc), refused_unread(pid.run_standins, doc, list(doc["registered_pairs"]["arms"])))
        return (all(got[0]) and (got[1] or "").startswith("stand-in run refused") and got[2] is not None
                and len(REACHED) == n0), ("reader, counter or signature reached by: " + str(REACHED[n0:]) if len(REACHED) > n0 else got)
finally:
    pid.read_equation, pid.S_p, pid.signature = real


@control("A13 no default-mode list, derived operation or stand-in record names an arm entry",
         "a default-mode list or a derived operation would name an arm entry")
def _():
    derived_of = [v["operation"]["of"] for v in doc["derived"].values() if isinstance(v, dict) and "operation" in v]
    stand_entries = [v[k] for v in st.values() for k in ("entry", "family_entry") if k in v]
    return not (set(arm_names) & (set(pid.COUNTED) | {n for n, _ in pid.ON_SIDE} | set(derived_of) | set(stand_entries) | {"NC5"}))


@control("A14 controls certificate: the pairing fields of the two arms are 'not_run_before_tag'; the default-mode gate "
         "is recorded as refusing; only the control surfaces are in it; the stored certificate carries the sha256 of "
         "this file", "the certificate would carry something for the arms, or would not pin the control suite")
def _():
    cert = pid._jsonable(pid.build_certificate(doc, report))
    arms = list(doc["registered_pairs"]["arms"])
    fields = [cert["arms"][a_][k] for a_ in arms for k in ("pair_key", "checker_sha", "candidate_inputs", "verdict", "verdicts", "S_p")]
    return (len(arms) == 2 and all(v == pid.NOT_RUN for v in fields) and cert["arm_gate"]["allowed"] is False
            and set(cert["result"]["surfaces"]) == set(pid.COUNTED)
            and cert["controls_suite_sha256"] == pid.sha_file(Path(__file__).resolve()))


@control("A15 run_standins takes (doc, names, p_max) and run_arms takes (tag, r2_root, checker_sha): neither takes a "
         "gate object or a record",
         "a keyword would again separate a committed control from a run on the arm records (code review R2)")
def _():
    return (list(inspect.signature(pid.run_standins).parameters) == ["doc", "names", "p_max"]
            and list(inspect.signature(pid.run_arms).parameters) == ["tag", "r2_root", "checker_sha"])


# ------------------------------------------------------------------------------------------------------------- X
print("X. comparisons with files outside the repository")


def need_r2():
    if not (R2_ROOT / "papers").is_dir():
        raise Skip(f"{R2_ROOT} not mounted")


@control("X1 every stored line is verbatim in the text layers (the neighbouring lines registered as empty included); "
         "sha256 of the PDFs, text layers and page image agree",
         "a stored line is not the line of the text layer, or a source file changed")
def _():
    need_r2()
    pb = pid.verify_source(doc, R2_ROOT)
    return pb == [], pb[:3]


@control("X2 a stored line altered together with its hash, and a neighbouring line registered at another number -> "
         "reported by the source comparison", "verify_source would not compare texts, or would not look at the neighbours")
def _():
    need_r2()
    t3 = copy.deepcopy(doc)
    rec = next(r for r in t3["printed"]["D11"]["lines"] if r["line"] == 670)
    rec["text"] = rec["text"].replace("t5 (t + 1)", "t4 (t + 1)")
    rec["sha256"] = sha(rec["text"])
    t4 = copy.deepcopy(doc)
    t4["printed"]["D11"]["neighbours"][0]["line"] = 668       # a line that is not empty in the source
    return len(pid.verify_source(t3, R2_ROOT)) > 0 and len(pid.verify_source(t4, R2_ROOT)) > 0


@control("X3 counts equal those of the two earlier codes at every common prime, same good primes",
         "this counter (pure Python) differs from the author's Sage sums or the reviewer's PARI traces")
def _():
    need_r2()
    scratch = R2_ROOT / "pid2_scratch"
    if not ((scratch / "author" / "controls_counts.json").exists() and (scratch / "redteam" / "rt_counts.json").exists()):
        raise Skip(f"{scratch} not available")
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
    print(f"       {n_cmp} comparisons, {len(names)} surfaces")
    return n_cmp > 0 and not diffs, diffs[:5]


# ------------------------------------------------------------------------------------------------------------- S
print("S. the command line, arm branch included, in sanitized sandbox copies (stand-ins only)")
CHK = "checkers/check_pid_regression.py"
CTL = "checkers/test_pid_regression_controls.py"
E1M4_LINE = e1m_text.replace("x3 + t4", "x3 + 4 t4")


def build_sandbox(dst, fake, rec3, rec4, line3, line4, line_family, selector_text=None, tag=FREEZE_TAG):
    """A sanitized copy of the tree under `dst` and of the source root under `fake`. The three stored lines of role
    'arm' are OVERWRITTEN BY INDEX, without being looked at, by the given stand-in lines; the two arm records are
    REPLACED by the stand-in records `rec3`, `rec4`. The copy is made a git repository with an annotated freeze tag."""
    for d in ("checkers", "refs", "data/certificates"):
        (dst / d).mkdir(parents=True, exist_ok=True)
    for f in (CHK, CTL):
        shutil.copy(REPO_ROOT / f, dst / f)
    (dst / "SELECTOR.md").write_text(frozen if selector_text is None else selector_text, encoding="utf-8")
    sdoc = copy.deepcopy(doc)
    by_line, new_printed = {}, {}
    for k, v in sdoc["printed"].items():
        if v.get("role") == "arm":
            ln = v["equation_line"]                                   # the line NUMBER only
            role = "family" if any(a_.get("family_entry") == k for a_ in doc["registered_pairs"]["arms"].values()) else \
                next(("4" if "family_entry" in a_ else "3") for a_ in doc["registered_pairs"]["arms"].values() if a_["entry"] == k)
            text, name = {"3": (" " * 29 + "X:     " + line3, "SBX_A3"), "4": (" " * 31 + "X:   " + line4 + " " * 27 + "(19)", "SBX_A4"),
                          "family": (" " * 24 + line_family, "SBX_A4_FAMILY")}[role]
            by_line[ln] = text
            v = {kk: vv for kk, vv in v.items() if kk not in ("lines", "note")}
            v.update(lines=[{"source": "S08", "line": ln, "text": text, "sha256": sha(text)}], note="SANDBOX STAND-IN, not a candidate")
            if role == "4":
                v["equation_number"] = "(19)"
            k = name
        new_printed[k] = v
    assert len(by_line) == 3
    sdoc["printed"] = new_printed
    for rng in sdoc["hash_only"].values():
        for rec in rng["lines"]:
            if rec["line"] in by_line:
                rec["sha256"] = sha(by_line[rec["line"]])
    src = sdoc["sources"]["S08"]
    txt = (R2_ROOT / src["txt"]).read_bytes().decode("utf-8").split("\n")
    for ln, t in by_line.items():
        txt[ln - 1] = t                                               # overwritten by index; the old line is not read
    (fake / src["txt"]).parent.mkdir(parents=True, exist_ok=True)
    (fake / src["txt"]).write_bytes("\n".join(txt).encode("utf-8"))
    src["txt_sha256"] = pid.sha_file(fake / src["txt"])
    for rel in (src["pdf"], str(Path(sdoc["sources"]["S05"]["txt"]).parent), "pid2_scratch"):
        if not (fake / rel).exists() and (R2_ROOT / rel).exists():
            os.symlink(R2_ROOT / rel, fake / rel)
    a3 = dict(copy.deepcopy(st[rec3]), entry="SBX_A3", arm="SBX3", T_gram=[[0, 0], [0, 0]])
    a4 = dict(copy.deepcopy(st[rec4]), entry="SBX_A4", family_entry="SBX_A4_FAMILY", arm="SBX4", T_gram=[[0, 0], [0, 0]])
    sdoc["registered_pairs"]["arms"] = {"SBX3": a3, "SBX4": a4}
    # by construction: every line of role 'arm' in the copy is one of the three stand-in lines
    assert all(r_["text"] == by_line[r_["line"]] for v in sdoc["printed"].values() if v.get("role") == "arm" for r_ in v["lines"])
    out = dst / "refs/pid_printed_equations.json"
    out.write_text(json.dumps(sdoc, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    man = pid.MANIFEST.read_text(encoding="utf-8").replace(pid.sha_file(pid.REFS_FILE), pid.sha_file(out))
    (dst / "refs/MANIFEST.md").write_text(man, encoding="utf-8")
    cmds = [("init", "-q"), ("add", "-A"), ("commit", "-q", "-m", "sanitized sandbox")]
    if tag:
        cmds.append(("tag", "-a", "-m", "sandbox freeze", tag))
    if not all(git(dst, *c).returncode == 0 for c in cmds):
        raise Skip("git could not create the sandbox repository")
    return dst


def launch(dst, *args):
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env["PID_SANDBOX_NESTED"] = "1"
    return subprocess.Popen([sys.executable, str(dst / CHK), *args], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, env=env)


def finish(proc):
    out, err = proc.communicate()
    return proc.returncode, out, err


def arm_cert(dst):
    f = dst / "data/certificates/PID_REGRESSION_ARMS.json"
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else None


SBX = {}
if NESTED:
    print("       group S is NOT RUN here: this file was launched by the arm branch of a sandbox copy (PID_SANDBOX_NESTED=1)")
else:
    try:
        need_r2()
        nc4_text = doc["derived"]["NC4"]["text"]
        base = tmp / "sbx"
        MIX = ("E1m_as_X3", "NC4_as_X4", e1m_text, nc4_text, nc4f_text)
        PASS = ("E1m_as_X3", "E1m4_as_X4", e1m_text, E1M4_LINE, doc["derived"]["E1m4_FAMILY"]["text"])
        SBX["mix"] = build_sandbox(base / "mix", base / "mix_R2", *MIX)
        SBX["pass"] = build_sandbox(base / "pass", base / "pass_R2", *PASS)
        SBX["draft"] = build_sandbox(base / "draft", base / "draft_R2", *MIX, selector_text=sel_now if markers_now else with_line(frozen, "no tag exists"), tag=None)
        SBX["stale"] = build_sandbox(base / "stale", base / "stale_R2", *MIX)
        SBX["skipping"] = build_sandbox(base / "skipping", base / "skipping_R2", *MIX)
        SBX["failing"] = build_sandbox(base / "failing", base / "failing_R2", *MIX)
        SBX["unreadable"] = build_sandbox(base / "unreadable", base / "unreadable_R2", "E1m_as_X3", "NC4_as_X4", "y 2 = x3 + t12", nc4_text, nc4f_text)
        SBX["source"] = build_sandbox(base / "source", base / "source_R2", *MIX)
        SBX["edited"] = build_sandbox(base / "edited", base / "edited_R2", *MIX)
        SBX["crash"] = build_sandbox(base / "crash", base / "crash_R2", *MIX)
        # the control suite of two copies is replaced by a stub: one reports a skip with exit code 0, one exits 1
        (SBX["skipping"] / CTL).write_text("print('70 ok, 0 FAIL, 1 skip')\n", encoding="utf-8")
        (SBX["failing"] / CTL).write_text("import sys\nprint('70 ok, 0 FAIL, 0 skip')\nsys.exit(1)\n", encoding="utf-8")
        # the source root of one copy loses a letter on a stored line that is not an arm line
        f670 = base / "source_R2" / doc["sources"]["S08"]["txt"]
        lines670 = f670.read_bytes().decode("utf-8").split("\n")
        lines670[669] = lines670[669].replace("t5 (t + 1)", "t4 (t + 1)")
        f670.write_bytes("\n".join(lines670).encode("utf-8"))
        # default mode in every copy that needs a stored controls certificate, in parallel
        procs = {k: launch(SBX[k]) for k in ("mix", "pass", "stale", "skipping", "failing", "unreadable", "edited", "crash")}
        DEFAULT = {k: finish(p) for k, p in procs.items()}
        # one copy: the stored certificate is altered after it was written
        f_cert = SBX["stale"] / "data/certificates/PID_REGRESSION_CONTROLS.json"
        c_ = json.loads(f_cert.read_text(encoding="utf-8"))
        c_["result"]["surfaces"]["K16"]["S_p"]["13"] += 1
        f_cert.write_text(json.dumps(c_, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        # one copy: SELECTOR.md gains a sentence after the controls certificate was written (code review R9)
        with open(SBX["edited"] / "SELECTOR.md", "a", encoding="utf-8") as fh:
            fh.write("\nA sentence added after the controls certificate was written.\n")
        # one copy: a directory stands where the arm certificate is to be written, so that the arm branch meets an
        # internal error (IsADirectoryError) after its run
        (SBX["crash"] / "data/certificates/PID_REGRESSION_ARMS.json").mkdir()
        procs = {k: launch(SBX[k], "--arms", "--selector-tag", FREEZE_TAG, "--verify-source", str(base / f"{k}_R2"))
                 for k in SBX if k != "edited"}
        procs["no_flag"] = launch(SBX["mix"], "--check")
        procs["edited_check"] = launch(SBX["edited"], "--check")
        RUN = {k: finish(p) for k, p in procs.items()}
    except Skip as e:
        SBX, skip_S = {}, str(e)
    except Exception as e:  # noqa: BLE001
        SBX, skip_S = {}, None
        check("S0 the sanitized sandbox copies are built and launched", False, f"{type(e).__name__}: {e}")

    def need_sbx():
        if not SBX:
            raise Skip(skip_S or "the sandbox copies could not be built")

    @control("S0 the sandbox copies hold no arm data: their three lines of role 'arm' are the stand-in lines, their two "
             "records are the stand-in records, and the default mode is conform in each",
             "a copy would still hold an arm line or record (the arm branch below would then run on it)")
    def _():
        need_sbx()
        ok = {}
        for k, d in SBX.items():
            sd = json.loads((d / "refs/pid_printed_equations.json").read_text(encoding="utf-8"))
            arm_e = {n: v for n, v in sd["printed"].items() if v.get("role") == "arm"}
            ok[k] = (set(arm_e) == {"SBX_A3", "SBX_A4", "SBX_A4_FAMILY"} and set(sd["registered_pairs"]["arms"]) == {"SBX3", "SBX4"}
                     and all(v["note"].startswith("SANDBOX STAND-IN") for v in arm_e.values())
                     and not set(sd["printed"]) & set(arm_names) - set(arm_e))
        return all(ok.values()) and all(v[0] == 0 for v in DEFAULT.values()), (ok, {k: v[0] for k, v in DEFAULT.items()})

    @control("S1 arm branch on the stand-ins E1m and NC4: exit code 1; verdicts passed and failed, printed and written; "
             "the certificate carries the sha256 of the refs file, of SELECTOR.md and of the controls certificate, the "
             "tag and its commit, the source root, the family line (l. 738) among the declared inputs, and a NOT "
             "APPLICABLE reason",
             "the arm branch would exit 0 whatever the rules, without a verdict per arm (code review R1, blocking)")
    def _():
        need_sbx()
        code, out, err = RUN["mix"]
        c = arm_cert(SBX["mix"])
        d = SBX["mix"]
        head = git(d, "rev-parse", "HEAD").stdout.strip()
        eq = c["result"]["arms"]["SBX4"]["candidate_inputs"]["equation"]
        return (code == 1 and c["exit_code"] == 1 and c["verdict_by_arm"] == {"SBX3": "passed", "SBX4": "failed"}
                and "ARM SBX3: PASSED" in out and "ARM SBX4: FAILED (RA fails; RB fails)" in out
                and c["certificate"] == "PID_REGRESSION_ARMS_SANDBOX" and "sandbox_nested" in c
                and c["inputs"]["refs_sha256"] == pid.sha_file(d / "refs/pid_printed_equations.json")
                and c["freeze"]["selector_sha256"] == pid.sha_file(d / "SELECTOR.md")
                and c["freeze"]["tag"] == FREEZE_TAG and c["freeze"]["tag_commit"] == head and c["freeze"]["tagger"]
                and c["inputs"]["verify_source_root"].endswith("mix_R2")
                and c["controls"]["controls_certificate_sha256"] == pid.sha_file(d / "data/certificates/PID_REGRESSION_CONTROLS.json")
                and c["controls"]["controls_suite"]["exit_code"] == 0 and c["checker_sha"] == pid.sha_file(d / CHK)
                and [e_["lines"] for e_ in eq] == [[729], [738]]
                and c["result"]["pairing_labels"]["refused_twist"].startswith("NOT APPLICABLE on SBX3: ")
                and c["environment"]["sympy"] and re.fullmatch(r"\d{4}-\d{2}-\d{2}", c["date"])), (code, out[-600:], err[-300:])

    @control("S2 arm branch on the stand-ins E1m and E1m4: exit code 0, both passed",
             "exit code 0 could not be reached through the command line (S1 alone would be met by a constant 1)")
    def _():
        need_sbx()
        code, out, err = RUN["pass"]
        c = arm_cert(SBX["pass"])
        return (code == 0 and c["verdict_by_arm"] == {"SBX3": "passed", "SBX4": "passed"} and c["exit_code"] == 0
                and c["result"]["pairing_labels"]["verdict of the arm"] == "shared"), (code, out[-600:], err[-300:])

    @control("S3 arm branch in a copy whose SELECTOR.md is a draft and carries no tag: exit code 3, 'ARM MODE REFUSED', "
             "no arm certificate", "the command line would go on after a refusal of the gate (mutant m28)")
    def _():
        need_sbx()
        code, out, err = RUN["draft"]
        return code == 3 and "ARM MODE REFUSED" in out and arm_cert(SBX["draft"]) is None, (code, out[-400:], err[-300:])

    @control("S4 arm branch when the stored controls certificate is not the recomputation: not started, exit code 4, "
             "both arms inconclusive, nothing computed on the records",
             "the arm mode would start although the stored certificate is stale (code review R5, mutant m29)")
    def _():
        need_sbx()
        code, out, err = RUN["stale"]
        c = arm_cert(SBX["stale"])
        return (code == 4 and "ARM MODE NOT STARTED" in out and set(c["verdict_by_arm"].values()) == {"inconclusive"}
                and "result" not in c), (code, out[-400:], err[-300:])

    @control("S5 arm branch when the control suite reports a skip with exit code 0, and when it exits 1 with a clean "
             "summary: not started both times, exit code 4",
             "the arm mode would start on a suite that skipped a control or failed (code review R5)")
    def _():
        need_sbx()
        got = {k: (RUN[k][0], "ARM MODE NOT STARTED" in RUN[k][1], "result" in (arm_cert(SBX[k]) or {"result": 1}))
               for k in ("skipping", "failing")}
        return all(v == (4, True, False) for v in got.values()), (got, RUN["skipping"][2][-300:])

    @control("S6 arm branch when the reader refuses the line of a record (a two-digit exponent): stopped before any "
             "count, exit code 2, both arms inconclusive",
             "a line the reader refuses would be skipped or guessed (protocol section 7.5)")
    def _():
        need_sbx()
        code, out, err = RUN["unreadable"]
        c = arm_cert(SBX["unreadable"])
        return (code == 2 and "ARM MODE STOPPED" in out and "exponent of more than one digit" in out
                and set(c["verdict_by_arm"].values()) == {"inconclusive"} and "result" not in c), (code, out[-400:], err[-300:])

    @control("S7 arm branch when a stored line differs from the source root: exit code 3, refused by the gate",
             "the arm mode would run on stored lines that are not the lines of the source")
    def _():
        need_sbx()
        code, out, err = RUN["source"]
        return code == 3 and "SOURCE DIFFERS" in out and "ARM MODE REFUSED" in out and arm_cert(SBX["source"]) is None, (code, out[-400:])

    @control("S8 `--check` in a sandbox copy: exit code 0 on its stored controls certificate",
             "the stored certificate of the copy would not be the recomputation (S4 would then say nothing)")
    def _():
        need_sbx()
        code, out, err = RUN["no_flag"]
        return code == 0 and re.search(r"identical to the recomputation.*: True", out) is not None, (code, out[-300:])


    @control("S10 arm branch when it meets an internal error (the arm certificate cannot be written): exit code 4, said in "
             "one line, no Python traceback, never the exit code 1 of a failed arm",
             "an uncaught exception would leave with exit code 1, which is the code of a failed arm")
    def _():
        need_sbx()
        code, out, err = RUN["crash"]
        return (code == 4 and "ARM MODE STOPPED by an internal error" in out and "IsADirectoryError" in out
                and "Traceback" not in err), (code, out[-400:], err[-300:])

    @control("S9 `--check` after SELECTOR.md gained a sentence: still exit code 0, and the gate block is reported as "
             "differing and as not compared (code review R9)",
             "the comparison would include the gate blocks: every edit of SELECTOR.md would turn the regression line red")
    def _():
        need_sbx()
        code, out, err = RUN["edited_check"]
        return (code == 0 and re.search(r"identical to the recomputation.*: True", out) is not None
                and "block 'arm_gate_if_arms_were_requested_today' differs" in out), (code, out[-500:])


print()
print("Not testable before the tag (stated, not hidden):")
print("  - whether the reader accepts the layout of the three stored arm lines is not known: they are not parsed;")
print("  - the arm branch of the command line has run in sanitized sandbox copies only, on stand-ins (group S);")
print("  - no stand-in was found that PASSES on the Q(i) side in the registered form: the passing pair is on the")
print("    Q(sqrt(-3)) side; the Q(i) rules pass on K16 in the default mode only;")
print("  - G0 against the arm records accepts no non-candidate: no positive control outside the arms;")
print("  - H1 (rationality of the Neron-Severi classes) has no control at all.")
if not os.environ.get("PID_KEEP_TMP"):
    shutil.rmtree(tmp, ignore_errors=True)
print(f"{n_ok} ok, {len(failures)} FAIL, {len(skips)} skip" + (" (nested: group S not run)" if NESTED else ""))
if failures:
    print("FAILURES:", failures)
    sys.exit(1)
if skips:
    print("SKIPPED, NOT PASSED:", skips)
    print("this is not a full run: the arm mode requires a run with no skip (--require-all)")
    if REQUIRE_ALL:
        sys.exit(1)
else:
    print("all controls behave as designed")
