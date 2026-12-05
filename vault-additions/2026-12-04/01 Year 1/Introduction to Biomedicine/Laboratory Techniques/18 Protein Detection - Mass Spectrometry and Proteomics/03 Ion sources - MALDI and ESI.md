---
title: "Ion sources: MALDI and ESI"
aliases: ["Ion sources: MALDI and ESI"]
tags: [biomed, topic]
type: topic
subject: Introduction to Biomedicine
part_of: "Protein Detection - Mass Spectrometry and Proteomics (Lab Techniques 8)"
kind: lecture
semester: Autumn
summary: "The block diagram, and the two soft ionisation methods that made protein MS possible"
source: "Laboratory Techniques Lecture 8: Protein detection methods - mass spectrometry and proteomics (Dr Maria Vardakou)"
cssclasses: [subject-biomed, page-topic]
created: 2026-12-05
updated: 2026-12-05
---
# Ion sources: MALDI and ESI

> [!path] [[Introduction to Biomedicine]] › [[Protein Detection - Mass Spectrometry and Proteomics (Lab Techniques 8)]]

*Source: Laboratory Techniques Lecture 8: Protein detection methods - mass spectrometry and proteomics (Dr Maria Vardakou), slides 18-29*

> [!key] The MS block diagram
> **Inlet → Ion source → Mass analyser → Detector → Data system**, with a **high vacuum system** throughout.
>
> The **high vacuum** is not incidental: ions must travel to the detector without colliding with gas molecules, or their flight paths and masses would be scrambled.

## Ion sources by mass range
| Source | Mass range |
| --- | --- |
| **MALDI** | up to **~300,000 Da** |
| **ESI** | **~1,000,000 Da** |
| **FAB** | 100–4,000 Da |
| **LSIMS** | 100–400 Da |
| **EI** | small molecules |

## MALDI — Matrix Assisted Laser Desorption Ionisation
> [!key] How it works
> - **Based on the bombardment of sample molecules with laser light to bring about sample ionisation**
> - **The sample is pre-mixed with an absorbing matrix compound** — **a low concentration of sample to matrix works best**
> - **The matrix disperses large amounts of energy absorbed by the laser**
> - This **minimises fragmentation of the molecule**
> - **Permits analysis of molecular weight over 10,000 Da**
> - Used for **polymers, proteins, peptides**
>
> The three steps:
> 1. **Sample is mixed with matrix (X) and dried on a plate**
> 2. **Laser flash ionises matrix molecules**
> 3. **Sample molecules (M) are ionised by proton transfer: XH⁺ + M → MH⁺ + X**
>
> The grid sits at **±20 kV** against a **0 V** sample plate.
>
> The **matrix is the whole trick**. A laser pulse delivered straight into a protein would tear it apart. The matrix **absorbs the energy instead** and passes on only a **proton** — so the protein is ionised without being destroyed.

## ESI — Electro-Spray Ionisation
> [!key] How it works
> - **Ions are produced using an electrospray in which high voltage is applied to a liquid to create an aerosol**
> - **The sample is dissolved in a polar, volatile solvent and pumped through a narrow, stainless steel capillary**
> - **Suited for analysis of polar molecules from less than 100 Da to more than 1,000,000 Da**
> - **Minimises fragmentation of the sample**
> - **Gives very little structural information about the sample**
>
> The arrangement: **high voltage applied to a metal sheath (~4 kV)**, **inner tube diameter ~100 µm**, **N₂ gas**, **pressure 1 atm** at the sample side and a **partial vacuum** beyond the nozzle. **Charged droplets** form and yield **MH⁺, MH₂²⁺, MH₃³⁺** — note the **multiple charge states**, which is how very large molecules come within range of the analyser.

> [!warning] The trade-off and the complementarity
> Both are **soft** ionisation methods — they **minimise fragmentation**, which is necessary for an intact protein mass but means **little structural information**. That limitation is exactly what tandem MS later solves by fragmenting deliberately.
>
> And the practical split: **ESI works from a liquid**, so it **couples directly to HPLC**. **MALDI works from a dried spot** on a plate, so it does not. That is why LC-MS means ESI in practice.

## Questions
> [!question]- Give the components of a mass spectrometer in order.
> Inlet, ion source, mass analyser, detector and data system, all under a high vacuum.

> [!question]- Why does a mass spectrometer need a high vacuum?
> So ions reach the detector without colliding with gas molecules, which would scramble their flight paths and apparent masses.

> [!question]- What does MALDI stand for and how does it work?
> Matrix Assisted Laser Desorption Ionisation. The sample is mixed with an absorbing matrix and dried on a plate; a laser flash ionises the matrix, which then ionises the sample by proton transfer - XH+ plus M gives MH+ plus X.

> [!question]- Why is the matrix essential in MALDI?
> It absorbs the laser energy that would otherwise fragment the protein, and passes on only a proton - so the molecule is ionised without being destroyed.

> [!question]- What does ESI stand for and how does it work?
> Electro-Spray Ionisation. High voltage applied to a liquid creates an aerosol; the sample is dissolved in a polar volatile solvent and pumped through a narrow steel capillary, forming charged droplets.

> [!question]- Give the mass ranges of MALDI and ESI.
> MALDI up to about 300,000 Da; ESI from under 100 Da to more than 1,000,000 Da.

> [!question]- Why can ESI handle such large molecules?
> It produces multiple charge states - MH+, MH2 2+, MH3 3+ - which brings high-mass species within the analyser’s m/z range.

> [!question]- What is the shared limitation of MALDI and ESI, and why does it matter?
> Both are soft ionisation methods that minimise fragmentation, so they give very little structural information - which is what tandem MS addresses by fragmenting deliberately.

> [!question]- Why does LC-MS use ESI rather than MALDI?
> ESI ionises from a liquid so it couples directly to an HPLC, whereas MALDI works from a dried spot on a plate.
