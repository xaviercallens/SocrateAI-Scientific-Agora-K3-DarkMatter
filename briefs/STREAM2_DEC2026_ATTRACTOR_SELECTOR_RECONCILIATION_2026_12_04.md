# The December 2026 selector decision against the ledger: what is already adopted, what needs a T0 text

**Date:** 2026-12-04 · **From:** Stream 2 (session) · **To:** T0 (Xavier) · **Status:** reconciliation record, flagged under the
escalation rule of `CLAUDE.md`. **Nothing in `K3_CRITERIA.md`, the ledger of `CLAUDE.md`, or any certificate has been touched.**
`SELECTOR.md` is added as a **DRAFT, not frozen**.

> **ANSWERED 2026-12-04 (D44′):** T0 chose **option B**, verbatim *"va pour B considerant notre nouvelle capacite de tester plus
> avec notre boucle"*. Executed as AM-10 and ledger item 15 (`briefs/T0_DECISIONS_2026_12_04_STREAM2.md`). The failure criterion and the
> arm template are still open. The text below is left as written; its "nothing touched" describes the state before the answer.

## The directive, as written

The owner's memo of 2026-12-02 ("Évolution du programme SocrateAI après la veille de décembre 2026", §1 bis; not in this repository)
says, in substance:

- the program retains the **attractor selector**, which minimises the discriminant of the charge form under positivity and selects
  the smallest black hole, X₃ = Inose(E_ω × E_ω), D = −3, τ = ω, T = A₂;
- the control arm is X₄ = Inose(E_i × E_i), D = −4, τ = i, evaluated in parallel on the Arm V / Arm P / Arm 0 template of the
  K3 review;
- the fallback is the symmetric selector (the Fricke fixed point), ambiguous from N = 7 because W₇ has two fixed points. It is
  activated only if the attractor selector fails its paired control, with that failure criterion pre-registered in `SELECTOR.md`;
- the agent drafts `SELECTOR.md`, T0 freezes it, and the D3 computations then start.

## Verified against this repository (standing rule 4: a directive's artifacts are checked before it is executed)

| directive item | found | where |
|---|---|---|
| a minimal-discriminant selector | **yes, already adopted within a family**: AM-8, SEL-D "minimal \|disc T\|" | `K3_CRITERIA.md` C6, selector clause; ledger item 9 |
| its value on cooper_s7: D = −3, T = A₂ | **yes**: `SEL-D/D = -3`, reduced form (1, 1, 1), unique on the curve, curve-complete | `data/certificates/C6_SELECTOR_COMPARISON.json` |
| its value on cooper_s10: D = −4 | **yes**: `SEL-D/D = -4`, reduced form (1, 0, 1), i.e. T = ⟨2⟩ ⊕ ⟨2⟩ | same certificate |
| the attractor mechanism, X₃ as the smallest black hole | **yes, in LeanMaster**: `smallest_black_hole` (p² = q² = 2, p·q = 1 gives T = A₂ = T(X₃), D = −3) | LeanMaster `DualScaleDyons/AttractorCharges.lean` (last change `eb791e7`); cited beside SEL-D in `briefs/STREAM2_AM8_SELECTOR_COMPARISON_2026_09_28.md` |
| X₄ = Inose(E_i × E_i) is cooper_s10's SEL-D pick | **as a lattice fact**: a singular K3 is fixed by its T (Shioda–Inose, Tier L), and the s10 pick has T = ⟨2⟩ ⊕ ⟨2⟩ | needs no new computation; to be stated with its Tier L source |
| the Fricke fallback, two fixed points at N = 7 | **yes**: W₇ gives two surfaces, D = −28 and D = −7 | `K3_CRITERIA.md` C6 selector clause (AM-6), audit clause F8 |
| the Arm V / Arm P / Arm 0 template of "the K3 review" | **not found** in this repository or in the other program repositories on this machine | — |

## Reading: one part is already adopted, one part is new

1. **Within cooper_s7, the attractor selector and SEL-D pick the same surface (D = −3, T = A₂).** Nothing new is adopted by
   repeating it. Their agreement is not corroboration: both minimise |D| over the same CM points (C6, "not corroboration").
   The memo's reason, "the charges fix the geometry", is a physical reading, **Tier C**. Two records sit beside it:
   - D33′ (2026-11-29) found that the proposed "physical reason for AM-8's selection" did not survive;
   - ledger item 4 still bars mapping any CM point to an observable.
2. **The new part is across families.** Choosing X₃ (cooper_s7's pick) with X₄ (cooper_s10's pick) as its control is an ordering of
   the two families by |D|. Four texts bar that today:
   - C6: "not a ranking — no ordering by |D|, no preference between families";
   - ledger item 8: no ranking of cooper_s7 over cooper_s10;
   - ledger item 9: a within-family floor only, "no cross-family ranking";
   - ledger item 13 / D31′: scoring not adopted; s7 and s10 tie on every hard gate.
   Each of them says that widening needs its own T0 text. **The memo is T0's own text, but it does not name these clauses.** Writing
   them in on its behalf would be improvising, so this brief asks instead.

## What T0 can answer (one sentence suffices; each option is reversible by one T0 sentence)

- **Option A: pairing, not ranking (the conservative reading).**
  - X₃ is the program's working object.
  - X₄ is run beside it on every computation, with the same protocol.
  - No statement orders the two families.
  - The fallback is triggered only by a named, pre-registered failure of X₃'s own protocol.
  - C6 and ledger items 8, 9 and 13 stay as written; `SELECTOR.md` records this reading.
- **Option B: a cross-family selector (a widening).**
  - A new amendment (AM-10) to C6 adopts "minimal |disc T| across the register families".
  - Ledger items 8, 9 and 13 get dated notes saying they are narrowed.
  - The outputs of the other selectors are listed beside it, as AM-6 requires.
  - Under the same rule, cooper_s10 would no longer be a co-equal candidate.
- **Option C: defer.** `SELECTOR.md` stays a draft. D3 (the fixed points of W_N, Gauss–Bonnet for Γ₀(7)+7 and Γ₀(10)+) runs anyway,
  since it needs no selector.

Also needed at the freeze, whatever the option:
- the **failure criterion** of the attractor arm, which triggers the fallback;
- the **Arm template**, or its replacement.

The draft leaves both as `TBD-AT-FREEZE`, and the session does not invent them.

## Not claimed

No candidate is preferred by this brief; no observable is attached to X₃ or X₄; no certificate is re-emitted; C6, the ledger and
`TODO.md`'s existing entries are unchanged (one line added under "Open — needs a human").

*Generated-by: Claude (Opus 5.5), Stream 2 session, 2026-12-04 | Verified-by: the certificate fields and the Lean declaration
quoted above, read at `9ac7e1f` and LeanMaster `eb791e7`; producer = verifier, not externally checked | Reviewed-by: T0 N*
