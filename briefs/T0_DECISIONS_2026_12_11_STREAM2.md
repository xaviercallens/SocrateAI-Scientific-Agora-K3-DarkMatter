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

## Third round, same day: D52′ (a fifth Layer T round) and three housekeeping answers

**Taken by:** T0, answering four questions put via AskUserQuestion after all of the day's PRs were merged.

| # | Question (short) | T0's answer (option label, verbatim) |
|---|---|---|
| 1 | The selector after the fallback: nothing is runnable on the three named points | « Nouvelle recherche couche T » |
| 2 | Draft PR #109 (cooper_s10 audit, kept as a backup since 2026-12-09) | « Garder en brouillon (Recommandé) » |
| 3 | The stale `refs/MANIFEST.md` hash of `lean_attestations_rankjump_2026_09_27.json` | « Correction + contrôle CI (Recommandé) » |
| 4 | Simulator files that still name X₃ as the pick | « Autoriser des notes datées (Recommandé) » |

The session had recommended recording the state (option « Consigner l'état (A3) ») for question 1. T0 chose otherwise. The choice
is recorded verbatim.

**D52′ — a fifth Layer T round (A1, part 5).** T0 did not name a domain, although the option invited one. **The session chose it,
and this is an assumption, not a T0 text:** statistical mechanics and condensed-matter physics (lattice Green functions, return
probabilities and Watson integrals, densities of states, Ising-class integrals).
- None of the earlier rounds covered this domain. T1, R1–R4 and parts 1–4 covered compactifications, flux vacua, dark energy and
  inflation, attractors, F-theory on K3×K3 and the banana Feynman integrals.
  - Checked on 2026-12-11 by a keyword search ("lattice Green", "Watson integral", "random walk", "return probability", "Ising")
    of the selector briefs and of the first 3000 characters of every downloaded paper text of T1 and R1–R4.
  - The only hits were substrings such as « realising ».
  - This is a search of what was downloaded, not a proof.
- In this domain, values at singular points of K3 families are printed and are read by defined observables (return
  probabilities), which bears on Q3.
- The domain is to be changed if T0 names another.

The round reuses part 4's discipline:
- T0's four questions verbatim;
- the sealing clause;
- an exclusion list of 254 arXiv ids (part 4's 233, plus its 17 opened and 4 barred);
- the fallback's discriminants were not given to the agent.

Banana Feynman integrals are barred by the sealing clause and stay out of scope. The result is part 5 of
`briefs/STREAM2_LAYER_T_V1_SCOUTING_2026_12_10.md`.

**Item 2.** #109 stays a draft.
- `main` was merged into its branch (a1425b4, not rebased). The only conflict was `refs/MANIFEST.md`, two appends at the same
  place, resolved as their union.
- The five Agora CI gates were green on a1425b4 (run 48772963806).
- Its six control scripts are not in CI. They pass locally (producer = verifier).

**Item 3.** K3-DarkMatter PR #116:
- the row is corrected with a dated note that keeps the old hash visible;
- `checkers/test_refs_manifest_hashes_controls.py` is added to Gate D;
- the five files of `refs/` that the manifest does not list are frozen as a ratchet, not vouched for.

**Item 4.** Simulator PR #28: dated notes in `CLAUDE.md`, `ROADMAP.md` and `docs/RAPPORT_CLAUDE_CODE_2026-12.md` §1 bis, nothing
deleted. `FUTURE_DIRECTIONS.md` §5 has stale wording ("activated only by the … paired control") but does not name X₃. It is
flagged, not edited.

Each PR needs T0's own yes before merging.

*Generated-by: Claude (Sonnet 5.5), Stream 2, 2026-12-11 | Verified-by: CI states and commits read from GitHub | Reviewed-by: T0 N*

## Fourth round, same day: D53′ and D54′ (two numerical checks of the part-5 chain, run outside the selector) and the merge answers

**Taken by:** T0, answering questions put via AskUserQuestion after the third round. Each merge answer is a one-time yes for that PR.

| # | Question (short) | T0's answer (option label, verbatim) |
|---|---|---|
| 1 | Merge K3 #117, K3 #116, Simulator #28 (multi-select) | « K3 #117 (Recommandé) », « K3 #116 (Recommandé) », « Simulator #28 (Recommandé) » |
| 2 | Layer T after five parts and no candidate: what next? | « Pré-enregistrer la chaîne » |
| 3 | TE-9: the tag | « Poser le tag et lancer --run (Recommandé) » |
| 4 | DualScale #38 (TE-9 pre-registration) | « Fusionner maintenant » |
| 5 | DualScale #39 (TE-9 results) | « Fusionner (Recommandé) » |
| 6 | K3 #118 (five unlisted `refs/` files listed) | « Fusionner (Recommandé) » |
| 7 | What next, once everything asked for was delivered? | « Pré-enregistrer L(T(Y₆),s) » |
| 8 | TE-10: the tag | « Poser le tag et lancer --run (Recommandé) » |
| 9 | DualScale #40 (TE-10 pre-registration) | « Fusionner après le tag (Recommandé) » |
| 10 | DualScale #41 (TE-10 results) | « Fusionner (Recommandé) » |

For question 2 the session had recommended closing A1; for question 7 it had recommended stopping. T0 chose otherwise both times.
The choices are recorded verbatim.

**D53′ — TE-9: the part-5 chain, first numerical check.** Run in the DualScale `k3_astro/` programme, where the Apéry–Fermi pencil
is already « K3 n°2 »; the placement is an assumption of the session.
- Reading first: arXiv:1208.6240 p. 9 prints m(P₆) as a lattice sum equal, term by term, to the Dirichlet series of L(f, 3) for the
  form f printed in arXiv:1207.2815 p. 21, so L(f, 3) = L_{Q(√−6)}(φ, 3) is settled by reading, not computed.
- Tested, as pre-registered under the tag `prereg/te9-spanning-tree-chain-2026-12-11` (commit `f492c1d`): **H1**, m(P₆) from the
  defining integral of the simple-cubic spanning-tree constant equals (24√6/π³)·L(f, 3); **H0**, agreement with the decimal printed
  in arXiv:1207.2815 p. 20.
- Result, tier N: **H1 confirmed at 80 digits** (relative residual 2.5·10⁻⁸¹); **H0 agrees** (difference +4.3·10⁻²²). The mutated
  control (the bcc form in place of f) misses by 0.085.
- DualScale #38 (pre-registration, `eae772e`) and #39 (results, `2d233ac`).

**D54′ — TE-10: the same chain, second numerical check.** Pre-registered under `prereg/te10-frobenius-y6-2026-12-11` (commit
`fe27b09`). Is the Frobenius trace on T(Y₆), counted on the elliptic fibration (fibres I₁₂ + 2·I₃ + 3·I₂, Mordell–Weil rank 0),
the coefficient of f (HT1) or of its twist by (−3/·) (HT2, the level-24 row of arXiv:1208.6240 p. 10)?
- Result, tier N: **HT1 confirmed** for the 76 good primes 5 ≤ p ≤ 397 (0 mismatches); HT2 not confirmed (20 mismatches, the first at
  p = 5, 11, 29). The run controls held: the Weil bound, and a_p = 0 at all 40 primes inert in Q(√−6).
- A positive control on printed data (k = 3 against the level-15 table of arXiv:1208.6240 p. 10, residual 0 at eight primes) was
  computed before the pre-registration and claims nothing about Y₃.
- DualScale #40 (pre-registration, `f84b353`) and #41 (results, `829a4a5`).

**What neither check changes.**
- **Q4 stays no.** No source read identifies a physical variable with a datum of T(X). No Layer T is admitted; only T0's text can
  admit one.
- The arm template stays NOT POSABLE, for X₃, X₄ and the Fricke points.
- **Sealing clause (SELECTOR.md §3):** TE-9 and TE-10 are results of the `k3_astro/` programme. Nothing in them is used to validate
  or save the selector, and T(Y₆) = [2 0 12] and Q(√−6) are compared with no register candidate and no fallback point.
- Limits written in the two pre-registrations: a finite set of primes is not an isomorphism of Galois representations (no
  Faltings–Serre claim); the Euler factors at 2 and 3 of L(T(Y₆), s) are not tested; the Kubert form and the trace formula were
  written from memory and are validated only by the controls.
- Whether to close A1 is still T0's. The part-5 option « pre-register the L-value check of the chain » is now done (twice).

**Merges, on T0's one-time yes each.**

| PR | Repo | Merge commit |
|---|---|---|
| #116 manifest hash correction and Gate D test | K3-DarkMatter | `8f319e0` |
| #117 Layer T part 5 and the third-round record | K3-DarkMatter | `0abcb64` |
| #28 dated notes on the Fricke fallback | Simulator | `f68cd01` |
| #118 the five unlisted `refs/` files listed, ratchet emptied | K3-DarkMatter | `9954eb0` |
| #38, #39, #40, #41 | DualScale | `eae772e`, `2d233ac`, `f84b353`, `829a4a5` |

The CI of `main` was read after each merge and was green. **One slip, recorded:** #40 was merged while the run triggered by the push
of its tag, on the same commit, was still in progress. It finished green, like the other two runs of that commit.

**What #118 found, for T0.** The five files had a git origin but no manifest row.
- `oeis_A279618_bfile.txt` is not an OEIS b-file: its first line reads « b-file synthesized from sequence entry ». Its 29 terms equal
  the OEIS entry's data lines, re-fetched. Six checkers and one control file reference it.
- `oeis_A279619_bfile.txt` has the same 500 values as the OEIS b-file but is re-indexed to n = 1..500 (OEIS: 0..499). The consumer
  `check_route_gamma_step0.py` reads it with offset 1.
- `oeis_A002652_bfile.txt` is byte-identical to the OEIS file.

**Flags for T0, not decided here.**
- Row-4 precedence (deferred under D51′).
- `FUTURE_DIRECTIONS.md` §5 of the Simulator keeps stale wording; not covered by the authorisation of #28.
- The 2024 paper on torsion-weighted spanning-acycle entropy (DOI 10.1007/s41468-024-00163-y) is unread; it needs publisher access.

*Generated-by: Claude (Sonnet 5.5), Stream 2, 2026-12-11 | Verified-by: PR states, merge commits and CI read from GitHub; certificates read from the DualScale repository | Reviewed-by: T0 N*
