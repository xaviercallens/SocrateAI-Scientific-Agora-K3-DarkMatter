#!/usr/bin/env python3
"""
check_pid_regression.py -- P-ID v2.1: a non-regression test of an EQUATION READER and of a POINT COUNTER, run on
surfaces that are NOT candidates. Emits data/certificates/PID_REGRESSION_CONTROLS.json.

Protocol: briefs/STREAM2_SELECTOR_PID_PROTOCOL_V2_1_2026_12_08.md (repairs of the adversarial review
briefs/STREAM2_SELECTOR_PID_PROTOCOL_V2_REDTEAM_2026_12_08.md applied to v2). Owner's decision of 2026-12-08: repair as
a non-regression test; execution on X3 / X4 only after his tag on SELECTOR.md.

STATUS: CONTROLS ONLY. Nothing here has been run on a model of X3 or X4, and the default mode cannot do it: the arm
equations are stored in refs/pid_printed_equations.json and are neither parsed nor counted. The arm mode exists and is
GATED (function `arm_gate`): it refuses unless `--arms` is given, SELECTOR.md carries none of its draft markers and
makes its positive statements (title FROZEN; footer `Reviewed-by: T0 Y`, `reading of this text Y`, `freeze Y`),
`--selector-tag` names an ANNOTATED git tag of the form selector-freeze-YYYY-MM-DD whose commit holds the SELECTOR.md
that is on disk, and `--verify-source` found every stored line verbatim in the text layers. A gate decision is a
record, not a key: whatever reads an arm entry recomputes the decision on this repository's SELECTOR.md
(`gate_recheck`). Once the gate allows, the arm mode still does not start unless the controls recomputed now are
conform, the stored controls certificate is that recomputation, and the control suite, run now, ends with no FAIL
and no skip (`controls_prerequisites`).
Before the tag the arm code runs on stand-ins that are not candidates: in process through `run_standins` (no gate, no
arm entry), and through the command line in sanitized sandbox copies whose refs file holds stand-ins in place of the
arm lines and records (control group S). What has never been executed: the reading of the three stored arm lines.

Exit codes. Default mode and --check: 0 conform, 1 not conform, 2 inputs refused. Arm mode: 0 both arms passed;
1 an arm failed and none is inconclusive; 2 stopped by a refusal before any count (both inconclusive); 3 the gate
refused (nothing is written); 4 inconclusive (the arm mode did not start, a floor is not met, an arm-level control
is not conform, or the run stopped on an internal error: never the code 1 of a failed arm). A certificate is written
in every case but 3 and the internal error.

Inputs. refs/pid_printed_equations.json only (sha256 in refs/MANIFEST.md, checked at load; every stored line carries
its own sha256, checked at load). No network, no Sage, no value from memory. Python integers and sympy polynomials
over Z, Q and F_p; no float anywhere.

What is computed.
1. READER (`read_equation`). Reads one line of the flattened text layer, such as `y 2 = x3 + t5 (t + 1)`, into
   (a1, a2, a3, a4, a6) in Z[t].
   Rule E, the only exponent rule: *a number is a coefficient only at the start of a term, that is after `=`, `+`,
   `−`, `(` or at the start of a side; anywhere else a digit is the exponent of the variable or of the closing bracket
   that precedes it.* The reader REFUSES, instead of guessing: an exponent of more than one digit, or equal to 0 or 1;
   a digit separated by a space from a closing bracket; a digit separated by a space from a variable and followed by
   another factor (`y 2t`); two numbers in a row (`3 2t2`); nested brackets; two spaces inside the equation; any
   character outside {digits, t, x, y, δ, +, −, =, (, ), space}, the ASCII hyphen included; anything that is not
   y^2 + a1 xy + a3 y = x^3 + a2 x^2 + a4 x + a6 with coefficients in Z[t]; a number of more than one digit, unless
   the entry registers `multi_digit_numbers` (in the flattened layer 33 could be 3^3). Around the equation it accepts
   a label `X:` or `Xδ :`, one final period, and, after three spaces or more, ONE field: the equation number that the
   entry REGISTERS (`equation_number`; any other bracketed number could be a factor and is refused), or the
   declaration `(δ ∈ Q∗ ).` on a line read with a value for δ; anything else is refused. The printed text-layer line
   of K27 (S08 l. 685) is refused by this rule (its large brackets are lost): K27 enters through a transcription of
   the page image, declared as typed.
   Limit, stated: the reader sees ONE line. An exponent pushed to the line above (the case of K27, l. 684) or a
   continuation on the line below would be lost without a refusal. So every printed entry it reads registers its two
   neighbouring lines as empty; `load_refs` requires it and `--verify-source` compares them with the text layer.
2. PRIMES. p prime, 5 <= p <= 199, "good for the fibration": the multiset of (ord c4, ord c6, ord Delta) over the
   geometric points of P^1 (K3 weights 8, 12, 24; the place at infinity included) is the same modulo p as over Q-bar,
   and the model is minimal at every place. Controls: per surface, exclusions printed. Arms: common to the four models.
3. COUNTER (`S_p`). S_p = N_W(p) - (p+1)^2, N_W(p) the number of F_p-points of the projective Weierstrass model above
   P^1(F_p), fibre at infinity included (a_i replaced by its coefficient of t^(2i)). Computed as
   sum_v sum_x chi(4x^3 + b2 x^2 + 2 b4 x + b6). A second counter (`N_W_bruteforce`, enumeration of (x, y)) is used by
   the controls at small primes. Mordell-Weil term as in the protocol: t_p = S_p - mw_trace * p, with mw_trace = 0
   when the trivial lattice has rank 20 (or equals rho) and mw_trace = +1 for K27 (rank 1, section over Q: S08 l. 691-
   693). A surface without a registered mw_trace is refused.
4. CHARACTER TABLES, from CM elliptic curves, exact. For E with complex multiplication and p split, a_p(E) = u + u-bar
   with u u-bar = p, so u^2 + u-bar^2 = a_p(E)^2 - 2p: the coefficient of the weight-3 form attached to the square of
   the Hecke character of E. a_p(E) = -sum_x chi(x^3 + A x + B).
   Q(sqrt -3): label (a,b) <-> a_p(y^2 = x^3 + 16 * 2^a * 3^b)^2 - 2p, a, b in Z/3 (nine sequences). These labels are
   the reviewer's; the protocol v2 used the opposite sign: v2's (1,0) is (2,0) here.
   Q(i): label e <-> (e/p) * (a_p(y^2 = x^3 - x)^2 - 2p), e in {1, 2, 3, 6}.
   Anchors: (0,0) and e = 1 are compared with rows 27 and 16 of S05 Table 1 where that table prints them (refs file).
   That these are the newforms of level 27 and 16 at the other primes was checked by the reviewer against Sage
   (rt_chars.log) and is NOT re-checked here.
5. GATE G0 (`gate_G0`), an EQUALITY TEST: K3 weights; signature equal to the registered one; minimal; every
   coefficient equal to the registered one except one slot (a6 or a4), where the two must be proportional. In the arm
   code the ratio must be exactly 1 for the line that is read and exactly the registered factor for its built twist.
   The square form (the ratio is a non-zero rational square) is used for the registered refusal N4' and in the
   controls. G0 is not a test of the rationality of the Neron-Severi classes (H1): that rests on a reading, with no
   control. Its signature and minimality clauses are implied by the equality of the coefficients: at run time they
   compare the hand-typed registered signature with that of the model read.
6. RULE RA: at every split good prime, (2p - t_p)/3 (side Q(sqrt -3)), resp. (2p - t_p)/4 (side Q(i)), is n_p^2 with
   n_p >= 1 an integer. Outcome: fail as soon as one split prime fails; pass only if at least RA_FLOOR split primes
   were seen; otherwise inconclusive.
7. RULE RB: the two values at the calibration primes ({7, 13}, resp. {5, 13}) designate exactly one label; its
   sequence, computed as in 4, equals t_p at every other split good prime. Outcome: inconclusive when a calibration
   prime is not good for the model; fail when no label or several are designated or a predicted prime differs; pass
   only if at least RB_FLOOR primes were predicted; otherwise inconclusive.
   Floors: at most TOLERANCE = 5 split primes of the range may be lost to the prime filter (RA_FLOOR = split primes
   of the range - 5; RB_FLOOR = that - the two calibration primes). Registered in the refs file; reasons in the brief.
8. RECORD RC: g = gcd of the n_p. A record, NOT a rule: once RB has passed, g is a function of the designated label.
9. VERDICT OF AN ARM (`arm_verdict`), protocol section 4. passed: G0, RA, RB pass on the model and on its registered
   twist and every control is conform. failed: a rule fails, controls conform. inconclusive: a control is not conform
   (those of the default mode and of the suite; the two arm-level controls: the printed family line re-read is the
   built twist, and the registered refused parameter is refused by the square clause of G0), or no rule fails and a
   floor is not met. Where a record has no family line, the two arm-level controls are NOT APPLICABLE and the
   registered reason is written. Pairing labels of SELECTOR.md section 2: `pairing_labels`.

NOT claimed.
- Nothing about X3 or X4: no count, no trace, no rule, no reading of their equations.
- Nothing about d beyond the reading of the fibres; nothing about selection, AM-10, or physics; no observable.
- G0 says nothing on H1. The counts do not see H1 (controls CL-H1: E1m3 and K16 twisted by 2 obtain g = 1).
- The derived control equations (K12, K16, E1*, NC1-NC4 and the twists) are not printed anywhere; that they are the
  surfaces named in the protocol is the author's and the reviewer's reading.
- 44 primes is a finite check: every "passes" below means "at the split good primes 5 <= p <= 199".

Controls: checkers/test_pid_regression_controls.py.

Generated-by: Claude (Fable 5.2), subagent, 2026-12-08; repaired the same day after the code review
briefs/STREAM2_SELECTOR_PID_V2_1_CODE_REVIEW_2026_12_08.md (R1-R12) | Verified-by:
checkers/test_pid_regression_controls.py (controls only; no execution on the arms) | Reviewed-by: T0 N
"""
import argparse
import datetime
import hashlib
import json
import os
import platform
import re
import shutil
import subprocess
import sys
from fractions import Fraction
from math import gcd, isqrt
from pathlib import Path

import sympy
from sympy import Poly, QQ, ZZ

REPO = Path(__file__).resolve().parent.parent
REFS_FILE = REPO / "refs" / "pid_printed_equations.json"
MANIFEST = REPO / "refs" / "MANIFEST.md"
SELECTOR = REPO / "SELECTOR.md"
CERT = REPO / "data" / "certificates" / "PID_REGRESSION_CONTROLS.json"
CERT_ARMS = REPO / "data" / "certificates" / "PID_REGRESSION_ARMS.json"
CONTROLS_SUITE = REPO / "checkers" / "test_pid_regression_controls.py"
PROTOCOL_DATE = "2026-12-08"      # the date of the protocol brief, not of a run: run dates are read from the clock
CHECKER_VERSION = "1.1.0"
PROTOCOL = "briefs/STREAM2_SELECTOR_PID_PROTOCOL_V2_1_2026_12_08.md"
P_MIN, P_MAX = 5, 199
NOT_RUN = "not_run_before_tag"
INF = 10 ** 9                      # stands for an infinite vanishing order (the form is identically zero)
MINUS = "−"
DELTA = "δ"
SLOTS = ("a1", "a2", "a3", "a4", "a6")
EMPTY_SHA = hashlib.sha256(b"").hexdigest()
WEIGHTS = (2, 4, 6, 8, 12)         # K3 weights: deg a_i <= 2i
T, X, Y, D_SYM = sympy.symbols("t x y delta")


class Refuse(Exception):
    pass


def chk(cond, msg):
    if not cond:
        raise Refuse(msg)


def sha_bytes(b):
    return hashlib.sha256(b).hexdigest()


def sha_file(p):
    return sha_bytes(Path(p).read_bytes())


# ----------------------------------------------------------------------------------------------------------------
# 1. The equation reader
# ----------------------------------------------------------------------------------------------------------------
LABEL_RE = re.compile(r"^X(" + DELTA + r" )?:")
TAG_RE = re.compile(r"^\(\d+\)$")
PARAM_DECL_RE = re.compile(r"^\(" + DELTA + " ∈ Q∗ \\)\\.$")


def split_line(line, tag=None, param_expected=False):
    """(equation field, trailing fields) of one text-layer line. Refuses what surrounds the equation unless it is a
    label `X:` / `Xδ :`, the REGISTERED equation number `tag` (a bracketed number after three spaces could as well be
    a factor: it is accepted only when the entry registers it), the declaration of δ on a line read with a value for
    δ, or one final period."""
    chk(isinstance(line, str), "a line must be a string")
    s = line.strip(" ")
    m = LABEL_RE.match(s)
    if m:
        s = s[m.end():].strip(" ")
    fields = re.split(r" {3,}", s)
    eq, trailing = fields[0], fields[1:]
    for f in trailing:
        if TAG_RE.match(f):
            chk(tag is not None and f == tag, f"a bracketed number {f!r} after the equation that is not the registered "
                                              "equation number of this entry: it could be a factor, refused")
        elif PARAM_DECL_RE.match(f):
            chk(param_expected, "a declaration of the parameter on a line read without a value for it: refused")
        else:
            raise Refuse(f"unreadable text after the equation: {f!r}")
    chk(len(trailing) <= 1, "more than one field after the equation: refused")
    if eq.endswith("."):
        eq = eq[:-1].rstrip(" ")
    chk(eq != "", "no equation on the line")
    return eq, trailing


def tokenize(eq):
    """Tokens (kind, value, spaces before). Kinds: NUM, VAR, PAR, OP, EQ, LP, RP."""
    toks, i, sp = [], 0, 0
    while i < len(eq):
        c = eq[i]
        if c == " ":
            sp += 1
            i += 1
            continue
        chk(sp <= 1 or not toks, "two spaces inside the equation: the layout is not the one the rule was stated for")
        if c in "0123456789":
            j = i
            while j < len(eq) and eq[j] in "0123456789":
                j += 1
            toks.append(("NUM", eq[i:j], sp))
            i = j
        elif c in "txy":
            toks.append(("VAR", c, sp))
            i += 1
        elif c == DELTA:
            toks.append(("PAR", c, sp))
            i += 1
        elif c in ("+", MINUS):
            toks.append(("OP", c, sp))
            i += 1
        elif c == "=":
            toks.append(("EQ", c, sp))
            i += 1
        elif c == "(":
            toks.append(("LP", c, sp))
            i += 1
        elif c == ")":
            toks.append(("RP", c, sp))
            i += 1
        else:
            raise Refuse(f"character {c!r} (U+{ord(c):04X}) is outside the reader's alphabet")
        sp = 0
    return toks


def _exponent(toks, j, after):
    """Rule E at position j, just after a variable (after='VAR') or a closing bracket (after='RP').
    Returns (exponent, next index)."""
    if j >= len(toks) or toks[j][0] != "NUM":
        return 1, j
    kind, val, sp = toks[j]
    chk(len(val) == 1, f"exponent of more than one digit ({val!r}): ambiguous, refused")
    chk(val not in "01", f"exponent {val!r}: never printed, refused")
    if sp == 1:
        chk(after == "VAR", "a digit separated by a space from a closing bracket: ambiguous, refused")
        nxt = toks[j + 1][0] if j + 1 < len(toks) else "END"
        chk(nxt in ("OP", "EQ", "RP", "END"),
            "a digit separated by a space from a variable and followed by another factor: ambiguous, refused")
    return int(val), j + 1


def _parse_term(toks, i, depth, multi):
    prod, prev, n = sympy.Integer(1), None, 0
    while i < len(toks) and toks[i][0] in ("NUM", "VAR", "PAR", "LP"):
        kind, val, sp = toks[i]
        if kind == "NUM":
            chk(prev is None, {"NUM": "two numbers in a row: ambiguous, refused",
                               "EXP": "a number after an exponent: ambiguous, refused"}.get(
                prev, "a number that is neither at the start of a term nor an exponent: refused"))
            chk(len(val) == 1 or multi, f"a number of more than one digit ({val!r}): in the flattened layer it could be "
                                        "a power of a constant (33 for 3^3); refused unless the entry registers "
                                        "`multi_digit_numbers`")
            prod *= sympy.Integer(int(val))
            prev, i = "NUM", i + 1
        elif kind == "VAR":
            e, j = _exponent(toks, i + 1, "VAR")
            prod *= {"t": T, "x": X, "y": Y}[val] ** e
            prev, i = ("EXP" if j > i + 1 else "VAR"), j
        elif kind == "PAR":
            prod *= D_SYM
            prev, i = "PAR", i + 1
            chk(not (i < len(toks) and toks[i][0] == "NUM"), "a number after the parameter: refused")
        else:
            chk(depth == 0, "nested brackets: refused")
            inner, j = _parse_sum(toks, i + 1, depth + 1, multi)
            chk(j < len(toks) and toks[j][0] == "RP", "unbalanced bracket")
            e, j2 = _exponent(toks, j + 1, "RP")
            prod *= inner ** e
            prev, i = ("EXP" if j2 > j + 1 else "RP"), j2
        n += 1
    chk(n > 0, "empty term")
    return prod, i


def _parse_sum(toks, i, depth, multi=False):
    total, sign = sympy.Integer(0), 1
    if i < len(toks) and toks[i][0] == "OP":
        chk(toks[i][1] == MINUS, "a leading '+': refused")
        sign, i = -1, i + 1
    while True:
        term, i = _parse_term(toks, i, depth, multi)
        total += sign * term
        if i < len(toks) and toks[i][0] == "OP":
            sign, i = (1 if toks[i][1] == "+" else -1), i + 1
            continue
        return total, i


def read_equation(line, param=None, tag=None, multi_digit=False):
    """One text-layer line -> the five coefficient tuples (a1, a2, a3, a4, a6), integers, low degree first.
    `param`: the value given to δ; a line that contains δ is refused when it is None.
    `tag`: the registered equation number of the entry, e.g. "(19)"; any other bracketed number after the equation is
    refused. `multi_digit`: the entry registers that its numbers of more than one digit are numbers.
    The reader sees ONE line: an exponent pushed to the line above or a continuation on the line below would be lost
    without a refusal. That is why every printed entry it reads registers its two neighbouring lines as empty
    (`load_refs`), and `verify_source` compares them with the text layer."""
    eq, _ = split_line(line, tag, param is not None)
    toks = tokenize(eq)
    n_eq = [k for k, (kind, _, _) in enumerate(toks) if kind == "EQ"]
    chk(len(n_eq) == 1, "an equation has exactly one '='")
    sides = []
    for part in (toks[:n_eq[0]], toks[n_eq[0] + 1:]):
        chk(part, "empty side")
        val, j = _parse_sum(part, 0, 0, multi_digit)
        if j != len(part):
            raise Refuse(f"unreadable token {part[j][1]!r}")
        sides.append(val)
    expr = sympy.expand(sides[0] - sides[1])
    if expr.has(D_SYM):
        chk(param is not None, "the line contains the parameter δ and no value was given")
        expr = sympy.expand(expr.subs(D_SYM, sympy.Integer(param)))
    poly = Poly(expr, X, Y)
    coeff = {m: c for m, c in poly.terms()}
    shape = {(0, 2), (1, 1), (0, 1), (3, 0), (2, 0), (1, 0), (0, 0)}
    chk(set(coeff) <= shape, "not a Weierstrass equation: unexpected monomial in x, y")
    chk(coeff.get((0, 2)) == 1 and coeff.get((3, 0)) == -1, "not a Weierstrass equation: y^2 and x^3 must have coefficient 1")
    out = []
    for mono, sgn in (((1, 1), 1), ((2, 0), -1), ((0, 1), 1), ((1, 0), -1), ((0, 0), -1)):
        c = Poly(sgn * coeff.get(mono, 0), T)
        chk(all(k.is_Integer for k in c.all_coeffs()), "coefficients must be integers")
        cs = [int(k) for k in reversed(c.all_coeffs())]
        while cs and cs[-1] == 0:
            cs.pop()
        out.append(tuple(cs))
    return tuple(out)


# ----------------------------------------------------------------------------------------------------------------
# 2. Polynomials, signature, good primes
# ----------------------------------------------------------------------------------------------------------------
def to_poly(c, p=None):
    e = sum(sympy.Integer(k) * T ** i for i, k in enumerate(c))
    return Poly(e, T, modulus=p) if p else Poly(e, T, domain=QQ)


def pretty(c):
    return str(sympy.factor(sum(sympy.Integer(k) * T ** i for i, k in enumerate(c))))


def check_weights(a):
    for name, c, w in zip(SLOTS, a, WEIGHTS):
        chk(len(c) - 1 <= w, f"{name} has degree {len(c) - 1} > {w}: not the K3 weights")


def invariants(a, p=None):
    a1, a2, a3, a4, a6 = [to_poly(c, p) for c in a]
    b2 = a1 * a1 + 4 * a2
    b4 = 2 * a4 + a1 * a3
    b6 = a3 * a3 + 4 * a6
    b8 = a1 * a1 * a6 + 4 * a2 * a6 - a1 * a3 * a4 + a2 * a3 * a3 - a4 * a4
    c4 = b2 * b2 - 24 * b4
    c6 = -b2 ** 3 + 36 * b2 * b4 - 216 * b6
    disc = -b2 * b2 * b8 - 8 * b4 ** 3 - 27 * b6 * b6 + 9 * b2 * b4 * b6
    return c4, c6, disc


def _val(c, f):
    if c.is_zero:
        return INF
    v = 0
    while True:
        q, r = c.div(f)
        if not r.is_zero:
            return v
        c, v = q, v + 1


def signature(a, p=None):
    """Sorted tuple of (ord c4, ord c6, ord Delta) over the geometric points of P^1 where Delta vanishes, with the K3
    weights at infinity. None when Delta is identically zero. p = None: over Q-bar; else over the closure of F_p."""
    check_weights(a)
    c4, c6, disc = invariants(a, p)
    if disc.is_zero:
        return None
    sig = []
    for f, e in disc.factor_list()[1]:
        if f.degree() > 0:
            sig += [(_val(c4, f), _val(c6, f), e)] * f.degree()
    oi = 24 - disc.degree()
    if oi > 0:
        sig.append((INF if c4.is_zero else 8 - c4.degree(), INF if c6.is_zero else 12 - c6.degree(), oi))
    return tuple(sorted(sig))


def is_minimal(sig):
    return all(not (o4 >= 4 and o6 >= 6 and od >= 12) for o4, o6, od in sig)


def sig_json(sig):
    return None if sig is None else [["inf" if v == INF else v for v in s] for s in sig]


def sig_from_json(js):
    return tuple(sorted(tuple(INF if v == "inf" else int(v) for v in s) for s in js))


def primes_in_range(lo=P_MIN, hi=P_MAX):
    return [p for p in range(lo, hi + 1) if p > 1 and all(p % q for q in range(2, isqrt(p) + 1))]


def good_primes(a, primes=None):
    """(signature over Q-bar, good primes, excluded primes) for one model."""
    sig0 = signature(a)
    chk(sig0 is not None, "Delta is identically zero")
    chk(is_minimal(sig0), "the model is not minimal over Q")
    good, bad = [], []
    for p in (primes if primes is not None else primes_in_range()):
        (good if signature(a, p) == sig0 else bad).append(p)
    return sig0, good, bad


# ----------------------------------------------------------------------------------------------------------------
# 3. The counter
# ----------------------------------------------------------------------------------------------------------------
def legendre_table(p):
    chi = [-1] * p
    chi[0] = 0
    for x in range(1, p):
        chi[(x * x) % p] = 1
    return chi


def _eval(c, v, p):
    r = 0
    for k in reversed(c):
        r = (r * v + k) % p
    return r


def _fibre_values(a, p, drop_infinity=False):
    """The (a1, a2, a3, a4, a6) of every fibre above P^1(F_p): t = 0..p-1, then infinity."""
    out = [tuple(_eval(c, v, p) for c in a) for v in range(p)]
    if not drop_infinity:
        out.append(tuple((c[w] % p if len(c) > w else 0) for c, w in zip(a, WEIGHTS)))
    return out


def S_p(a, p, drop_infinity=False):
    """S_p = N_W(p) - (p+1)^2 as a character sum. `drop_infinity` exists for the controls only (a mutated counter)."""
    chi = legendre_table(p)
    tot = 0
    for a1, a2, a3, a4, a6 in _fibre_values(a, p, drop_infinity):
        b2 = (a1 * a1 + 4 * a2) % p
        b4x2 = (2 * (2 * a4 + a1 * a3)) % p
        b6 = (a3 * a3 + 4 * a6) % p
        tot += sum(chi[(((4 * x + b2) * x + b4x2) * x + b6) % p] for x in range(p))
    return tot


def N_W_bruteforce(a, p):
    """Number of F_p-points of the projective Weierstrass model above P^1(F_p), by enumeration of (x, y) on every
    fibre plus the point at infinity of each fibre. Shares only `_fibre_values` with `S_p`."""
    n = 0
    for a1, a2, a3, a4, a6 in _fibre_values(a, p):
        n += 1
        for x in range(p):
            rhs = (((x + a2) * x + a4) * x + a6) % p
            lin = (a1 * x + a3) % p
            n += sum(1 for y in range(p) if (y * y + lin * y - rhs) % p == 0)
    return n


def quadratic_twist(a, d):
    """Quadratic twist by the constant d: y^2 = x^3 + d (b2/4) x^2 + d^2 (b4/2) x + d^3 (b6/4)."""
    a1, a2, a3, a4, a6 = [Poly(sum(sympy.Integer(k) * T ** i for i, k in enumerate(c)), T, domain=ZZ) for c in a]
    out = [()]
    for poly, den, mul in ((a1 * a1 + 4 * a2, 4, d), (None, 1, 0), (2 * a4 + a1 * a3, 2, d * d),
                           (a3 * a3 + 4 * a6, 4, d ** 3)):
        if poly is None:
            out.append(())
            continue
        cs = [int(k) for k in reversed(poly.all_coeffs())]
        chk(all(k % den == 0 for k in cs), "the twist is not integral in this form")
        cs = [mul * k // den for k in cs]
        while cs and cs[-1] == 0:
            cs.pop()
        out.append(tuple(cs))
    return tuple(out)


def scale_slot(a, slot, factor):
    i = SLOTS.index(slot)
    return tuple(tuple(factor * k for k in c) if j == i else c for j, c in enumerate(a))


# ----------------------------------------------------------------------------------------------------------------
# 4. Character tables from CM elliptic curves
# ----------------------------------------------------------------------------------------------------------------
SIDES = {3: {"field": "Q(sqrt(-3))", "d_K": -3, "m": 3, "calibration": (7, 13)},
         4: {"field": "Q(i)", "d_K": -4, "m": 4, "calibration": (5, 13)}}
LABELS = {3: [f"({a},{b})" for a in range(3) for b in range(3)], 4: ["e=1", "e=2", "e=3", "e=6"]}


def is_split(p, side):
    return p % SIDES[side]["m"] == 1


def curve_trace(A, B, p):
    """a_p of y^2 = x^3 + A x + B, as minus a character sum."""
    chi = legendre_table(p)
    return -sum(chi[(x * x * x + A * x + B) % p] for x in range(p))


def character_table(side, primes, base_constant=16):
    """{label: {p: coefficient}} at the split primes of `primes`. See the module docstring, point 4.
    `base_constant` is 16 (the curve y^2 = x^3 + 16); another value is used by the controls only."""
    sp = [p for p in primes if is_split(p, side)]
    if side == 3:
        return {f"({a},{b})": {p: curve_trace(0, base_constant * 2 ** a * 3 ** b, p) ** 2 - 2 * p for p in sp}
                for a in range(3) for b in range(3)}
    base = {p: curve_trace(-1, 0, p) ** 2 - 2 * p for p in sp}
    return {f"e={e}": {p: legendre_table(p)[e % p] * base[p] for p in sp} for e in (1, 2, 3, 6)}


# ----------------------------------------------------------------------------------------------------------------
# 5-8. Gate G0, rules RA and RB, record RC
# ----------------------------------------------------------------------------------------------------------------
# Registered floors (protocol section 4, repair R3). A rule that holds at every prime it saw is "pass" only if it saw
# enough of them; below the floor the outcome is "inconclusive", never "pass". The floor is stated as a tolerance on
# the split primes of the range that the prime filter may remove: TOLERANCE of them at most. Nothing about the arm
# models entered this choice (see the protocol brief, section 4, for the three reasons, all computed on non-candidates
# or without any surface).
TOLERANCE = 5
N_SPLIT_RANGE = {s: sum(1 for p in primes_in_range() if is_split(p, s)) for s in SIDES}
RA_FLOOR = {s: N_SPLIT_RANGE[s] - TOLERANCE for s in SIDES}
RB_FLOOR = {s: N_SPLIT_RANGE[s] - len(SIDES[s]["calibration"]) - TOLERANCE for s in SIDES}


def is_rational_square(fr):
    fr = Fraction(fr)
    return fr > 0 and isqrt(fr.numerator) ** 2 == fr.numerator and isqrt(fr.denominator) ** 2 == fr.denominator


def gate_G0(a, registered_coefficients, registered_signature, slot, required_ratio=None):
    """EQUALITY with the registered equation, except in one slot where the two coefficients must be proportional.
    `required_ratio` given (arm code: 1 for the line that is read, the registered factor for its built twist): the
    ratio must be exactly that number. `required_ratio` None (the registered refusal N4', and the controls): the ratio
    must be a non-zero rational square. Returns a dict; never raises on a mere mismatch."""
    reasons, ratio = [], None
    try:
        check_weights(a)
        sig = signature(a)
    except Refuse as e:
        return {"pass": False, "ratio": None, "signature": None, "reasons": [str(e)]}
    if sig is None:
        return {"pass": False, "ratio": None, "signature": None, "reasons": ["Delta is identically zero"]}
    if sig != sig_from_json(registered_signature):
        reasons.append("signature differs from the registered one")
    if not is_minimal(sig):
        reasons.append("not minimal")
    for name, c in zip(SLOTS, a):
        reg = tuple(registered_coefficients[name])
        if name != slot:
            if c != reg:
                reasons.append(f"{name} differs from the registered coefficient")
            continue
        if not reg or not c or len(reg) != len(c):
            reasons.append(f"{name} is not a multiple of the registered coefficient")
            continue
        ratio = Fraction(c[-1], reg[-1])
        if any(Fraction(k) != ratio * r for k, r in zip(c, reg)):
            reasons.append(f"{name} is not a multiple of the registered coefficient")
        elif required_ratio is not None:
            if ratio != Fraction(required_ratio):
                reasons.append(f"the ratio {ratio} in {name} is not the registered {Fraction(required_ratio)}")
        elif not is_rational_square(ratio):
            reasons.append(f"the ratio {ratio} in {name} is not a non-zero rational square")
    return {"pass": not reasons, "ratio": None if ratio is None else str(ratio), "signature": sig_json(sig),
            "reasons": reasons}


def rule_RA(tp, side):
    """tp: {p: t_p} at good primes. At each split prime, (2p - t_p)/m must be n^2, n >= 1.
    status: 'fail' as soon as one split prime fails; else 'pass' when at least RA_FLOOR[side] split primes were seen;
    else 'inconclusive' (no split prime at all included)."""
    m = SIDES[side]["m"]
    sp = sorted(p for p in tp if is_split(p, side))
    n = {}
    for p in sp:
        q, r = divmod(2 * p - tp[p], m)
        n[p] = isqrt(q) if (r == 0 and q > 0 and isqrt(q) ** 2 == q) else None
    ok = [p for p in sp if n[p] is not None]
    status = "fail" if len(ok) != len(sp) else ("pass" if len(sp) >= RA_FLOOR[side] else "inconclusive")
    return {"status": status, "pass": status == "pass", "n_split": len(sp), "n_pass": len(ok), "floor": RA_FLOOR[side],
            "first_fail": next((p for p in sp if n[p] is None), None), "pass_primes": ok, "n_p": n}


def record_RC(ra):
    """g = gcd of the n_p; None when RA does not pass (g is then undefined). A record, not a rule."""
    if not ra["pass"]:
        return None
    g = 0
    for v in ra["n_p"].values():
        g = gcd(g, v)
    return g


def rule_RB(tp, side, table):
    """As registered: calibrate on the calibration primes of the side, then predict every other split good prime.
    status: 'inconclusive' when a calibration prime is not good for the model (the rule cannot be evaluated); 'fail'
    when the calibration designates no label or several, or a predicted prime differs; else 'pass' when at least
    RB_FLOOR[side] primes were predicted; else 'inconclusive'."""
    cal = tuple(SIDES[side]["calibration"])
    sp = sorted(p for p in tp if is_split(p, side))
    out = {"status": None, "pass": False, "calibration_primes": list(cal), "matching_at_calibration": [],
           "designated": None, "n_predicted": 0, "floor": RB_FLOOR[side], "mismatch_primes": []}
    if any(p not in tp for p in cal):
        return dict(out, status="inconclusive", note="a calibration prime is not good for this model")
    chk(all(p in table[lab] for lab in LABELS[side] for p in set(cal) | set(sp)),
        "the character table has no value at a split prime of this run: the table and the rule do not use the same primes")
    match = [lab for lab in LABELS[side] if all(table[lab][p] == tp[p] for p in cal)]
    if len(match) != 1:
        return dict(out, status="fail", matching_at_calibration=match)
    others = [p for p in sp if p not in cal]
    mism = [p for p in others if table[match[0]][p] != tp[p]]
    status = "fail" if mism else ("pass" if len(others) >= RB_FLOOR[side] else "inconclusive")
    return dict(out, status=status, **{"pass": status == "pass"}, matching_at_calibration=match, designated=match[0],
                n_predicted=len(others), mismatch_primes=mism)


def retired_RC_arm_form(g0, g1):
    """The rule v2 registered for the arms and v2.1 RETIRES: 'g = 1 for at least one of the two twists'.
    Kept only to show, on non-candidates, that it cannot fail once RB has passed (review F1)."""
    return 1 in (g0, g1)


def evaluate(S, mw_trace, side, table, without_mw=False):
    """RA, RB and the record g for one model on one side. Inert zeros are reported without weight."""
    chk(isinstance(mw_trace, int) and not isinstance(mw_trace, bool),
        "no registered Mordell-Weil trace for this surface: refused")
    tp = {p: s - (0 if without_mw else mw_trace) * p for p, s in S.items()}
    ra = rule_RA(tp, side)
    rb = rule_RB(tp, side, table)
    inert = [p for p in tp if not is_split(p, side)]
    return {"side": SIDES[side]["field"], "RA": {k: v for k, v in ra.items() if k != "n_p"},
            "n_p": {str(p): v for p, v in ra["n_p"].items()} if ra["pass"] else None, "RB": rb, "g": record_RC(ra),
            "inert": {"n": len(inert), "zero": sum(1 for p in inert if tp[p] == 0),
                      "note": "computed as a check of the code, without weight (identity of symmetry on some models)"}}


# ----------------------------------------------------------------------------------------------------------------
# The refs file
# ----------------------------------------------------------------------------------------------------------------
def _walk_lines(node, found):
    if isinstance(node, dict):
        if "line" in node and "sha256" in node and isinstance(node["line"], int):
            found.append(node)
        for v in node.values():
            _walk_lines(v, found)
    elif isinstance(node, list):
        for v in node:
            _walk_lines(v, found)


def manifest_sha(manifest, name):
    for row in Path(manifest).read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in row.split("|")]
        if len(cells) > 2 and cells[1] == name:
            return cells[2]
    return None


def load_refs(path=REFS_FILE, manifest=MANIFEST):
    """The refs file, after two integrity checks: its sha256 is the one of refs/MANIFEST.md (skipped only when
    manifest is None, which the controls use on sandbox copies), and every stored line has the sha256 stored with it."""
    raw = Path(path).read_bytes()
    if manifest is not None:
        want = manifest_sha(manifest, Path(path).name)
        chk(want is not None, f"{Path(path).name} has no row in the manifest")
        chk(want == sha_bytes(raw), f"{Path(path).name}: sha256 differs from the manifest row")
    doc = json.loads(raw.decode("utf-8"))
    found = []
    _walk_lines(doc, found)
    chk(found, "no stored line in the refs file")
    for rec in found:
        if "text" in rec:
            chk(sha_bytes(rec["text"].encode("utf-8")) == rec["sha256"],
                f"stored line {rec['line']}: the text does not have the stored sha256 (tampered or mistyped)")
    for name, e in list(doc["transcribed_from_image"].items()) + [
            (k, v) for k, v in doc["derived"].items() if isinstance(v, dict)]:
        if "d" in e:
            chk(f"{MINUS}{abs(e['d']['value'])}" in e["d"]["line"]["text"],
                f"{name}: the registered d is not on the cited line")
    for name, e in doc["printed"].items():
        if "d" in e:
            chk(f"{MINUS}{abs(e['d']['value'])}" in e["d"]["line"]["text"],
                f"{name}: the registered d is not on the cited line")
    check_records(doc)
    return doc


RECORD_KEYS = ("arm", "entry", "side", "slot", "twist_factor", "twist_reading", "T_gram", "registered_coefficients",
               "registered_signature", "calibration_primes", "mw_trace")


def check_records(doc):
    """The registered records against the constants of this file, so that a typed constant cannot silently replace a
    registered value (repair R9), and the layout assumptions of the reader (repair R8). Reads no equation."""
    rp = doc["registered_pairs"]
    chk(rp.get("floors", {}).get("max_split_primes_lost") == TOLERANCE,
        "the registered floor (max_split_primes_lost) differs from the checker's TOLERANCE")
    for block in ("arms", "stand_ins"):
        for name, spec in rp[block].items():
            missing = [k for k in RECORD_KEYS if k not in spec]
            chk(not missing, f"{name}: the record has no field {', '.join(missing)}")
            chk(spec.get("side") in SIDES, f"{name}: unknown side")
            chk(list(spec.get("calibration_primes", [])) == list(SIDES[spec["side"]]["calibration"]),
                f"{name}: the registered calibration primes differ from the checker's")
            chk(isinstance(spec.get("mw_trace"), int) and not isinstance(spec.get("mw_trace"), bool),
                f"{name}: no registered Mordell-Weil trace")
            chk(spec.get("slot") in SLOTS and isinstance(spec.get("twist_factor"), int), f"{name}: slot or twist factor")
            if "family_entry" in spec:
                chk(isinstance(spec.get("refused_twist", {}).get("delta"), int),
                    f"{name}: a family line is registered without its refused parameter")
            else:
                na = spec.get("not_applicable", {})
                chk(all(isinstance(na.get(k), str) and na[k] for k in ARM_CONTROLS),
                    f"{name}: no family line, and no stated reason why {' and '.join(ARM_CONTROLS)} are NOT APPLICABLE")
    for name, e in doc["printed"].items():
        if e.get("role") in ("control", "arm"):
            nb = {r.get("line"): r.get("sha256") for r in e.get("neighbours", [])}
            n = e["equation_line"]
            chk(nb.get(n - 1) == EMPTY_SHA and nb.get(n + 1) == EMPTY_SHA,
                f"{name}: the lines above and below the equation line are not registered as empty (the reader sees one "
                "line only)")


def verify_source(doc, r2_root):
    """Compares every stored line, and the sha256 of every source file, with the files under the R2 root.
    Returns the list of differences (empty = verbatim)."""
    r2_root, problems, cache = Path(r2_root), [], {}
    for key, s in doc["sources"].items():
        for kind in ("txt", "pdf"):
            f = r2_root / s[kind]
            if not f.exists():
                problems.append(f"{key}: {f} is missing")
            elif sha_file(f) != s[f"{kind}_sha256"]:
                problems.append(f"{key}: sha256 of {s[kind]} differs")
        if (r2_root / s["txt"]).exists():
            cache[key] = (r2_root / s["txt"]).read_bytes().decode("utf-8").split("\n")
    for key, img in doc["page_images"].items():
        f = r2_root / img["file"]
        if not f.exists() or sha_file(f) != img["sha256"]:
            problems.append(f"page image {key}: missing or sha256 differs")

    found = []
    _walk_lines({k: doc[k] for k in ("printed", "printed_statements", "hash_only", "printed_tables",
                                     "transcribed_from_image", "derived")}, found)
    for node in found:
        src = node.get("source")
        if src not in cache:
            problems.append(f"line {node['line']}: source {src!r} not available")
            continue
        if not 1 <= node["line"] <= len(cache[src]):
            problems.append(f"{src} l. {node['line']}: no such line in the file")
            continue
        t = cache[src][node["line"] - 1]
        if sha_bytes(t.encode("utf-8")) != node["sha256"]:
            problems.append(f"{src} l. {node['line']}: sha256 differs from the file")
        if "text" in node and node["text"] != t:
            problems.append(f"{src} l. {node['line']}: text differs from the file")
        if "text_prefix" in node and not t.startswith(node["text_prefix"]):
            problems.append(f"{src} l. {node['line']}: stored prefix is not a prefix of the file line")
    return problems


def read_table(tbl):
    """S05 Table 1 as stored: {level: {p: a_p}}. Split on white space; a row of another length is refused."""
    head = tbl["header"]["text"].replace("\x0c", " ").split()
    chk(head[0] == "N" and all(h.isdigit() for h in head[1:]), "unreadable table header")
    primes = [int(h) for h in head[1:]]
    chk(primes == [p for p in primes_in_range(2, primes[-1])], "the header is not the list of the first primes")
    out = {}
    for level, rec in tbl["rows"].items():
        cells = rec["text"].split()
        chk(len(cells) == len(primes) + 1, f"row {level}: {len(cells)} cells for {len(primes)} primes")
        chk(all(re.fullmatch(r"-?\d+", c) for c in cells), f"row {level}: a cell is not an integer")
        chk(cells[0] == level, f"row {level}: the first cell is {cells[0]}")
        out[int(level)] = {p: int(c) for p, c in zip(primes, cells[1:])}
    return out


# ----------------------------------------------------------------------------------------------------------------
# The arm gate
# ----------------------------------------------------------------------------------------------------------------
class GateDecision:
    """What `arm_gate` decided, and on what: the file it read (resolved path, sha256 of its bytes), the tag and the
    commit the tag resolves to, the root the stored lines were compared with. It is a RECORD. Nothing that reads an arm
    entry trusts it: `gate_recheck` recomputes the decision on this repository's own SELECTOR.md (repair R2)."""

    def __init__(self, allowed, reasons, markers=(), selector_path=None, selector_sha256=None, tag=None,
                 tag_commit=None, tagger=None, r2_root=None, git=None):
        self.allowed, self.reasons, self.markers = bool(allowed), list(reasons), list(markers)
        self.selector_path, self.selector_sha256 = selector_path, selector_sha256
        self.tag, self.tag_commit, self.tagger, self.r2_root, self.git = tag, tag_commit, tagger, r2_root, git

    def as_dict(self):
        return {"allowed": self.allowed, "reasons": self.reasons, "draft_markers_found": self.markers,
                "selector_file": None if self.selector_path is None else Path(self.selector_path).name,
                "selector_sha256": self.selector_sha256, "tag": self.tag, "tag_commit": self.tag_commit}


# How a SELECTOR.md says that it is NOT frozen. The first six are the wordings of the file read on 2026-12-08 (commit
# d6244ab), widened after the code review (R7: case, punctuation, line wraps); the last two are its footer field
# "reading of this text N" and its "Still open:" item. Each is enough to refuse. The list is FINITE: a draft worded
# in a way that none of these sees, in a file that also carries the three positive statements below, would not be
# refused by wording. What then still refuses is the tag: the freeze is T0's annotated tag on the file he read.
_TITLE = lambda t: t.split("\n", 1)[0]                                      # noqa: E731
_FLAT = lambda t: re.sub(r"\s+", " ", t)                                   # noqa: E731
DRAFT_MARKERS = [
    ("title_not_frozen", lambda t: re.search(r"\bNOT\b|\bYET\b|\bDRAFT\b", _TITLE(t), re.I)),
    ("status_line_draft", lambda t: re.search(r"^\W*\*\*Status:?\*\*:?\s*draft\b", t, re.I | re.M)),
    ("not_frozen", lambda t: re.search(r"\bnot\s+(yet\s+)?frozen\b", _FLAT(t), re.I)),
    ("no_tag", lambda t: re.search(r"\bno\s+tag\b", _FLAT(t), re.I)),
    ("stays_a_draft", lambda t: re.search(r"\b(stays|remains|is\s+still|still)\s+(a\s+)?draft\b", _FLAT(t), re.I)),
    ("freeze_N", lambda t: re.search(r"\bfreeze\s*:?\s*N\b", _FLAT(t))),
    ("reading_of_this_text_N", lambda t: re.search(r"\breading of this text\s*:?\s*N\b", _FLAT(t))),
    ("still_open_item", lambda t: re.search(r"^\W*\*\*Still open:?\*\*", t, re.I | re.M)),
]
# What a frozen SELECTOR.md must say, positively: its title says FROZEN, and its last paragraph (the provenance
# footer) carries T0's review with both fields at Y.
FROZEN_REQUIRED = [
    ("the title does not say FROZEN", lambda t: re.search(r"\bFROZEN\b", _TITLE(t))),
    ("the footer does not state 'Reviewed-by: T0 Y'", lambda t: re.search(r"Reviewed-by: T0 Y\b", _footer(t))),
    ("the footer does not state 'reading of this text Y'", lambda t: re.search(r"\breading of this text Y\b", _footer(t))),
    ("the footer does not state 'freeze Y'", lambda t: re.search(r"\bfreeze Y\b", _footer(t))),
]
# The name a freeze tag must have (a release tag set for another purpose must not open the gate), proposed to T0 in
# the protocol brief, section 7. The tag must be ANNOTATED and resolve to a commit.
TAG_NAME_RE = re.compile(r"selector-freeze-\d{4}-\d{2}-\d{2}")


def _footer(text):
    """The last paragraph of the file (the lines after its last blank line), white space collapsed."""
    paras = [p for p in re.split(r"\n\s*\n", text.strip("\n")) if p.strip()]
    return _FLAT(paras[-1]) if paras else ""


def selector_draft_markers(text):
    return [name for name, found in DRAFT_MARKERS if found(text)]


def _git(repo, *args):
    """git in `repo`, with every GIT_* variable removed from the environment (GIT_DIR pointing elsewhere must not
    answer for this repository). A hostile `git` first on PATH is NOT defended against: the binary used is recorded."""
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    return subprocess.run(["git", "-C", str(repo), *args], capture_output=True, env=env)


def arm_gate(arms_requested, selector_path=SELECTOR, tag=None, repo=None, source_problems=None, r2_root=None):
    """Decides whether the arm mode may run. ALL of these are needed:
    (1) `--arms` was given;
    (2) SELECTOR.md is a regular file at the top level of `repo`, carries none of DRAFT_MARKERS and satisfies every
        line of FROZEN_REQUIRED;
    (3) `tag` has the form selector-freeze-YYYY-MM-DD, is an ANNOTATED git tag of `repo`, resolves to a commit, and
        SELECTOR.md in that commit is byte-identical to the file on disk;
    (4) the stored lines were compared with the text layers (`--verify-source`) and are verbatim: `source_problems`
        is the empty list (None = not compared).
    Fail closed: a frozen file or a tag worded in another way is refused until this function is changed in a reviewed
    commit. The parameters exist so that the function can be exercised on sandbox repositories; a decision obtained
    there opens nothing here (`gate_recheck`)."""
    reasons, markers = [], []
    if arms_requested is not True:
        reasons.append("--arms was not given")
    if source_problems is None:
        reasons.append("the stored lines were not compared with the source text layers (--verify-source)")
    elif not isinstance(source_problems, list) or source_problems:
        reasons.append(f"{len(list(source_problems)) if hasattr(source_problems, '__len__') else 'some'} stored line(s) "
                       "differ from the source text layers")
    p = Path(selector_path)
    rec = {"tag": tag, "r2_root": None if r2_root is None else str(r2_root), "git": shutil.which("git")}
    if not p.exists() or p.is_symlink() or not p.is_file():
        reasons.append(f"{p.name} not found, or not a regular file")
        return GateDecision(False, reasons, **rec)
    raw = p.read_bytes()
    rec.update(selector_path=str(p.resolve()), selector_sha256=sha_bytes(raw))
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        reasons.append(f"{p.name} is not UTF-8")
        return GateDecision(False, reasons, **rec)
    markers = selector_draft_markers(text)
    if markers:
        reasons.append(f"{p.name} declares itself a draft ({len(markers)} marker(s): {', '.join(markers)})")
    for why, found in FROZEN_REQUIRED:
        if not found(text):
            reasons.append(f"{p.name}: {why}")
    if tag is None:
        reasons.append("no --selector-tag: the freeze is T0's git tag on SELECTOR.md")
        return GateDecision(False, reasons, markers, **rec)
    repo = Path(repo) if repo is not None else p.parent
    if not (isinstance(tag, str) and TAG_NAME_RE.fullmatch(tag)):
        reasons.append(f"tag {tag!r} does not have the form selector-freeze-YYYY-MM-DD")
        return GateDecision(False, reasons, markers, **rec)
    try:
        top = _git(repo, "rev-parse", "--show-toplevel")
        if top.returncode != 0 or Path(top.stdout.decode().strip()).resolve() != repo.resolve() \
                or p.resolve().parent != repo.resolve():
            reasons.append(f"{p.name} is not at the top level of the git repository {repo.name}")
            return GateDecision(False, reasons, markers, **rec)
        kind = _git(repo, "cat-file", "-t", f"refs/tags/{tag}")
        if kind.returncode != 0:
            reasons.append(f"git tag {tag!r} does not exist")
        elif kind.stdout.strip() != b"tag":
            reasons.append(f"git tag {tag!r} is not an annotated tag")
        else:
            commit = _git(repo, "rev-parse", "-q", "--verify", f"refs/tags/{tag}^{{commit}}")
            if commit.returncode != 0:
                reasons.append(f"git tag {tag!r} does not resolve to a commit")
            else:
                rec["tag_commit"] = commit.stdout.decode().strip()
                who = _git(repo, "for-each-ref", "--format=%(taggername) %(taggeremail) %(taggerdate:iso-strict)",
                           f"refs/tags/{tag}")
                rec["tagger"] = who.stdout.decode("utf-8", "replace").strip() if who.returncode == 0 else None
                at_tag = _git(repo, "show", f"{rec['tag_commit']}:{p.name}")
                if at_tag.returncode != 0 or at_tag.stdout != raw:
                    reasons.append(f"{p.name} at tag {tag!r} is not the file on disk")
    except OSError as e:
        reasons.append(f"git not available: {e}")
    return GateDecision(not reasons, reasons, markers, **rec)


def gate_recheck(doc, gate):
    """(ok, why). Never trusts the object it is given: recomputes the whole decision on THIS repository's SELECTOR.md
    (the module constants SELECTOR and REPO), with the tag and the source root the object names, and requires the
    same file bytes and the same tag commit. A decision obtained on another repository, a forged object and a
    decision made before SELECTOR.md changed are all refused (repair R2)."""
    if not isinstance(gate, GateDecision) or gate.allowed is not True:
        return False, "; ".join(getattr(gate, "reasons", None) or ["no gate decision"])
    if gate.r2_root is None:
        return False, "the gate decision names no source root"
    fresh = arm_gate(True, SELECTOR, gate.tag, REPO, verify_source(doc, gate.r2_root), gate.r2_root)
    if not fresh.allowed:
        return False, "recomputed on this repository: " + "; ".join(fresh.reasons)
    if (fresh.selector_path, fresh.selector_sha256, fresh.tag_commit) != (
            gate.selector_path, gate.selector_sha256, gate.tag_commit):
        return False, "the gate decision was not made on this repository's SELECTOR.md at this tag"
    return True, ""


def find_entry(doc, name):
    for block in ("printed", "transcribed_from_image", "derived"):
        if name in doc[block] and isinstance(doc[block][name], dict):
            return block, doc[block][name]
    raise Refuse(f"no entry {name!r} in the refs file")


def model_from_entry(doc, name, gate=None, param=None):
    """The coefficients of one registered equation. An entry of role 'arm' is REFUSED unless `gate_recheck` accepts
    `gate`: this is what keeps the arm lines unparsed before the tag."""
    block, e = find_entry(doc, name)
    if e.get("role") == "arm":
        ok, why = gate_recheck(doc, gate)
        chk(ok, f"{name} is an arm equation: not parsed before the tag ({why})")
    if "operation" in e:
        op = e["operation"]
        base = model_from_entry(doc, op["of"], gate)
        if "quadratic_twist" in op:
            return quadratic_twist(base, op["quadratic_twist"])
        return scale_slot(base, op["scale"]["slot"], op["scale"]["factor"])
    if block == "printed":
        chk(e.get("role") != "control_refusal", f"{name} is registered as a line the reader must refuse")
        text = next(rec["text"] for rec in e["lines"] if rec["line"] == e["equation_line"])
    else:
        text = e["text"]
    return read_equation(text, param, e.get("equation_number"), bool(e.get("multi_digit_numbers")))


# ----------------------------------------------------------------------------------------------------------------
# Two records (model, registered twist) run together: the code the arms will run. Before the tag it runs on
# stand-ins only, through `run_standins`, which takes no gate and refuses every entry of role 'arm'.
# ----------------------------------------------------------------------------------------------------------------
ARM_CONTROLS = ("family_line_reread", "refused_twist")
PASSED, FAILED, INCONCLUSIVE = "passed", "failed", "inconclusive"
EXIT_PASSED, EXIT_FAILED, EXIT_REFUSED, EXIT_GATE, EXIT_INCONCLUSIVE = 0, 1, 2, 3, 4


def _worst(statuses):
    return "fail" if "fail" in statuses else ("inconclusive" if "inconclusive" in statuses else "pass")


def run_pair(doc, spec, key, gate=None, primes=None, tables=None):
    """G0, the two registered arm-level controls, counts, RA, RB and the record g for the model named by
    spec['entry'] and its registered twist. `gate` goes to model_from_entry, which refuses an arm entry without it."""
    side, slot, factor = spec["side"], spec["slot"], spec["twist_factor"]
    m0 = model_from_entry(doc, spec["entry"], gate)
    m1 = scale_slot(m0, slot, factor)
    reg = (spec["registered_coefficients"], spec["registered_signature"], slot)
    g0 = [gate_G0(m0, *reg, required_ratio=1), gate_G0(m1, *reg, required_ratio=factor)]
    out = {"arm": spec["arm"], "side": SIDES[side]["field"], "twist": spec["twist_reading"],
           "G0": {"0": dict(g0[0], note="the line as read: the ratio must be 1"),
                  "1": dict(g0[1], note="forced once '0' passes: the twist is built from the read equation")},
           "equation": {name: pretty(c) for name, c in zip(SLOTS, m0)}}
    if "family_entry" in spec:
        fam = model_from_entry(doc, spec["family_entry"], gate, param=factor)
        out["family_line_reread"] = {"expected": "the printed family line, read with the registered parameter, is the "
                                                 "built twist", "equal_to_built_twist": fam == m1, "conform": fam == m1,
                                     "note": "a re-reading of the printed family line, not a new test"}
        delta = spec["refused_twist"]["delta"]
        g_bad = gate_G0(model_from_entry(doc, spec["family_entry"], gate, param=delta), *reg)
        out["refused_twist"] = {"delta": delta, "expected": "G0 refuses it, by its square clause and by nothing else",
                                "G0": g_bad, "conform": (not g_bad["pass"]) and len(g_bad["reasons"]) == 1
                                and "not a non-zero rational square" in g_bad["reasons"][0]}
    else:
        for k in ARM_CONTROLS:
            out[k] = {"NOT APPLICABLE": spec["not_applicable"][k]}
    if not all(g["pass"] for g in g0):
        out["verdicts"] = {"G0": "fail", "RA": None, "RB": None}
        out["counted"] = False
        return out
    if primes is None:
        sig0 = [signature(m) for m in (m0, m1)]
        primes = [p for p in primes_in_range() if all(signature(m, p) == s for m, s in zip((m0, m1), sig0))]
    out["primes"] = primes
    tables = tables or {side: character_table(side, primes)}
    res = []
    for tw, m in enumerate((m0, m1)):
        S = {p: S_p(m, p) for p in primes}
        ev = evaluate(S, spec["mw_trace"], side, tables[side])
        ev.update({"pair_key": f"{key}/{tw}", "S_p": {str(p): v for p, v in S.items()}})
        res.append(ev)
    out["counted"] = True
    out["models"] = {"0": res[0], "1": res[1]}
    out["verdicts"] = {"G0": "pass", "RA": _worst([r["RA"]["status"] for r in res]),
                       "RB": _worst([r["RB"]["status"] for r in res])}
    out["record_RC"] = {"g": [r["g"] for r in res],
                        "reading": "S08 Observation 18, per model: N divides g, under H0-H3 of the protocol. A record."}
    return out


def arm_verdict(r, controls_conform=True):
    """The verdict of the protocol, section 4, for one record: (verdict, reasons).
    passed: G0, RA and RB pass on the model and on its registered twist, the floors are met, and every control is
    conform. failed: a rule fails, controls conform. inconclusive: a control is not conform (those of section 5, or
    one of the two arm-level controls), or no rule fails and a floor is not met. RC does not enter."""
    if not controls_conform:
        return INCONCLUSIVE, ["a control of section 5 is not conform"]
    bad = [k for k in ARM_CONTROLS if r[k].get("conform") is False]
    if bad:
        return INCONCLUSIVE, [f"arm-level control not conform: {k}" for k in bad]
    v = r["verdicts"]
    failed = [k for k in ("G0", "RA", "RB") if v[k] == "fail"]
    if failed:
        return FAILED, [f"{k} fails" for k in failed]
    weak = [k for k in ("RA", "RB") if v[k] != "pass"]
    if weak:
        return INCONCLUSIVE, [f"{k}: no failure, but the registered floor is not met or the rule could not be evaluated"
                              for k in weak]
    return PASSED, []


def arm_exit_code(verdicts):
    """0 only when every arm passed; 4 when one is inconclusive; 1 when one failed and none is inconclusive."""
    verdicts = list(verdicts)
    if not verdicts or any(v not in (PASSED, FAILED) for v in verdicts):
        return EXIT_INCONCLUSIVE
    return EXIT_PASSED if all(v == PASSED for v in verdicts) else EXIT_FAILED


def pairing_labels(arms):
    """The labels of SELECTOR.md section 2 for what is reported, computed from the two records. 'shared' is written
    only for values that were computed on both arms and are equal; a G0 failure on both arms is NOT 'shared'."""
    names = list(arms)
    further = "differs, uses further inputs (equation, model over Q, twist)"

    def vals(k):
        return [arms[n]["verdicts"][k] for n in names]
    labels = {}
    g = vals("G0")
    labels["verdict of G0"] = ("shared" if g == ["pass", "pass"] else further if "pass" in g else
                               "differs, uses further inputs (each arm's equation and its reading): G0 FAILED ON BOTH "
                               "ARMS, nothing was counted; recorded as a defect of each arm's model or reading "
                               "(protocol section 7.4), not as a shared result")
    for k in ("RA", "RB"):
        v = vals(k)
        missing = [n for n, x in zip(names, v) if x is None]
        labels[f"verdict of {k}"] = (
            "not evaluated on either arm (G0 failed on both): nothing to label" if len(missing) == 2 else
            f"UNPAIRED: not evaluated on {missing[0]} (G0 failed there)" if missing else
            "shared" if v[0] == v[1] else further)
    av = [arms[n]["verdict"] for n in names]
    labels["verdict of the arm"] = (
        labels["verdict of G0"] if g == ["fail", "fail"] else
        "shared" if av[0] == av[1] and av[0] in (PASSED, FAILED) and g == ["pass", "pass"] else
        "no result on " + " and ".join(n for n, x in zip(names, av) if x == INCONCLUSIVE) + " (inconclusive): nothing "
        "to label" if INCONCLUSIVE in av else further)
    for k in ARM_CONTROLS:
        na = {n: arms[n][k]["NOT APPLICABLE"] for n in names if "NOT APPLICABLE" in arms[n][k]}
        if na:
            labels[k] = "; ".join(f"NOT APPLICABLE on {n}: {why}" for n, why in na.items()) + \
                " (stated reason, to be accepted by T0; until then not cited as a result about the selected surface)"
        else:
            c = [arms[n][k]["conform"] for n in names]
            labels[k] = "shared" if c[0] == c[1] else further
    labels["K, d_K, split / inert partition, twist type, size of the character list"] = "differs, function of T only"
    labels["S_p, designated label, g of each twist"] = ("differs, uses further inputs (model over Q, twist, fibration); "
                                                        "never read as a datum of the surface")
    labels["signature (orders per place)"] = "differs, uses further inputs (choice of fibration)"
    return labels


def _line_refs(doc, name):
    block, e = find_entry(doc, name)
    if block != "printed":
        return {"block": block, "entry": name, "note": "not a printed line"}
    return {"entry": name, "file": e["file"], "lines": [x["line"] for x in e["lines"]],
            "sha256_of_lines": [x["sha256"] for x in e["lines"]], "pdf_sha256": doc["sources"][e["source"]]["pdf_sha256"]}


def _run_records(doc, specs, gate, checker_sha, key_prefix, p_max=P_MAX):
    """Reads the two registered equations, takes the primes good for the four models, and runs `run_pair` on each
    under one checker_sha; then the verdict of each record, the pairing labels and the exit code.
    If any entry named by the records has role 'arm', the gate is re-checked HERE, before anything is read."""
    chk(len(specs) == 2, "exactly two records are run together (the selected surface and its control arm)")
    named = [spec[k] for spec in specs.values() for k in ("entry", "family_entry") if k in spec]
    if any(find_entry(doc, n)[1].get("role") == "arm" for n in named):
        ok, why = gate_recheck(doc, gate)
        chk(ok, "arm mode refused: " + why)
    models = []
    for spec in specs.values():
        m0 = model_from_entry(doc, spec["entry"], gate)
        models += [m0, scale_slot(m0, spec["slot"], spec["twist_factor"])]
    sig0 = [signature(m) for m in models]
    chk(all(s is not None and is_minimal(s) for s in sig0), "a model of this run is not minimal")
    allp = primes_in_range(P_MIN, p_max)
    primes = [p for p in allp if all(signature(m, p) == s for m, s in zip(models, sig0))]
    excluded = [p for p in allp if p not in primes]
    tables = {s: character_table(s, primes) for s in SIDES}
    arms = {}
    for name, spec in specs.items():
        r = run_pair(doc, spec, f"{key_prefix}/{name}", gate, primes, tables)
        r.update({"arm": name, "pair_key": f"{key_prefix}/{name}", "checker_sha": checker_sha,
                  "candidate_inputs": {"T_gram": spec["T_gram"],
                                       "equation": [_line_refs(doc, spec[k]) for k in ("entry", "family_entry") if k in spec],
                                       "model_over_Q": "the printed equation and its registered twist",
                                       "twist": spec["twist_reading"], "fibration_signature": spec["registered_signature"],
                                       "mw_trace": spec["mw_trace"], "primes": primes,
                                       "calibration_primes": spec["calibration_primes"],
                                       "floors": {"RA": RA_FLOOR[spec["side"]], "RB": RB_FLOOR[spec["side"]]},
                                       "character_list": LABELS[spec["side"]]}})
        r["verdict"], r["verdict_reasons"] = arm_verdict(r)
        arms[name] = r
    return {"arms": arms, "primes": primes, "excluded": excluded, "pairing_labels": pairing_labels(arms),
            "exit_code": arm_exit_code(r["verdict"] for r in arms.values())}


STANDIN_PAIR = ("E1m_as_X3", "NC4_as_X4")


def run_standins(doc, names=STANDIN_PAIR, p_max=P_MAX):
    """The arm code on two STAND-IN records, which are not candidates. Takes no gate and no record: only names of
    `registered_pairs.stand_ins`. Refuses any record that names an entry of role 'arm'; `model_from_entry`, called
    without a gate, refuses such an entry a second time. `p_max` exists for the controls of the floors."""
    st = doc["registered_pairs"]["stand_ins"]
    chk(all(n in st for n in names), "run_standins takes names of registered stand-in records only")
    specs = {n: st[n] for n in names}
    for n, spec in specs.items():
        for k in ("entry", "family_entry"):
            if k in spec:
                chk(find_entry(doc, spec[k])[1].get("role") != "arm",
                    f"stand-in run refused: record {n} names {spec[k]}, an entry of role 'arm'")
    return _run_records(doc, specs, None, "stand-in run: no checker_sha", "PID2.1/STANDIN", p_max)


def run_arms(tag, r2_root, checker_sha):
    """ARM MODE. Takes neither a gate nor a refs document: it loads this repository's refs file, compares its stored
    lines with the source root, and computes the gate on this repository's SELECTOR.md itself. Returns
    (doc, gate, result). Never executed before the tag, except in sanitized sandbox copies whose refs file holds
    stand-ins in place of the arm lines and records."""
    doc = load_refs()
    chk(r2_root is not None, "arm mode refused: no source root (--verify-source)")
    gate = arm_gate(True, SELECTOR, tag, REPO, verify_source(doc, r2_root), r2_root)
    chk(gate.allowed, "arm mode refused: " + "; ".join(gate.reasons))
    return doc, gate, _run_records(doc, doc["registered_pairs"]["arms"], gate, checker_sha, "PID2.1")


# ----------------------------------------------------------------------------------------------------------------
# Default mode: the controls on non-candidates
# ----------------------------------------------------------------------------------------------------------------
COUNTED = ["D11", "K27", "K12", "K16", "E1", "E1m", "E1m3", "E1m4", "E1m36", "K12x-1", "K16x2", "NC1", "NC2", "NC3",
           "NC4", "NC4x4"]
ON_SIDE = [("K27", 3), ("K12", 3), ("E1", 3), ("E1m", 3), ("E1m3", 3), ("E1m4", 3), ("E1m36", 3), ("K12x-1", 3),
           ("NC1", 3), ("NC2", 3), ("K16", 4), ("K16x2", 4), ("NC3", 4), ("NC2", 4), ("NC4", 4), ("NC4x4", 4)]


def count_surfaces(doc, names=COUNTED):
    """Reads and counts the non-candidate surfaces. Refuses any entry of role 'arm' (no gate is passed)."""
    out = {}
    for name in names:
        a = model_from_entry(doc, name)
        _, e = find_entry(doc, name)
        sig0, good, bad = good_primes(a)
        if "registered_signature" in e:
            chk(sig0 == sig_from_json(e["registered_signature"]), f"{name}: signature differs from the registered one")
        out[name] = {"a": a, "mw_trace": e.get("mw_trace"), "signature": sig0, "good": good, "bad": bad,
                     "S": {p: S_p(a, p) for p in good}}
    return out


def _control(cid, what, expected, observed, conform, can_fail):
    return {"id": cid, "what": what, "expected": expected, "observed": observed, "conform": bool(conform),
            "can_fail_because": can_fail}


def compute_controls(doc):
    """Everything the default mode reports. Returns a dict that json can dump as it is (plus '_raw' for the tests)."""
    surf = count_surfaces(doc)
    allp = primes_in_range()
    tables = {s: character_table(s, allp) for s in (3, 4)}
    rows = read_table(doc["printed_tables"]["S05_TABLE1"])
    ev = {f"{n}|{s}": evaluate(surf[n]["S"], surf[n]["mw_trace"], s, tables[s]) for n, s in ON_SIDE}
    table_g = {s: {lab: record_RC(rule_RA(tables[s][lab], s)) for lab in LABELS[s]} for s in (3, 4)}
    C = []

    def printed_cmp(name, level):
        S, row, mw = surf[name]["S"], rows[level], surf[name]["mw_trace"]
        ps = [p for p in row if p in S]
        return ps, [p for p in ps if S[p] - mw * p != row[p]]

    # --- reader + counter against printed traces
    ps, bad = printed_cmp("D11", 11)
    C.append(_control("CP-11", "reader and long-form counter on the printed d = -11 line (S08 l. 670): S_p against S05 "
                      "Table 1 row 11", f"equal at every good prime of the table ({len(ps)} primes)",
                      {"primes": ps, "differ_at": bad, "excluded": surf["D11"]["bad"]}, ps and not bad,
                      "the reader, the a2/a4 terms of the counter or the fibre at infinity are wrong"))
    ps, bad = printed_cmp("K27", 27)
    sp3 = [p for p in surf["K27"]["good"] if is_split(p, 3)]
    off = [p for p in sp3 if surf["K27"]["S"][p] - surf["K27"]["mw_trace"] * p != tables[3]["(0,0)"][p]]
    C.append(_control("CP-27", "K27 (equation transcribed from the page image), Mordell-Weil term: S_p - p against row 27 "
                      "where printed, and against label (0,0) at every split prime",
                      "equal", {"printed_primes": ps, "differ_from_row_at": bad, "n_split": len(sp3),
                                "differ_from_label_at": off, "inert": ev["K27|3"]["inert"]},
                      ps and not bad and not off,
                      "the -p term, the a1/a3 terms of the counter or the transcription are wrong"))
    nomw = evaluate(surf["K27"]["S"], 1, 3, tables[3], without_mw=True)
    C.append(_control("CP-27-noMW", "K27 without the -p term", "RA passes at no split prime",
                      {"RA_n_pass": nomw["RA"]["n_pass"], "n_split": nomw["RA"]["n_split"]}, nomw["RA"]["n_pass"] == 0,
                      "RA would be blind to the Mordell-Weil term"))
    ps, bad = printed_cmp("K16", 16)
    sp4 = [p for p in surf["K16"]["good"] if is_split(p, 4)]
    off = [p for p in sp4 if surf["K16"]["S"][p] != tables[4]["e=1"][p]]
    C.append(_control("CP-16", "K16 (derived equation), side Q(i): S_p against row 16 where printed and against e = 1",
                      "equal", {"printed_primes": ps, "differ_from_row_at": bad, "n_split": len(sp4),
                                "differ_from_label_at": off}, ps and not bad and not off,
                      "the derived equation is in another twist class, or the a1/a2/a3 terms are wrong"))
    # --- character tables
    for side, lab, level in ((3, "(0,0)", 27), (4, "e=1", 16)):
        pr = [p for p in rows[level] if p >= P_MIN and is_split(p, side)]
        bad = [p for p in pr if tables[side][lab][p] != rows[level][p]]
        inert_nz = [p for p in rows[level] if p >= P_MIN and not is_split(p, side) and rows[level][p] != 0]
        C.append(_control(f"TAB-{level}", f"label {lab} against S05 Table 1 row {level} (no surface)",
                          "equal at the printed split primes; the row is 0 at the printed inert primes",
                          {"split_primes": pr, "differ_at": bad, "inert_nonzero": inert_nz}, pr and not bad and not inert_nz,
                          "the CM curve, the squaring a_p^2 - 2p or the table reader are wrong"))
    for side in (3, 4):
        cal = SIDES[side]["calibration"]
        seqs = {lab: tuple(sorted(tables[side][lab].items())) for lab in LABELS[side]}
        calv = {lab: tuple(tables[side][lab][p] for p in cal) for lab in LABELS[side]}
        C.append(_control(f"TAB-SEP-{side}", f"the {len(LABELS[side])} sequences on side {SIDES[side]['field']}",
                          "pairwise distinct, and already distinct at the calibration primes",
                          {"distinct": len(set(seqs.values())), "distinct_at_calibration": len(set(calv.values())),
                           "g_by_label": table_g[side]},
                          len(set(seqs.values())) == len(LABELS[side]) == len(set(calv.values())),
                          "two labels would give one sequence, and RB could not designate"))
    # --- CB, lookup, negatives
    cb = {k: {"RA": ev[k]["RA"]["pass"], "RB": ev[k]["RB"]["pass"], "designated": ev[k]["RB"]["designated"]}
          for k in ("K27|3", "K12|3", "K16|4")}
    C.append(_control("CB", "blindness: K12, K27 under the Q(sqrt -3) rules, K16 under the Q(i) rules",
                      "RA and RB pass although |d| != |d_K|", cb, all(v["RA"] and v["RB"] for v in cb.values()),
                      "RA or RB would depend on N, or a derived model would be in the wrong twist class"))
    lk = {}
    for name, side in (("K27", 3), ("K12", 3), ("K16", 4)):
        _, e = find_entry(doc, name)
        n2 = Fraction(e["d"]["value"], SIDES[side]["d_K"])
        chk(is_rational_square(n2), f"{name}: d / d_K is not a square")
        N = isqrt(n2.numerator)
        g = ev[f"{name}|{side}"]["g"]
        lk[name] = {"d": e["d"]["value"], "N": N, "g": g, "N_divides_g": g is not None and g % N == 0,
                    "g_of_designated_label": table_g[side].get(ev[f"{name}|{side}"]["RB"]["designated"])}
    C.append(_control("LOOKUP-after-CB", "the record g on K27, K12, K16 (was CN-C in v2): a lookup after CB",
                      "N divides g, N from the printed d; g equals the g of the label CB designated",
                      lk, all(v["N_divides_g"] and v["g"] == v["g_of_designated_label"] for v in lk.values()),
                      "only if CB fails: g is a function of the designated label. Not an independent control"))
    na = {k: ev[k]["RA"] for k in ("NC1|3", "NC3|4", "NC4|4")}
    C.append(_control("CN-A", "RA on surfaces without complex multiplication (NC1; NC3 and NC4 under the Q(i) rules)",
                      "RA fails", {k: {"n_pass": v["n_pass"], "n_split": v["n_split"], "first_fail": v["first_fail"],
                                       "pass_primes": v["pass_primes"]} for k, v in na.items()},
                      all(not v["pass"] for v in na.values()),
                      "a trace without CM satisfies RA at an isolated prime; the rule bears on all split primes"))
    nb = {k: ev[k]["RB"] for k in ("NC1|3", "NC2|3", "NC3|4", "NC2|4", "NC4|4", "E1|3", "K12x-1|3")}
    C.append(_control("CN-B", "RB on NC1, NC2, NC3, NC4, E1 and K12 twisted by -1", "RB designates no label",
                      {k: {"pass": v["pass"], "matching_at_calibration": v["matching_at_calibration"],
                           "mismatch_primes": v["mismatch_primes"][:5]} for k, v in nb.items()},
                      all(not v["pass"] for v in nb.values()),
                      "RB would accept any sequence, or a quadratic twist on the Q(sqrt -3) side"))
    e1 = ev["E1|3"]["RA"]
    C.append(_control("CN-E", "exponent error E1 under the Q(sqrt -3) rules", "RA fails",
                      {"n_pass": e1["n_pass"], "n_split": e1["n_split"], "first_fail": e1["first_fail"],
                       "E1m_RA_n_pass": ev["E1m|3"]["RA"]["n_pass"]}, not e1["pass"],
                      "the failure hangs on a sign: E1m, the twist by -1, passes RA"))
    h1 = {k: {"RA": ev[k]["RA"]["pass"], "RB": ev[k]["RB"]["pass"], "designated": ev[k]["RB"]["designated"],
              "g": ev[k]["g"]} for k in ("E1m3|3", "K16x2|4")}
    C.append(_control("CL-H1", "limit of the counts: E1m3 (|disc NS| = 12) and K16 twisted by 2 (d = -16)",
                      "RA and RB pass and g = 1 on both: the counts do not see H1", h1,
                      all(v["RA"] and v["RB"] and v["g"] == 1 for v in h1.values()),
                      "if it failed, the counts would carry information on d that the protocol says they do not carry"))
    # --- RC as a record: the two demonstration pairs, and the table fact behind them
    demo = {}
    for a_, b_, side in (("K16", "K16x2", 4), ("E1m", "E1m3", 3), ("E1m", "E1m4", 3), ("E1m", "E1m36", 3)):
        ea, eb = ev[f"{a_}|{side}"], ev[f"{b_}|{side}"]
        demo[f"({a_}, {b_})"] = {"RA": [ea["RA"]["pass"], eb["RA"]["pass"]], "RB": [ea["RB"]["pass"], eb["RB"]["pass"]],
                                 "labels": [ea["RB"]["designated"], eb["RB"]["designated"]], "g": [ea["g"], eb["g"]],
                                 "retired_arm_form_RC_would_pass": retired_RC_arm_form(ea["g"], eb["g"])}
    reg = ("(K16, K16x2)", "(E1m, E1m3)")
    C.append(_control("DEMO-RC", "the retired arm form of RC ('g = 1 for at least one twist') on non-candidate pairs "
                      "with the registered type of twist: d = -16, and T = [4,2,4]",
                      "RA and RB pass on both models and the retired rule passes: it does not exclude |d| != |d_K|",
                      demo, all(all(demo[k]["RA"]) and all(demo[k]["RB"]) and demo[k]["retired_arm_form_RC_would_pass"]
                                for k in reg),
                      "the counts or the twists are wrong; if it failed, RC would have been a rule after all"))

    def shift3(l0, l1):
        a0, b0, a1, b1 = int(l0[1]), int(l0[3]), int(l1[1]), int(l1[3])
        return ((a1 - a0) % 3, (b1 - b0) % 3)
    s3 = shift3(*demo["(E1m, E1m3)"]["labels"]) if all(demo["(E1m, E1m3)"]["labels"]) else None
    s4 = {"e=1": "e=2", "e=2": "e=1", "e=3": "e=6", "e=6": "e=3"}
    f1 = {"shift_measured_on_(E1m,E1m3)": s3, "side4_shift": "e -> 2e up to squares",
          "side4_measured_on_(K16,K16x2)": demo["(K16, K16x2)"]["labels"]}
    ok = s3 is not None and s4.get(demo["(K16, K16x2)"]["labels"][0]) == demo["(K16, K16x2)"]["labels"][1]
    if ok:
        pairs3 = {lab: [table_g[3][lab], table_g[3][f"({(int(lab[1]) + s3[0]) % 3},{(int(lab[3]) + s3[1]) % 3})"]]
                  for lab in LABELS[3]}
        pairs4 = {lab: [table_g[4][lab], table_g[4][s4[lab]]] for lab in LABELS[4]}
        f1.update({"g_pairs_side3": pairs3, "g_pairs_side4": pairs4})
        ok = all(1 in v for v in pairs3.values()) and all(1 in v for v in pairs4.values())
    C.append(_control("F1-TABLE", "for every label, g of the label and g of its registered twist (no surface)",
                      "at least one of the two is 1, for 9 of 9 and 4 of 4 labels: the retired rule cannot fail after RB",
                      f1, ok, "the tables or the measured shift are wrong; this is the reason RC is a record"))
    # --- count identities (review F4, F8): records that also test the twist operations
    def kron(e, p):
        return legendre_table(p)[e % p]
    def same(a, b, e=1):
        """S_p(a) = (e/p) S_p(b) at every good prime of b; a prime of b at which a has no count makes it false."""
        return all(p in surf[a]["S"] and surf[a]["S"][p] == kron(e, p) * surf[b]["S"][p] for p in surf[b]["good"])
    ident = {
        "K16x2 = (2/p) K16": same("K16x2", "K16", 2),
        "K12x-1 = (-1/p) K12": same("K12x-1", "K12", -1),
        "E1 = (-1/p) E1m": same("E1", "E1m", -1),
        "NC4x4 = (2/p) NC4": same("NC4x4", "NC4", 2),
        "K12 = E1m at the common primes": same("E1m", "K12"),
    }
    for tw in ("E1m3", "E1m4", "E1m36"):
        n_ok = 0
        sp = [p for p in surf["E1m"]["good"] if is_split(p, 3)]
        for p in sp:
            S = surf["E1m"]["S"][p]
            if 2 * p - S < 0 or 2 * p + S < 0:
                continue
            n, x = isqrt((2 * p - S) // 3), isqrt(2 * p + S)
            n_ok += surf[tw]["S"].get(p) in {S, (-S + 3 * n * x) // 2, (-S - 3 * n * x) // 2}
        ident[f"{tw} in the 3-element orbit fixed by E1m"] = (n_ok == len(sp))
    C.append(_control("IDENT", "count identities between a model and its twists (review F4, F8)", "all hold", ident,
                      all(ident.values()),
                      "the twist operations or the counter are wrong. They are the reason the second twist is a "
                      "re-reading up to a root of unity, not a second test"))
    ce = {p: curve_trace(-1, 0, p) * curve_trace(-1, -1, p) for p in surf["NC4"]["good"]}
    bad = [p for p in ce if ce[p] != surf["NC4"]["S"][p]]
    C.append(_control("NC4-CLOSED", "S_p(NC4) against the closed form a_p(y^2 = x^3 - x) * a_p(s^2 = t^3 - t - 1)",
                      "equal at every good prime", {"n_primes": len(ce), "differ_at": bad}, ce and not bad,
                      "the loop over the base, the a4 term or the fibre at infinity are wrong"))
    # --- G0 as an equality test, on stand-ins
    st = doc["registered_pairs"]["stand_ins"]
    g0 = {}

    def g0_case(key, model, reg_key, expect, required_ratio=None, reasons=None, registered=None):
        rec = st[reg_key]
        r = gate_G0(model, registered or rec["registered_coefficients"], rec["registered_signature"], rec["slot"],
                    required_ratio)
        g0[key] = {"pass": r["pass"], "expected": expect, "ratio": r["ratio"], "reasons": r["reasons"]}
        if reasons is not None:
            g0[key]["expected_reasons"] = reasons
    for name, reg_key, expect in (("E1m", "E1m_as_X3", True), ("E1m3", "E1m_as_X3", True), ("E1m4", "E1m_as_X3", True),
                                  ("E1", "E1m_as_X3", False), ("K12", "E1m_as_X3", False), ("NC1", "E1m_as_X3", False),
                                  ("NC4", "NC4_as_X4", True), ("NC4x4", "NC4_as_X4", True), ("NC3", "NC4_as_X4", False)):
        g0_case(f"{name} vs {reg_key}", surf[name]["a"], reg_key, expect)
    for reg_key, slot, factor in (("E1m_as_X3", "a6", 2), ("E1m_as_X3", "a6", -1), ("NC4_as_X4", "a4", 2)):
        g0_case(f"{st[reg_key]['entry']} with {slot} times {factor} vs {reg_key}",
                scale_slot(surf[st[reg_key]["entry"]]["a"], slot, factor), reg_key, False)
    # each clause alone (code review R11): the model below is refused by ONE clause, named in expected_reasons
    nc4 = surf["NC4"]["a"]
    g0_case("NC4 after y -> y + t x (a1 = 2t, a2 = -t^2: same c4, c6, Delta, same a4) vs NC4_as_X4",
            ((0, 2), (0, 0, -1), nc4[2], nc4[3], nc4[4]), "NC4_as_X4", False,
            reasons=["a1 differs from the registered coefficient", "a2 differs from the registered coefficient"])
    g0_case("y^2 = x^3 + t^4 (t + 2)^3 (same orders, same degree, not proportional) vs E1m_as_X3",
            read_equation("y 2 = x3 + t4 (t + 2)3"), "E1m_as_X3", False,
            reasons=["a6 is not a multiple of the registered coefficient"])
    e1m_reg = st["E1m_as_X3"]["registered_coefficients"]
    g0_case("E1m with a6 times 4 vs a record with a6 times 3 (ratio 4/3)", surf["E1m4"]["a"], "E1m_as_X3", False,
            reasons=["the ratio 4/3 in a6 is not a non-zero rational square"],
            registered=dict(e1m_reg, a6=[3 * k for k in e1m_reg["a6"]]))
    # the exact-ratio form used by the arm code (code review R6)
    g0_case("exact ratio 1: E1m vs E1m_as_X3", surf["E1m"]["a"], "E1m_as_X3", True, required_ratio=1)
    g0_case("exact ratio 1: E1m4 (a square multiple) vs E1m_as_X3", surf["E1m4"]["a"], "E1m_as_X3", False,
            required_ratio=1, reasons=["the ratio 4 in a6 is not the registered 1"])
    g0_case("exact ratio 9: E1m3 vs E1m_as_X3", surf["E1m3"]["a"], "E1m_as_X3", True, required_ratio=9)
    g0_case("exact ratio 9: E1m36 vs E1m_as_X3", surf["E1m36"]["a"], "E1m_as_X3", False, required_ratio=9,
            reasons=["the ratio 36 in a6 is not the registered 9"])
    C.append(_control("G0-EQ", "gate G0 as an equality test, on stand-ins that are not candidates (a6 slot: E1m as the "
                      "registered record; a4 slot: NC4)",
                      "square form: accepts the registered equation and its multiples by a rational square in the slot, "
                      "refuses the rest, and three models are refused by one clause each; exact form: accepts the "
                      "registered ratio only",
                      g0, all(v["pass"] == v["expected"] and v.get("expected_reasons", v["reasons"]) == v["reasons"]
                              for v in g0.values()),
                      "the slot comparison, the comparison outside the slot, the proportionality test or the square "
                      "test are wrong. It cannot test H1, and against the arm records it accepts no non-candidate"))
    # --- the arm code on the two stand-in records (no gate, no arm entry)
    dry = run_standins(doc)
    d3, d4 = dry["arms"]["E1m_as_X3"], dry["arms"]["NC4_as_X4"]
    common = dry["primes"]
    okd = (d3["verdicts"] == {"G0": "pass", "RA": "pass", "RB": "pass"} and d3["verdict"] == PASSED
           and d3["models"]["0"]["S_p"] == {str(p): surf["E1m"]["S"][p] for p in common}
           and d3["models"]["1"]["S_p"] == {str(p): surf["E1m3"]["S"][p] for p in common}
           and d4["verdicts"] == {"G0": "pass", "RA": "fail", "RB": "fail"} and d4["verdict"] == FAILED
           and d4["family_line_reread"]["conform"] and d4["refused_twist"]["conform"]
           and all("NOT APPLICABLE" in d3[k] for k in ARM_CONTROLS)
           and dry["excluded"] == sorted(set(surf["E1m"]["bad"]) | set(surf["NC4"]["bad"]))
           and dry["exit_code"] == EXIT_FAILED)
    C.append(_control("DRY-RUN", "the arm code (`_run_records`, through `run_standins`) on two stand-ins: E1m with "
                      "a6 -> 9 a6, NC4 with a4 -> 4 a4 and its family line",
                      "E1m: G0, RA, RB pass, verdict passed, counts equal to those of E1m and E1m3 at the common primes; "
                      "NC4: G0 passes, RA and RB fail, verdict failed, the family line with delta = 4 is the built "
                      "twist, delta = 2 is refused by the square clause of G0; exit code 1",
                      {"verdict": {k: v["verdict"] for k, v in dry["arms"].items()},
                       "verdict_reasons": {k: v["verdict_reasons"] for k, v in dry["arms"].items()},
                       "verdicts": {k: v["verdicts"] for k, v in dry["arms"].items()},
                       "record_RC": {k: v.get("record_RC") for k, v in dry["arms"].items()},
                       "arm_controls": {k: {c: v[c] for c in ARM_CONTROLS} for k, v in dry["arms"].items()},
                       "primes": common, "excluded": dry["excluded"], "pairing_labels": dry["pairing_labels"],
                       "exit_code": dry["exit_code"]}, okd,
                      "the arm code differs from the control code path, or its verdict does not follow the rules"))
    # --- the prime filter looks at c4 and c6, not at Delta alone (code review R12)
    nc5 = model_from_entry(doc, "NC5")
    sig5, good5, bad5 = good_primes(nc5)
    delta_only = [p for p in allp if [x[2] for x in (signature(nc5, p) or ())] != [x[2] for x in sig5]]
    by_c = [p for p in bad5 if p not in delta_only]
    C.append(_control("FILTER-C4C6", "prime filter on a synthetic model (NC5) built so that an order of c4 changes at a "
                      "prime where no order of Delta does",
                      "at least one prime is excluded although the orders of Delta are unchanged there",
                      {"signature": sig_json(sig5), "excluded": bad5, "excluded_by_the_orders_of_Delta_alone": delta_only,
                       "excluded_by_c4_or_c6_only": by_c,
                       "signature_there": {str(p): sig_json(signature(nc5, p)) for p in by_c}}, bool(by_c),
                      "the filter would compare the orders of Delta only"))
    # --- floors (code review R3): what the tolerance leaves, computed without any surface and on the controls
    sep, lost = {}, {}
    for s in SIDES:
        pred = [p for p in allp if is_split(p, s) and p not in SIDES[s]["calibration"]]
        d = {f"{l1} / {l2}": sum(1 for p in pred if tables[s][l1][p] != tables[s][l2][p])
             for i, l1 in enumerate(LABELS[s]) for l2 in LABELS[s][i + 1:]}
        sep[SIDES[s]["field"]] = {"n_split_in_range": N_SPLIT_RANGE[s], "n_predicted_in_range": len(pred),
                                  "RA_floor": RA_FLOOR[s], "RB_floor": RB_FLOOR[s],
                                  "min_number_of_predicted_primes_where_two_labels_differ": min(d.values()),
                                  "closest_pair": min(d, key=d.get)}
    for n, s in ON_SIDE:
        lost[f"{n}|{s}"] = sum(1 for p in surf[n]["bad"] if is_split(p, s))
    C.append(_control("FLOORS", "the registered tolerance (at most %d split primes of the range lost) against the tables "
                      "and against the control surfaces" % TOLERANCE,
                      "any two labels of a side differ at more predicted primes than the tolerance; no control surface "
                      "loses more split primes than the tolerance",
                      {"tolerance": TOLERANCE, "tables": sep, "split_primes_lost_by_control": lost,
                       "max_lost_by_a_control": max(lost.values())},
                      all(v["min_number_of_predicted_primes_where_two_labels_differ"] > TOLERANCE for v in sep.values())
                      and max(lost.values()) <= TOLERANCE,
                      "two labels would agree on so many predicted primes that the tolerated loss could hide the "
                      "difference; or a control would fall below the floor"))
    report = {
        "primes": {"range": [P_MIN, P_MAX], "all": allp,
                   "excluded_by_surface": {n: surf[n]["bad"] for n in COUNTED if surf[n]["bad"]}},
        "surfaces": {n: {"equation": {name: pretty(c) for name, c in zip(SLOTS, surf[n]["a"])},
                         "signature": sig_json(surf[n]["signature"]), "mw_trace": surf[n]["mw_trace"],
                         "n_good_primes": len(surf[n]["good"]), "excluded": surf[n]["bad"],
                         "S_p": {str(p): v for p, v in surf[n]["S"].items()}} for n in COUNTED},
        "character_tables": {SIDES[s]["field"]: {lab: {str(p): v for p, v in tables[s][lab].items()} for lab in LABELS[s]}
                             for s in (3, 4)},
        "floors": {"tolerance_split_primes_lost": TOLERANCE, "RA": {SIDES[s]["field"]: RA_FLOOR[s] for s in SIDES},
                   "RB": {SIDES[s]["field"]: RB_FLOOR[s] for s in SIDES}},
        "rules": ev, "controls": C,
        "all_controls_conform": all(c["conform"] for c in C),
    }
    report["_raw"] = {"surf": surf, "tables": tables, "rows": rows, "ev": ev, "table_g": table_g}
    return report


def reader_controls(doc):
    """The reader on the stored lines it must refuse. Returns {name: refusal message or None}."""
    out = {}
    e = doc["printed"]["K27_TEXTLAYER"]
    for rec in e["lines"]:
        try:
            read_equation(rec["text"])
            out[f"S08 l. {rec['line']}"] = None
        except Refuse as ex:
            out[f"S08 l. {rec['line']}"] = str(ex)
    return out


def environment():
    return {"python": platform.python_version(), "sympy": sympy.__version__,
            "note": "the equations of this certificate are written by sympy.factor: another sympy may print them in "
                    "another order"}


# Blocks of the controls certificate that are NOT part of the `--check` comparison, because they change without any
# change of the checker, of the refs file or of the controls: the run date, the two gate blocks (they follow
# SELECTOR.md, which T0 will edit at the freeze) and the versions of python and sympy.
VOLATILE = ("date", "arm_gate", "arm_gate_if_arms_were_requested_today", "environment")


def comparable(cert):
    return {k: v for k, v in cert.items() if k not in VOLATILE}


def build_certificate(doc, report):
    rep = {k: v for k, v in report.items() if k != "_raw"}
    refusals = reader_controls(doc)
    arm = {"arm": None, "pair_key": NOT_RUN, "checker_sha": NOT_RUN, "candidate_inputs": NOT_RUN, "verdict": NOT_RUN,
           "verdicts": NOT_RUN, "S_p": NOT_RUN, "equation_parsed": NOT_RUN}
    return {
        "certificate": "PID_REGRESSION_CONTROLS", "checker": "checkers/check_pid_regression.py",
        "checker_version": CHECKER_VERSION, "checker_sha256": sha_file(Path(__file__)),
        "controls_suite": "checkers/test_pid_regression_controls.py", "controls_suite_sha256": sha_file(CONTROLS_SUITE),
        "date": datetime.date.today().isoformat(), "protocol": PROTOCOL, "protocol_date": PROTOCOL_DATE,
        "environment": environment(),
        "not_compared_by_check": list(VOLATILE),
        "tier": "B",
        "tier_note": "B (computed here) for the counts and the rule outcomes on the controls; the identification of "
                     "each derived control equation with a surface of the literature is a reading (C)",
        "status": "CONTROLS ONLY. Non-regression test of an equation reader and of a point counter, run on surfaces "
                  "that are not candidates. Nothing was read, counted or evaluated on a model of X3 or X4. The arm mode "
                  "is gated and has not run.",
        "verdict": "CONTROLS_CONFORM" if rep["all_controls_conform"] and all(refusals.values()) else "CONTROLS_NOT_CONFORM",
        "order_checked": {"primes": [P_MIN, P_MAX], "note": "every 'passes' is at the split good primes in this range"},
        "arm_gate": dict(arm_gate(False, SELECTOR, None, REPO).as_dict(),
                         asked_with="arms_requested = False, stored lines not compared, no tag (default mode)"),
        "arm_gate_if_arms_were_requested_today": dict(
            arm_gate(True, SELECTOR, None, REPO, []).as_dict(),
            asked_with="arms_requested = True, stored lines taken as verbatim, no tag; the gate function only, "
                       "nothing is run"),
        "arms": {name: dict(arm, arm=name) for name in doc["registered_pairs"]["arms"]},
        "reader": {"rule": "a number is a coefficient only at the start of a term (after '=', '+', '−', '(' or at "
                           "the start of a side); anywhere else a digit is the exponent of the variable or closing "
                           "bracket that precedes it; see the checker docstring for the refusals",
                   "refused_printed_lines": refusals},
        "result": rep,
        "inputs": {"sha256": {"refs/pid_printed_equations.json": sha_file(REFS_FILE)},
                   "sources": {k: {"pdf_sha256": v["pdf_sha256"], "txt_sha256": v["txt_sha256"]}
                               for k, v in doc["sources"].items()}},
        "not_claimed": [
            "anything about X3 or X4: no count, no trace, no rule, no reading of their equations",
            "anything about d beyond the reading of the fibres; RC is a record, never a rule",
            "that G0 tests the rationality of the Neron-Severi classes (H1): it is an equality of equations",
            "that the derived control equations are the surfaces of the literature they are named after (a reading)",
            "anything about selection, AM-10 or physics; no observable (ledger item 4)",
            "that the two labels (0,0) and e = 1 are the newforms of level 27 and 16 beyond the primes S05 prints "
            "(checked by the reviewer against Sage, not here)",
        ],
        "untestable_before_the_tag": [
            "the reading of the three stored arm lines: never executed. The arm branch of main has run in sanitized "
            "sandbox copies only, on stand-ins (control group S); `_run_records` and `run_pair` have run on stand-ins",
            "G0 against the arm records: it accepts no non-candidate, so it has no positive control outside the arms",
            "a stand-in that PASSES on the Q(i) side in the registered form (one slot scaled): none was found; the "
            "passing stand-in pair is on the Q(sqrt(-3)) side",
            "H1: no control at all",
        ],
        "controls": "checkers/test_pid_regression_controls.py",
        "provenance": "Generated-by: Claude (Fable 5.2), subagent | Verified-by: "
                      "checkers/test_pid_regression_controls.py (controls only; no execution on the arms) | "
                      "Reviewed-by: T0 N",
    }


def _jsonable(o):
    if isinstance(o, dict):
        return {str(k): _jsonable(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [_jsonable(v) for v in o]
    return o


def controls_prerequisites(doc, r2_root):
    """What the arm mode requires of the controls before it starts (repair R5). All of:
    (a) the default-mode controls recomputed now are conform, the reader refuses the K27 text-layer lines;
    (b) the stored controls certificate is the recomputation (VOLATILE blocks apart). It carries the sha256 of the
        checker, of the refs file and of the control suite: the suite that runs in (c) is the one of the certificate;
    (c) the control suite, run now with --require-all and the same source root, exits 0 with no FAIL and no skip.
    Returns a dict with 'conform' and the reasons."""
    out = {"conform": False, "reasons": [], "nested_sandbox": os.environ.get("PID_SANDBOX_NESTED") == "1"}
    try:
        cert = _jsonable(build_certificate(doc, compute_controls(doc)))
    except Refuse as e:
        out["reasons"].append(f"the controls were refused: {e}")
        return out
    out["controls_verdict"] = cert["verdict"]
    if cert["verdict"] != "CONTROLS_CONFORM":
        out["reasons"].append("a control of the default mode is not conform")
    try:
        stored = json.loads(CERT.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        stored = None
    if stored is None or comparable(stored) != comparable(cert):
        out["reasons"].append(f"the stored {CERT.name} is missing or is not the recomputation")
    else:
        out["controls_certificate_sha256"] = sha_file(CERT)
    out["controls_suite_sha256"] = cert["controls_suite_sha256"]
    if out["reasons"]:
        out["controls_suite"] = "not run: (a) or (b) already failed"
        return out
    r = subprocess.run([sys.executable, str(CONTROLS_SUITE), "--require-all"], capture_output=True, text=True,
                       env=dict(os.environ, PID_R2_ROOT=str(r2_root)))
    m = re.search(r"^(\d+) ok, (\d+) FAIL, (\d+) skip", r.stdout, re.M)
    out["controls_suite"] = {"exit_code": r.returncode, "summary": m.group(0) if m else None,
                             "stdout_sha256": sha_bytes(r.stdout.encode("utf-8"))}
    if r.returncode != 0 or not m or int(m.group(1)) == 0 or int(m.group(2)) != 0 or int(m.group(3)) != 0:
        out["reasons"].append("the control suite did not end with exit code 0, no FAIL and no skip")
    out["conform"] = not out["reasons"]
    return out


def arm_main(a, doc, problems):
    """The arm branch of the command line. Exit codes: 0 both arms passed; 1 an arm failed and none is inconclusive;
    2 stopped by a refusal before any count (inconclusive); 3 the gate refused (nothing is written); 4 inconclusive."""
    gate = arm_gate(a.arms, SELECTOR, a.selector_tag, REPO, problems, a.verify_source)
    if not gate.allowed:
        print("ARM MODE REFUSED:")
        for r in gate.reasons:
            print("  -", r)
        return EXIT_GATE
    sha = sha_file(Path(__file__))
    nested = os.environ.get("PID_SANDBOX_NESTED") == "1"
    names = list(doc["registered_pairs"]["arms"])
    cert = {"certificate": "PID_REGRESSION_ARMS_SANDBOX" if nested else "PID_REGRESSION_ARMS",
            "checker": "checkers/check_pid_regression.py", "checker_version": CHECKER_VERSION, "checker_sha": sha,
            "date": datetime.date.today().isoformat(), "protocol": PROTOCOL, "environment": environment(),
            "arm_gate": gate.as_dict(),
            "freeze": {"selector_sha256": gate.selector_sha256, "tag": gate.tag, "tag_commit": gate.tag_commit,
                       "tagger": gate.tagger, "git": gate.git},
            "inputs": {"refs_sha256": sha_file(REFS_FILE), "verify_source_root": str(a.verify_source),
                       "sources": {k: {"pdf_sha256": v["pdf_sha256"], "txt_sha256": v["txt_sha256"]}
                                   for k, v in doc["sources"].items()}},
            "reading": "a non-regression test of a reader and a counter; no information on d beyond the reading of "
                       "the fibres; nothing about selection or physics"}
    if nested:
        cert["sandbox_nested"] = ("PID_SANDBOX_NESTED=1: the control suite ran without its group S. This is the "
                                  "certificate of a sandbox run on stand-ins; it is not a certificate about X3 or X4 and "
                                  "is never cited")

    def finish(code, verdicts, reasons, result=None):
        cert.update({"verdict_by_arm": verdicts, "verdict_reasons": reasons, "exit_code": code})
        if result is not None:
            cert["result"] = _jsonable(result)
        CERT_ARMS.write_text(json.dumps(cert, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        for n in names:
            print(f"  ARM {n}: {verdicts[n].upper()}" + (f" ({'; '.join(reasons[n])})" if reasons[n] else ""))
        print("wrote", CERT_ARMS)
        print("exit code", code)
        return code

    pre = controls_prerequisites(doc, a.verify_source)
    cert["controls"] = pre
    if not pre["conform"]:
        print("ARM MODE NOT STARTED:", "; ".join(pre["reasons"]))
        return finish(EXIT_INCONCLUSIVE, {n: INCONCLUSIVE for n in names},
                      {n: ["not started: " + "; ".join(pre["reasons"])] for n in names})
    try:
        doc2, gate2, res = run_arms(a.selector_tag, a.verify_source, sha)
    except Refuse as e:
        print("ARM MODE STOPPED by a refusal, before any count:", e)
        return finish(EXIT_REFUSED, {n: INCONCLUSIVE for n in names},
                      {n: [f"stopped before any count: {e}"] for n in names})
    print("  primes good for the four models of this run:", res["primes"], "excluded:", res["excluded"])
    for n, r in res["arms"].items():
        print(f"  {n}: G0 {r['verdicts']['G0']}, RA {r['verdicts']['RA']}, RB {r['verdicts']['RB']}; "
              + "; ".join(f"{k} {'NOT APPLICABLE' if 'NOT APPLICABLE' in r[k] else ('conform' if r[k]['conform'] else 'NOT CONFORM')}"
                          for k in ARM_CONTROLS))
    for k, v in res["pairing_labels"].items():
        print(f"  label | {k}: {v}")
    return finish(res["exit_code"], {n: r["verdict"] for n, r in res["arms"].items()},
                  {n: r["verdict_reasons"] for n, r in res["arms"].items()}, res)


def main(argv=None):
    ap = argparse.ArgumentParser(description="P-ID v2.1 non-regression controls (default) or gated arm mode.")
    ap.add_argument("--arms", action="store_true", help="arm mode; refused unless the gate allows (see arm_gate)")
    ap.add_argument("--selector-tag", default=None, help="the annotated git tag by which T0 froze SELECTOR.md")
    ap.add_argument("--verify-source", type=Path, default=None, metavar="R2_ROOT",
                    help="also compare every stored line with the text layers under this directory")
    ap.add_argument("--check", action="store_true", help="recompute and compare with the stored certificate; write nothing")
    a = ap.parse_args(argv)
    try:
        doc = load_refs()
    except Refuse as e:
        print("REFUSED:", e)
        return EXIT_REFUSED
    problems = None
    if a.verify_source is not None:
        problems = verify_source(doc, a.verify_source)
        for pb in problems:
            print("  SOURCE DIFFERS:", pb)
        print(f"  stored lines against the source files: {'verbatim' if not problems else 'NOT verbatim'}")
    if a.arms:
        try:
            return arm_main(a, doc, problems)
        except Exception as e:  # noqa: BLE001 -- on purpose: Python leaves with 1 on an uncaught exception, and 1 is
            # the exit code of a failed arm. An internal error is not a verdict.
            print(f"ARM MODE STOPPED by an internal error, not by a rule: {type(e).__name__}: {e}")
            print("no verdict; exit code", EXIT_INCONCLUSIVE)
            return EXIT_INCONCLUSIVE
    if problems:
        return 1
    try:
        report = compute_controls(doc)
    except Refuse as e:
        print("REFUSED:", e)
        return EXIT_REFUSED
    cert = _jsonable(build_certificate(doc, report))
    print(f"  primes {P_MIN}..{P_MAX}: {len(report['primes']['all'])}; excluded by surface: {report['primes']['excluded_by_surface']}")
    for name, why in cert["reader"]["refused_printed_lines"].items():
        print(f"  reader refuses {name}: {why}")
    for c in report["controls"]:
        print(f"  {'conform    ' if c['conform'] else 'NOT CONFORM'} {c['id']}: {c['what']}")
    gate = cert["arm_gate_if_arms_were_requested_today"]
    print("  arm gate today:", "ALLOWED" if gate["allowed"] else "refused", "|", "; ".join(gate["reasons"]))
    print(f"  arms {', '.join(cert['arms'])}:", NOT_RUN)
    if a.check:
        try:
            stored = json.loads(CERT.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            stored = None
        same = stored is not None and comparable(stored) == comparable(cert)
        print("stored certificate identical to the recomputation (run date, gate blocks and versions apart):", same)
        for k in VOLATILE:
            if stored is not None and stored.get(k) != cert.get(k):
                print(f"  note: block '{k}' differs from the stored certificate; it is not part of the comparison")
        return 0 if same and cert["verdict"] == "CONTROLS_CONFORM" else 1
    CERT.write_text(json.dumps(cert, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("wrote", CERT)
    print("verdict:", cert["verdict"])
    return 0 if cert["verdict"] == "CONTROLS_CONFORM" else 1


if __name__ == "__main__":
    sys.exit(main())
