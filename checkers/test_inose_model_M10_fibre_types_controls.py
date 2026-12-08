#!/usr/bin/env python3
"""
test_inose_model_M10_fibre_types_controls.py -- controls for
checkers/check_inose_model_M10_fibre_types.py

  P0  real run; every special x has orders equal to INOSE_MODEL_M10.json and types summing to 24
  P1  y^2 = X^3 + t on a rational elliptic surface (weight 1): one II at 0, one II* at infinity
  P2  y^2 = X^3 - 3 X + 2 t (weight 1): two I1 and one II* at infinity
  P3  the lookup on five further rows of the table: III, I0*, I2*, IV*, III*
  N1  W_x with t^5 replaced by t^6: non-minimal at t = 0, refused
  N2  an inconsistent triple of orders, (1, 1, 5): refused
  N3  vanishing order not uniform along a factor: refused
  N4  the squarefree decomposition over Q(sqrt 2) returns the planted multiplicities
  N5  the output depends on the table: with the rows II and III exchanged the types at
      the roots of N change (or the lookup refuses)
  N6  a reducible "factor" is refused (the field arithmetic needs an irreducible modulus)
"""
import json
import sys
from pathlib import Path

import sympy as sp

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "checkers"))

import check_inose_model_M10_fibre_types as ft  # noqa: E402

failures = []
X, T = ft.X, ft.T
ROWS = json.loads(ft.TABLE.read_text())["rows"]


def check(name, cond, detail=""):
    print(f"  {'ok   ' if cond else 'FAIL '} {name}" + (f"  ({detail})" if detail and not cond else ""))
    if not cond:
        failures.append(name)


def refused(name, fn, needle):
    try:
        fn()
        check(name, False, "not refused")
    except ft.Refuse as e:
        check(name, needle in str(e), f"refused for another reason: {e}")


res = ft.run()
ok = all(sum(s["orders"]) == 24 and len(s["types"]) == len(s["orders"]) for s in res["special_x"])
check("P0 real run; orders sum to 24 at every special x", ok and res["generic_x"]["types"].count("I1") == 4)

pl = ft.places(sp.Integer(0) * T, T, X, ROWS, weight=1)
check("P1 y^2 = X^3 + t: II at 0 and II* at infinity", ft.summary(pl) == ["II*", "II"], str(ft.summary(pl)))
pl = ft.places(sp.Integer(-3) + 0 * T, 2 * T, X, ROWS, weight=1)
check("P2 y^2 = X^3 - 3X + 2t: II*, I1, I1", ft.summary(pl) == ["II*", "I1", "I1"], str(ft.summary(pl)))
look = {(1, 2, 3): "III", (2, 3, 6): "I0*", (2, 3, 8): "I2*", (3, 4, 8): "IV*", (3, 5, 9): "III*"}
check("P3 five further rows of the table", all(ft.fibre_type(*k, ROWS) == v for k, v in look.items()))

refused("N1 non-minimal variant refused", lambda: ft.run(tamper="nonminimal"), "non-minimal")
refused("N2 inconsistent orders refused", lambda: ft.fibre_type(1, 1, 5, ROWS), "inconsistent")
K = ft.KT(X)
refused("N3 non-uniform vanishing order refused",
        lambda: K.val_along(K.lift(T - 1), K.lift((T - 1) * (T + 1)), "ctl"), "not uniform")
K2 = ft.KT(X ** 2 - 2)
dec = K2.sqf(K2.lift((T - X) * (T + 2) ** 2 * (T ** 2 + 1) ** 3))
check("N4 squarefree decomposition over Q(sqrt 2)", sorted((len(g) - 1, m) for g, m in dec) == [(1, 1), (1, 2), (2, 3)],
      str([(len(g) - 1, m) for g, m in dec]))

swapped = [dict(r, type={"II": "III", "III": "II"}.get(r["type"], r["type"])) for r in ROWS]
_, Np, Mp, delta = ft.load_model()
a = -3 * Np * T ** 4
b = T ** 5 * (T ** 2 - 2 * Mp * T + delta)
real = ft.summary(ft.places(a, b, Np, ROWS))
try:
    alt = ft.summary(ft.places(a, b, Np, swapped))
except ft.Refuse:
    alt = None
check("N5 the types at the roots of N depend on the table", real.count("II") == 2 and alt != real)
refused("N6 reducible modulus refused", lambda: ft.KT(X ** 2 - 1), "not irreducible")

print(f"\n{len(failures)} failure(s)" if failures else "\nall controls behave as designed")
sys.exit(1 if failures else 0)
