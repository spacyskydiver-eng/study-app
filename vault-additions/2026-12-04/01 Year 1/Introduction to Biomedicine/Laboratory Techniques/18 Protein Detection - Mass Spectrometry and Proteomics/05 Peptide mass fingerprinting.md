---
title: "Peptide mass fingerprinting"
aliases: ["Peptide mass fingerprinting"]
tags: [biomed, topic]
type: topic
subject: Introduction to Biomedicine
part_of: "Protein Detection - Mass Spectrometry and Proteomics (Lab Techniques 8)"
kind: lecture
semester: Autumn
summary: "Why whole-protein mass is not enough, trypsin, and 2D gels"
source: "Laboratory Techniques Lecture 8: Protein detection methods - mass spectrometry and proteomics (Dr Maria Vardakou)"
cssclasses: [subject-biomed, page-topic]
created: 2026-12-05
updated: 2026-12-05
---
# Peptide mass fingerprinting

> [!path] [[Introduction to Biomedicine]] › [[Protein Detection - Mass Spectrometry and Proteomics (Lab Techniques 8)]]

*Source: Laboratory Techniques Lecture 8: Protein detection methods - mass spectrometry and proteomics (Dr Maria Vardakou), slides 37-39*

> [!warning] Why identification by molecular weight alone fails
> **Identification of proteins by MW alone is not straightforward:**
> - **Other proteins may have very similar MW**
> - **Proteins may have modifications (post-translational modification) that affect MW**

> [!key] Peptide mass fingerprinting
> 1. **Degrade the protein to peptides** — e.g. using **trypsin**, which **cleaves after Lys/Arg residues**
> 2. **Masses of all the peptides are determined**
> 3. **Compared computationally to databases of virtual tryptic digests**
>
> Three advantages:
> - **Unequivocally identifies known proteins**
> - **Doesn't matter if some peptides are modified** — the unmodified ones still match
> - **Masses are smaller so can be determined more accurately**
>
> The logic is a genuine improvement, not just a workaround. One protein gives **one** number, which may coincide with another protein's. A tryptic digest gives **a set** of numbers, and the chance of a whole set coinciding is vanishingly small — so a **pattern** identifies where a **single value** cannot. And because the digest is **predictable from sequence**, every known protein's expected pattern can be computed in advance.

**Trypsin's specificity** is what makes the prediction possible: cleaving only **after Lys/Arg** means the peptide set is **determined** by the sequence, not random.

The worked example is **E. coli malate dehydrogenase**, comparing **experimental masses from MALDI-MS** against **theoretical masses**.

> [!key] 2D gel electrophoresis
> **Proteomics often combines MS with 2D gel electrophoresis.**
>
> - **Proteins separated by both MW and isoelectric point** — **isoelectric focusing** in one dimension and **SDS-PAGE** in the other
> - This **greatly improves resolution**
> - **Individual protein spots are then subjected to peptide mass fingerprinting**
>
> **2D electrophoresis greatly increases the power of MS methods.** Two independent properties separate far more proteins than either alone — the same reasoning as combining retention time with mass in LC-MS.

## Questions
> [!question]- Why can a protein not be reliably identified by its molecular weight alone?
> Other proteins may have very similar molecular weights, and post-translational modifications alter the mass.

> [!question]- Describe peptide mass fingerprinting.
> Digest the protein - typically with trypsin, which cleaves after lysine and arginine - determine the masses of all resulting peptides, and compare them computationally against databases of virtual tryptic digests.

> [!question]- Why does a set of peptide masses identify a protein when a single mass cannot?
> The chance of an entire set of masses coinciding with another protein’s is vanishingly small, so a pattern is far more discriminating than one value.

> [!question]- Why is trypsin’s specificity important?
> Cleaving only after Lys and Arg means the peptide set is predictable from the sequence, so expected patterns can be computed for every known protein.

> [!question]- Give three advantages of peptide mass fingerprinting.
> It unequivocally identifies known proteins; it tolerates some peptides being modified since the others still match; and smaller masses can be measured more accurately.

> [!question]- How does a 2D gel separate proteins, and why does it help?
> By isoelectric point using isoelectric focusing in one dimension and by molecular weight using SDS-PAGE in the other. Two independent properties resolve far more proteins than either alone, and individual spots can then be fingerprinted.
