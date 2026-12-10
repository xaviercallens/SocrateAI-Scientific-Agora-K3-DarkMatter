# SELECTOR — FROZEN BY T0 ON 2026-12-09 (annotated tag selector-freeze-2026-12-09)

**Status:** frozen by T0 on 2026-12-09 by the annotated tag `selector-freeze-2026-12-09` on this file. Written by the Stream 2 session from
the owner's memo of 2026-12-02 (§1 bis); entries decided by T0 (D44′, D45′, 2026-12-09).
- **Scope decided:** T0 chose option B the same day (D44′, `briefs/T0_DECISIONS_2026_12_04_STREAM2.md`). The selector of record is
  C6's AM-10, minimal |disc T| across the Tier-A register, verified by `C6_CROSSFAMILY_SELECTOR.json`. §1 and §2 below restate it
  and may be relied on.
- **Entries decided:** on 2026-12-07 T0 chose the arm template (§2), the curve, the N = 7 rule, the fallback's scope and the
  two-level failure criterion (§3): D45′, `briefs/T0_DECISIONS_2026_12_07_STREAM2.md`. Each was chosen from written options
  (`briefs/STREAM2_SELECTOR_FREEZE_OPTIONS_2026_12_07.md`, `briefs/STREAM2_SELECTOR_LOOP_PROPOSAL_2026_12_07.md`).
- **Added 2026-12-09:** T0's pre-registered failure criterion, pasted verbatim at the end of §3, with four session notes.
  Its relation to the decided D45′ criterion was settled by T0 on 2026-12-09 ("Compléter"; dated note after the D45′
  paragraph "Activated only if").
- **Not yet written (not a draft marker):** two checkers named in §3 do not exist yet; §3 says how the verdict is read until
  they do.

## 1. Selector

**Attractor selector:** minimise the discriminant of the charge form under positivity. In cooper_s7 it coincides with SEL-D:
D = −3, T = A₂, at z = ∞ (`data/certificates/C6_SELECTOR_COMPARISON.json`). It is the surface X₃ = Inose(E_ω × E_ω) of
LeanMaster's `smallest_black_hole`. The agreement is forced and is not corroboration (C6). The physical reading, "the charges fix the
geometry", is **Tier C**.

**Scope across families: decided, option B (AM-10, D44′).** Minimal |disc T| across {cooper_s7, cooper_s10} selects X₃ (3 < 4, no
tie; checker `check_C6_selector_crossfamily.py`). This is a selector rule, not a score (K3_CRITERIA §4, D31′).

*Dated note, 2026-12-08 (reading packages R1 and R4; nothing above is changed).* The rule is AM-10's: minimal |disc T|
across the Tier-A register. What the word "attractor" contributes, read at the source:
- Moore (hep-th/9807087v3; Tier L). Corollary 4.4.1: charges (p, q) that span a primitive rank-two sublattice give the
  attractor variety S × E, with S the Shioda–Inose surface of the form 2Q_{p,q} (Q_{p,q} > 0 is his condition for a
  solution, l. 1115–1116). Theorem 4.3.2: attractive K3 surfaces correspond one-to-one to classes of positive even
  binary forms. He prints A/4π = √(−D) in four dimensions (eq. 3.8, supergravity approximation). This is a statement
  about solutions of the attractor equations; the physical reading stays Tier C, as above.
- No extremisation over charges was found in that paper (full-text search; the paper was not read cover to cover).
  The minimisation is the program's, in two places that agree by construction: over charge forms in LeanMaster
  (`discriminant_gap`, `smallest_black_hole`) and over the register in the rule above. AM-10 itself says nothing about
  charges.
- A printed statement of minimality is Vinberg's (Math. Ann. 265, 1983, p. 1; Tier L): X₃ and X₄ are the K3 surfaces
  of Picard number 20 with the smallest discriminants, 3 and 4. Brandhorst–Zach (arXiv:2311.11766v1, abstract) call X₃
  "Vinberg's most algebraic K3 surface". Both state the same fact, that 3 and 4 are the two smallest discriminants;
  neither is support independent of it (reading, Tier C).
- Characterisation theorems return each surface alone, in twin pairs (Oguiso–Zhang 1996, Theorems 3 and 4, read second
  hand in Zhang, arXiv:math/0506612v1, Thm 3.16 and 3.15): a non-symplectic automorphism of order 3 whose fixed locus
  consists of rational curves and isolated points, with at least 6 rational curves, gives X₃; a non-symplectic
  involution with at least 10 fixed rational curves gives X₄ (Zhang's X₂; identification in his Remark 3.17).
- In Dolgachev's level-1 family (Example 7.8; lattices Tier L, identification derived and not yet certified) the
  non-ample point carries the Picard lattice of determinant 4, that is X₄.
- No criterion read that maximises a symmetry group returns either surface (R4: the sigma-model group ℤ₂⁸:M₂₀ and,
  second hand, Kondo's group of order 3840 sit on surfaces of form diag(4,4); Brandhorst–Hashimoto's 42 pairs, tables
  read on image). The ℤ₃-orbifold type of sigma-model group is linked to X₃ only by a composition of three printed
  statements (Tier C); it is an equivalence, not a maximisation.
The sentence "The agreement is forced and is not corroboration (C6)" stands.
Other published principles, each with what it returns and how it was read:
`briefs/STREAM2_SELECTOR_PROPOSAL_V3_2026_12_08.md` §2.

## 2. Control arm

X₄ = Inose(E_i × E_i), D = −4, T = ⟨2⟩ ⊕ ⟨2⟩: cooper_s10's SEL-D pick (same certificate; it is the same surface because a singular K3
is fixed by its T, Shioda–Inose, Tier L; named X₄ in `SELECTED_K3_IDENTIFICATION.json`). It runs beside X₃ with the same protocol. It
is a control, not a co-candidate, and it stays in the register (AM-10).

**Arm template** (Arm V / Arm P / Arm 0 of the K3 review,
`docs/literature/external_reviews/FABLE51_K3_SELECTION_REVIEW_2026_09_21.md` l. 404–412; cited as a protocol, not as
evidence). *(Dated correction, 2026-12-07: the draft of 2026-12-04 said the template "was not found in the program
repositories". It is in this repository, at the lines cited.)* For each surface S in {X₃ (selected), X₄ (paired control)}:
- Arm V(S): S itself, the rank-20 CM point of its family (z = ∞).
- Arm P(S): a nearby non-CM member of the same family, matched on every continuous quantity the model has, with no
  rank jump.
- Arm 0(S): a generic (non-CM) member of the same family, with the family's generic transcendental lattice as in its
  C2 certificate (`C2_cooper_s7_v6.json`, `C2_cooper_s10_v5.json`).
- Kill rule: if V and P cannot be matched, no claim.

X₄ is a second V-type point (also CM, rank 20), run in parallel with X₃; it is not Arm P.

**Status of the template: NOT POSABLE** (`briefs/EXTERNAL_REVIEW_FABLE51_AUDIT_AND_DIRECTIONS_2026_09_27.md` §3 item 4: the
design needs an observable at a CM point; ledger item 4 / F5b; the lattice-only version is vacuous). No arm is run until
the conditions of §3, level 2, are met. Until then the only operative arm rule is AM-10's: every checker-level computation
that uses X₃ is run on X₄ with the same protocol.

**Pairing rule (outside the failure criterion of §3; levels 1 and 2 are unchanged).** It applies to certificates emitted
after the tag. Every certificate that uses the selected surface carries the fields `arm`, `pair_key`, `checker_sha` and
`candidate_inputs` (its declared candidate-dependent inputs), and its counterpart on the control arm (X₄ at this
commit) is produced with the same protocol and under the same `checker_sha`. Each reported property is labelled from
these fields. The labels are checked on what is declared; a script cannot check that a declaration is complete, and
the choice between UNPAIRED and NOT APPLICABLE is declared, not computed.
- *shared*: equal values on the two arms;
- *differs, function of T only*: the Gram matrix of T is the only candidate-dependent input;
- *differs, uses further inputs*: anything else; each further input is named (the family and its level, an explicit
  equation, a choice of fibration, a model over ℚ, a partner surface);
- *UNPAIRED*: the counterpart is defined and was not computed. This is a defect to close, not a reporting option: an
  UNPAIRED result is not cited as a result about the selected surface;
- *NOT APPLICABLE*: the counterpart is not defined; the reason is stated in the certificate. AM-10 has no exception
  for this case: such a result is not cited as a result about the selected surface until T0 has accepted the stated
  reason.
For the arms X₃ and X₄, each is fixed up to isomorphism by T (Shioda–Inose, Tier L; one reduced form at discriminant 3
and one at 4, `most_attractive`). So a difference of the second kind is a function of the integers 3 and 4. A
difference of the third kind cannot be attributed to T alone: it depends on the further input named. Outside §3,
neither kind is read as evidence for or against the selector rule (reading, Tier C).

## 3. Fallback

**Symmetric selector:** the Fricke fixed point on the period modulus. It is known to be ambiguous at N = 7: W₇ gives two surfaces,
D = −28 and D = −7 (C6, AM-6; audit clause F8).

**D3 record (2026-12-05, `briefs/STREAM2_D3_FRICKE_FALLBACK_2026_12_05.md`, `D3_FRICKE_FALLBACK.json`):**
- On X₀(7)\*, W₇ fixes two elliptic points, D = −28 and D = −7: ambiguous.
- On X₀(10)\*, W₁₀ fixes one, D = −40, which has two Γ₀(10)-classes: unique on the quotient curve, not on X₀(10).
- Neither X₃ nor X₄ is a Fricke point.

**Curve (decided, D45′).** Fixed points of W_N are counted on X₀(N)\* = X₀(N)/⟨all Atkin–Lehner involutions⟩, the curve
the family's coordinate uniformises (T1):
- for N = 7, X₀(7)\* = X₀(7)/⟨W₇⟩ (written Γ₀(7)+ in this repository, 7+ in Conway–Norton);
- for N = 10, X₀(10)\* = X₀(10)/⟨W₂, W₅, W₁₀⟩ (Γ₀(10)\* here, 10+ in Conway–Norton; **not** Γ₀(10)+10 = X₀(10)/⟨W₁₀⟩).

This is the curve on which AM-8 and AM-10 count uniqueness (`CM_COMPLETENESS.json`, `points_on_X0n_star`).

**N = 7 (decided, D45′): the fallback names two surfaces, not one.** They are the W₇-fixed points D = −28 (z = 1/27) and
D = −7 (z = −1) on X₀(7)\* (`D3_FRICKE_FALLBACK.json`). No tiebreak is adopted. If the fallback is activated in cooper_s7,
both are run with the same protocol, and nothing downstream may treat either as "the" K3 of the program. A tiebreak, if
ever wanted, needs its own T0 text naming the extremised quantity, with the other selectors listed beside it (AM-6).

**Scope (decided, D45′): paired.** The fallback keeps AM-10's pairing.
- The selected arm is replaced by the Fricke point(s) of the family that carried the attractor pick (cooper_s7: W₇, the
  N = 7 rule above).
- The control arm is replaced by the Fricke point(s) of the control family (cooper_s10: W₁₀; at this commit one point,
  D0 = −40, per `D3_FRICKE_FALLBACK.json` `result.cooper_s10.fricke_fixed_elliptic_points`).
- Both are counted on X₀(N)\*.
- The fallback's candidates are read from `D3_FRICKE_FALLBACK.json` **re-emitted** on the inputs that produced the failure
  verdict, never from the copy at the tag: D3 reads the same input whose change would cause the failure.
- A family removed by a failing hard gate contributes no arm. If only one family remains, its Fricke point(s) are run
  without a control, flagged UNCONTROLLED, and T0 is asked before anything downstream relies on them.

### Failure criterion (decided, D45′): two levels

**Activated only if** the attractor arm fails at level 1 or at level 2 below. "Inconclusive" never activates the fallback;
it is escalated to T0. The criterion is a gate, never a margin: it excludes or activates, and contributes no score term
(K3_CRITERIA §4, D31′).

*(Dated note, 2026-12-09, T0's choice "Compléter" when asked how T0's pre-registered criterion at the end of this section relates
to D45′; nothing above or below is edited.)* T0's criterion fixes the levels and the consequences of a failure of the attractor
selector. The two D45′ levels keep their content and are cited, in this file, as **D45′ level 1 (integrity)** and **D45′ level 2
(loop clause)**, so as not to be confused with T0's "Niveau 1 / Niveau 2".
- *D45′ level 1 (integrity: checks (S) and (H))* stays as a precondition. Its verdicts and its consequence are unchanged:
  "failed" activates the fallback; "inconclusive" is escalated to T0.
- *D45′ level 2 (loop clause)* stays as the procedure that evaluates a candidate quantity once one passes the four
  questions of T0's level 2. **Superseded: the phrase "or at level 2 below" in the sentence "Activated only if the attractor
  arm fails at level 1 or at level 2 below".** No level-2 verdict, D45′'s or T0's, activates the fallback; it is recorded.
- The fallback is activated by a failure of D45′ level 1, or of T0's level 1 (structural separation).

**Level 1, integrity (evaluable now).** It tests that the attractor rule stays defined on certified inputs and that its
pick survives the hard gates. It does not test that the attractor selector is physically right.

Checks, each run on both arms with the same inputs at every re-emission of a certificate they read:
- **(S) Separation.** `checkers/check_C6_selector_crossfamily.py` exits 0, and its certificate names
  selected = cooper_s7 (D = −3, z = ∞) and control_arm = cooper_s10 (D = −4, z = ∞), as in
  `data/certificates/C6_CROSSFAMILY_SELECTOR.json` (fields `selected.D`, `control_arm.D`).
- **(H) Hard gates** (K3_CRITERIA.md §4 as it stands at the tag, plus T3 under AM-9). For the arm's family: no certificate
  with a failing verdict for C1, C2 or C3-symbolic, and no `T3_DISAGREE`.

Verdicts of level 1:
- **failed**:
  - (S) refuses for a reason that names cooper_s7 (not unique on its curve; the window does not realise its minimum);
  - or (S) refuses on a tie between the two arms;
  - or (S) names a selected surface other than cooper_s7 / D = −3;
  - or (H) fails for cooper_s7 while (H) passes for cooper_s10.
- **passed**: (S) exits 0 as stated and (H) passes on both arms.
- **inconclusive**:
  - (H) fails for cooper_s10 (the control is lost), or fails on both arms;
  - or (S) refuses for a reason that does not single out cooper_s7 (for example AM-10's prose text missing);
  - or a certificate that a check needs is absent or DRAFT (K3_CRITERIA.md §4: neither a pass nor a failure).

*Disclosed prior knowledge.* When this text was written every input existed and every check passed, on both families:
C1 `PASS(60)`, C2 LIVE (v6, v5), C3b `SYM2_OPERATOR_IDENTITY_PROVEN`, `T3_AGREE`, and
`check_C6_selector_crossfamily.py` exit 0 (re-run on 2026-12-07). Level 1 therefore reads "passed" today, and it can only
change through a re-emitted or retracted certificate.

*Evaluator.* A dedicated checker with negative controls, to be written from this text alone; it does not exist yet. Until
it does, the verdict is read by hand from the certificate fields listed above, and each reading is recorded in a brief as
a manual reading. The extension of `check_D3_fricke_fallback.py` that tells which arm was removed does not exist either.

**Level 2, loop clause (evaluable only in a registered campaign of the vacua-filter loop).** The loop is the programme
`vacua_filter/` of the DualScaleSimulator repository; its register is `vacua_filter/REGISTER.md` (version 0 at Simulator
commit `34412f1`). A campaign may evaluate this level only if all of the following hold, each recorded in the campaign's
own registration before any real data vector is read:
1. T0 has admitted, in writing, a translation layer (Layer T, version ≥ 1) in which the arithmetic of the transcendental
   lattice enters. Every hypothesis set of that layer is pinned to its source by file and lines. Its tier is C.
2. At least two hypothesis sets are registered (the loop's gate VF-R).
3. The loop's identifiability gate VF-I passes: the share of the score's variance carried by the geometry is at least
   0.5, with a permutation p-value at most 0.01. A translation that ignores the lattice is run as the control and must
   fail this gate.
4. The arms are those of §2: V(X₃) and V(X₄); for each, its arm P, matched on every continuous input of the
   translation; and arm 0, the reference model of the loop's judge. Kill rule: if an arm P cannot be matched to its
   arm V, there is no verdict.
5. The statistic is the paired difference Δ = E(X₃) − E(X₄) of the campaign's exclusion statistic. Its null distribution
   is measured on at least 1 000 mocks, and the threshold is the 99 % quantile, under the loop's rule N_null·(1 − q) ≥ 10.

Verdicts of level 2:
- **failed**: under at least two hypothesis sets, Δ exceeds the threshold (X₄ is preferred to X₃), and neither arm P
  reproduces the preference.
- **passed**: conditions 1–5 hold; an injection test finds that the campaign would detect a registered difference in at
  least 80 % of realisations; and Δ does not exceed the threshold.
- **inconclusive**: any other case. This includes: no admitted Layer T, gate VF-I failed, arms not matched, sensitivity
  insufficient, judge out of scope.

*Disclosed at the time of writing.*
- No Layer T of version ≥ 1 exists. On Layer T version 0, gate VF-I fails (share 0.32, p = 0.999; Simulator
  `vacua_filter/REGISTER.md` §5, `vacua_filter/VF_J0B_REPORT.md`). Level 2 therefore reads "inconclusive" today.
- Register version 0 states that no candidate can pass on the present data (its header and §4). It enables exclusion
  records only.
- Two facts were seen before this protocol, so no later criterion may treat them as blind predictions:
  - in `KK1_K3xK3_FLUX_CENSUS.json` (`result.census`), the rows whose two forms are both (1,1,1) carry flux 3, 9, 12
    and 21, and the rows whose two forms are both (1,0,1) carry flux 4, 8, 16 and 20; all eight have
    `orientifold_reading = false`. The smallest of each (3 and 4) are the first two rows of the loop's Lean data
    (Simulator `vacua_filter/lean/VacuaFilter/K3K3Data.lean` l. 11–12). K3-SEL-F1 then checked in the Lean kernel that,
    for each of the 19 reduced forms with D ≤ 24 in its box, the smallest flux of a row q × q is the discriminant of q
    (`k3sel_diagonal_first_is_disc`, Simulator PR #27; new statement, not reviewed). So the order 3 < 4 of these flux
    values is the order of the discriminants: it is forced, and it is not corroboration. The census is a record, never
    a gate (ledger item 14), and its base-rate block is part of any citation;
  - in `KK4_NARAIN_POINTS_OF_A_LATTICE.json`, `result.table[0]` (T = (1,0,1)) has tr H = 4 with `saturates_bound = true`,
    and `result.table[6]` (T = (1,1,1)) has tr H = 16/3 with `saturates_bound = false`. The certificate's `not_claimed`
    block bars reading this as a selection or as an ordering of the two candidates.

A level-2 verdict is a record about a translation hypothesis (Tier C). It is not evidence that either surface is
physical, and it attaches no observable to X₃ or X₄ outside the registered campaign. Admitting a Layer T is T0's own text
under the pin protocol (ledger item 5); this file does not admit one.

### Pre-registered failure criterion of the attractor selector (T0's text, 2026-12-09)

*Pasted verbatim, in French, at T0's instruction of 2026-12-09 ("intègre dans SELECTOR.md la section ..."). T0's text is the
authority; the session's notes follow it and are not part of it. T0 may strike either note.*

> ## Critère d'échec pré-enregistré du sélecteur attracteur (gelé avant calcul)
>
> **Sélecteur évalué :** sélecteur attracteur (minimisation du discriminant de la forme des charges sous condition de positivité), retenant $X_3 = \operatorname{Inose}(E_\omega \times E_\omega)$ ($D = -3$, $\tau = \omega$, $T = A_2$).
> **Bras de contrôle apparié :** $X_4 = \operatorname{Inose}(E_i \times E_i)$ ($D = -4$, $\tau = i$), évalué en parallèle selon le gabarit Arm V ($X_3$) / Arm P ($X_4$) / Arm 0.
>
> ### Niveau 1 — Échec de séparation structurale ($X_3$ vs $X_4$)
> Le sélecteur attracteur est déclaré **en échec au niveau 1** si l'une des conditions suivantes est réalisée :
> 1. Aucune propriété structurale interne calculée dans le protocole (groupe d'automorphismes, fibration, monodromie, arithmétique de $T(X)$) ne distingue $X_3$ de $X_4$ autrement que par l'inégalité numérique des discriminants ($3 < 4$).
> 2. Le bras de contrôle $X_4$ satisfait exactement les mêmes critères de sélection que $X_3$ à l'issue du test apparié Arm V / Arm P / Arm 0.
>
> ### Niveau 2 — Échec de prise observationnelle ($T(X)$)
> Le sélecteur est déclaré **en échec au niveau 2** si aucune quantité candidate ne satisfait simultanément les quatre questions du journal v3 (§4.3) :
> 1. Dépendance imprimée et explicite en l'arithmétique du réseau transcendant $T(X)$.
> 2. Variation non triviale de cette quantité sur la famille K3.
> 3. Juge externe (mesure ou observable définie) identifié qui lit cette quantité.
> 4. Variable physique identifiée explicitement à une donnée de $T(X)$.
>
> ### Règles de bascule et de quarantaine
> - **Si le niveau 1 échoue :** activation de la solution de repli (sélecteur symétrique par point fixe de Fricke), avec obligation de lever explicitement l'ambiguïté dès $N = 7$ ($W_7$ admet deux points fixes).
> - **Si le niveau 1 réussit mais le niveau 2 échoue :** le sélecteur est acté comme résultat mathématique pur (Tier A/B), sans revendication physique. Aucune nouvelle surface K3 n'est introduite a posteriori pour forcer un accord.
> - **Cloison étanche :** aucun résultat issu du volet `k3_astro/` (réseaux de la banane ou de 4PM) ni aucune construction en quarantaine ($M_{24}$, verrou 27720, $\alpha' = \ell_P c/H_0$) ne peut être utilisé pour valider ou sauver le sélecteur.

**Session notes (Stream 2, 2026-12-09; not part of T0's text).**

1. **Relation to the decided D45′ criterion: resolved by T0 on 2026-12-09 ("Compléter").** The two texts use the labels
   "level 1" and "level 2" for different tests (D45′: integrity, then the loop clause; T0's text: structural separation, then
   the four questions of the journal v3 §4.3, `briefs/STREAM2_SELECTOR_PROPOSAL_V3_2026_12_08.md` §4.3, on the branch of
   PR #108) and disagreed on one consequence (D45′ activated the fallback on a level-2 failure; T0's text does not). T0 chose
   to complete: T0's text governs the levels and the consequences; D45′'s integrity checks stay as a precondition and its loop
   clause as the evaluation procedure. The dated note after the D45′ paragraph "Activated only if" records the one phrase
   that is superseded.
2. **Disclosed prior knowledge (as D45′ does for its own levels).** Read on 2026-12-09, from what exists:
   - *T0's level 2:* the journal of v3 §4.3 lists four hypotheses, and none passes the four questions (the 7-brane gauge
     algebra passes (a) and (d) and fails (b) and (c)). On what was read, this level would therefore read "failed" today. It is
     a statement about what was read (170 paper directories, none read cover to cover), not a proof of absence.
   - *T0's level 1, condition 2:* not evaluable today. The arm template is "NOT POSABLE" (§2). Condition 1: §1 lists printed
     structural differences between X₃ and X₄ (Oguiso–Zhang: automorphism of order 3 versus an involution; Vinberg's two
     smallest discriminants; Tier L). None is computed in this protocol, and no checker for this level exists. The level
     reads "inconclusive" until one does.
3. **N = 7.** The reading used here of "lever explicitement l'ambiguïté dès N = 7" is the D45′ rule above: the fallback names
   both W₇ fixed points (D = −28 and D = −7), runs both with the same protocol, and adopts no tiebreak. Confirmed by T0 at the freeze.
4. **Sealing clause.** The two pivot results the clause names exist and are not used here: the K3-Astro results (banana, 4PM)
   live in another repository, and nothing in this file reads them.

## 4. What may start before the freeze

D3: the fixed points of W_N, and the Gauss–Bonnet arithmetic for Γ₀(7)+ and Γ₀(10)\* (the memo's "Γ₀(10)+" in Conway–Norton notation; the Fricke-only Γ₀(10)+10 fails it). It needs no
selector, and it was run on 2026-12-05 (§3). Nothing that uses X₃
as "the" K3 starts before the freeze.

Started on 2026-12-07 on T0's decision (D45′), because neither uses X₃ as "the" K3 and neither computes anything about a
candidate that is not already certified:
- **K3-SEL-F1**: the paired formal dossier of X₃, X₄ and the Fricke points is assembled from theorems already checked by
  the Lean kernel, with one new record of the flux rows ("certificates only, never scored"). *Returned the same day:*
  `briefs/STREAM2_K3_SEL_F1_PAIRED_DOSSIER_2026_12_07.md`. T0's reading of the cited statements is owed;
- **K3-SEL-T1**: a reading package that looks in the literature for a translation in which the arithmetic of T enters.
  No computation. *Returned the same day: none found*
  (`briefs/STREAM2_K3_SEL_T1_READING_2026_12_07.md`; arXiv only, 43 papers fetched, not read cover to cover). Level 2
  of §3 therefore stays "inconclusive".

*Dated note, 2026-12-08.* Further reading packages (R1 to R4) and three adversarial reviews were run. In what was read,
no printed quantity depends on the arithmetic of T, is not a discrete invariant fixed in advance, and has an
observational handle (`briefs/STREAM2_SELECTOR_R3_T1_GAPS_AND_JUDGES_2026_12_08.md` §B2). The nearest case with two of
the three is the 7-brane gauge algebra (same brief, §B1 row 9): it depends on T and on a choice of fibration, it is
discrete, and its sources say that K3 × K3 cannot carry a semi-realistic model. Level 2 stays "inconclusive", and no
route to evaluating it was found. This is a statement about what was read, not a proof of absence. Papers fetched,
counted by script on the directories: 170 distinct paper directories over five packages (T1 43, R1 28, R2 24, R3 47,
R4 39; 11 directories occur in two packages; not deduplicated against `docs/literature/`). None was read cover to
cover; several were searched by pattern only.

*(The briefs cited in the three additions dated 2026-12-08, in §1, §2 and here, are on the branch of PR #108, which is stacked on this one. T0 approved pasting the three texts on 2026-12-08.)*

## 5. What this file does not do

It does not edit C6 or the ledger: AM-10 and ledger item 15 do that. It defines no score. It attaches no observable to X₃ or X₄
(ledger item 4; F5b stands).

*Generated-by: Claude (Opus 5.5), 2026-12-04; §2–§4 entries Claude (Fable 5.2), 2026-12-07; the 2026-12-09 section is T0's text, pasted by Claude (Fable 5.2), with session notes | Verified-by: the certificate
fields quoted, read at `9ac7e1f` (2026-12-04) and re-read at `b320b3d` (2026-12-07; `check_C6_selector_crossfamily.py`
re-run, exit 0); the loop's figures read at Simulator `34412f1`; producer = verifier | Reviewed-by: T0 Y (scope, D44′;
choice of entries, D45′; criterion of 2026-12-09 and "Compléter"), reading of this text Y, freeze Y*
