# R2 — heterotic K3×T² thresholds and modular-invariant condensation potentials: a literature investigation (2026-11-29)

Status: investigation only (D34′, `T0_DECISIONS_2026_11_29_STREAM2_DELEGATED.md`). **No checker, no certificate, no work
package.** Everything below is Tier L (a reading of the sources named) except §5, which is scratch arithmetic and is labelled.
The sources were fetched from arxiv.org on 2026-11-29 and read as PDF pages by a separate agent; **they are not yet pinned in
`docs/literature/MANIFEST.md`**, so nothing here may be cited from another document until they are (pending list in §6).
Page numbers are printed page numbers.

**Answer first.** R2 does not make the K3 an output of a physical condition. In the standard setting the K3 enters the torus
potential only through topological data.

## 1. Threshold corrections: the K3 enters through topology only

- One N=2 sector: Δ_a = −b_a log[(Im T)|η(T)|⁴ (Im U)|η(U)|⁴] (Gonzalo–Ibáñez–Uranga, arXiv:1812.06520, eq. (3.4), p.10,
  attributed there to Dixon–Kaplunovsky–Louis; the 1991 original was not fetched).
- Harvey–Moore (hep-th/9510182): the K3 sector enters through the elliptic genus (eq. (3.14), p.12), which "depends only on
  the topology of the manifold and the topology of the gauge bundle" and "is invariant under deformations of the
  hypermultiplet moduli" (p.13). The full answer also has a universal log[J(iT) − J(iU)] term (eq. (4.26), p.19).
- "Since the K3 moduli belong to hypermultiplets, they cannot appear in the threshold correction" (1812.06520, p.9).
- No Picard number, transcendental lattice or choice of attractive surface appears in any formula read.

## 2. The condensation potential: where the minima are

- W = Ω(S) H(T)/η(T)⁶, K = −log(S − S̄) − 3 log(T − T̄) (1812.06520, eqs. (4.12)–(4.13), p.26; Leedom–Righi–Westphal,
  arXiv:2212.03876, eq. (2.18), p.9).
- T = i and T = ρ are always extrema. For H = 1: a supersymmetric AdS maximum at ρ, a saddle at i, a non-supersymmetric AdS
  minimum near Im T = 1.2 (1812.06520, Fig. 2 and p.21); quoted as 0.000 + 1.235 i in Novichkov–Penedo–Petcov,
  arXiv:2201.02020, Table 1, p.11. So for H = 1 neither self-dual point is a minimum.
- Minima at or near i or ρ need a non-trivial H(T) (2201.02020, Table 1). H is a choice; it is not derived from the orbifold.
- No dS minimum: Theorems 1–3 of 2212.03876 (pp.14, 25–26, 46), with one stated loophole, non-perturbative corrections to the
  dilaton Kähler potential whose form is not known from a heterotic calculation (p.37).

## 3. The modular group: no bridge to n = 7, 10, 12 in N=1

- The full SL(2,ℤ) needs the lattice to split as T²⊕T⁴ (Mayr–Stieberger, hep-th/9303017, pp.2–3). ℤ₃ and ℤ₇ orbifolds have no
  N=2 sector, hence no moduli-dependent threshold (1812.06520, p.11).
- Non-factorizable lattices give congruence subgroups of **level 2 and 3 only** in the cases worked out (hep-th/9303017,
  eqs. (2.20), (2.31), (2.41)).
- **One lead, N=2 only.** CHL orbifolds (K3×T²)/ℤ_N, N = 2, 3, 5, 7 (arXiv:1510.05425; author list not re-checked here): the difference of two
  thresholds is −48 log[(det Im Ω)^k |Φ_k(T,U,V)|²], and Φ_k → V² (η(T)η(NT))^{k+2}(η(U)η(NU))^{k+2} as V → 0 (eqs. (1.7)–(1.8),
  (6.1)). For N = 7 that is (η(T)η(7T))³. Here a lattice condition on the K3 does enter: the K3 must admit an order-N symplectic
  automorphism. Three caveats: the condition is an input; the theory has N=2 supersymmetry and no condensation potential; nothing
  is published in the sources read for N = 10 or 12.

## 4. Assessment

| Question | Answer |
|---|---|
| Does R2 turn a K3 selection into a consequence? | No. The K3 drops out of the threshold (§1) |
| Does the derived potential sit at a self-dual point? | Not for H = 1 (§2). Other H are chosen, not derived |
| Does it reach the program's Γ₀(n)⁺ mathematics? | Not in N=1 (§3). In N=2 CHL models, the level-7 eta product appears |
| Does it address F5b's first obstruction? | Only for the torus moduli and the dilaton of a different, N=1, model, and with the dilaton unsolved |

Nothing here contradicts the standing answer of `STREAM2_K3xT2_DUAL_SCALE_SCOPING_2026_10_10.md`: the physical theory is
Tier C and is not validated. D29′ is untouched: a compactification's T² is not identified with E or E′.

## 5. Scratch arithmetic (not a checker; no certificate; 30-digit mpmath; reproducible from the formulas quoted)

- The H = 1 potential of 1812.06520 eqs. (2.7)–(2.8) has its minimum on the imaginary axis at Im T = 1.23458, which agrees
  with the 1.235 printed in 2201.02020 Table 1. This is the positive control a future checker would have to pass first.
- f₇(T) = Im T·|η(T)η(7T)|² is unchanged, to the working precision of the truncated product, under T → T+1, T → T/(7T+1),
  T → (2T+1)/(7T+4) and the Fricke map T → −1/(7T); it changes under T → −1/T (the negative control). Its logarithm has
  critical points at i/√7 and at 1/2 + i/(2√7); at i/√7 the two second derivatives have opposite signs (a saddle).
- Reading: the level-7 Fricke-extended symmetry does occur in a published string threshold function, and the Fricke fixed
  point is a critical point of it, as it must be for any invariant function. This is a property of a function in an N=2 model.
  It is not a potential, not a minimum, and not a statement about the program's K3.

## 6. Sources to pin before any citation (fetched 2026-11-29, hashes not yet recorded)

hep-th/9510182 (Harvey–Moore); 1812.06520 (Gonzalo–Ibáñez–Uranga); 2212.03876 (Leedom–Righi–Westphal); 2201.02020
(Novichkov–Penedo–Petcov); hep-th/9303017 (Mayr–Stieberger); 1510.05425 (CHL orbifolds of K3×T²); 1611.01893 (its extension to further classes; abstract and
pp.2–3 only). The author names given in §1–§3 for the other papers are as the reading agent was handed them and should be
confirmed against the title pages when the files are pinned. Not fetched: the 1990–91 originals (DKL, FILQ, FMTV, CFILQ), which pre-date arXiv.

One unresolved discrepancy: the vertical axis of 1812.06520 Fig. 2 is about half the value its own eq. (2.7) gives; the
normalization of 2201.02020 was used as the reference.

*Generated-by: Claude (Fable 5.2) with a general-purpose reading agent, Stream 2, 2026-11-29 | Verified-by: sources read as PDF
pages this session (not pinned); §5 scratch run once | Reviewed-by: N*
