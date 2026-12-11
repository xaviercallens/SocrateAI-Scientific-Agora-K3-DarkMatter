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

## Part 5 (2026-12-11): statistical mechanics and condensed matter (D52′)

**Origin.** T0 asked for a new Layer T search without naming a domain (« Nouvelle recherche couche T »;
`briefs/T0_DECISIONS_2026_12_11_STREAM2.md`, third round, D52′). The session chose the domain as an assumption, recorded as
such in D52′: lattice Green functions, densities of states, Watson integrals, spanning-tree and Mahler-measure constants, and
the Ising class. T0 may redirect it.

**Method.** One literature agent, briefed with:
- T0's four questions verbatim;
- the sealing clause, with banana Feynman integrals out of scope for this round (a source whose K3 is the banana K3 was to be
  marked "barred, not read");
- an exclusion list of 254 arXiv ids, which contains every arXiv id named in parts 1–4 of this brief (checked by script).

**Lead map, disclosed.** The agent was pointed to an earlier general literature review on K3 surfaces in physics, stored in the
DualScale k3_astro worktree (`research_notes/Surfaces K3 en physique revue/reseaux_green_ising.md`), and to its source cache,
as a map of leads only. It took no claim from it and re-opened every source. Two consequences follow:
- this part's coverage of the domain shares that review's blind spots;
- the file of the best candidate below (PS89) comes from that review's cache, because Springer refused a fresh download.

**Searches.** Physics keywords and paper ids only:
- 37 arXiv API keyword queries;
- 5 alphaXiv semantic searches;
- Semantic Scholar citation lists of PS89 (59 citing items), 1207.2815 (25) and 1208.6240 (9);
- 3 Crossref lookups.
About 210 entries were screened by title or abstract (the agent's count).

**Opened: 13 sources.** 12 arXiv PDFs downloaded fresh, and one book chapter, Peters–Stienstra 1989 (PS89), read as a cached
scan with an OCR text layer. All were quoted from the `pdftotext -layout` text layer with page numbers. Producer = verifier.

**Spot check by the session.**
- 1208.6240, 1207.2815 and 2112.09592 were re-downloaded from arXiv into new directories. The sha256 prefixes match the agent's.
- The quoted passages are at the pages given:
  - 1208.6240 p. 5 ("T(Yk ) is its transcendental lattice") and p. 6 ("For k = 6, | det T(Y6 )| = 24, rank = 0");
  - 1207.2815 p. 2 ("refers to it as the tree entropy"), p. 20 ("Since g1 (6) = λsc") and p. 28 (ref. [34], "In progress");
  - 2112.09592 p. 2 ("Y6 [2 0 12]");
  - PS89 p. 1, printed p. 110 ("physical interpretation as density of states function").
- PS89: the sha256 of the cached original equals that of the agent's copy. That compares the same scan twice; it is not an
  independent check against the publisher's text.
- The Q3 "no" of the two Q1-yes sources (1208.6240, 0803.0413) was re-checked by a case-insensitive search for physics wording
  (Fermi, density, Green, spanning, physic, energy, electron, observable, random walk, Ising). Outside the reference lists, the only
  hits are "Mahler measure of …".

| # | Source | K3 family, as printed | Q1 | Q2 | Q3 | Q4 | sha256[:16] |
|---|---|---|---|---|---|---|---|
| S1 | Peters–Stienstra 1989, LNM 1399, pp. 110–127 (no arXiv; cached scan, OCR) | Apéry–Fermi pencil ξ₁+ξ₁⁻¹+ξ₂+ξ₂⁻¹+ξ₃+ξ₃⁻¹ = s. Generic T printed (OCR) as H ⊥ ⟨12⟩ (Cor. 1, p. 116), T also at s = ±6, ±2 (Remark 1) | partial: T enters the period vector and the monodromy group (Thm 6, p. 125); no density-of-states value carries T | partial: no value printed at any Picard-20 fibre | **yes**: the period over the real torus "has a physical interpretation as density of states function" (p. 110) | no: s is "essentially the energy of the electron", a family parameter | a8c0fbeb15b7a705 |
| S2 | 1207.2815 Guttmann–Rogers | no K3 named (grep: 0 hits) | no: λ_sc as an L-value of a modular form, no T(X) | partial | **yes**: the spanning-tree constant, "tree entropy" (p. 2) | no | 540fb5f56defb6d2 |
| S3 | 1208.6240 Bertin–Feaver–Fuselier–Lalín–Manes | Apéry–Fermi P_k, singular members Y_k | **yes**: m(P_k) in terms of \|det T(Y_k)\|^{3/2} and L(T(Y_k), 3) at k = 2, 3, 6, 10, 18 (pp. 3, 5) | **yes**: \|det T(Y_k)\| = 24, 15, 120 at k = 6, 3, 18 (p. 6) | no: no observable named | no | c38b4ee1a1256262 |
| S4 | 0803.0413 Bertin | same pencil, member Y₁₀ | **yes**: m(P₁₀) with \|det T_{Y₁₀}\|^{3/2} (p. 3); "only the transcendental lattice is relevant for the Mahler measure" (p. 2) | partial | no | no | 5eac26c6f393b304 |
| S5 | math/0501153 Bertin | same pencil; generic T printed (p. 5) | partial: CM fields, not T, at singular members | yes: m(P₂), m(P₃), m(P₆) as L-values (Thm 4.1, p. 11) | no | no | 7ff2d645e4336c72 |
| S6 | 2112.09592 Bertin–Lecacheux | Y_k column only (X_k and Z_k columns barred, not read) | partial: T only, no derived quantity | yes, **for T itself**: table of T(Y_k), e.g. Y₆ [2 0 12] (p. 2) | no | no | fc096c4eb5e78c51 |
| S7 | 1205.4803 Samart | bcc-type family | partial: CM newforms, no T | yes | no | no | 1e9547ff361f5a02 |
| S8 | 1309.7730 Samart | bcc-type family X_s, generic Picard number 19 | partial | partial | no | no | a0c062b227bbb017 |
| S9 | 1004.1435 Guttmann | cubic lattice Green functions; no K3 named | no | no | **yes**: Watson integral = lattice Green function at z = 1 (p. 4) | no | 64563939c4b47f4a |
| S10 | 2608.28141 (2026 preprint) | hyperkagome lattice Green function; K3 only as reported from Lian–Yau (p. 14) | no | no | **yes**: Green function, local density of states, return probabilities (p. 2) | no | 549f0d1a87b70793 |
| S11 | 2611.26076 (2026 preprint) | quartic Mahler measure n₄(s); no K3 surface named | no | yes: at Heegner points | no | no | 6ba23c6c9c5178e0 |
| S12 | 1007.0535 Bostan et al. (2D Ising) | K3 only in a footnote (Apéry family); the CM points are those of an elliptic curve | no | no | no | no | 63ee35636701fb69 |
| S13 | 2502.11025 Shimada | Apéry–Fermi, generic member, Aut(X) | no | no | partial: a physics origin named, no observable | no | b143e40258679bff |

**Result.** None of the 13 passes T0's four questions. From the agent's table, counted by script:
- Q4 is no for all 13.
- Q3 is yes for 4 (S1, S2, S9, S10); Q1 is yes for 2 (S3, S4); no source has both.

The question that fails has moved. In parts 1–4 no source was marked Q3 yes. Here four are, but the quantity each one names
carries no printed T(X)-arithmetic (Q1 partial or no), and Q4 fails in all 13.

**Best single source: S1, Peters–Stienstra 1989.** It is the only source opened that names a physical observable (the density of
states, as a period over the real torus), puts it on a K3 family whose T is printed, and ties the monodromy of that period to T.
It prints no density-of-states value at any special or CM fibre (Q1, Q2 partial), and it identifies no physical variable with a
datum of T (Q4 no).

**A chain across sources: the agent's reading, quarantined.** The agent assembled a chain from separate printed statements:
- S2 gives the simple-cubic spanning-tree constant, at z = 1, as a logarithmic Mahler measure of the Apéry–Fermi polynomial;
- S3 prints m(P₆) through |det T(Y₆)| and L(T(Y₆), 3);
- S6 prints T(Y₆) = [2 0 12].

No single source prints the chain. Its gaps:
- two identifications across notations are unchecked: S2's g₁ with S3's m(P_k), and S2's L(f, 3) with S5's L-value;
- S2's L-value formula rests on a reference printed as "In progress" (ref. [34], p. 28).

Even if every link held, Q4 would stay no: no source identifies z, s or k with a datum of T. Checking the L-value equality would be
a numerical experiment, so under the standing rule it would need pre-registration under a tag first. It is offered to T0 as an
option. It was not run.

**Not obtained:**
- Glasser–Zucker 1977 (PNAS): HTTP 403 and a stub page;
- Zucker 2011 (J. Stat. Phys.) and a fresh copy of PS89: Springer client challenge;
- Joyce 1973–2003 and Watson 1939: no arXiv version found, publishers not tried;
- a 2024 paper on torsion-weighted spanning-acycle entropy and Mahler measures (DOI 10.1007/s41468-024-00163-y). It cites both S2
  and S3, and it is the main unread lead;
- three J. Phys. A / J. Stat. Mech. papers on spanning-tree generating functions (2021, 2022, 2025): no arXiv version found.

**Not opened, by rule.**
- On the exclusion list: 1406.2664, 1809.04970, 2502.15325.
- Barred as banana-side:
  - eight arXiv ids: math/0407327, 0801.0891, 0801.4813, 1604.03057, 1706.08308, 2610.04772, 0803.1007, 1801.02182;
  - the X_k and Z_k columns of 2112.09592;
  - the Verrill family of math/0501153;
  - the diamond and fcc lines of 1207.2815;
  - the Ising-class Bessel-moment integrals.

### « Ce que ce module ne prouve pas » (part 5)

- Not that no source passes. No candidate was found among the 13 sources read. The unobtained leads were not read, the 2024
  spanning-acycle paper above in particular.
- The coverage of this domain was steered by one earlier review's lead map. Its blind spots are this part's.
- The PS89 quotes come from an OCR layer of a cached scan that was not re-fetched from the publisher. The bracketed lattice
  readings are the agent's.
- The chain above is unchecked and is not a pass. Nothing was computed. No band-edge or van Hove reading of s = ±6 is claimed,
  because no source read prints one.
- Producer = verifier for the 13 readings. The session's spot check covers four sources, plus the Q3 marks of two.
- Nothing here bears on the selector:
  - no Layer T is admitted;
  - the four questions are unchanged;
  - the lattices printed in these sources are not compared with any register candidate or fallback point.
- No result of the DualScale `k3_astro/` work, no quarantined construction and no banana source was used as evidence.

*Generated-by: Claude (Sonnet 5.5), Stream 2, 2026-12-11, from one literature agent's report (producer = verifier) and a
four-source spot check by the session | Verified-by: the session re-downloaded 1208.6240, 1207.2815 and 2112.09592 (same
sha256 prefixes) and located the quoted passages at their pages; PS89 cache versus copy only (the same scan, not independent);
the Q3 marks of 1208.6240 and 0803.0413 were re-checked by keyword search | Reviewed-by: T0 N*

## State after A1, parts 1 to 5

- **No candidate was found among the sources read.** 45 arXiv ids were opened in the five parts (33 in parts 1–4, 12 in
  part 5), plus one book chapter in part 5 (Peters–Stienstra 1989), beyond the ~170 of the earlier rounds. This is a statement
  about the sources read, not a proof that none exists.
- In part 5 a physical observable read off a K3 period is in print (PS89's density of states, Q3 yes), but Q4 is no in all
  13 sources: no source opened identifies a physical variable with a datum of T.
- No Layer T is admitted; only T0's text can admit one.
- The arm template stays NOT POSABLE, for X₃ and X₄ and equally for the Fricke points named after D49′.
- Options open to T0, none of them started:
  - read the unobtained sources, which needs publisher access;
  - pre-register the L-value check of the chain;
  - redirect D52′'s domain;
  - close A1.

*Generated-by: Claude (Sonnet 5.5), Stream 2, 2026-12-11 | Verified-by: counts computed from the part tables (33 + 12 arXiv ids,
no part-5 id among the 254 excluded) | Reviewed-by: T0 N*

*(Dated note 2026-12-11, later the same day; nothing above is edited.)* Of the options listed above, « pre-register the L-value check
of the chain » was chosen by T0 and carried out twice, in the DualScale `k3_astro/` programme (TE-9, then TE-10; recorded in
`briefs/T0_DECISIONS_2026_12_11_STREAM2.md`, fourth round, D53′ and D54′). Both are confirmed at tier N: the spanning-tree constant
equals (24√6/π³)·L(f, 3), and the Frobenius trace on T(Y₆) is the coefficient of f at 76 good primes. **Q4 is unchanged (no), no Layer T
is admitted, and the arm template stays NOT POSABLE.** The sealing clause applies: these are `k3_astro/` results and nothing here uses
them for the selector. Whether to close A1 is still T0's.
