# D45′ level 1 (integrity): first evaluator run (2026-12-10)

**Origin.** SELECTOR.md §3 was frozen by T0 on 2026-12-09 under the tag `selector-freeze-2026-12-09`. Its "Evaluator"
paragraph reads: « A dedicated checker with negative controls, to be written from this text alone; it does not exist yet. Until
it does, the verdict is read by hand from the certificate fields listed above ».

On 2026-12-10 the owner answered « Continue » to a report that listed this evaluator among the open items. The session took that
answer as covering an evaluator the frozen text itself calls for. Merging this work needs a separate yes.

**Checker.** `checkers/check_SEL_D45_L1_integrity.py` (commit `4281ece`, pushed before the run). It writes
`data/certificates/SEL_D45_L1_INTEGRITY.json`.

**Controls.** `checkers/test_SEL_D45_L1_integrity_controls.py`: 24 of 24 pass, as a script (exit 0) and under pytest (exit 0).
Every control runs on a full sandbox copy of the certificates. They cover:
- every « failed » path:
  - (H) failing for cooper_s7 only, through C1, C3b or T3;
  - end to end through the real C6 checker: cooper_s7's point count is set to 2, and the checker refuses with the template
    "not unique";
  - the certificate naming another selected surface;
- the « inconclusive » paths: control lost, DRAFT, absent or RETRACTED certificate, a C6 refusal that does not single out
  cooper_s7, another control arm;
- three refusals: a verdict outside the checker's vocabulary, a wrong candidate field, a criteria file that differs from the
  one at the tag;
- the link to the C6 checker's wording, through its template fragments;
- a crash of the C6 checker, which is reported as an evaluator error and not as a refusal.

## How the text is implemented

- **(S).** `check_C6_selector_crossfamily.py` runs as a subprocess with the same interpreter, never with `--emit`. Exit 0
  means "as stated" once the certificate fields have been checked. Exit 2 with a `REFUSED:` line: the reason is classified
  against the checker's own f-string templates. Any other exit is an evaluator error.
- **(H).** Gates C1, C2, C3-symbolic and T3 for each family.
  - Each family's certificate is the one that `SOURCES` in `scripts/render_status_table.py` names. That file generates
    `K3_CRITERIA.md` §5; it is imported, not copied. C3-symbolic is certified by `C3b_symsqrt_*` (AM-2, T0 D8′).
  - Each certificate is validated with the renderer's own cell checks.
  - A verdict string outside its checker's vocabulary is refused.
  - An absent, DRAFT or RETRACTED certificate counts as "neither".
- **Pinning.** `K3_CRITERIA.md` and `scripts/render_status_table.py` must be byte-identical to their copies at the freeze tag.
  Their sha256 values, and those of every certificate read, are recorded in the certificate.

## Result

**D45′ level 1: « passed »** (Tier B: a mechanical reading of certified inputs).

| Check | cooper_s7 (X₃ arm) | cooper_s10 (X₄ arm) |
|---|---|---|
| (S) | the C6 checker exits 0; its certificate names selected = cooper_s7 (D = −3, z = ∞) and control_arm = cooper_s10 (D = −4, z = ∞) | — |
| C1 | `PASS(60)` | `PASS(60)` |
| C2 | LIVE v6 | LIVE v5 |
| C3-symbolic (C3b) | `SYM2_OPERATOR_IDENTITY_PROVEN(…)` | `SYM2_OPERATOR_IDENTITY_PROVEN(…)` |
| T3 | `T3_AGREE(n=7)` | `T3_AGREE(n=10)` |

This agrees with the hand reading disclosed in SELECTOR.md §3 (2026-12-07). It is not blind.

Adding this certificate to `data/certificates/` changes nothing for the C6 checker. Run again afterwards, it exits 0 with the
same selected arm, the same control arm and the same 9 in-band "no ranking" entries as its committed certificate.

## Where SELECTOR.md §3 stands (each level kept separate)

| Level | Status | Source |
|---|---|---|
| **D45′ level 1 (integrity, precondition)** | **passed** | this run |
| **T0's level 1, condition 1** | « non réalisée » (natural reading, D47′) | `SEL_L1_STRUCTURAL_SEPARATION.json` |
| **T0's level 1, condition 2** | « non évaluable »: the arm template is NOT POSABLE | — |
| **T0's level 1, overall** | « aucun échec établi », not "passed": T0's text defines failure only | — |
| **T0's level 2** | not evaluated | — |

## Flags for T0

1. **The precedence rule.** When bullets overlap, a fully established « failed » bullet wins. Otherwise, any "neither" input,
   any (S) reason that does not single out cooper_s7, or a lost control gives « inconclusive ». « (H) fails for cooper_s7 »
   counts only if (H) is strictly "pass" for cooper_s10.
2. **C2 cannot fail.** `check_U1_lattice.py` emits LIVE or DRAFT, and no failing verdict, so (H) cannot fail through C2. The
   certificate declares this under `not_covered`.
3. **The hard set.** `K3_CRITERIA.md` §4 still reads « TBD-AT-FREEZE: confirm the hard set ». The evaluator follows the
   explicit list of SELECTOR.md (C1, C2, C3-symbolic, T3).

## What this does not claim

- That the attractor selector is physically right. The frozen text says level 1 does not test that.
- Any physical reading of either arm (ledger item 4; F5b). No score and no ranking run (D31′).
- Validity after a re-emission of any input: the evaluator must then run again.
- Scope. These stay outside:
  - the `check_D3_fricke_fallback.py` extension that tells which arm was removed;
  - T0's condition 2 and level 2;
  - any edit to the frozen `SELECTOR.md`.

*Generated-by: Claude (Sonnet 5.5), Stream 2, 2026-12-10 | Verified-by: checkers/test_SEL_D45_L1_integrity_controls.py (24/24; script exit 0, pytest exit 0); evaluator exit 0 | Reviewed-by: T0 N*
