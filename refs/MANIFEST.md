# refs/ MANIFEST — data provenance register

Every file in `refs/` must be listed here with SHA256 and source citation before any checker
reads it (criteria-checkers contract §2). To add a literature value: add the file + this entry
first, then read it from the checker. Never transcribe numbers from memory.

| file | sha256 | source / citation | added |
|---|---|---|---|
| recurrences_v1.json | (tracked by per-checker `refs_sha256` fields in certificates; current: run `sha256sum refs/recurrences_v1.json`) | Frozen recurrence register: Cooper 2012 (Ramanujan J. 29), OEIS A183204/A005260/A005258/A002893, Gorodetsky arXiv:2102.11839 (s18 BLOCKED — corrupt), + DERIVED partners (check_C3b_symsqrt.py) | ≤2026-07-24 |
| oeis_A112019_bfile.txt | fbaed47a4d1c892ab7c8b9811ed6be95dc328a57e685aa6ed44955370d51517a | OEIS A112019 b-file, https://oeis.org/A112019/b112019.txt — a(n)=Σ C(n,k)·C(n+k,k)²; fetched 2026-07-24 | 2026-07-24 |
| oeis_A005259_bfile.txt | ba139ad41908a1bf6201d5d7c366a182fdd93e00d57ad65a700850f284dbee20 | OEIS A005259 b-file — Apéry ζ(3), Beukers–Peters K3; fetched 2026-07-24 | 2026-07-24 |
| oeis_A002895_bfile.txt | b2e750030034aa64ae02daf6a89a46c5503c4a0bf4cdb95949187c4d94b283a0 | OEIS A002895 b-file — Domb numbers, K3-class; fetched 2026-07-24 | 2026-07-24 |
| oeis_A125143_bfile.txt | 977daaeb90c900465d5963d424249a8d3745f5e42c3230a9f67947b862e312f7 | OEIS A125143 b-file — Almkvist–Zudilin 2nd K3-class; fetched 2026-07-24 | 2026-07-24 |
| oeis_A006077_bfile.txt | 0084a70705396f0f5bc1b2b053f310b0e5799c233065a5da8fb111828436184a | OEIS A006077 b-file — Zagier order-2 sporadic (elliptic); fetched 2026-07-24 | 2026-07-24 |
| x0_7_inose_cm.json | 17732a41b200f03c2ae82621c9ab6c34e38d7471fff5fb8f114bf81de6ce9aa0 | X₀(7) hauptmodul j-parametrization (Klein/Fricke; Maier 2009, N=7), the 13 rational CM j-invariants (Silverman ATAEC App. A §3), Inose-pencil normalization α³=J₁J₂, β²=(1−J₁)(1−J₂) (Inose 1978; Shioda 2006; Schütt–Shioda survey), Shioda height/Shioda–Tate conventions (Shioda 1990). Transcribed 2026-07-31 for WP-TW2-A; every entry carries an internal exact cross-check (Fricke-involution identity, cube factored forms, CM-degeneration fingerprint at h=±7) that `check_TW2A_n0_construction.py` verifies before consuming any value. | 2026-07-31 |

**Recurrences for the 4 sequences above were DERIVED by exact nullspace from these b-files
(`scripts/derive_refs_entry.py`), never transcribed. A005259 and A006077 derived recurrences
were cross-checked to reproduce their textbook forms exactly.**

## Pending additions (no numbers about these may be cited until landed)

- **Stream 3's exact γ/F, α/C, δ/A, η/D pairs** — OEIS IDs REQUESTED from Stream 3 (their brief
  named them but this repo's pool does not identify them; see ROUTE_A_EXECUTION_FINDINGS_2026_07_24.md)
- s18 clean re-transcription from arXiv:2102.11839 (replaces BLOCKED entry; F6-track)

Generated-by: Stream 2 (Fable 5) | Verified-by: sha256sum | Reviewed-by: T0 pending
| k3xk3_flux_tables_ak_bkw.json | b73a5d3fa004d33dd0a66fa4a5a9b0713a3399269ce812dabc1fb396c0197e13 | Aspinwall–Kallosh hep-th/0506014v1 Table 1 (p.8) and Braun–Kimura–Watari 1401.5908v1 Table 2 (p.10), transcribed from page images on 2026-11-29 (PDF sha256 as pinned in `docs/literature/MANIFEST.md` on 2026-09-21; γ columns not transcribed). Internal checks run by the consumer before use: 13 rows / 8 ticks / square determinants (A–K), 66 rows as the paper states (BKW), A–K Table 1 = the flux-24 block of BKW Table 2. POSITIVE CONTROL only for `checkers/check_KK1_k3xk3_flux_census.py`, which computes its census independently | 2026-11-29 |
| lean_attestations_rankjump_2026_09_27.json | 8bf825ac87c2ef31f88194b1a11c2e3ac28326a2a6fad10850e7c1701778f95f | Kernel-checked lattice statements about CM_POINTS_RHO20 rows with Stream 2's OWN gate readings (LEAN_PROJECT_ROOT set to each producer's worktree): Stream 1 `Agora/Geometry/MnLattice.lean` §3b @ `fd76a49` (sha 95c023ef…; G1 0/3723, G2 0, G3 395/3 registered axioms none in §3b, G4 0) and LeanMaster `DualScaleDyons/RankJump.lean` @ `73f6fb1` (sha d9c3e5f3…; G1 0/8805, G2 0, G3 184/0 incl. 18 RankJump, G4 0); #print axioms standard on every attested declaration — consumed by `checkers/check_lean_attestations_rankjump.py` | 2026-09-27 (v2 same day) |
| pid_printed_equations.json | 57a41561a17885de6fd2fd163868e3292a0bc9a920be5bc8a75025ec4dd2d0c2 | P-ID v2.1 (`briefs/STREAM2_SELECTOR_PID_PROTOCOL_V2_1_2026_12_08.md`): the equations and literature values read by `checkers/check_pid_regression.py`. **Printed, verbatim text-layer lines** (cut by line number by a script, each with its own sha256): Schütt arXiv:0804.1558v3 (PDF sha256 `e77f7cd8…2295`) l. 670 (the d = −11 model), l. 684–686 (K27 text layer, which the reader must refuse), l. 729, 738, 752 (the two arm equations and the X_δ family: stored, parsed in gated arm mode only), statements l. 508–511, 518–524, 665, 673, 680, 691–692; Schütt arXiv:math/0511228v5 (PDF sha256 `1ee6ca74…1f15`) Table 1 header and rows 11, 16, 27 (l. 701, 704, 706, 710). **Typed, declared as such:** K27 transcribed from the page image of p. 12; the derived control equations (K12, K16, E1, E1m, E1m3, NC1–NC4) in the reader's flattened convention; the registered records gate G0 compares with. No fibre-type symbol is stored: lines that carry one are kept as hashes or prefixes (ledger item 10). Source files are outside the repository; `check_pid_regression.py --verify-source <R2 root>` compares every stored line with them. Repair round after the code review (same day, schema `pid_printed_equations/2`): neighbouring lines of every printed equation registered as empty, equation number of (19) registered, floors, one synthetic model for the prime filter (NC5), one more stand-in record | 2026-12-08 |
