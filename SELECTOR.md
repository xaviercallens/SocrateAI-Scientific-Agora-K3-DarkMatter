# SELECTOR — DRAFT, NOT FROZEN

**Status:** draft by the Stream 2 session, 2026-12-04, from the owner's memo of 2026-12-02 (§1 bis). **Not frozen.**
- **Scope decided:** T0 chose option B the same day (D44′, `briefs/T0_DECISIONS_2026_12_04_STREAM2.md`). The selector of record is
  C6's AM-10, minimal |disc T| across the Tier-A register, verified by `C6_CROSSFAMILY_SELECTOR.json`. §1 and §2 below restate it
  and may be relied on.
- **Still open:** §3's failure criterion and §2's arm template. T0 freezes this file, under a git tag, once both are given.

## 1. Selector

**Attractor selector:** minimise the discriminant of the charge form under positivity. In cooper_s7 it coincides with SEL-D:
D = −3, T = A₂, at z = ∞ (`data/certificates/C6_SELECTOR_COMPARISON.json`). It is the surface X₃ = Inose(E_ω × E_ω) of
LeanMaster's `smallest_black_hole`. The agreement is forced and is not corroboration (C6). The physical reading, "the charges fix the
geometry", is **Tier C**.

**Scope across families: decided, option B (AM-10, D44′).** Minimal |disc T| across {cooper_s7, cooper_s10} selects X₃ (3 < 4, no
tie; checker `check_C6_selector_crossfamily.py`). This is a selector rule, not a score (K3_CRITERIA §4, D31′).

## 2. Control arm

X₄ = Inose(E_i × E_i), D = −4, T = ⟨2⟩ ⊕ ⟨2⟩: cooper_s10's SEL-D pick (same certificate; it is the same surface because a singular K3
is fixed by its T, Shioda–Inose, Tier L; named X₄ in `SELECTED_K3_IDENTIFICATION.json`). It runs beside X₃ with the same protocol. It
is a control, not a co-candidate, and it stays in the register (AM-10).

**Arm template** (Arm V / Arm P / Arm 0 of "the K3 review"): `TBD-AT-FREEZE` — the template was not found in the program repositories.

## 3. Fallback

**Symmetric selector:** the Fricke fixed point on the period modulus. It is known to be ambiguous at N = 7: W₇ gives two surfaces,
D = −28 and D = −7 (C6, AM-6; audit clause F8).

**D3 record (2026-12-05, `briefs/STREAM2_D3_FRICKE_FALLBACK_2026_12_05.md`, `D3_FRICKE_FALLBACK.json`):**
- On X₀(7)\*, W₇ fixes two elliptic points, D = −28 and D = −7: ambiguous.
- On X₀(10)\*, W₁₀ fixes one, D = −40, which has two Γ₀(10)-classes: unique on the quotient curve, not on X₀(10).
- Neither X₃ nor X₄ is a Fricke point.

The freeze therefore also needs: a tiebreak at N = 7, or the acceptance of two surfaces; the curve on which fixed points are
counted; and the fallback's scope across families under AM-10.

**Activated only if:** `TBD-AT-FREEZE` — the pre-registered failure criterion of the attractor arm against its paired control.
It must name the observable or check, its threshold, and the verdicts "failed", "passed" and "inconclusive", before any computation
that could inform it.

## 4. What may start before the freeze

D3: the fixed points of W_N, and the Gauss–Bonnet arithmetic for Γ₀(7)+ and Γ₀(10)\* (the memo's "Γ₀(10)+" in Conway–Norton notation; the Fricke-only Γ₀(10)+10 fails it). It needs no
selector, and it was run on 2026-12-05 (§3). Nothing that uses X₃
as "the" K3 starts before the freeze.

## 5. What this file does not do

It does not edit C6 or the ledger: AM-10 and ledger item 15 do that. It defines no score. It attaches no observable to X₃ or X₄
(ledger item 4; F5b stands).

*Generated-by: Claude (Opus 5.5), 2026-12-04 | Verified-by: the certificate fields quoted, read at `9ac7e1f` | Reviewed-by: T0 Y (scope, D44′), freeze N*
