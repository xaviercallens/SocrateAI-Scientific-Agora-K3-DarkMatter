# D3 — Gauss–Bonnet of the two family curves and the Fricke fixed points (the fallback's candidates)

**Date:** 2026-12-05 · **From:** Stream 2 (session) · **To:** T0 · **Status:** RECORD, NOT A GATE, Tier B. It is run before
`SELECTOR.md` is frozen, which its §4 allows: D3 needs no selector. It freezes nothing, scores nothing and ranks nothing.
**Checker:** `checkers/check_D3_fricke_fallback.py` → `data/certificates/D3_FRICKE_FALLBACK.json`, with 8 controls in
`checkers/test_D3_fricke_fallback_controls.py`. **Inputs:** `ELLIPTIC_POINTS_ARE_CM.json` (stabilisers, with their
determinants) and `CM_COMPLETENESS.json`. No value is typed.

## Notation first (standing rule 4)

The memo of 2026-12-02 asks for "Gauss–Bonnet pour Γ₀(7)+7 et Γ₀(10)+". The two conventions read "Γ₀(10)+" differently.
- **The memo follows Conway–Norton.** There "N+" is Γ₀(N) extended by all its Atkin–Lehner involutions, and "N+e" by W_e alone, so
  the memo's "Γ₀(10)+" is **Γ₀(10)\***, the quotient by W₂, W₅ and W₁₀.
- **This repository writes Γ₀(n)+ for the Fricke extension alone** (Dolgachev/Doran; `DEEPTHINK_ALIGNMENT_BRIEF_S10_COMPOSITE_LEVEL_2026_08_01.md`).
  In its notation the memo's group is Γ₀(10)\*, and Γ₀(10)+ would be Γ₀(10)+10.

The computation uses Γ₀(10)\*, the group the memo names in Conway–Norton's notation.
- With cooper_s10's elliptic orders (2, 2, 4), Γ₀(10)\* satisfies the exact orbifold identity (area/2π = 3/4 = 3/4).
- The Fricke-only Γ₀(10)+10 fails it (3/2 against 7/4). It is kept as a control so that the notation cannot be misread.
- Audit clause F6 recorded this on 2026-09-21, and this checker recomputes it.
- For N = 7 the two notations agree: Γ₀(7)+ = Γ₀(7)\*, orders (2, 2, 3), 2/3 = 2/3.

## The fixed points of W_N among the elliptic points

A point is fixed by W_N on the family curve iff its stabiliser contains an element of determinant N. The checker also requires
that element to be an involution: trace 0, order 2.

| family | curve | W_N-fixed elliptic points (z, D₀) | Γ₀(N)-classes at D₀ | points on X₀(N)\* | fallback candidates |
|---|---|---|---|---|---|
| cooper_s7 | X₀(7)\* | z = 1/27, D₀ = −28; z = −1, D₀ = −7 | 1; 1 | 1; 1 | **2, ambiguous** |
| cooper_s10 | X₀(10)\* | z = 1/16, D₀ = −40 | 2 | 1 | **1, unique on X₀(10)\*** |

The selected surface X₃ and the control arm X₄ (both at z = ∞) are **not** Fricke points: their stabilisers carry determinants
{1} and {1, 2}.

## What this means for the freeze (for T0; nothing is decided here)

1. **At N = 7 the fallback is ambiguous**, as the memo says. Two surfaces, D = −28 and D = −7, are both single points on the
   curve. A fallback that is to name one surface needs a tiebreak, adopted by its own T0 text with the alternatives listed
   beside it (AM-6). No tiebreak is proposed here.
2. **At N = 10 the fallback is unique on the quotient curve X₀(10)\*** (D = −40). On X₀(10) itself, D = −40 has two Γ₀(10)
   classes. The fallback's definition must therefore say on which curve its fixed points are counted.
3. **Under AM-10 the fallback also needs a scope across the families**: is it applied to the selected family only, or across
   both? The memo's "ambiguous from N = 7" describes the selected family.

These three points join the failure criterion and the Arm template as items for the freeze of `SELECTOR.md` §3.

## Not claimed

- No definition of the fallback, and no tiebreak.
- No claim that the fallback is or is not triggered.
- No physical reading (ledger item 4, F5b).
- No count of fixed points of W_N on X₀(N) beyond the Γ₀(N)-class counts read from `CM_COMPLETENESS.json`.

*Generated-by: Claude (Opus 5.5), Stream 2 session | Verified-by: `check_D3_fricke_fallback.py` (exit 0) + 8 controls (exit 0);
producer = verifier, not externally checked | Reviewed-by: T0 N*
