# T0 decision 2026-12-04 — D44′: the C6 selector widened across the Tier-A register (AM-10)

**Date:** 2026-12-04 · **Owner:** T0 (Xavier Callens) · **Taken by:** T0, in T0's own words. Not delegated: the session only
executes it.

**Question put:** `briefs/STREAM2_DEC2026_ATTRACTOR_SELECTOR_RECONCILIATION_2026_12_04.md` (K3 PR #105). The options were:
- **A**: pairing, no ranking;
- **B**: a cross-family selector, as amendment AM-10, narrowing ledger items 8, 9 and 13;
- **C**: defer.

**T0's answer, verbatim (in session):** *"va pour B considerant notre nouvelle capacite de tester plus avec notre boucle"*
("go for B, considering our new capacity to test more with our loop").

## D44′ — Option B adopted

**Ruling.**
- `K3_CRITERIA.md` C6 gains **AM-10**: the selector is minimal `|disc T|` across the Tier-A register (§1 `TIER_A_POOL` =
  {K-s7, K-s10}; K-s18 stays quarantined and outside it).
- It **selects X₃**: cooper_s7, T = A₂, D = −3, z = ∞.
- The control arm is **X₄**: cooper_s10, T = ⟨2⟩⊕⟨2⟩, D = −4, z = ∞.

**Values computed, not typed (standing rule 5).** `checkers/check_C6_selector_crossfamily.py` (exit 0) emits
`data/certificates/C6_CROSSFAMILY_SELECTOR.json`:
- it recomputes each family's minimum with AM-8's `sel_D`;
- it requires uniqueness on the modular curve (`CM_COMPLETENESS.json`);
- it refuses a tie;
- it compares the result with AM-10's prose.

`checkers/test_C6_selector_crossfamily_controls.py` has 10 controls, all green. Each of the nine mutations is refused for its
own reason: missing text, a tie, the rule inverted, the claim swapped, a curve count of 2, a one-family register, the
quarantined s18 added, and an unconfirmed F8. The tenth checks the in-band list.

**Why X₄ is the control arm.** The owner's memo of 2026-12-02 (§1 bis) names X₄ = Inose(E_i × E_i) as the control arm,
"evaluated in parallel". Option B in the reconciliation brief said cooper_s10 "would no longer be a co-equal candidate". Both
statements hold together:
- X₄ is no longer a co-candidate;
- it stays in the register and runs beside X₃ with the same protocol.

T0's reason, "our new capacity to test more with our loop", is recorded as given; the session does not read more into it.

**What changes (each a dated, in-band note; nothing is rewritten):**
- `K3_CRITERIA.md`:
  - §1, the D4 sentence of the D5 freeze;
  - C6, "What C6 is NOT", whose "not a ranking" clause is narrowed for the selector only;
  - AM-8's "What AM-8 still does not do";
  - the AM-10 bullet itself;
  - §4 scoring, which is not a score;
  - §6, version row v0.1g ("rankings invalidated: n/a, no ranking run yet");
  - §7, the selector line.
- `CLAUDE.md`: new ledger item 15, and dated notes on items 8, 9, 11, 12 and 13.
- Certificates: none is rewritten. Nine earlier certificates have a `not_claimed` or `status` entry excluding a ranking of
  the two families. `C6_CROSSFAMILY_SELECTOR.json` lists them under `supersedes_no_ranking_entries`, with the field (standing
  rule 3). They remain true
  records of their own dates.

**What does not change:**
- §4 and D31′: no score and no ranking run before v1.0.
- The register (D5): cooper_s10 stays in `TIER_A_POOL`.
- Ledger item 4 and F5b: no observable. "The charges fix the geometry" is Tier C.
- Not corroboration: LeanMaster's `smallest_black_hole` and SEL-D minimise the same |D|.
- The published papers are not edited; each is accurate about its own date.

**Still open (T0):** `SELECTOR.md` stays a **DRAFT**. Two items are needed to freeze it:
- the fallback's pre-registered failure criterion, which triggers the Fricke selector;
- the Arm V / P / 0 template, or its replacement.

D3 (the fixed points of W_N and the Gauss–Bonnet arithmetic) needs neither.

**Mirrors.** `K3_CRITERIA.md` is canonical in this repository (AM-5).
- The Stream 1 and Stream 3 copies carry AM-8 and AM-9, so earlier amendments were propagated. A mirror re-pin for AM-10 is owed
  in both repositories once this PR is merged.
- S1's `check_k3_criteria_mirror.py` compares the copy with a hash pinned inside S1, and with origin/main here only under
  `--source`. S1's CI does not go red at the merge.

Neither copy is edited from here.

Reversible by one T0 sentence, which restores AM-8 alone.

*Generated-by: Claude (Opus 5.5), Stream 2 session | Verified-by: `check_C6_selector_crossfamily.py` + 10 controls; producer =
verifier, not externally checked | Reviewed-by: T0 Y (the decision), record N*
