# Comments on the asymmetric mirror model with a massive mirror photon

Xavier Callens, SocrateAI Lab · Dec 22, 2026

**Draft for discussion. Not submitted, not reviewed by a human specialist.**

These comments concern [Mohapatra and Okada, arXiv:2502.14981](https://arxiv.org/abs/2502.14981). The model links inflation, asymmetric reheating, baryogenesis and dark matter through one field, which is what drew us to it. We examined what happens when the mirror photon is massive, as its section 8 requires. Four points may need attention, and each seems to have a possible remedy:

1. The heavy neutrinos may share the inflaton energy differently from equation (8).
2. A massive mirror photon needs a way to disappear.
3. The vev of η′ opens a decay of the mirror electron.
4. A photon heavy enough to disappear in time is too heavy for useful self-interactions.

We would be grateful to know where we have misread the model.

## 1. Energy sharing between the two sectors

**N₁ and N′₁ are the two chiral halves of one Dirac fermion of mass M.** This follows from equations (4) and (5). Its width, about 3 × 10⁻¹⁰ GeV per generation in Set I, is far below M. Its branching ratios therefore do not depend on the chirality in which it was produced. The Majorana splitting from the oscillating Φ is also far too small to separate the two halves. It reaches both sectors, through ℓH with coupling y\_N c\_α and through ℓ′H′ with coupling y\_N s\_β.

The mirror share of the energy would then be, when both channels are open:

```latex
f \simeq \frac{s_\beta^2}{c_\alpha^2+s_\beta^2}\simeq\delta_\beta^2 ,\qquad \text{instead of}\quad \mathrm{Br}\simeq\delta_\beta^4 .
```

- **If the channel is open (Set II),** the choice δ\_β = 0.32 gives f ≈ 0.09, and ΔN\_eff ≈ 0.64 with the paper’s own formula. Taking δ\_β ≈ 0.10 restores f = 0.01. The relation between dark matter mass and mirror share is unchanged, with Br replaced by f.
- **If it is closed (Set I),** the problem is sharper. With M\_N = 10⁶ GeV, the mirror W and Higgs weigh about 2.6 × 10⁷ and 4.1 × 10⁷ GeV. Only three-body mirror decays remain, and the mirror share falls to about 3 × 10⁻⁷ for δ\_β = 0.32.

**Possible remedy for Set I.** M\_Φ = 10⁹ GeV, M\_N = 10⁸ GeV, y\_Φ = 10⁻⁸ and δ\_β = 0.11 keep T\_R = 7.5 × 10⁴ GeV and open the mirror channel. The mirror boson masses reduce the available phase space by about 10 to 20 %, and this δ\_β compensates to give f ≈ 0.01. The choice satisfies equations (14) to (23) and (36) as we read them. We have not scanned the parameter space.

## 2. The fate of a massive mirror photon

We found no decay channel for the mirror photon in the paper, and kinetic mixing is explicitly set aside. For a mirror share of 0.01, the options are:

| Mirror photon | Consequence |
| --- | --- |
| Massless | ΔN\_eff ≈ 7 to 10 times the mirror share, depending on whether ν′ thermalised. The [recent limit of 0.107](https://arxiv.org/abs/2603.13226) then requires a share below about 0.011 to 0.015 |
| Massive, stable | Ωh² ≈ 2 × 10⁴ at 10 MeV, rising with mass: excluded |
| Massive, decays to ν′ν̄′ through γ′–Z′ mixing | Lifetime 10⁹ to 10¹⁸ s for 10 to 100 MeV: far too slow |
| Massive, kinetic mixing with our photon | Works above a minimum mass, given below |

The last option follows the mechanism of [Ibe, Kamada, Kobayashi and Nakano (2018)](https://arxiv.org/abs/1805.06876). The mixing must be large enough for decay before neutrino decoupling, and small enough for direct detection. With the published LZ limits and α′ = α, the minimum masses are:

| Charged dark matter | N\_eff and LZ only | Adding [low-energy supernovae](https://arxiv.org/abs/2610.35379) |
| --- | --- | --- |
| Mirror electron, 166 GeV | 155 to 175 MeV | 302 to 313 MeV |
| Mirror baryon, 469 GeV | 118 to 137 MeV | 302 to 313 MeV |

The ranges reflect the initial mirror-photon temperature, 0.35 to 0.54 of ours. Once the photon has gone, ΔN\_eff from ν′ alone is at most about the mirror share itself, so the lower bound predicted for ΔN\_eff no longer holds.

## 3. Stability of the mirror electron

**Making Re η′ heavy does not close the decay of the mirror electron.** The other component of η′ becomes the longitudinal mirror photon, which stays light. For a coupling y of e′ν′η′, neglecting the photon mass:

```latex
\Gamma(e'\to \bar\nu'\gamma'_L)\simeq\frac{y^2 m_{e'}}{64\pi}
```

For a 166 GeV mirror electron this requires:

- y < 1.4 × 10⁻²¹ from the age of the Universe alone;
- y ≲ 10⁻²⁴ from the [microwave background](https://arxiv.org/abs/1610.06933), if the photon then decays to e⁺e⁻;
- y ≲ 10⁻²⁶ from [gamma rays](https://arxiv.org/abs/1811.05988) and [positrons](https://arxiv.org/abs/1309.2570), in the same case.

**Setting the ℓ′ℓ′η′ coupling to zero is not enough.** The gauge symmetries also allow N̄\_R e′\_L η′ at dimension four, which conserves L + L′ if η′ carries none. At dimension five they allow the operator below. Suppressed by the reduced Planck mass, it gives y ≈ v′/M\_P ≈ 2 × 10⁻¹¹ in Set I, hence a lifetime near 10⁻³ s.

```latex
\frac{1}{M_P}\,(\bar\ell'_R\tilde H')\,e'_L\,\eta'
```

In addition, a mirror photon below 300 MeV implies a vev of η′ below 1 GeV. A mass of Re η′ near v′ would then need a quartic coupling above 10¹⁵. These points concern Set I; in Set II, mirror baryon number protects the dark matter.

## 4. Self-interactions

**The 10 to 100 MeV range is quoted in the paper for a mirror electron of a few GeV, while the benchmark mass is 166 GeV.** We solved the repulsive Yukawa scattering by partial waves, for identical fermions with α′ = 1/137.

*Chart: Useful self-interactions and timely decay need different photon masses (Partial-wave viscosity cross section, repulsive Yukawa potential, α′ = 1/137. Decay region without supernova limits.)*

At 30 km/s, a cross section of at least 0.1 cm²/g needs a mirror photon below 29 MeV at 166 GeV, and below 17 MeV at 469 GeV. At 155 MeV, a 166 GeV mirror electron gives only about 10⁻³ cm²/g. Kinetic mixing can therefore remove the photon, but not while keeping useful self-interactions.

## 5. What could work

**A scalar of mirror charge 2 in place of η′.** It gives the photon the same mass with half the vev. The vacuum then absorbs charge only in pairs, so a single mirror electron cannot decay into neutral particles, at any operator dimension. Three conditions apply:

- Every charged mirror hadron must be heavier than the mirror electron.
- Lepton number must forbid the e′e′ coupling of this scalar, which gauge invariance alone allows. Otherwise the mirror electron gains a small Majorana mass and oscillates into its antiparticle. Even a Planck-suppressed term would start this near 20 to 30 MeV. We estimate that the relic density survives, but annihilation resumes and would face indirect-detection limits. A gauged version of lepton number may therefore be needed.
- Its visible partner must decay or never be produced.

The ingredients are known. [Batell (2010)](https://arxiv.org/abs/1007.0045) discusses dark matter stabilised by the discrete symmetry left after gauge breaking. [Batell and Verhaaren (2019)](https://arxiv.org/abs/1904.10468) break mirror hypercharge with a scalar and note the problem of its charged visible partner. [Curtin et al. (2021)](https://arxiv.org/abs/2106.12578) use charge 2 to stabilise a twin tau. We only suggest applying the idea here. A Stueckelberg mass is another route, without a charged scalar.

**Keeping self-interactions** would need another fast decay for a photon of 5 to 30 MeV, for instance into new light mirror states. The energy would then stay in the mirror sector as dark radiation. We have not built such a model.

## Questions for the authors

1. Is there a reason for N₁ and N′₁ to decay separately, despite their common Dirac mass?
2. Was a decay channel intended for the massive mirror photon?
3. Is η′ needed for anything other than the photon mass?
4. Would a charge-2 scalar conflict with another part of the model?

## Methods and status

| Result | How it was obtained | Checked by |
| --- | --- | --- |
| Minimum photon masses | Boltzmann equation on a momentum grid, with neutrino decoupling and published limit curves | Two separate codes, the second blind; quoted values are from the second |
| Decay width and limits on y | Analytic, with published lifetime limits | Second AI system |
| Charge-2 selection rule | Lean 4 proof, without gaps | Lean kernel. It covers charge arithmetic only, not the physics |
| Energy sharing, section 1 | Analytic widths; exact three-body weights for Set I in the second calculation | Second AI system, blind: same sharing formula |
| Self-interactions, section 4 | Partial waves; Born limit recovered to 0.01 % | Second code, blind: agreement within 0.03 % at the quoted points |

**Not included:** full nucleosynthesis yields, a scan of the model parameters, and cosmic strings.

**Use of AI.** The calculations and this text were produced with Claude (Anthropic). Gemini (Google) carried out the cross-checks listed above. Code, frozen predictions, failed predictions and the Lean file are available on request.
