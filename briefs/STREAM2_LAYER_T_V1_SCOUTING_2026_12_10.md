# Layer T, version 1: scouting for option A1 (D48′) — no admissible candidate found (2026-12-10)

**Origin.** T0 chose option **A1** of `briefs/STREAM2_ARM_TEMPLATE_STATUS_2026_12_10.md`: admit a Layer T (version ≥ 1) in which
the arithmetic of T(X) enters an observable. That would make the arm template posable, and with it condition 2 of T0's level 1
and level 2 of SELECTOR.md §3.

A Layer T is admitted by **T0's own text** under the pin protocol (ledger item 5; SELECTOR.md §3, level 2, condition 1). The
session can only prepare candidates. This brief reports the first scouting.

**Method.** One literature agent, briefed with T0's four questions verbatim. It excluded the 170 paper directories already read
on 2026-12-07/08 (briefs R1–R4 and K3-SEL-T1), after reading their lists and the judging of R3 §B. It opened every source it
kept and quoted it from the text layer of arXiv PDFs it downloaded itself (sha256 prefixes recorded in its report). No page
image was checked, and the agent is both producer and verifier. Queries carried only paper ids and physics keywords.

## T0's four questions (level 2, frozen text)

1. Dépendance imprimée et explicite en l'arithmétique du réseau transcendant T(X).
2. Variation non triviale de cette quantité sur la famille K3.
3. Juge externe (mesure ou observable définie) identifié qui lit cette quantité.
4. Variable physique identifiée explicitement à une donnée de T(X).

## Result: nothing opened passes all four

| Source (arXiv) | What it prints, as quoted by the agent | Q1 | Q2 | Q3 | Q4 |
|---|---|---|---|---|---|
| **1511.07947** Samart, "Feynman integrals and critical modular L-values" | The three-loop equal-mass banana integral I(t) takes L-values of different CM forms at different t. The K3 X_t is singular at t = 64, 8, −8, with CM discriminants −15, −8, −24 (§6, p. 14). "it would be interesting to understand a physical interpretation" (§6) | yes | yes (t = 64 is an analytic continuation) | **no** | yes, in the Feynman sense: t is the external momentum invariant |
| 1406.2664 Bloch–Kerr–Vanhove | CM by Q(√−15) at one point (§7.1, p. 62) | yes | no (one CM point) | no | yes |
| 2603.15252 Lellouch–Lupo–Sjö–Vanhove (+ 2510.12885) | A K3 period inside a contribution to the hadronic vacuum polarization (p. 6, p. 2) | no (no CM value printed) | no | partial: the hadronic vacuum polarization, hence muon g−2, but integrated over the virtuality, never at a CM point | partial |
| 1710.00853 Hull–Israël–Sarti | The order p of an automorphism acting on T sets a gravitino mass pattern (§5.1, pp. 37–38) | partial (order, not discriminant) | partial (discrete) | no | partial |
| 1006.4064 Brown–Schnetz | A singular K3 of discriminant −7 in φ⁴ theory (§1, Thm 7) | yes | no (one graph) | no | no |
| 1809.04970 Festi–van Straten | Bhabha K3 pencil, T ≅ U ⊕ ⟨12⟩ (Cor. 5.7) | partial | partial | no | not checked |
| 1908.01079 Besier–Festi–Harrison–Naskręcki | Drell–Yan K3, Picard rank 19, discriminant 24 (Thm 1.2) | partial | no | no | no |
| 2203.09426 Bönisch–Klemm–Scheidegger–Zagier | D-brane masses as L-values at rank-two attractor points | not a K3 (a threefold) | yes | no | partial |
| 1801.07464 Kondo–Watari | A weight-2 form as a sum of U(1) charges (abstract) | partial (a CM elliptic curve) | yes | no (worldsheet) | partial |
| 0710.3429 Kallosh–Sivanandam–Soroush | "When the complex structure is stabilized by fluxes, the K3 surface becomes an attractive K3" (§6.3.1, p. 28) | no | no | partial (r, n_s) | no |

**Leads that did not hold** (NOT FOUND):
- threshold corrections or Yukawa couplings at CM points in K3 duals (an INSPIRE full-text search for "Chowla-Selberg" gave nothing relevant);
- follow-ups to Kanno–Watari 2012.01111;
- a cosmological use of a CM datum of a K3, apart from the negative 0710.3429;
- black-hole attractors beyond Moore.

**Not opened.** 2510.25708, 2306.10282, Duhr 2502.15325, and Duhr–Maggio on modular forms of the K3 banana.

## The best candidate is barred by the frozen text

The only source in which **one physical function** takes printed arithmetic values (L-values of different CM forms) at different
members of a K3 family, with the member chosen by a physical variable, is **Samart's three-loop banana** (1511.07947, with BKV).
It fails Q3. It is also **excluded by the sealing clause** of T0's frozen criterion (SELECTOR.md §3):

> « **Cloison étanche :** aucun résultat issu du volet `k3_astro/` (réseaux de la banane ou de 4PM) ni aucune construction en
> quarantaine […] ne peut être utilisé pour valider ou sauver le sélecteur. »

Moreover, that K3 is the singular locus of a loop integrand, not a compactification space. Carrying it over to the programme's
K3 would be a step of the programme's own, which is what R3 §B2 says no source supplies.

The link between the vacuum-polarization integral of 2603.15252 and Samart's I(t) is the agent's own inference (tier C). It
rests on the same Picard–Fuchs coefficients, but the printed signs differ (E₁(2;0) = −7ζ(3) against I(0) = +7ζ(3)), and the t
conventions are not checked.

## State after this scouting, and options for T0

**A1 has no admissible candidate today.** The arm template stays NOT POSABLE in fact. Condition 2 of T0's level 1 stays « non
évaluable », and T0's level 2 stays where its session note left it: nothing read passes the four questions.

| Option | What it takes | Note |
|---|---|---|
| **A1-continue** | Read the unopened sources (Duhr–Maggio, 2502.15325, 2306.10282, 2510.25708) and widen the search to K3 *compactifications* with CM moduli and a measurable coupling | Low expected yield after 180+ sources; no computation on X₃ or X₄ |
| A1-amend | T0 amends the sealing clause to admit Feynman-integral K3s | **Not recommended.** The clause was written to stop exactly this rescue, and the K3 is not a compactification space |
| A3 de facto | Record that A1 found no candidate and keep NOT POSABLE | The selector then stands as T0's switching rules provide for a level-2 failure: a pure mathematical result (Tier A/B), with no physical claim |

**Outside the selector, a note for the k3_astro programme in DualScale.** The banana K3 with a CM discriminant per kinematic
point (Samart), and the hadronic-vacuum-polarization route (2603.15252), are natural next targets for the period toolbox, where
K3s appear in actual observables. Recorded here only as a pointer, for the reason given by the sealing clause; it is not used
for the selector.

## What this does not do

- It admits no Layer T. Only T0's text can.
- It edits neither SELECTOR.md nor the vacua-filter register.
- It computes nothing on X₃ or X₄.
- It allows no physical reading (ledger item 4; F5b).

*Generated-by: Claude (Sonnet 5.5), Stream 2, 2026-12-10, from one literature agent's report (producer = verifier) | Verified-by: the sealing-clause quotation checked against SELECTOR.md l. 252 | Reviewed-by: T0 N*

## Part 2 (same day): the four sources not opened, read on T0's instruction « A1-continue »

**Correction, in band.** Part 1 named the remaining sources "Duhr 2502.15325, and Duhr–Maggio on modular forms of the K3
banana". That mixed two papers up:
- arXiv:2502.15325 is by Duhr alone, "Modular forms for three-loop banana integrals";
- Duhr–Maggio is arXiv:2502.15326, "Feynman integrals, elliptic integrals and two-parameter K3 surfaces".

The agent identified them from reference [28] of 2603.15252 and from the INSPIRE record. The same agent applied the same rules
as in part 1: text layer only, producer = verifier.

| Source (arXiv) | K3 type: admissible for the selector? | Q1 | Q2 (values at more than one CM point?) | Q3 (a measurement named?) | Q4 |
|---|---|---|---|---|---|
| 2510.25708 Jockers–Kuusela–Sarve | no K3 at all (worldsheet rational CFTs, threefold targets) | no | partial (two Gepner points, two different families; no quantity) | no | partial (worldsheet only) |
| 2306.10282 Okada–Watari | K3×T² as a compactification target, as motivation only. « The rest of this article is mathematics » (§1, p. 2) | partial (a CM-type condition, no physical quantity) | no | no | no |
| 2502.15325 Duhr | Feynman K3 (three-loop banana): **not admissible** (sealing clause) | partial (T fixes the class of modular form, not a value) | partial (the lattice changes with the masses; no value printed at any CM point) | no | yes (mass ratios z_i = m_i²/p² ↔ lattice cases, §5, pp. 30–31) |
| 2502.15326 Duhr–Maggio | Feynman K3 (banana with three equal masses): **not admissible** | partial (signature (2,2), product structure; no discriminant) | no | no | partial |

**Result of A1-continue.** None of the four passes T0's four questions, and **Q3 fails for every source read so far**: no source
names a measurement or defined observable that reads a value at a CM point. Over the two parts:
- the best candidate stays Samart 1511.07947 (with BKV), which is barred by the sealing clause;
- the only compactification-type source among the new ones (Okada–Watari) is pure mathematics.

**Not opened:** arXiv:2511.19245 (Duhr–Maggio, "Three-loop banana integrals with three equal masses").

**Side findings, for the k3_astro programme only (sealing clause: not used for the selector).**
- *Sign.* 2510.12885 eq. (D.1) gives E₁(2;t) = −8∫ x I₀(x√t) K₀(x)⁴ dx, while BKV eq. (2.1.3) gives
  I(t) = 2³ ∫ x I₀(√t x) ∏K₀ dx. Hence E₁ = −I. The sign is a normalisation convention from the Wick rotation (p. 11). The
  "E₁(2;0) = 7ζ(3)" on its p. 38 contradicts its own (D.1) and (A.16a).
- *Kinematic regions.* t > 0 is timelike (2603.15252, figure caption, p. 11). In that labelling, Samart's points fall at:
  - t = 4 and t = 16: exactly the two- and four-pion thresholds;
  - t = 1: timelike below threshold;
  - t = −2, −8, −32: spacelike.
  This placement is the agent's reading (tier C). No source evaluates the muon g−2 integral at these points.

**State.** A1, part 1 and part 2, found no Layer T candidate that T0 could admit. The arm template stays NOT POSABLE.

## Part 3 (2026-12-11): the last unopened source, arXiv:2511.19245

Read by this session directly, not by an agent, from the text layer of the arXiv PDF (v1, sha256 prefix `be6d1d4ff7c77f96`).
No page image was checked. Producer = verifier.

| Source (arXiv) | K3 type: admissible for the selector? | Q1 | Q2 | Q3 | Q4 |
|---|---|---|---|---|---|
| 2511.19245 Duhr–Maggio, "Three-loop banana integrals with three equal masses" | Feynman K3 (maximal cuts of the three-loop banana, three of four masses equal): **not admissible** (sealing clause) | no: "CM" and "discriminant" do not occur anywhere in the text; "Picard" and "lattice" occur only in reference titles. It prints the K3 periods as products of periods of two different elliptic curves (p. 6) and a Γ₀(12) Hauptmodul for the mirror map (eq. 2.32, p. 8) | no: no value printed at any CM point | no: no measurement named. The conclusion (p. 18) points to a K3 in gravitational-wave scattering, its ref. [117] = Dlapa–Kälin–Liu–Porto 2403.04853 (4PM), which is the k3_astro 4PM route and is itself under the sealing clause | partial: two mass ratios |

**Second-source check of the part 2 correction.** Its references [52] and [53] read: [52] = 2502.15325, C. Duhr, "Modular forms
for three-loop banana integrals"; [53] = 2502.15326, C. Duhr and S. Maggio, "Feynman integrals, elliptic integrals and
two-parameter K3 surfaces". This matches part 2.

**Result.** Every source named in parts 1 and 2 has now been opened. None passes T0's four questions, and Q3 fails in every one.
A1 has no candidate that T0 could admit; the arm template stays NOT POSABLE.

**Side finding, for the k3_astro programme only (sealing clause: not used for the selector).** A two-parameter K3 family whose
periods and mirror map have an explicit modular parametrisation for Γ₁(12) (p. 8). Recorded as a pointer for the period
toolbox, nothing more.

*Generated-by: Claude (Sonnet 5.5), Stream 2, 2026-12-11, read directly by the session (producer = verifier) | Verified-by: grep of the PDF text layer for the terms above; references [52], [53], [117] read at their lines | Reviewed-by: T0 N*

## Part 4 (2026-12-11): A1 widened (D50′) — K3 compactifications with CM moduli and a measurable coupling

**Method.** One literature agent, briefed with:
- T0's four questions verbatim;
- the sealing clause;
- an exclusion list of 233 arXiv ids: the eight earlier review briefs, the 17 sources of parts 1–3, and the earlier scout's id list.

It was **not** told the fallback's discriminants (D49′), so that it scouts rather than fits. It ran:
- 19 INSPIRE queries, carrying physics keywords and record ids only;
- a screen by title of the papers citing Gukov–Vafa, Harvey–Moore (FHSV), Miller–Moore and Moore hep-th/9807087 (298 citers).

It opened 17 new sources, each quoted from the text layer of an arXiv PDF it downloaded itself; the sha256 prefixes are in its
report. Producer = verifier. **Spot check by the session:** it re-downloaded three of the PDFs and found the same sha256
prefixes, with the quoted passages where the agent placed them (1611.09442 p. 5; 1410.0212 p. 2; 2612.15655 p. 40).

**Opened:** 1611.09442, 2612.15655, 1404.7645, hep-th/9611176, 1410.0212, 2608.20459, 1911.09934, hep-th/9903267,
hep-th/0509109, 2603.17713, 2610.35798, hep-th/9707224, hep-th/9606044, 0710.2959, 2311.12974, 2009.12650, 1110.5318.
**Barred by the sealing clause, not read:** 1708.07523, 2009.14710, 2202.08277, 2202.08271 (moonshine). About 25 further titles
were screened and not opened.

| Source (arXiv) | K3 role | Q1 | Q2 | Q3 | Q4 |
|---|---|---|---|---|---|
| 0710.2959 Hattori–Matsunaga–Matsuoka–Nakanishi | **no K3**: a CM elliptic curve as T² | partial | partial | closest of all, still no. A measured texture (fermion masses and mixing, CKM λ = 0.22, p. 29) is reproduced by a Galois group of torsion points of a CM curve, but which CM curve it is stays open: « the subsequent problem is open as to how to trace back to … the elliptic curves EΛ with CM » (p. 31) | partial |
| hep-th/9611176 Harvey–Moore (FHSV); 1410.0212 Yoshikawa | K3 compactification (FHSV; Borcea–Voisin (K3×E)/θ) | no: F₁ is an automorphic form on the period domain, and no value is printed at any CM point | no | no | partial: « The function − log τBCOV is identified with the physical quantity F1 » (1410.0212, p. 2) |
| hep-th/9606044 Dasgupta–Mukhi | K3 → T⁴/Zₙ branches | partial: τ = i or e^{iπ/3}, fixed by the elliptic fibre, not by T(X) (p. 2) | partial (constant on each branch) | no (a speculation, p. 13) | partial |
| 1611.09442 Angelantonj–Israël–Sarkis | heterotic T² bundle over K3 | no: « independent of the moduli of the K3 surface » (p. 5); only the torus moduli are arithmetic | no | no | no |
| 2612.15655 Grimm | a CY fourfold whose W = 0 vacua contain an attractive K3 (p. 40) | no | no | partial: the observed smallness of the cosmological constant is named as the judge of the general programme; nothing is evaluated at a CM point | no |

The other eleven are worldsheet-only, threefold or fourfold, or not K3 (the rational-CFT and Gepner-point sources; 1404.7645,
whose arithmetic sits at threefold/fourfold orbifold points). Or they use "Chowla–Selberg" for an Eisenstein-series expansion, not
for CM periods (1110.5318).

**Result.** None of the 17 passes T0's four questions. Q3 fails for every source in which the K3 is a compactification space.
The closest on Q3 (0710.2959) has no K3.

## State after A1, parts 1 to 4

- **No candidate was found among the sources read.** That is 33 arXiv ids opened in the four parts (11 in part 1, counting 2510.12885; 4 in part 2; 1 in
  part 3; 17 in part 4), beyond the ~170 of the earlier rounds. This is a statement about the sources read, not a proof that none exists.
- No Layer T is admitted; only T0's text can admit one.
- The arm template stays NOT POSABLE, for X₃ and X₄ and equally for the Fricke points named after D49′.

*Generated-by: Claude (Sonnet 5.5), Stream 2, 2026-12-11, from one literature agent's report (producer = verifier) and a
three-PDF spot check by the session | Verified-by: sha256 prefixes and quoted passages of 1611.09442, 1410.0212, 2612.15655
re-checked by the session | Reviewed-by: T0 N*
