# T0's level 1 fails through condition 2 (D49′): the Fricke fallback is activated (2026-12-11)

**Origin.** On 2026-12-11 T0 read « critères de sélection » in condition 2 of their level 1 as the hard gates C1, C2, C3-symbolic
and T3 (D49′, `briefs/T0_DECISIONS_2026_12_11_STREAM2.md`). This brief records what follows from that reading under the frozen
switching rules of SELECTOR.md §3 (tag `selector-freeze-2026-12-09`). Neither SELECTOR.md nor the ledger is edited.

## 1. The verdict, read from the certificate

`checkers/check_SEL_L1_condition2_hard_gates.py` (controls 12/12) → `data/certificates/SEL_L1_CONDITION2_HARD_GATES.json`:

| | C1 | C2 | C3-symbolic (C3b) | T3 |
|---|---|---|---|---|
| cooper_s7 (X₃) | pass | pass | pass | pass |
| cooper_s10 (X₄) | pass | pass | pass | pass |

- Condition 2: **réalisée**. X₄ passes exactly the gates X₃ passes.
- Condition 1, recomputed under D47′: « non réalisée ».
- T0's level 1: **échec au niveau 1**.
- Fallback: **activated**. SELECTOR.md §3: « The fallback is activated by a failure of D45′ level 1, or of T0's level 1
  (structural separation). »

Under this reading the attractor pick survives level 1 in none of the four reachability rows of the certificate. That table is
reproduced in the D49′ record. It is the reading T0 chose, with this consequence stated to them beforehand.

## 2. The fallback's surfaces, read from the re-emitted D3 certificate

SELECTOR.md §3 requires the candidates to be read from `D3_FRICKE_FALLBACK.json` « re-emitted on the inputs that produced the
failure verdict ». `checkers/check_D3_fricke_fallback.py --emit` was rerun at this commit; it exited 0 and printed « D3 record
verified against the brief: True ». The re-emitted file is byte-identical to its copy at the freeze tag.

| Role (scope: paired, D45′) | Family, curve | Fricke-fixed point(s) | D₀ | Points on X₀(N)\* | Γ₀(N)-classes |
|---|---|---|---|---|---|
| replaces the attractor arm X₃ | cooper_s7, X₀(7)\*, W₇ | z = 1/27 | −28 | 1 | 1 |
| replaces the attractor arm X₃ | cooper_s7, X₀(7)\*, W₇ | z = −1 | −7 | 1 | 1 |
| replaces the control arm X₄ | cooper_s10, X₀(10)\*, W₁₀ | z = 1/16 | −40 | 1 | 2 |

- **No family was removed by a failing hard gate:** every gate passes on both. So both families contribute arms. The missing
  extension of `check_D3_fricke_fallback.py` "that tells which arm was removed" is not needed for this activation.
- **N = 7.** D45′: « No tiebreak is adopted. If the fallback is activated in cooper_s7, both are run with the same protocol, and
  nothing downstream may treat either as "the" K3 of the program. » T0's switching rule asks for the ambiguity to be lifted
  explicitly. Whether "both are run" does that is flag 1 of the D49′ record, for T0.
- **These are elliptic points of order 2** (stabiliser order 2 in the certificate):
  - z = 1/27 and z = −1 are cooper_s7's two finite singular loci;
  - z = 1/16 is one of cooper_s10's (ledger item 3).
  No Kodaira reading is made or allowed (ledger items 3 and 10).

## 3. What can be run on them: nothing yet

The arm template (Arm V / Arm P / Arm 0, SELECTOR.md §2) is NOT POSABLE for want of an observable at a CM point
(`briefs/STREAM2_ARM_TEMPLATE_STATUS_2026_12_10.md`). That lack is the same for D₀ = −28, −7 and −40 as for D = −3 and −4. The
activation changes **which surfaces are named**; it makes nothing runnable. The widened Layer T search (D50′) is what any arm
needs, now for these points.

## 4. What this does not prove (« Ce que ce module ne prouve pas »)

- It does not show that the attractor selector is wrong, or that the Fricke selector is right, in any physical sense. Level 1
  tests separation on certified inputs under a T0 reading, not physics (ledger item 4; F5b).
- It does not establish that the hard-gates reading is the literal one. The session recommended the paired-test reading, and T0
  chose otherwise; the choice is recorded verbatim.
- It names no "K3 of the programme". Two cooper_s7 points are named, and neither may be treated as "the" K3 (D45′).
- It does not check whether the family's member at each of these z is a smooth K3. The order-2 elliptic points are singular
  points of the Picard–Fuchs operator in the z coordinate. That is not examined here.
- It computes no score and no ranking (D31′).
- It does not edit SELECTOR.md, K3_CRITERIA.md or CLAUDE.md. CLAUDE.md ledger item 15 ("selects X₃") is flagged to T0 in the
  D49′ record, flag 3.

*Generated-by: Claude (Sonnet 5.5), Stream 2, 2026-12-11 | Verified-by: `SEL_L1_CONDITION2_HARD_GATES.json` and the re-emitted
`D3_FRICKE_FALLBACK.json` (byte-identical to the tag copy), read at this commit | Reviewed-by: T0 N*
