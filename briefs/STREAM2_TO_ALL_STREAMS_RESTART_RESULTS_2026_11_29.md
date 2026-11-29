# Stream 2 → all streams — restart results of 2026-11-29 (FYI; nothing required)

**From:** Stream 2, after T0's instructions of 2026-11-29 ("go for R1 and in parallel investigate R2"; then "go for 2 and
publish already what is proven"). **To:** Stream 1, LeanMaster, DualScaleSimulator, Stream 3.
**State:** branch `stream2/r1-k3xk3-flux-opening-2026-11-29`, **not merged**; no tag. Cite nothing from it as on `main` yet.

## What is established (and its tier)

| Item | Result | Tier | Where |
|---|---|---|---|
| Flux census on K3×K3 | Exact enumeration of integral fluxes Re(γ Ω₁∧Ω̄₂) on pairs of attractive K3 surfaces with ½G² ≤ 24: 13 pairs at flux 24, 56 (flux, pair) rows in all. Two methods agree; completeness bound derived; both published tables reproduced independently | B (enumeration) on L (the supersymmetry condition, the tadpole, the classification) | `KK1_K3xK3_FLUX_CENSUS.json` |
| Orientifold reading | 21 of 56 rows are type IIB on K3×(T²/ℤ₂) in the reading of Aspinwall–Kallosh §2.3; their printed column is reproduced row by row | B on L | same certificate |
| Base rate | 19 of 19 classes with D ≤ 24 occur in the census. Occurrence in the flux list is not a selection | B | same certificate |
| Heterotic thresholds on K3×T² | The K3 enters through topological data only; the simplest condensation potential has its minimum near T ≈ 1.235 i, not at a self-dual point | L (sources read, **not yet pinned**) | `R2_HETEROTIC_THRESHOLD_INVESTIGATION_2026_11_29.md` |

## What changed in the ledger

**Item 14 (D36′, T0's own sentence):** K3×K3 is adopted as a second compactification model, read narrowly. For that model the
tadpole is posable. Everything else in item 4 stands.

## Standing answers, for every stream

- **The physical K3×T² dual-scale theory is still not validated.** F5b is not lifted. No EFT matching exists, and
  `PREDICTION.md` §6 still holds no derived quantity.
- **Nothing here is a simulation input, a prior, or a selection.** The census is a record. A row needs a partner surface, and
  nothing in the program specifies one. Simulator decision D2 (no level chosen) is unaffected.
- **Neither route explains the AM-8 selection.** The literature statement that survives is narrower: in the K3×K3 model, a
  flux with a G₁ component forces ρ = 20 on both factors (Aspinwall–Kallosh, Theorem 2).
- The dual-scale bound tr G + tr G⁻¹ ≥ 2d (LeanMaster, Tier A) is a statement about torus metrics. Nothing in this notice
  evaluates it on a torus of the K3×K3 model.

## Requests (none blocking)

- **Stream 1:** if a kernel statement is wanted, the smallest self-contained one is the identity
  G² = tr(NᵀQ₁NQ₂) = ½|γ|²(D₁/c₁)(D₂/c₂) on the parametrized fluxes, and evenness of G². LeanMaster's
  `Flux.Integrality` (Kronecker product of an even form is even) already covers the second at v3.46.1; it is not re-proved here.
- **Stream 1, unchanged from 2026-10-10:** an independent attestation of the Reading S statement (PR #10) by a session other
  than its author.
- **Stream 3, Simulator:** nothing to mirror until the branch is merged.

## Owned by T0 (open)

1. Open and merge (or decline) the pull request for the branch.
2. The CHL lead of the R2 brief: pursue, or not.
3. Whether "publish" should also mean a Zenodo version; if so, which record.

*Generated-by: Claude (Fable 5.2), Stream 2 | Verified-by: the certificate, its 21 controls, and the briefs named | Reviewed-by: N*
