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
states `freeze Y`, `--selector-tag` names a git tag whose SELECTOR.md is the file on disk, and `--verify-source` found
every stored line verbatim in the text layers. The arm functions (`run_arms`, `run_pair`) are executed before the tag
on two stand-ins that are not candidates. What has never been executed: the arm branch of `main`, and the reading of
the three stored arm lines.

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
   y^2 + a1 xy + a3 y = x^3 + a2 x^2 + a4 x + a6 with coefficients in Z[t]. Around the equation it accepts a label
   `X:` or `Xδ :`, one final period, and, after three spaces or more, an equation number `(n)` or the declaration
   `(δ ∈ Q∗ ).`; anything else is refused. The printed text-layer line of K27 (S08 l. 685) is refused by this rule
   (its large brackets are lost): K27 enters through a transcription of the page image, declared as typed.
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
   coefficient equal to the registered one except one slot (a6 or a4), where the ratio must be a non-zero rational
   square (c^2, resp. delta a square). It is not a test of the rationality of the Neron-Severi classes (H1): that
   rests on a reading, with no control.
6. RULE RA: at every split good prime, (2p - t_p)/3 (side Q(sqrt -3)), resp. (2p - t_p)/4 (side Q(i)), is n_p^2 with
   n_p >= 1 an integer.
7. RULE RB: the two values at the calibration primes ({7, 13}, resp. {5, 13}) designate exactly one label; its
   sequence, computed as in 4, equals t_p at every other split good prime.
8. RECORD RC: g = gcd of the n_p. A record, NOT a rule: once RB has passed, g is a function of the designated label.

NOT claimed.
- Nothing about X3 or X4: no count, no trace, no rule, no reading of their equations.
- Nothing about d beyond the reading of the fibres; nothing about selection, AM-10, or physics; no observable.
- G0 says nothing on H1. The counts do not see H1 (controls CL-H1: E1m3 and K16 twisted by 2 obtain g = 1).
- The derived control equations (K12, K16, E1*, NC1-NC4 and the twists) are not printed anywhere; that they are the
  surfaces named in the protocol is the author's and the reviewer's reading.
- 44 primes is a finite check: every "passes" below means "at the split good primes 5 <= p <= 199".

Controls: checkers/test_pid_regression_controls.py.

Generated-by: Claude (Fable 5.2), subagent, 2026-12-08 | Verified-by: checkers/test_pid_regression_controls.py
(controls only; no execution on the arms) | Reviewed-by: T0 N
"""
import argparse
import hashlib
import json
import re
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
AUDIT_DATE = "2026-12-08"
CHECKER_VERSION = "1.0.0"
PROTOCOL = "briefs/STREAM2_SELECTOR_PID_PROTOCOL_V2_1_2026_12_08.md"
P_MIN, P_MAX = 5, 199
NOT_RUN = "not_run_before_tag"
INF = 10 ** 9                      # stands for an infinite vanishing order (the form is identically zero)
MINUS = "−"
DELTA = "δ"
SLOTS = ("a1", "a2", "a3", "a4", "a6")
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


def split_line(line):
    """(equation field, trailing fields) of one text-layer line. Refuses what surrounds the equation unless it is a
    label `X:` / `Xδ :`, an equation number, the declaration of δ, or one final period."""
    chk(isinstance(line, str), "a line must be a string")
    s = line.strip(" ")
    m = LABEL_RE.match(s)
    if m:
        s = s[m.end():].strip(" ")
    fields = re.split(r" {3,}", s)
    eq, trailing = fields[0], fields[1:]
    for f in trailing:
        chk(TAG_RE.match(f) or PARAM_DECL_RE.match(f), f"unreadable text after the equation: {f!r}")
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


def _parse_term(toks, i, depth):
    prod, prev, n = sympy.Integer(1), None, 0
    while i < len(toks) and toks[i][0] in ("NUM", "VAR", "PAR", "LP"):
        kind, val, sp = toks[i]
        if kind == "NUM":
            chk(prev is None, {"NUM": "two numbers in a row: ambiguous, refused",
                               "EXP": "a number after an exponent: ambiguous, refused"}.get(
                prev, "a number that is neither at the start of a term nor an exponent: refused"))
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
            inner, j = _parse_sum(toks, i + 1, depth + 1)
            chk(j < len(toks) and toks[j][0] == "RP", "unbalanced bracket")
            e, j2 = _exponent(toks, j + 1, "RP")
            prod *= inner ** e
            prev, i = ("EXP" if j2 > j + 1 else "RP"), j2
        n += 1
    chk(n > 0, "empty term")
    return prod, i


def _parse_sum(toks, i, depth):
    total, sign = sympy.Integer(0), 1
    if i < len(toks) and toks[i][0] == "OP":
        chk(toks[i][1] == MINUS, "a leading '+': refused")
        sign, i = -1, i + 1
    while True:
        term, i = _parse_term(toks, i, depth)
        total += sign * term
        if i < len(toks) and toks[i][0] == "OP":
            sign, i = (1 if toks[i][1] == "+" else -1), i + 1
            continue
        return total, i


def read_equation(line, param=None):
    """One text-layer line -> the five coefficient tuples (a1, a2, a3, a4, a6), integers, low degree first.
    `param`: the value given to δ; a line that contains δ is refused when it is None."""
    eq, _ = split_line(line)
    toks = tokenize(eq)
    n_eq = [k for k, (kind, _, _) in enumerate(toks) if kind == "EQ"]
    chk(len(n_eq) == 1, "an equation has exactly one '='")
    sides = []
    for part in (toks[:n_eq[0]], toks[n_eq[0] + 1:]):
        chk(part, "empty side")
        val, j = _parse_sum(part, 0, 0)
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
def is_rational_square(fr):
    fr = Fraction(fr)
    return fr > 0 and isqrt(fr.numerator) ** 2 == fr.numerator and isqrt(fr.denominator) ** 2 == fr.denominator


def gate_G0(a, registered_coefficients, registered_signature, slot):
    """EQUALITY with the registered equation up to a rational square in one slot. Returns a dict; never raises on a
    mere mismatch."""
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
        elif not is_rational_square(ratio):
            reasons.append(f"the ratio {ratio} in {name} is not a non-zero rational square")
    return {"pass": not reasons, "ratio": None if ratio is None else str(ratio), "signature": sig_json(sig),
            "reasons": reasons}


def rule_RA(tp, side):
    """tp: {p: t_p} at good primes. At each split prime, (2p - t_p)/m must be n^2, n >= 1."""
    m = SIDES[side]["m"]
    sp = sorted(p for p in tp if is_split(p, side))
    n = {}
    for p in sp:
        q, r = divmod(2 * p - tp[p], m)
        n[p] = isqrt(q) if (r == 0 and q > 0 and isqrt(q) ** 2 == q) else None
    ok = [p for p in sp if n[p] is not None]
    return {"pass": bool(sp) and len(ok) == len(sp), "n_split": len(sp), "n_pass": len(ok),
            "first_fail": next((p for p in sp if n[p] is None), None), "pass_primes": ok, "n_p": n}


def record_RC(ra):
    """g = gcd of the n_p; None when RA does not pass (g is then undefined). A record, not a rule."""
    if not ra["pass"]:
        return None
    g = 0
    for v in ra["n_p"].values():
        g = gcd(g, v)
    return g


def rule_RB(tp, side, table, calibration=None):
    """As registered: calibrate on the calibration primes, then predict every other split good prime."""
    cal = tuple(calibration or SIDES[side]["calibration"])
    sp = sorted(p for p in tp if is_split(p, side))
    if any(p not in tp for p in cal):
        return {"pass": False, "calibration_primes": list(cal), "matching_at_calibration": [], "designated": None,
                "n_predicted": 0, "mismatch_primes": [], "note": "a calibration prime is not good for this model"}
    match = [lab for lab in LABELS[side] if all(table[lab][p] == tp[p] for p in cal)]
    if len(match) != 1:
        return {"pass": False, "calibration_primes": list(cal), "matching_at_calibration": match, "designated": None,
                "n_predicted": 0, "mismatch_primes": []}
    others = [p for p in sp if p not in cal]
    mism = [p for p in others if table[match[0]][p] != tp[p]]
    return {"pass": not mism, "calibration_primes": list(cal), "matching_at_calibration": match,
            "designated": match[0], "n_predicted": len(others), "mismatch_primes": mism}


def retired_RC_arm_form(g0, g1):
    """The rule v2 registered for the arms and v2.1 RETIRES: 'g = 1 for at least one of the two twists'.
    Kept only to show, on non-candidates, that it cannot fail once RB has passed (review F1)."""
    return 1 in (g0, g1)


def evaluate(S, mw_trace, side, table, without_mw=False):
    """RA, RB and the record g for one model on one side. Inert zeros are reported without weight."""
    chk(isinstance(mw_trace, int), "no registered Mordell-Weil trace for this surface: refused")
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
    return doc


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


class GateDecision:
    def __init__(self, allowed, reasons, markers=()):
        self.allowed, self.reasons, self.markers = bool(allowed), list(reasons), list(markers)

    def as_dict(self):
        return {"allowed": self.allowed, "reasons": self.reasons, "draft_markers_found": self.markers}


def find_entry(doc, name):
    for block in ("printed", "transcribed_from_image", "derived"):
        if name in doc[block] and isinstance(doc[block][name], dict):
            return block, doc[block][name]
    raise Refuse(f"no entry {name!r} in the refs file")


def model_from_entry(doc, name, gate=None, param=None):
    """The coefficients of one registered equation. An entry of role 'arm' is REFUSED unless `gate` is a
    GateDecision that allows: this is what keeps the arm lines unparsed before the tag."""
    block, e = find_entry(doc, name)
    if e.get("role") == "arm":
        chk(isinstance(gate, GateDecision) and gate.allowed, f"{name} is an arm equation: not parsed before the tag")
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
    return read_equation(text, param)


# ----------------------------------------------------------------------------------------------------------------
# The arm gate
# ----------------------------------------------------------------------------------------------------------------
# How SELECTOR.md states that it is a draft, read on 2026-12-08 (commit d6244ab). Each is enough to refuse.
DRAFT_MARKERS = [
    ("title_not_yet_frozen", re.compile(r"^# SELECTOR.*NOT YET FROZEN", re.M)),
    ("status_line_draft", re.compile(r"^\*\*Status:\*\* draft", re.M)),
    ("not_frozen_sentence", re.compile(r"Not frozen:")),
    ("no_tag_exists", re.compile(r"no tag exists")),
    ("stays_a_draft", re.compile(r"stays a DRAFT")),
    ("footer_freeze_N", re.compile(r"\bfreeze N\b")),
]
FROZEN_MARKER = re.compile(r"\bfreeze Y\b")


def selector_draft_markers(text):
    return [name for name, rx in DRAFT_MARKERS if rx.search(text)]


def arm_gate(arms_requested, selector_path=SELECTOR, tag=None, repo=None, source_problems=None):
    """Decides whether the arm mode may run. All five conditions are needed:
    (1) `--arms` was given; (2) SELECTOR.md carries none of DRAFT_MARKERS; (3) it states `freeze Y`;
    (4) `tag` names a git tag of `repo` whose SELECTOR.md is byte-identical to the file on disk;
    (5) the stored lines were compared with the text layers (`--verify-source`) and are verbatim:
        `source_problems` is the empty list (None = not compared).
    Fail closed: a frozen file worded in another way is refused until this function is changed in a reviewed commit."""
    reasons, markers = [], []
    if not arms_requested:
        reasons.append("--arms was not given")
    if source_problems is None:
        reasons.append("the stored lines were not compared with the source text layers (--verify-source)")
    elif list(source_problems):
        reasons.append(f"{len(list(source_problems))} stored line(s) differ from the source text layers")
    p = Path(selector_path)
    if not p.exists():
        reasons.append(f"{p.name} not found")
        return GateDecision(False, reasons)
    raw = p.read_bytes()
    text = raw.decode("utf-8")
    markers = selector_draft_markers(text)
    if markers:
        reasons.append(f"{p.name} declares itself a draft ({len(markers)} marker(s): {', '.join(markers)})")
    if not FROZEN_MARKER.search(text):
        reasons.append(f"{p.name} does not state 'freeze Y'")
    if tag is None:
        reasons.append("no --selector-tag: the freeze is T0's git tag on SELECTOR.md")
    else:
        repo = Path(repo) if repo is not None else p.parent
        try:
            ok = re.fullmatch(r"[A-Za-z0-9._/-]+", tag) is not None and not tag.startswith("-")
            r1 = ok and subprocess.run(["git", "-C", str(repo), "rev-parse", "-q", "--verify", f"refs/tags/{tag}"],
                                       capture_output=True)
            if not ok or r1.returncode != 0:
                reasons.append(f"git tag {tag!r} does not exist")
            else:
                r2 = subprocess.run(["git", "-C", str(repo), "show", f"refs/tags/{tag}:{p.name}"], capture_output=True)
                if r2.returncode != 0 or r2.stdout != raw:
                    reasons.append(f"{p.name} at tag {tag!r} is not the file on disk")
        except OSError as e:
            reasons.append(f"git not available: {e}")
    return GateDecision(not reasons, reasons, markers)


# ----------------------------------------------------------------------------------------------------------------
# One pair (model, registered twist): the code the arms will run, also run before the tag on stand-ins
# ----------------------------------------------------------------------------------------------------------------
def run_pair(doc, spec, key, gate=None, primes=None, tables=None):
    """G0, primes, counts, RA, RB and the record g for the model named by spec['entry'] and its registered twist.
    `gate` is passed to model_from_entry, which refuses an arm entry without it."""
    side, slot, factor = spec["side"], spec["slot"], spec["twist_factor"]
    m0 = model_from_entry(doc, spec["entry"], gate)
    m1 = scale_slot(m0, slot, factor)
    g0 = [gate_G0(m, spec["registered_coefficients"], spec["registered_signature"], slot) for m in (m0, m1)]
    out = {"arm": spec["arm"], "side": SIDES[side]["field"], "twist": spec["twist_reading"],
           "G0": {"0": g0[0], "1": dict(g0[1], note="forced: the twist is built from the read equation")},
           "equation": {name: pretty(c) for name, c in zip(SLOTS, m0)}}
    if "family_entry" in spec:
        fam = model_from_entry(doc, spec["family_entry"], gate, param=factor)
        out["family_line_reread"] = {"equal_to_built_twist": fam == m1,
                                     "note": "a re-reading of the printed family line, not a new test"}
        if "refused_twist" in spec:
            bad = model_from_entry(doc, spec["family_entry"], gate, param=spec["refused_twist"]["delta"])
            out["refused_twist"] = {"delta": spec["refused_twist"]["delta"],
                                    "G0": gate_G0(bad, spec["registered_coefficients"], spec["registered_signature"], slot)}
    if not all(g["pass"] for g in g0):
        out["verdict"] = "G0 failed: nothing is counted"
        return out
    if primes is None:
        sig0 = [signature(m) for m in (m0, m1)]
        primes = [p for p in primes_in_range() if all(signature(m, p) == s for m, s in zip((m0, m1), sig0))]
    out["primes"] = primes
    tables = tables or {side: character_table(side, primes)}
    res = []
    for tw, m in enumerate((m0, m1)):
        S = {p: S_p(m, p) for p in primes}
        ev = evaluate(S, 0, side, tables[side])
        ev.update({"pair_key": f"{key}/{tw}", "S_p": {str(p): v for p, v in S.items()}})
        res.append(ev)
    out["models"] = {"0": res[0], "1": res[1]}
    out["verdicts"] = {"G0": True, "RA": all(r["RA"]["pass"] for r in res), "RB": all(r["RB"]["pass"] for r in res)}
    out["record_RC"] = {"g": [r["g"] for r in res],
                        "reading": "S08 Observation 18, per model: N divides g, under H0-H3 of the protocol. A record."}
    return out


def run_arms(doc, gate, checker_sha, specs=None):
    """ARM MODE. Refuses unless `gate` allows. Reads the two registered equations, takes the primes good for the four
    models, and runs `run_pair` on each under one checker_sha. `specs` defaults to the arm records; the controls pass
    the stand-in records (with a gate obtained in a sandbox repository), which is the only way this function has run."""
    chk(isinstance(gate, GateDecision) and gate.allowed, "arm mode refused: " + "; ".join(getattr(gate, "reasons", ["no gate"])))
    specs = doc["registered_pairs"]["arms"] if specs is None else specs
    models = []
    for spec in specs.values():
        m0 = model_from_entry(doc, spec["entry"], gate)
        models += [m0, scale_slot(m0, spec["slot"], spec["twist_factor"])]
    sig0 = [signature(m) for m in models]
    chk(all(s is not None and is_minimal(s) for s in sig0), "an arm model is not minimal")
    primes = [p for p in primes_in_range() if all(signature(m, p) == s for m, s in zip(models, sig0))]
    excluded = [p for p in primes_in_range() if p not in primes]
    print("  primes good for the four models of this run:", primes, "excluded:", excluded)
    tables = {s: character_table(s, primes) for s in (3, 4)}
    arms = {}
    for name, spec in specs.items():
        r = run_pair(doc, spec, f"PID2.1/{name}", gate, primes, tables)
        block, e = find_entry(doc, spec["entry"])
        if block == "printed":
            eq_ref = {"file": e["file"], "lines": [x["line"] for x in e["lines"]],
                      "sha256_of_lines": [x["sha256"] for x in e["lines"]],
                      "pdf_sha256": doc["sources"][e["source"]]["pdf_sha256"]}
        else:
            eq_ref = {"block": block, "entry": spec["entry"], "note": "not a printed line"}
        r.update({"arm": name, "pair_key": f"PID2.1/{name}", "checker_sha": checker_sha,
                  "candidate_inputs": {"T_gram": spec["T_gram"], "equation": eq_ref,
                                       "model_over_Q": "the printed equation and its registered twist",
                                       "twist": spec["twist_reading"], "fibration_signature": spec["registered_signature"],
                                       "primes": primes, "calibration_primes": spec["calibration_primes"],
                                       "character_list": LABELS[spec["side"]]}})
        arms[name] = r
    v3, v4 = [r.get("verdicts") for r in arms.values()]
    labels = {"verdicts G0, RA, RB": "shared" if v3 == v4 else
              "differs, uses further inputs (equation, model over Q, twist)",
              "K, d_K, split / inert partition, twist type, size of the character list": "differs, function of T only",
              "S_p, designated label, g of each twist": "differs, uses further inputs (model over Q, twist, fibration); "
                                                        "never read as a datum of the surface",
              "signature": "differs, uses further inputs (choice of fibration)"}
    return {"arms": arms, "primes": primes, "excluded": excluded, "pairing_labels": labels}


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
    ident = {
        "K16x2 = (2/p) K16": all(surf["K16x2"]["S"][p] == kron(2, p) * surf["K16"]["S"][p] for p in surf["K16"]["good"]),
        "K12x-1 = (-1/p) K12": all(surf["K12x-1"]["S"][p] == kron(-1, p) * surf["K12"]["S"][p] for p in surf["K12"]["good"]),
        "E1 = (-1/p) E1m": all(surf["E1"]["S"][p] == kron(-1, p) * surf["E1m"]["S"][p] for p in surf["E1m"]["good"]),
        "NC4x4 = (2/p) NC4": all(surf["NC4x4"]["S"][p] == kron(2, p) * surf["NC4"]["S"][p] for p in surf["NC4"]["good"]),
        "K12 = E1m at the common primes": all(surf["K12"]["S"][p] == surf["E1m"]["S"][p] for p in surf["K12"]["good"]),
    }
    for tw in ("E1m3", "E1m4", "E1m36"):
        n_ok = 0
        sp = [p for p in surf["E1m"]["good"] if is_split(p, 3)]
        for p in sp:
            S = surf["E1m"]["S"][p]
            if 2 * p - S < 0 or 2 * p + S < 0:
                continue
            n, x = isqrt((2 * p - S) // 3), isqrt(2 * p + S)
            n_ok += surf[tw]["S"][p] in {S, (-S + 3 * n * x) // 2, (-S - 3 * n * x) // 2}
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
    for name, reg_key, expect in (("E1m", "E1m_as_X3", True), ("E1m3", "E1m_as_X3", True), ("E1m4", "E1m_as_X3", True),
                                  ("E1", "E1m_as_X3", False), ("K12", "E1m_as_X3", False), ("NC1", "E1m_as_X3", False),
                                  ("NC4", "NC4_as_X4", True), ("NC4x4", "NC4_as_X4", True), ("NC3", "NC4_as_X4", False)):
        r = gate_G0(surf[name]["a"], st[reg_key]["registered_coefficients"], st[reg_key]["registered_signature"],
                    st[reg_key]["slot"])
        g0[f"{name} vs {reg_key}"] = {"pass": r["pass"], "expected": expect, "ratio": r["ratio"], "reasons": r["reasons"]}
    for reg_key, slot, factor in (("E1m_as_X3", "a6", 2), ("E1m_as_X3", "a6", -1), ("NC4_as_X4", "a4", 2)):
        m = scale_slot(surf[st[reg_key]["entry"]]["a"], slot, factor)
        r = gate_G0(m, st[reg_key]["registered_coefficients"], st[reg_key]["registered_signature"], slot)
        g0[f"{st[reg_key]['entry']} with {slot} times {factor} vs {reg_key}"] = {
            "pass": r["pass"], "expected": False, "ratio": r["ratio"], "reasons": r["reasons"]}
    C.append(_control("G0-EQ", "gate G0 as an equality test, on stand-ins that are not candidates (a6 slot: E1m as the "
                      "registered record; a4 slot: NC4)",
                      "accepts the registered equation and its multiples by a rational square in the slot; refuses the rest",
                      g0, all(v["pass"] == v["expected"] for v in g0.values()),
                      "the slot comparison or the square test are wrong. It cannot test H1, and against the arm records "
                      "it accepts no non-candidate"))
    # --- the pair code of the arm mode, on stand-ins
    dry = {k: run_pair(doc, st[k], f"PID2.1/DRYRUN/{k}") for k in ("E1m_as_X3", "NC4_as_X4")}
    d3, d4 = dry["E1m_as_X3"], dry["NC4_as_X4"]
    okd = (d3.get("verdicts") == {"G0": True, "RA": True, "RB": True}
           and d3["models"]["0"]["S_p"] == {str(p): v for p, v in surf["E1m"]["S"].items()}
           and d3["models"]["1"]["S_p"] == {str(p): v for p, v in surf["E1m3"]["S"].items()}
           and d4.get("verdicts") == {"G0": True, "RA": False, "RB": False}
           and d4["family_line_reread"]["equal_to_built_twist"] and not d4["refused_twist"]["G0"]["pass"])
    C.append(_control("DRY-RUN", "the pair code of the arm mode (`run_pair`) on two stand-ins: E1m with a6 -> 9 a6, NC4 "
                      "with a4 -> 4 a4 and its family line",
                      "E1m: G0, RA, RB pass, counts equal to those of E1m and E1m3; NC4: G0 passes, RA and RB fail, the "
                      "family line with delta = 4 is the built twist, delta = 2 is refused by G0",
                      {k: {kk: v[kk] for kk in ("verdicts", "record_RC", "family_line_reread", "refused_twist", "primes")
                           if kk in v} for k, v in dry.items()}, okd,
                      "the pair code differs from the control code path"))
    report = {
        "primes": {"range": [P_MIN, P_MAX], "all": allp,
                   "excluded_by_surface": {n: surf[n]["bad"] for n in COUNTED if surf[n]["bad"]}},
        "surfaces": {n: {"equation": {name: pretty(c) for name, c in zip(SLOTS, surf[n]["a"])},
                         "signature": sig_json(surf[n]["signature"]), "mw_trace": surf[n]["mw_trace"],
                         "n_good_primes": len(surf[n]["good"]), "excluded": surf[n]["bad"],
                         "S_p": {str(p): v for p, v in surf[n]["S"].items()}} for n in COUNTED},
        "character_tables": {SIDES[s]["field"]: {lab: {str(p): v for p, v in tables[s][lab].items()} for lab in LABELS[s]}
                             for s in (3, 4)},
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


def build_certificate(doc, report, gate):
    rep = {k: v for k, v in report.items() if k != "_raw"}
    sha = sha_file(Path(__file__))
    refusals = reader_controls(doc)
    arm = {"arm": None, "pair_key": NOT_RUN, "checker_sha": NOT_RUN, "candidate_inputs": NOT_RUN, "verdicts": NOT_RUN,
           "S_p": NOT_RUN, "equation_parsed": NOT_RUN}
    return {
        "certificate": "PID_REGRESSION_CONTROLS", "checker": "checkers/check_pid_regression.py",
        "checker_version": CHECKER_VERSION, "checker_sha256": sha, "date": AUDIT_DATE, "protocol": PROTOCOL,
        "tier": "B",
        "tier_note": "B (computed here) for the counts and the rule outcomes on the controls; the identification of "
                     "each derived control equation with a surface of the literature is a reading (C)",
        "status": "CONTROLS ONLY. Non-regression test of an equation reader and of a point counter, run on surfaces "
                  "that are not candidates. Nothing was read, counted or evaluated on a model of X3 or X4. The arm mode "
                  "is gated and has not run.",
        "verdict": "CONTROLS_CONFORM" if rep["all_controls_conform"] and all(refusals.values()) else "CONTROLS_NOT_CONFORM",
        "order_checked": {"primes": [P_MIN, P_MAX], "note": "every 'passes' is at the split good primes in this range"},
        "arm_gate": dict(gate.as_dict(), selector_sha256=sha_file(SELECTOR) if SELECTOR.exists() else None,
                         asked_with="arms_requested = False, stored lines not compared, no tag (default mode)"),
        "arm_gate_if_arms_were_requested_today": dict(
            arm_gate(True, SELECTOR, None, REPO, []).as_dict(),
            asked_with="arms_requested = True, stored lines taken as verbatim, no tag; the gate function only, "
                       "nothing is run"),
        "arms": {"X3": dict(arm, arm="X3"), "X4": dict(arm, arm="X4")},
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
            "the arm branch of main and the reading of the three stored arm lines: never executed (run_arms and "
            "run_pair have run on two stand-ins only)",
            "G0 against the arm records: it accepts no non-candidate, so it has no positive control outside the arms",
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


def main(argv=None):
    ap = argparse.ArgumentParser(description="P-ID v2.1 non-regression controls (default) or gated arm mode.")
    ap.add_argument("--arms", action="store_true", help="arm mode; refused unless the gate allows (see arm_gate)")
    ap.add_argument("--selector-tag", default=None, help="the git tag by which T0 froze SELECTOR.md")
    ap.add_argument("--verify-source", type=Path, default=None, metavar="R2_ROOT",
                    help="also compare every stored line with the text layers under this directory")
    ap.add_argument("--check", action="store_true", help="recompute and compare with the stored certificate; write nothing")
    a = ap.parse_args(argv)
    try:
        doc = load_refs()
    except Refuse as e:
        print("REFUSED:", e)
        return 2
    problems = None
    if a.verify_source is not None:
        problems = verify_source(doc, a.verify_source)
        for pb in problems:
            print("  SOURCE DIFFERS:", pb)
        print(f"  stored lines against the source files: {'verbatim' if not problems else 'NOT verbatim'}")
        if problems:
            return 1
    gate = arm_gate(a.arms, SELECTOR, a.selector_tag, REPO, problems)
    if a.arms:
        if not gate.allowed:
            print("ARM MODE REFUSED:")
            for r in gate.reasons:
                print("  -", r)
            return 3
        report = compute_controls(doc)
        if not report["all_controls_conform"]:
            print("ARM MODE NOT STARTED: a control is not conform (verdict of both arms: inconclusive)")
            return 1
        sha = sha_file(Path(__file__))
        try:
            res = run_arms(doc, gate, sha)
        except Refuse as e:
            print("ARM MODE STOPPED before any count:", e)
            return 2
        cert = {"certificate": "PID_REGRESSION_ARMS", "checker": "checkers/check_pid_regression.py",
                "checker_sha": sha, "date": AUDIT_DATE, "protocol": PROTOCOL, "arm_gate": gate.as_dict(),
                "selector_tag": a.selector_tag, "result": _jsonable(res),
                "reading": "a non-regression test of a reader and a counter; no information on d beyond the reading of "
                           "the fibres; nothing about selection or physics"}
        CERT_ARMS.write_text(json.dumps(cert, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        print("wrote", CERT_ARMS)
        return 0
    try:
        report = compute_controls(doc)
    except Refuse as e:
        print("REFUSED:", e)
        return 2
    # the certificate records the gate as asked in default mode, whatever flags were given: identical inputs give an
    # identical certificate
    cert = _jsonable(build_certificate(doc, report, arm_gate(False, SELECTOR, None, REPO)))
    print(f"  primes {P_MIN}..{P_MAX}: {len(report['primes']['all'])}; excluded by surface: {report['primes']['excluded_by_surface']}")
    for name, why in cert["reader"]["refused_printed_lines"].items():
        print(f"  reader refuses {name}: {why}")
    for c in report["controls"]:
        print(f"  {'conform    ' if c['conform'] else 'NOT CONFORM'} {c['id']}: {c['what']}")
    print("  arm gate today:", "ALLOWED" if gate.allowed else "refused", "|", "; ".join(gate.reasons))
    print("  arms X3, X4:", NOT_RUN)
    text = json.dumps(cert, indent=1, ensure_ascii=False) + "\n"
    if a.check:
        same = CERT.exists() and CERT.read_text(encoding="utf-8") == text
        print("stored certificate identical to the recomputation:", same)
        return 0 if same and cert["verdict"] == "CONTROLS_CONFORM" else 1
    CERT.write_text(text, encoding="utf-8")
    print("wrote", CERT)
    print("verdict:", cert["verdict"])
    return 0 if cert["verdict"] == "CONTROLS_CONFORM" else 1


if __name__ == "__main__":
    sys.exit(main())
