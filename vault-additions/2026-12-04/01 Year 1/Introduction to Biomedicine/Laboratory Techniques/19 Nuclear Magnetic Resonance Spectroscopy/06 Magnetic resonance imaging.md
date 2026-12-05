---
title: "Magnetic resonance imaging"
aliases: ["Magnetic resonance imaging"]
tags: [biomed, topic]
type: topic
subject: Introduction to Biomedicine
part_of: "Nuclear Magnetic Resonance Spectroscopy (Lab Techniques 9)"
kind: lecture
semester: Autumn
summary: "What MRI detects, where contrast comes from, and the gradient insight that made it possible"
source: "Laboratory Techniques Lecture 9: Protein detection methods - nuclear magnetic resonance spectroscopy (Dr Maria Vardakou)"
cssclasses: [subject-biomed, page-topic]
created: 2026-12-05
updated: 2026-12-05
---
# Magnetic resonance imaging

> [!path] [[Introduction to Biomedicine]] › [[Nuclear Magnetic Resonance Spectroscopy (Lab Techniques 9)]]

*Source: Laboratory Techniques Lecture 9: Protein detection methods - nuclear magnetic resonance spectroscopy (Dr Maria Vardakou), slides 31-36*

> [!key] What MRI is
> **¹H NMR.** It **basically detects water (~60% of the body) and lipid**.
>
> **The radiation used is non-ionising**, *cf.* **CT/X-ray** — which is the main clinical advantage.

> [!key] Where the contrast comes from
> **Image contrast comes from the differing relaxation properties of protons in different environments.**
>
> **Relaxation is the time it takes for nuclei aligned in a magnetic field to regain equilibrium:**
>
> | | Effect |
> | --- | --- |
> | **T2 (spin-spin) relaxation** | **Signal broadening** |
> | **T1 (spin-lattice) relaxation** | **Loss of signal intensity** |
>
> The crucial point: **water is water everywhere**, so MRI cannot distinguish tissues by **what** they contain. It distinguishes them by **how protons behave** in each — how fast they return to equilibrium. Contrast is a **kinetic** property, not a compositional one.

> [!example] Approximate T1 and T2 values (ms)
> | Tissue | T1 | T2 |
> | --- | --- | --- |
> | Water | 400–1200 | 40–200 |
> | Fat | 100–150 | 10–100 |
> | Adipose tissues | 240–250 | 60–80 |
> | **Whole blood (deoxygenated)** | **1350** | **50** |
> | **Whole blood (oxygenated)** | **1350** | **200** |
> | **Cerebrospinal fluid** | **4200–4500** | **2100–2300** |
> | Gray matter of cerebrum | 920 | 100 |
> | White matter of cerebrum | 780 | 90 |
> | Liver | 490 | 40 |
> | Kidneys | 650 | 60–75 |
> | Muscles | 860–900 | 50
>
> Two rows worth noticing. **Oxygenated and deoxygenated blood have identical T1 (1350) but T2 differing fourfold (200 vs 50)** — so a **T2-weighted** image distinguishes them and a T1-weighted one does not. That difference is the basis of **functional MRI**. And **CSF is an outlier on both**, which is why ventricles are so conspicuous.
>
> **PD — proton density — is a combination of T1 and T2.**

> [!warning] The trade-off
> **MRI sacrifices the sensitivity of other NMR techniques to gain spatial information**, and **represents the MR signal as a black/white image**.
>
> Compare the microscopy lecture: the same bargain between **quantitative precision** and **spatial information** appears in [[Light Microscopy (Lab Techniques 3)]].

> [!key] How you get a picture at all
> **Paul Lauterbur (USA) discovered the possibility of creating a two-dimensional picture by introducing gradients in the magnetic field.** **By analysis of the characteristics of the emitted radio waves, he could determine their origin.** This **made it possible to build up two-dimensional pictures of structures that could not be visualised with other methods.**
>
> **Peter Mansfield (University of Nottingham) further developed the utilisation of gradients in the magnetic field**, showing **how the signals could be mathematically analysed.**
>
> The insight is elegant: in a **uniform** field every proton resonates at the same frequency, so the signal carries **no positional information**. Introduce a **gradient** and resonant frequency becomes a **function of position** — so **frequency encodes location**. A modern MRI machine is **a very powerful electromagnet with magnetic gradients in three different directions**, one per spatial axis.

## Questions
> [!question]- What does MRI actually detect, and what is its main clinical advantage?
> It is proton NMR, detecting water - about 60% of the body - and lipid. The radiation is non-ionising, unlike CT or X-ray.

> [!question]- Define relaxation, and distinguish T1 from T2.
> The time taken for nuclei aligned in a magnetic field to regain equilibrium. T2, spin-spin relaxation, causes signal broadening; T1, spin-lattice relaxation, causes loss of signal intensity.

> [!question]- Why is MRI contrast a kinetic rather than compositional property?
> Water is chemically the same everywhere, so tissues are distinguished not by what they contain but by how quickly their protons return to equilibrium.

> [!question]- How do oxygenated and deoxygenated blood differ on MRI, and what does that enable?
> Their T1 values are identical at 1350 ms but T2 differs fourfold - 200 versus 50 ms - so a T2-weighted image distinguishes them. This underlies functional MRI.

> [!question]- Why is cerebrospinal fluid so conspicuous on MRI?
> It is an outlier on both T1 (4200-4500 ms) and T2 (2100-2300 ms), far above any other tissue.

> [!question]- What does MRI sacrifice, and what does it gain?
> It sacrifices the sensitivity of other NMR techniques in order to gain spatial information, representing the signal as a black and white image.

> [!question]- What was Lauterbur’s insight, and why does it work?
> Introducing gradients into the magnetic field. In a uniform field all protons resonate at the same frequency so there is no positional information; with a gradient, resonant frequency becomes a function of position, so frequency encodes location.

> [!question]- What did Peter Mansfield contribute?
> He further developed the use of magnetic field gradients and showed how the signals could be mathematically analysed.

> [!question]- What does a modern MRI machine consist of?
> A very powerful electromagnet, plus magnetic gradients in three different directions - one per spatial axis.
