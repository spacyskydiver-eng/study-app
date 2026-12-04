---
title: "Practical considerations and applications"
aliases: ["Practical considerations and applications"]
tags: [biochem, topic]
type: topic
subject: Biological Chemistry
part_of: "Biological Spectroscopy I"
kind: lecture
semester: Year-long
summary: "Where Beer-Lambert breaks down, choosing a cuvette, DNA purity and redox monitoring"
source: "Biological Spectroscopy I (Dr David Swainsbury)"
cssclasses: [subject-biochem, page-topic]
created: 2026-12-04
updated: 2026-12-04
---
# Practical considerations and applications

> [!path] [[Biological Chemistry]] › [[Biological Spectroscopy I]]

*Source: Biological Spectroscopy I (Dr David Swainsbury), slides 35-40*

> [!warning] Beer-Lambert breaks down at higher concentrations
> This is due to a **decrease in transmittance** of light through the sample, and also the **accuracy of the spectrophotometer**.
>
> The relationship between absorbance and transmittance is **A = −log₁₀(%T/100)**.
>
> **For accurate quantitation, sample absorbance must always be measured within the linear range of the instrument.** This may involve **dilution of the chromophore**. The response is linear at low absorbance and non-linear at high.

## Cuvettes
Virtually all UV-visible spectra are recorded in the **solution phase**, with samples measured in **cuvettes**.

| Material | Useful range |
| --- | --- |
| **Quartz** (and some plastics) | Transparent across the full **200–1100 nm** |
| Most **plastic and glass** | Only suitable for **visible** spectra (from ~380 nm) |

**Choice of cuvette is an important consideration in experimental design** — a glass cuvette simply will not let you measure a protein at 280 nm or DNA at 260 nm.

## Assessment of DNA purity
Nucleic acids are isolated from organisms for many purposes — but how do you know a sample is pure, i.e. free of bound protein?

- **DNA peak absorbance is 260 nm**; proteins containing aromatic residues absorb at **280 nm**
- **Pure DNA has a 260/280 ratio of 1.8–2.0.** Samples close to this range are relatively free from protein contamination
- Ratios **below 1.8** indicate **protein contaminants**
- The average ε₂₆₀ for **double-stranded DNA** is **0.020 (µg/ml)⁻¹ cm⁻¹**, so a pure DNA sample with **A₂₆₀ = 1.0** corresponds to **50 µg/ml** in a 1 cm cuvette

## Monitoring a reaction
**Cytochrome bc₁** catalyses the reduction of cytochrome c₂ by oxidising quinol (QH₂) to quinone (Q). **Monitoring the rise in absorbance at 550 nm** as cytochrome c₂ is reduced allows the reaction to be followed in real time — a change in **redox state** read off as a change in absorbance.

## Questions
> [!question]- Why does the Beer-Lambert law break down at high concentration?
> Transmittance through the sample falls, and the accuracy of the spectrophotometer suffers. You must work within the instrument’s linear range, diluting the chromophore if necessary.

> [!question]- Give the relationship between absorbance and percentage transmittance.
> A = -log10(%T/100).

> [!question]- Which cuvette material would you need to measure DNA at 260 nm, and why?
> Quartz - it is transparent across 200-1100 nm, whereas most plastic and glass cuvettes only work in the visible range above about 380 nm.

> [!question]- What A260/A280 ratio indicates pure DNA, and what does a lower ratio mean?
> 1.8-2.0 indicates relatively protein-free DNA. Below 1.8 indicates protein contamination.

> [!question]- A DNA sample has A260 = 1.0 in a 1 cm cuvette. What is its concentration?
> About 50 micrograms per ml, since the average epsilon-260 for double-stranded DNA is 0.020 (ug/ml)^-1 cm^-1.

> [!question]- How can absorbance follow a redox reaction?
> The oxidised and reduced forms absorb differently, so for example the rise in absorbance at 550 nm tracks the reduction of cytochrome c2 by cytochrome bc1.
