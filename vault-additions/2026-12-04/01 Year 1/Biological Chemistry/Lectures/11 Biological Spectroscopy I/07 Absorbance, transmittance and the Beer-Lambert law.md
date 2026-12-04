---
title: "Absorbance, transmittance and the Beer-Lambert law"
aliases: ["Absorbance, transmittance and the Beer-Lambert law"]
tags: [biochem, topic]
type: topic
subject: Biological Chemistry
part_of: "Biological Spectroscopy I"
kind: lecture
semester: Year-long
summary: "The absorbance definition, A = εcl, and two worked examples"
source: "Biological Spectroscopy I (Dr David Swainsbury)"
cssclasses: [subject-biochem, page-topic]
created: 2026-12-04
updated: 2026-12-04
---
# Absorbance, transmittance and the Beer-Lambert law

> [!path] [[Biological Chemistry]] › [[Biological Spectroscopy I]]

*Source: Biological Spectroscopy I (Dr David Swainsbury), slides 29-33, 41-42*

> [!key] Calculating absorbance
> Absorbance is calculated from the intensity of light **before and after** passing through the sample:
>
> **A = −log₁₀(I/I₀)**  or equivalently  **A = log₁₀(I₀/I)**
>
> - **A** — absorbance at a defined wavelength
> - **I₀** — intensity of incident radiation
> - **I** — intensity of transmitted radiation
>
> **Transmittance T = I/I₀.**
>
> There are **no units** — they cancel — but absorbance is often quoted in "absorbance units" (AU).

> [!key] The Beer-Lambert law
> The concentration of an absorbing species (**chromophore**) in a solution can be measured with:
>
> **A = εcl**
>
> - **ε** — extinction coefficient at the absorbing wavelength, units **M⁻¹ cm⁻¹**
> - **c** — concentration of the absorbing species, units **M**
> - **l** — pathlength of the sample, units **cm**
>
> Common rearrangement: **c = A / (εl)**

> [!example] Worked example 1 — NADH
> *15.8% of the radiation at 340 nm incident on a sample of NADH was transmitted. ε₃₄₀ for NADH is 6.22 × 10³ M⁻¹ cm⁻¹ and the pathlength was 1 cm.*
>
> **A: What is the absorbance at 340 nm?**
> As 15.8% of I₀ was transmitted, I = 15.8 and I₀ = 100.
> A = −log₁₀(15.8/100) = **0.801**
>
> **B: What is the concentration of NADH?**
> c = A / (εl) = 0.801 / (6.22 × 10³ M⁻¹ cm⁻¹ × 1 cm) = **1.29 × 10⁻⁴ M, or 129 µM**

> [!example] Worked example 2 — cytochrome c₂
> *76.4% of the radiation at 550 nm incident on a sample of reduced cytochrome c₂ was transmitted. ε₅₅₀ = 29.5 × 10³ M⁻¹ cm⁻¹ and the pathlength was 0.2 cm.*
>
> **A:** A = −log₁₀(76.4/100) = **0.117**
> **B:** c = A/(εl) = 0.117 / (29 500 × 0.2) = **1.98 × 10⁻⁵ M, or 19.8 µM**

> [!warning] Watch the pathlength
> It is easy to leave *l* out when it is 1 cm and then forget it when it isn't. In example 2 the 0.2 cm pathlength changes the answer fivefold.

## Questions
> [!question]- Give the two equivalent expressions for absorbance.
> A = -log10(I/I0) = log10(I0/I).

> [!question]- State the Beer-Lambert law and the units of each term.
> A = epsilon x c x l, with epsilon in M^-1 cm^-1, c in M and l in cm. Absorbance itself has no units.

> [!question]- 30% of incident light is transmitted. What is the absorbance?
> A = -log10(30/100) = 0.52.

> [!question]- 15.8% of light at 340 nm is transmitted through NADH (epsilon = 6.22 x 10^3, l = 1 cm). Find A and c.
> A = -log10(0.158) = 0.801. c = 0.801 / (6220 x 1) = 1.29 x 10^-4 M, or 129 micromolar.

> [!question]- 76.4% of light at 550 nm is transmitted through cytochrome c2 (epsilon = 29.5 x 10^3, l = 0.2 cm). Find A and c.
> A = -log10(0.764) = 0.117. c = 0.117 / (29500 x 0.2) = 1.98 x 10^-5 M, or 19.8 micromolar.

> [!question]- Does absorbance have units?
> No - they cancel. It is sometimes quoted as absorbance units (AU).
