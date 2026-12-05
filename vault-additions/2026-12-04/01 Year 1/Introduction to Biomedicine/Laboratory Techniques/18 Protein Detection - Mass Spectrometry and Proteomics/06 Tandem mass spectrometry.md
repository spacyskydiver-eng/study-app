---
title: "Tandem mass spectrometry"
aliases: ["Tandem mass spectrometry"]
tags: [biomed, topic]
type: topic
subject: Introduction to Biomedicine
part_of: "Protein Detection - Mass Spectrometry and Proteomics (Lab Techniques 8)"
kind: lecture
semester: Autumn
summary: "Two analysers in series, deliberate fragmentation, and reading a sequence from fragments"
source: "Laboratory Techniques Lecture 8: Protein detection methods - mass spectrometry and proteomics (Dr Maria Vardakou)"
cssclasses: [subject-biomed, page-topic]
created: 2026-12-05
updated: 2026-12-05
---
# Tandem mass spectrometry

> [!path] [[Introduction to Biomedicine]] › [[Protein Detection - Mass Spectrometry and Proteomics (Lab Techniques 8)]]

*Source: Laboratory Techniques Lecture 8: Protein detection methods - mass spectrometry and proteomics (Dr Maria Vardakou), slides 40-44*

> [!key] MS/MS
> **MS/MS uses two mass analysers, combined in one instrument, to select an analyte (ion) from a mixture, then generate fragments from it to give structural information.** It is used for **structure determination and analysis of molecules**.
>
> **Ion source → mixture of ions → MS-1 → single ion → MS-2 → fragments**

## How a protein is sequenced
1. **Protein degraded to peptides with trypsin**
2. **MS separates into M⁺ (molecular ions)**
3. **Individual molecular ions — i.e. a single peptide — are selected**, termed the **precursor ion**
4. **This ion is purposely fragmented in a second mass spectrometer**
5. **Fragmentation usually occurs at peptide bonds**
6. **Measure masses (m/z ratios) of product ions**
7. **m/z data pieced together computationally to derive the peptide sequence**

**Very powerful: proteins can often be unequivocally identified from relatively little material.**

> [!key] Why fragmenting at peptide bonds gives you the sequence
> This is the heart of the technique. If a peptide breaks at **peptide bonds**, the fragments form a **nested series** — each one differing from the next by exactly **one amino acid residue**.
>
> So the **difference between consecutive fragment masses** is the **mass of a single residue**, and each amino acid has a characteristic mass. Reading the gaps along the spectrum reads out the **sequence**.
>
> **Use the fragment ion masses as specific pieces of the puzzle to help piece the intact molecule back together, and derive structural information about the molecule.**

> [!warning] Why this needed a second analyser
> MALDI and ESI were chosen precisely because they **minimise fragmentation** — necessary to get an intact mass, but it means **no structural information**. MS/MS resolves the conflict by separating the two jobs in **space and time**: **MS-1 measures the intact peptide**, then fragmentation happens, then **MS-2 measures the pieces**.
>
> From a peptide mixture, MS alone gives **only masses**. With MS/MS you get **sequence** — which is why co-IP partners can be identified without guessing them in advance, as in [[Protein Detection: Western, IP and ELISA (Lab Techniques 7)]].

## Questions
> [!question]- What does tandem MS use, and what for?
> Two mass analysers combined in one instrument - the first selects an ion from a mixture and the second fragments it to give structural information.

> [!question]- Give the steps of sequencing a protein by MS/MS.
> Digest with trypsin; separate into molecular ions by MS; select a single peptide as the precursor ion; fragment it purposely in the second analyser; measure the m/z of the product ions; and piece the data together computationally to derive the sequence.

> [!question]- Where does fragmentation usually occur?
> At peptide bonds.

> [!question]- Why does fragmenting at peptide bonds reveal the sequence?
> The fragments form a nested series differing by one residue each, so the mass difference between consecutive fragments is the mass of a single amino acid - and reading those gaps reads out the sequence.

> [!question]- Why was a second analyser necessary at all?
> MALDI and ESI deliberately minimise fragmentation to give intact masses, so they yield no structural information. MS/MS separates the two jobs: MS-1 measures the intact peptide and MS-2 measures its fragments.

> [!question]- What does MS/MS give you that MS alone does not?
> Sequence rather than merely mass - which is how an unknown protein, such as an unexpected co-IP partner, can be identified without being guessed in advance.
