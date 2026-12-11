# T0 decisions 2026-12-11 — D49′: condition 2 of T0's level 1 is read as the hard gates; D50′: A1 widened

**Date:** 2026-12-11. **Owner:** T0.

**Taken by:** T0, answering four questions put to them by the session (AskUserQuestion) after part 3 of the Layer T scouting
(`briefs/STREAM2_LAYER_T_V1_SCOUTING_2026_12_10.md`, PR #113). Nothing was delegated; the session only executes.

| # | Question (short) | T0's answer (option label, verbatim) |
|---|---|---|
| 1 | Merge PR #113? | « Yes, merge once CI is green (Recommended) » |
| 2 | Reading of condition 2 of T0's level 1 | « Hard gates C1/C2/C3b/T3 » |
| 3 | After A1 | « A1 widened » |
| 4 | Next period-toolbox target (DualScale `k3_astro/`, outside the selector) | « Samart banana K3 (Recommended) » |

Item 1 is an action, executed only after green CI. Item 4 belongs to the DualScale `k3_astro/` programme. The sealing clause of
SELECTOR.md §3 bars it from the selector, and it is recorded here only so that the list is complete.

## D49′ — « critères de sélection » in condition 2 are the hard gates

**The text (SELECTOR.md §3, T0's criterion, frozen at tag `selector-freeze-2026-12-09`):**

> 2. Le bras de contrôle $X_4$ satisfait exactement les mêmes critères de sélection que $X_3$ à l'issue du test apparié Arm V / Arm P / Arm 0.

**What T0 was shown before choosing** (the option's description, verbatim): « X₄ passes the same hard gates as X₃ (D45
certificate « passed »), so condition 2 is réalisée. Level 1 then FAILS and the Fricke fallback activates, with the N = 7
ambiguity to resolve (W₇ has two fixed points). »

The other option was the literal reading: the paired arm test, which cannot be posed, leaving condition 2 « non évaluable ». The
session recommended that reading; T0 chose the hard gates.

**Executed as:**
- the checker `checkers/check_SEL_L1_condition2_hard_gates.py`;
- its controls `checkers/test_SEL_L1_condition2_hard_gates_controls.py` (12/12);
- the certificate `data/certificates/SEL_L1_CONDITION2_HARD_GATES.json`.

The set is C1, C2, C3-symbolic (certified by C3b) and T3. C6 is outside it by T0's choice: C6 is the selector itself, so including
it would make the condition unrealisable by construction. « Exactement les mêmes » is implemented as follows:
- every gate is pass or fail on both arms;
- the set of gates passed by cooper_s10 equals the set passed by cooper_s7;
- any absent, DRAFT or RETRACTED input gives « non évaluable », never « réalisée ».

**Result, read from the certificate:**
- Both arms pass C1, C2, C3 and T3, so condition 2 is **réalisée**.
- Condition 1 is recomputed under D47′ and stays « non réalisée ».
- T0's level 1 is therefore **in failure**.
- By SELECTOR.md §3 (« The fallback is activated by a failure of D45′ level 1, or of T0's level 1 »), **the Fricke fallback is
  activated**.

The consequences are recorded in `briefs/STREAM2_SEL_L1_FALLBACK_ACTIVATION_2026_12_11.md`.

**Disclosed in band: under this reading the attractor pick cannot survive level 1.** The certificate's `reachability` block runs
the D45′ level-1 verdict function and this condition on the four patterns "each arm passes every gate, or fails C1 only":

| cooper_s7 | cooper_s10 | D45′ level 1 | condition 2 | outcome |
|---|---|---|---|---|
| all pass | all pass | passed | réalisée | fallback |
| C1 fails | all pass | failed | non réalisée | fallback |
| all pass | C1 fails | inconclusive | non réalisée | escalated to T0 |
| C1 fails | C1 fails | inconclusive | réalisée | fallback, and escalated |

In no row does the attractor pick stand. SELECTOR.md §3 already disclosed that every gate passes on both families, so the outcome
was fixed once the reading was chosen. This is the mirror image of standing rule 1 (a test that cannot fail). It is recorded, not
re-asked: T0 was shown the consequence before choosing.

**Superseded, in band:** the `condition_2` and `level_1_reading` fields of `SEL_L1_STRUCTURAL_SEPARATION.json` (« non évaluable »;
« aucun échec établi »). They are listed in the new certificate's `supersedes` block. D47′ itself (condition 1, natural reading)
is unchanged. `SEL_D45_L1_INTEGRITY.json` is unchanged and still reads « passed »: the failure is in T0's level 1, not D45′'s.

## D50′ — A1 widened

T0 chose to widen the Layer T search to K3 **compactifications** with CM moduli and a measurable coupling. Every source named in
parts 1 to 3 has already been read, and none passes the four questions.

**Executed as:** one literature agent. It was briefed with:
- the four questions verbatim;
- the full exclusion list (R1–R4, K3-SEL-T1, the earlier Stream 2 reviews, and the 17 sources of parts 1–3);
- the sealing clause;
- the rules on quoting from the text layer and recording sha256 prefixes.

It was given no target discriminant: the fallback's points were not named to it, so that it scouts rather than fits. Its result is
appended to the scouting brief when it lands.

*Dated note (same day).*
- **Item 1 executed.** PR #113 was squash-merged as `5331ddf` after all five CI gates were green on its head `08b98f5`.
- **D50′ executed.** None of the 17 new sources passes the four questions, and Q3 fails for every K3 compactification read
  (scouting brief, part 4).

**Scope after D49′.** Level 1 having failed, no level-2 verdict decides anything about the fallback; such a verdict is recorded
only. A Layer T candidate is still what any arm template needs, for the Fricke points as much as for X₃ and X₄.

## Flags for T0 (decisions this session does not take)

1. **N = 7.** The two texts may disagree:
   - T0's switching rule: « activation de la solution de repli … avec obligation de lever explicitement l'ambiguïté dès N = 7
     ($W_7$ admet deux points fixes) »;
   - D45′ (SELECTOR.md §3): « No tiebreak is adopted. If the fallback is activated in cooper_s7, both are run with the same
     protocol ».

   Does "both are run" discharge the obligation, or does T0 want a tiebreak? A tiebreak needs its own T0 text naming the
   extremised quantity, with the other selectors listed beside it (AM-6).
2. **Row 4 of the table** gives two rules at once: D45′ "inconclusive" says escalate, T0's level 1 says activate. Which governs?
   This is hypothetical today: every gate passes.
3. **CLAUDE.md ledger item 15** still reads "Minimal |disc T| … selects X₃". CLAUDE.md is T0-owned and not edited by this
   session. A dated note would have to say that the attractor pick is replaced by the Fricke fallback under D49′, with the C6
   computation itself unchanged.
4. **Documents elsewhere that name X₃ as the programme's pick** (the Simulator owner-memo files, the selector proposals) are flagged
   here, not rewritten. Published artifacts are never rewritten.

*Generated-by: Claude (Sonnet 5.5), Stream 2, 2026-12-11 | Verified-by: the certificate fields quoted above, read from
`SEL_L1_CONDITION2_HARD_GATES.json` as emitted at this commit | Reviewed-by: T0 N*

## Second round, same day: D51′ and the answers to the D49′ flags

**Taken by:** T0, answering four questions put via AskUserQuestion after the D49′/D50′ work and TE-8.

| # | Question (short) | T0's answer (option label, verbatim) |
|---|---|---|
| 1 | Merges (one-time yes per PR, only on green CI at the final head) | « #114 K3-DarkMatter (Recommended) », « #36 DualScale (Recommended) » |
| 2 | N = 7 | « Both points, no tiebreak (Recommended) » |
| 3 | Dated notes where X₃ is still named as the pick | « Authorise me to draft them (Recommended) » |
| 4 | Row 4 of the reachability table | « Defer (Recommended) » |

**Item 1, executed.**
- #114 was squash-merged as `13cce1b` after all five gates were green on its head `a3043ef`.
- DualScale #36 (TE-8) was squash-merged as `6347453` after `axiom-rule` was green on `2e91af7`.

**D51′ — N = 7: both W₇ points, no tiebreak.** Both halves of the question were put to T0:
- strictly, « lever explicitement l'ambiguïté » means deciding between the two points, and D45′ does not decide;
- a tiebreak chosen now, with D₀ = −28 and −7 already in view, would be post hoc.

T0 chose D45′ as written. The fallback runs **both** W₇-fixed points of cooper_s7, z = 1/27 (D₀ = −28) and z = −1 (D₀ = −7), with
the same protocol. Neither is "the" K3 of the programme. T0's switching rule is read as discharged by naming both explicitly.
A tiebreak, if ever wanted, still needs its own T0 text naming the extremised quantity (AM-6).

**Row 4: deferred.** It arises only if X₃ and X₄ both fail the same hard gate, and every gate passes today. The precedence between
"D45′ inconclusive → escalate" and "T0's level 1 fails → activate" stays open, as a flag.

**Dated notes, drafted on T0's authorisation.** Each is an addition only and needs T0's yes before merging:
- CLAUDE.md ledger item 15: this PR;
- DualScale `CLAUDE.md` and `docs/RAPPORT_CLAUDE_CODE_2026-12.md` §1 bis: DualScale PR #37.

The Simulator owner-memo files are not covered by the authorisation and stay flagged.

*Generated-by: Claude (Sonnet 5.5), Stream 2, 2026-12-11 | Verified-by: merge commits and CI states read from GitHub | Reviewed-by: T0 N*
