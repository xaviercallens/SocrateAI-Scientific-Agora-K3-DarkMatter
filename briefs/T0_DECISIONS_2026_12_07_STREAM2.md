# T0 decisions 2026-12-07 — D45′: the entries of `SELECTOR.md`, and the start of K3-SEL-F1 / K3-SEL-T1

**Date:** 2026-12-07 · **Owner:** T0 (Xavier Callens) · **Taken by:** T0, by choosing among written options put through
`AskUserQuestion`. Not delegated: the session only executes.

**Questions put:** `briefs/STREAM2_SELECTOR_FREEZE_OPTIONS_2026_12_07.md` (the five open entries) and
`briefs/STREAM2_SELECTOR_LOOP_PROPOSAL_2026_12_07.md` (the proposal based on the vacua-filter loop, written on T0's request
of the same day: *"help me on the K3 selection and make proposal based on the loop of simulean"*).

## D45′ — what T0 chose

| # | question | T0's answer (label of the option chosen) | executed as |
|---|---|---|---|
| 1 | failure criterion of the attractor arm | "Deux niveaux" | `SELECTOR.md` §3: level 1 = integrity check (option 1-A); level 2 = loop clause (proposal §3.1) |
| 2 | arm template, N = 7 rule, curve, fallback scope | "Oui, les quatre" | `SELECTOR.md` §2 and §3: options 2-A, 3-C, 4-A, 5-B |
| 3 | formal dossier and reading package | "F1 et T1" | K3-SEL-F1 and K3-SEL-T1 started the same day (`SELECTOR.md` §4) |

The option text for question 3 said that the answer counts as T0's sentence "certificates only, never scored" for the
record of the flux rows in the loop.

## What D45′ does not do

- **It does not freeze `SELECTOR.md`.** The freeze is T0's git tag on the file, after reading the text. No tag exists.
- It does not edit C6, `K3_CRITERIA.md` or the ledger. Ledger item 15 still says that `SELECTOR.md` is a DRAFT until T0
  freezes it; that stays true.
- It admits no translation layer and no observable. Level 2 of the criterion reads "inconclusive" until T0 admits a
  Layer T by a separate text (ledger items 4 and 5; F5b stands).
- It adopts no tiebreak at N = 7 and no ordering of the Fricke points.
- It defines no score (D31′).

## Added by the session, for T0 to keep or strike

`SELECTOR.md` §3 lists two facts "seen before this protocol" (the flux rows of the two lattices, and the KK4 record). T0
was shown them in the proposal (§4) but was not asked a separate question about them. They restrict what a later
criterion may claim; they widen nothing.

## State after D45′ (read, not typed)

- Level 1: "passed". Fields re-read at `b320b3d` on 2026-12-07: C1 `PASS(60)` on both families; C2 `LIVE v6` / `LIVE v5`;
  C3b `SYM2_OPERATOR_IDENTITY_PROVEN(…)` on both; `T3_AGREE(n=7)`, `T3_AGREE(n=10)`;
  `check_C6_selector_crossfamily.py` exit 0, selected cooper_s7 / D = −3, control cooper_s10 / D = −4. This is a manual
  reading: the combined checker does not exist.
- Level 2: "inconclusive" (no Layer T of version ≥ 1).
- Fallback: inactive.

## Owed

1. T0's reading of `SELECTOR.md`, then the tag.
2. The combined level-1 checker, with negative controls (a mutated C1 verdict, an injected `T3_DISAGREE`, a tie, a lost
   control), written from the frozen text alone.
3. The extension of `check_D3_fricke_fallback.py` that tells which arm was removed.
4. Certificates that still carry the string "SELECTOR.md … TBD-AT-FREEZE" (`C6_CROSSFAMILY_SELECTOR.json`,
   `D3_FRICKE_FALLBACK.json`) are not re-emitted here; the string becomes stale at the tag, not before.
5. The results of K3-SEL-F1 and K3-SEL-T1.

*Generated-by: Claude (Fable 5.2), 2026-12-07 | Verified-by: T0's answers copied from the session's `AskUserQuestion`
record; certificate fields re-read at `b320b3d` | Reviewed-by: T0 N (this record)*
