---
title: "Carbon-13 and proton NMR"
aliases: ["Carbon-13 and proton NMR"]
tags: [biomed, topic]
type: topic
subject: Introduction to Biomedicine
part_of: "Nuclear Magnetic Resonance Spectroscopy (Lab Techniques 9)"
kind: lecture
semester: Autumn
summary: "The abundance problem, what each experiment tells you, and the deuterated solvent trick"
source: "Laboratory Techniques Lecture 9: Protein detection methods - nuclear magnetic resonance spectroscopy (Dr Maria Vardakou)"
cssclasses: [subject-biomed, page-topic]
created: 2026-12-05
updated: 2026-12-05
---
# Carbon-13 and proton NMR

> [!path] [[Introduction to Biomedicine]] › [[Nuclear Magnetic Resonance Spectroscopy (Lab Techniques 9)]]

*Source: Laboratory Techniques Lecture 9: Protein detection methods - nuclear magnetic resonance spectroscopy (Dr Maria Vardakou), slides 15-23*

## Carbon-13 NMR
> [!warning] The abundance problem
> **The less common isotope of carbon has an abundance of about 1%.**
>
> The lecture works it through: **1 mmol of methane (CH₄) will contain 10⁻³ × 6.022 × 10²³ × 0.01 = 6.022 × 10¹⁸ molecules** with a ¹³C.
>
> So only **one carbon in a hundred** contributes at all. ¹²C has **no net spin** and is **invisible** — which is why ¹³C-NMR needs more material and longer acquisition than proton NMR.

> [!key] What ¹³C-NMR tells you
> 1. **The number of carbons in chemically different environments**
> 2. **The relative number of carbons in each environment**
> 3. **The environments of the carbons**
>
> Note that all three are about **environment**, not identity. NMR does not count carbons directly; it counts **distinguishable chemical surroundings**, which is what makes it structural rather than merely compositional.

## Proton NMR
> [!key] ¹H-NMR
> **The most common form of laboratory NMR, and the basis of MRI.**
>
> **Advantages:**
> - **High abundance of proton nuclei (99.98%)**
> - **Quicker than ¹³C-NMR and can be performed with much lower concentrations — high sensitivity**
> - **Present in all biological molecules**
>
> **Disadvantages:**
> - **Also present in water** → **use a deuterated solvent**
> - **Doesn't detect all protons**
> - **Spectra can get complicated by coupling effects**

> [!warning] The water problem and the deuterium trick
> Water is **~55 M in protons** and the analyte may be **millimolar**, so the solvent signal would swamp everything.
>
> **Deuterium (²H) has spin 1, not ½**, so it does not appear in the ¹H spectrum. Running the experiment in **D₂O makes the solvent invisible**.
>
> The side effect: **labile protons are also invisible**. Any proton that **exchanges** with the solvent — on –OH, –NH, –SH — swaps for deuterium and disappears. The lecture illustrates this with **glycine** and the **amino acids**: exchangeable protons vanish while carbon-bound ones remain.
>
> That is simultaneously a limitation and a tool: comparing spectra in H₂O and D₂O identifies **which protons are exchangeable**, i.e. **solvent-accessible**.

NMR of small molecules this way is the basis of **metabolomics**.

## Questions
> [!question]- What is the natural abundance of carbon-13, and why does carbon-12 not appear?
> About 1%. Carbon-12 has no net nuclear spin, so it is invisible to NMR.

> [!question]- What three things does carbon-13 NMR tell you?
> The number of carbons in chemically different environments, the relative number in each, and the nature of those environments.

> [!question]- Why is it significant that NMR reports environments rather than atoms?
> It counts distinguishable chemical surroundings, which makes the information structural rather than merely compositional.

> [!question]- Give three advantages of proton NMR over carbon-13 NMR.
> Proton abundance is 99.98%; it is quicker and works at much lower concentrations, so it is more sensitive; and protons are present in all biological molecules.

> [!question]- Why is a deuterated solvent used, and why does deuterium not interfere?
> Water protons would swamp the analyte signal. Deuterium has spin 1 rather than one half, so it does not appear in the proton spectrum - running in D2O makes the solvent invisible.

> [!question]- What are labile protons and why are they invisible in D2O?
> Protons on groups such as OH, NH and SH that exchange with the solvent - they swap for deuterium and disappear from the spectrum.

> [!question]- How can the labile proton limitation be turned into a tool?
> Comparing spectra in water and in D2O identifies which protons are exchangeable, and therefore solvent-accessible.

> [!question]- What are the two disadvantages of proton NMR besides the water signal?
> It does not detect all protons, and spectra can become complicated by coupling effects.
