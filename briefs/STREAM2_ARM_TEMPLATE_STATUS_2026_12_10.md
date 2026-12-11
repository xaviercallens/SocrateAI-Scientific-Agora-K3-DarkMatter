# Arm template (SELECTOR.md §2): what is written, why it is NOT POSABLE, what would make it posable (2026-12-10)

**Origin.** On 2026-12-10 the session's report offered three next steps. The first was "(a) write the arm template, the only
thing blocking condition 2". The owner answered « Do a and B and c ».

**Correction, in band.** That offer was wrong. The template is **already written**, in the frozen `SELECTOR.md` §2 (tag
`selector-freeze-2026-12-09`), from the K3 review (`docs/literature/external_reviews/FABLE51_K3_SELECTION_REVIEW_2026_09_21.md`
l. 404–412). For each surface S in {X₃, X₄}:
- Arm V(S): S itself;
- Arm P(S): a nearby non-CM member of the same family, matched on every continuous quantity;
- Arm 0(S): a generic member of the family;
- kill rule: if V and P cannot be matched, no claim.

What blocks it is not missing text. `briefs/EXTERNAL_REVIEW_FABLE51_AUDIT_AND_DIRECTIONS_2026_09_27.md` §3 item 4 says:
> « It needs an observable evaluated at a CM point; ledger item 4 / F5b: no observable exists, and no member of C6 maps to one.
> The design is recorded as the pre-registration template for whenever one does (pin protocol, rule 5). The purely lattice
> version is vacuous — the rank jump is by construction. »

Writing a template would therefore change nothing. Nothing is written into `SELECTOR.md`, which stays frozen.

## Consequence for T0's level 1, condition 2

The condition reads: « Le bras de contrôle X₄ satisfait exactement les mêmes critères de sélection que X₃ à l'issue du test
apparié Arm V / Arm P / Arm 0 ». It cannot be evaluated while the template cannot be posed. T0's level 1 therefore stays at
« aucun échec établi », with condition 2 « non évaluable ».

**Disclosed, for T0, and not applied here.** Suppose « critères de sélection » were read as the hard gates, outside the paired
test. Then `SEL_D45_L1_INTEGRITY.json` already shows that cooper_s10 (X₄'s family) satisfies exactly the same gates as
cooper_s7 (C1, C2, C3b and T3 pass on both). Under that reading, condition 2 would be « réalisée », level 1 would fail, and
T0's switching rules would activate the Fricke fallback.

The clause, however, says « à l'issue du test apparié Arm V / Arm P / Arm 0 ». That test is arm-level, and the hard gates are
family-level. The session does not apply this reading. It is flagged because the consequence is large.

## What would make the template posable (options for T0)

| Option | What it takes | Effect |
|---|---|---|
| **A1. Admit a Layer T** (version ≥ 1; ledger item 5, pin protocol; SELECTOR.md §3, level 2, condition 1) | A T0 text admitting a translation in which the arithmetic of T enters an observable, with every hypothesis set pinned to its source; tier C | Makes Arm V / P / 0 posable, and with it condition 2 and level 2. Prior knowledge: the 12-08 reading packages found no quantity that passes T0's four questions. The candidate DualScale TE-1 (e) (K3×K3 flux vacua) is the one left to examine, and the nearest K3×K3 quantity fails questions (b) and (c) |
| **A2. Amend §2 to accept a lattice-level arm test** | A T0 amendment of the frozen text | Not recommended: §2 and the 09-27 audit call the lattice-only version vacuous, since the rank jump is built in |
| **A3. Keep NOT POSABLE (status quo)** | Nothing | Condition 2 stays « non évaluable », and T0's level 1 stays « aucun échec établi ». Under T0's switching rules, a level-2 failure would leave the selector recorded as a pure mathematical result, without a physical claim |

**Recommendation: A3 now.** A1 is pursued only through the reading of TE-1 (e) against the four questions, with no computation
on X₃ or X₄.

## What this does not do

- It does not edit `SELECTOR.md`.
- It evaluates nothing.
- It allows no physical reading (ledger item 4; F5b).
- It adopts no reading of condition 2.

*Generated-by: Claude (Sonnet 5.5), Stream 2, 2026-12-10 | Verified-by: quotations checked against the files cited | Reviewed-by: T0 N*
