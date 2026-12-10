# SEL-L1: T0's level 1, condition 1, evaluated on the arithmetic of T(X) (2026-12-10)

**Origin.** The owner chose candidate (c) of DualScale `briefs/TE1_T_SEUL_OBSERVABLES_2026_12_10.md`: the isometries of T,
with the conditions under which they lift to X. The next day the owner answered "Yes 1" to writing a checker for T0's level 1
from that candidate, after being told that running it would give the first verdict on X₃ against X₄. The DualScale note is
cited only as the origin of the choice. Nothing from DualScale or `k3_astro/` is read here (sealing clause of the frozen text).

**Criterion evaluated.** SELECTOR.md §3, T0's pre-registered failure criterion. It was frozen by T0 on 2026-12-09 under the
annotated tag `selector-freeze-2026-12-09` (commit `78e8c7e`, branch of PR #107), and it is not edited here. Its "Niveau 1"
fails the attractor selector if either of two conditions holds:
1. « Aucune propriété structurale interne calculée dans le protocole (groupe d'automorphismes, fibration, monodromie,
   arithmétique de T(X)) ne distingue X₃ de X₄ autrement que par l'inégalité numérique des discriminants (3 < 4). »
2. « Le bras de contrôle X₄ satisfait exactement les mêmes critères de sélection que X₃ à l'issue du test apparié Arm V / Arm P /
   Arm 0. »

**Checker.** `checkers/check_SEL_L1_structural_separation.py` (commit `d81ff02`) writes
`data/certificates/SEL_L1_STRUCTURAL_SEPARATION.json`.
- **Controls.** `checkers/test_SEL_L1_structural_separation_controls.py`: 14/14 pass, run as a script (exit 0) and under pytest
  (exit 0). Every control uses non-candidate forms.
  - An independent brute force cross-checks the group orders.
  - An equivalent pair, and a pair differing only in D, both give « réalisée ».
  - A structurally different pair gives « non réalisée ».
  - A tamper test and three refusals.
- **Order of work.** The checker and its controls were committed and pushed before the first run on the arms.

## Inputs

Both forms are read from `data/certificates/C6_CROSSFAMILY_SELECTOR.json`, at the freeze tag; its sha256 is in the
certificate. The checker recomputes D from each form and matches it against the certificate.
- selected = cooper_s7, form (1,1,1), D = −3;
- control_arm = cooper_s10, form (1,0,1), D = −4;
- class number 1 for both, as recorded in `per_family`.

Convention: T = [[2a, b], [b, 2c]] (`checkers/check_selected_k3_identification.py:5`).

## Result (Tier B: exact integer enumeration)

| Property | Counted? | X₃ (cooper_s7) | X₄ (cooper_s10) |
|---|---|---|---|
| \|O(T)\| | yes (« arithmétique de T(X) ») | 12 | 8 |
| \|SO(T)\|, the isometries preserving the orientation of the positive 2-plane (Hodge isometries of T) | yes | 6 | 4 |
| root system of T (vectors of norm 2) | yes | A₂ (6 vectors) | A₁+A₁ (4 vectors) |
| D, \|D\| | no: discriminant data | −3, 3 | −4, 4 |
| discriminant group (Smith invariants) | no: discriminant data | [1, 3] | [2, 2] |
| CM field, squarefree part of D | no: discriminant data | −3 | −1 |

**Not computed:**
- Aut(X): it needs the lifting of a Hodge isometry to X and its compatibility with the Kähler/B data, which is not verified;
- elliptic fibrations;
- monodromy.

The printed differences between X₃ and X₄ cited in the frozen session note (Oguiso–Zhang, Vinberg) are **not** used as input.

## Verdicts

**Condition 1.** The verdict depends on how T0's clause is read. **It is to be confirmed by T0** (« lecture à confirmer par
T0 »), because the two readings have opposite consequences.

- **Natural reading (declared): « non réalisée ».**
  - Reading: a property counts if it is a structural invariant of T other than the discriminant data.
  - Three counted properties differ: |O(T)|, |SO(T)| and the root system.
  - Argument for this reading: T0's own list names « arithmétique de T(X) » as a qualifying kind of property. For a pair of
    class number 1, every invariant of T is a function of D, so the strict reading would leave that category empty for every
    such pair.
- **Strict reading: « réalisée ».**
  - Reading: only properties *not determined by D* count.
  - Both arms have class number 1, so no property counts. Level 1 would then fail, and T0's switching rules would activate the
    Fricke fallback.

**Condition 2: « non évaluable ».** §2 of SELECTOR.md marks the Arm V / Arm P / Arm 0 template « NOT POSABLE ». This checker
does not evaluate condition 2.

**Level 1 overall, under the declared reading:** « aucun échec établi au niveau 1 ; condition 2 non évaluable ». This is **not**
"passed": T0's text defines failure only.

## Flags for T0 (decisions not taken here)

1. **The reading of condition 1** (above): natural or strict. It decides between "no failure established" and "activate the
   fallback".
2. **« calculée dans le protocole ».** The clause may mean the paired arm protocol (Arm V / P / 0), which cannot be posed today.
   Whether a standalone checker counts as « le protocole » is T0's call.
3. **D45′ level 1 (integrity: checks (S) and (H))** is a precondition and is **not** evaluated here. Its own evaluator does not
   exist yet (SELECTOR.md §3).
4. **Recording the verdict.** SELECTOR.md is frozen and is not touched. Whether and where this verdict is recorded is T0's call.

## What this does not claim

- **No blindness.** The frozen session note already disclosed printed structural differences between X₃ and X₄. The result was
  expected and is not a discovery.
- **No automorphisms of X.** |O(T)|, |SO(T)| and the root system of T are lattice invariants, not automorphisms of X.
- **No physical reading** of either arm (ledger item 4; F5b): no gauge group, no symmetry of a compactification, no
  observable.
- **No promotion, no score, no ranking run** (item 13, D31′). No tier changes.

*Generated-by: Claude (Sonnet 5.5), Stream 2, 2026-12-10 | Verified-by: checkers/test_SEL_L1_structural_separation_controls.py (14/14; script exit 0, pytest exit 0); checker exit 0 | Reviewed-by: T0 N*

## Dated note, 2026-12-10 — T0 ruled (D47′)

T0 answered the flags: « Natural for 1, 2 yes and 3 merge » (`briefs/T0_DECISIONS_2026_12_10_STREAM2.md`).
- **Flag 1 is closed.** Condition 1 is read naturally; its verdict of record is « non réalisée ».
- **Flag 2 is closed.** This standalone checker counts as « le protocole ».
- **Flags 3 and 4 stay open.**
  - D45′ level 1 is still not evaluated.
  - The verdict is recorded here and in the T0 decisions brief, not in the frozen `SELECTOR.md`.

The certificate was re-emitted by checker v1.1.0 with the ruling in band. Its computed fields are identical to v1.0.0.
