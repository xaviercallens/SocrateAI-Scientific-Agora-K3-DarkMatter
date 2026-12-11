# T0 decisions 2026-12-10 — D47′: the reading of T0's level 1, condition 1, and what counts as « le protocole »

**Date:** 2026-12-10. **Owner:** T0 (Xavier Callens).

**Taken by:** T0, in one message answering a numbered list of decisions put in the session's report: « Natural for 1, 2 yes and
3 merge ». Nothing was delegated; the session only executes.

**Question put:** the "Flags for T0" of `briefs/STREAM2_SEL_L1_STRUCTURAL_SEPARATION_2026_12_10.md`, after the first run of
`checkers/check_SEL_L1_structural_separation.py` (PR #110).

## D47′ — what T0 chose

| # | Question | T0's answer | Executed as |
|---|---|---|---|
| 1 | Reading of condition 1 of T0's « Niveau 1 » (SELECTOR.md §3, frozen under `selector-freeze-2026-12-09`): does « arithmétique de T(X) » count when every invariant of a class-number-1 pair is a function of D? | "Natural" | Condition 1 is read naturally: a structural invariant of T other than the discriminant data counts. In band in the certificate, through the `RULING` constant of the checker (v1.1.0): `t0_ruling`, `condition_1.reading_status`, `condition_1.verdict_of_record` |
| 2 | Does a standalone checker count as « le protocole » named in T0's clause? | "yes" | Recorded in `t0_ruling.standalone_checker_counts_as_le_protocole = true`; the corresponding entry is removed from `not_claimed` |
| 3 | PR #110 | "merge" | PR #110 merged into the branch of PR #107, which it is stacked on |

## State after D47′ (read from the certificate, not typed)

From `data/certificates/SEL_L1_STRUCTURAL_SEPARATION.json`, checker v1.1.0:
- **Condition 1: « non réalisée ».** The values are identical to the v1.0.0 run:
  - |O(T)| is 12 vs 8;
  - |SO(T)| is 6 vs 4;
  - the root system is A₂ vs A₁+A₁.
- **Condition 2: « non évaluable ».** The arm template is still marked NOT POSABLE.
- **Level 1:** « aucun échec établi au niveau 1 (lecture naturelle, D47′) ; condition 2 non évaluable ». This is not "passed".

## What D47′ does not do

- **It does not edit `SELECTOR.md`,** which stays frozen. The frozen text is unchanged. Its session note 2, « no checker for this
  level exists », remains as written and is now outdated by this checker; it is not corrected in place.
- **It does not evaluate:**
  - condition 2 of level 1;
  - D45′ level 1 (S)(H);
  - T0's level 2.
- **It promotes nothing,** and it adds no score or ranking run (D31′).
- **It allows no physical reading** of X₃ or X₄ (ledger item 4; F5b). Lattice invariants of T are not automorphisms of X.
- **It does not activate the fallback.**

*Generated-by: Claude (Sonnet 5.5), Stream 2, 2026-12-10 | Verified-by: certificate re-emitted, computed fields identical to v1.0.0 | Reviewed-by: T0 Y (D47′)*

## D48′ — option A1 for the arm template (added the same day)

**Taken by:** T0, answering « 1 merge 2 A1 » to the options of `briefs/STREAM2_ARM_TEMPLATE_STATUS_2026_12_10.md` (PR #112).
- **Item 1** is the merge of DualScale #35 and K3-DarkMatter #111 and #112. It was executed after green CI.
- **Item 2, A1:** pursue a Layer T, version ≥ 1, in which the arithmetic of T(X) enters an observable. Such a layer is admitted
  only by T0's own text, under the pin protocol (ledger item 5).

**Executed as:** a first scouting, reported in `briefs/STREAM2_LAYER_T_V1_SCOUTING_2026_12_10.md`.
- No source opened passes T0's four questions.
- The best candidate is the three-loop banana K3 (Samart, arXiv:1511.07947). It fails Q3 and is barred by the sealing clause.
- No Layer T is admitted, and the arm template stays NOT POSABLE.

**Still open, not answered by D48′:** the reading of condition 2 of T0's level 1, « critères de sélection » as the paired arm test
or as the hard gates (flagged in PR #112).

*Dated note (same day): T0 instructed « A1-continue: read the four papers not yet opened ». Done (scouting brief, part 2).*
- None passes the four questions, and Q3 fails for every source read.
- One identifier is corrected in band: Duhr–Maggio is arXiv:2502.15326.
