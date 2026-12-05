---
title: "RT-PCR and real-time PCR"
aliases: ["RT-PCR and real-time PCR"]
tags: [biomed, topic]
type: topic
subject: Introduction to Biomedicine
part_of: "Gene and Gene Expression Analysis (Lab Techniques 5)"
kind: lecture
semester: Autumn
summary: "Reverse transcription, the probe chemistry, and the cycle threshold"
source: "Laboratory Techniques Lecture 5: Gene and gene expression analysis - PCR, RT-PCR, cDNA microarrays, RNAseq and in situ hybridisation (Dr Helen James, 6 November 2026)"
cssclasses: [subject-biomed, page-topic]
created: 2026-12-05
updated: 2026-12-05
---
# RT-PCR and real-time PCR

> [!path] [[Introduction to Biomedicine]] › [[Gene and Gene Expression Analysis (Lab Techniques 5)]]

*Source: Laboratory Techniques Lecture 5: Gene and gene expression analysis - PCR, RT-PCR, cDNA microarrays, RNAseq and in situ hybridisation (Dr Helen James, 6 November 2026), slides 8-14*

## Reverse-transcriptase PCR
> [!key] Two primer strategies
> - **Primers can be specifically designed to reverse transcribe one mRNA** (or other, non-coding, RNAs) **to cDNA**
> - **Alternatively, a poly-T primer creates cDNAs of all poly-A mRNAs**
>
> The choice is **targeted** versus **everything**: a specific primer if you know which transcript you want, poly-T if you want a cDNA library of the whole transcriptome. The poly-T approach works because **eukaryotic mRNAs are polyadenylated** — so the poly-A tail is a universal handle.

## Real-time PCR (qPCR and qRT-PCR)
> [!key] The probe chemistry
> Real-time PCR **uses two specific primers like conventional PCR, but also a third oligonucleotide — the probe**.
>
> - The **probe has a fluorescent reporter group and a quencher group**
> - **The proximity of the quencher to the reporter prevents fluorescence prior to and during binding to the target sequence**
> - **Hydrolysis of the probe during the polymerisation phase of PCR releases the fluorescent reporter, generating a signal proportional to the amount of target amplified**
>
> The sequence per cycle: **polymerisation → strand displacement → probe cleavage → polymerisation completed**.

> [!warning] Why this gives quantification and conventional PCR does not
> The signal appears **only when the polymerase actually reaches and destroys a probe**, so **one fluorescence increment corresponds to one successful amplification event**. Fluorescence therefore tracks product accumulation **cycle by cycle, in real time** — hence the name.
>
> Conventional PCR only lets you look at the **end point** on a gel, by which time the reaction has often plateaued and the relationship to the starting amount is lost.

> [!key] Cycle threshold
> **Standard curves allow quantitation of unknowns.** The **cycle threshold (Ct)** is used to determine the level of the target DNA being amplified.
>
> **A low Ct means more copies** — because a sample that started with more template crosses the detection threshold in fewer cycles.

Results are often displayed as **gene expression heatmaps**, which **allow quantification** across many genes and samples at once.

> [!example] Allele-specific qPCR for mutant KRAS
> The two ideas combined. Assay method, standard curves for **mutant versus wild type**, and detection of mutant KRAS in clinical samples: **the more mutant sequence compared with wild type, the earlier the PCR cycle at which signal appears.**
>
> The sample classification is the interesting part — samples called **wild type by both PCR and sequencing**, **mutant by both**, and **mutant by PCR but wild type by sequencing**. That third category is the point: **qPCR is more sensitive than sequencing** for a rare mutant allele in a mixed sample, so the methods disagree at low mutant fractions.

## Questions
> [!question]- Give the two primer strategies for RT-PCR and when each is used.
> A specific primer to reverse transcribe one chosen mRNA, or a poly-T primer to make cDNAs of all poly-A mRNAs - targeted versus whole transcriptome.

> [!question]- Why does a poly-T primer capture nearly all mRNAs?
> Because eukaryotic mRNAs are polyadenylated, so the poly-A tail provides a universal priming site.

> [!question]- What three oligonucleotides does real-time PCR use?
> Forward and reverse primers as in conventional PCR, plus a third oligonucleotide, the probe.

> [!question]- Explain how the real-time PCR probe generates signal.
> The probe carries a fluorescent reporter and a quencher; their proximity suppresses fluorescence until the polymerase hydrolyses the probe during polymerisation, releasing the reporter and giving a signal proportional to the amount of target amplified.

> [!question]- Why does real-time PCR quantify when conventional PCR does not?
> Each fluorescence increment corresponds to one successful amplification event, so product accumulation is tracked cycle by cycle. Conventional PCR shows only an end point, by which time the reaction has often plateaued and the link to the starting amount is lost.

> [!question]- What is Ct, and what does a low Ct mean?
> The cycle threshold - the cycle at which signal crosses the detection threshold. A low Ct means more copies, because more starting template crosses the threshold in fewer cycles.

> [!question]- In the mutant KRAS assay, what did the disagreement between PCR and sequencing show?
> Some samples were called mutant by PCR but wild type by sequencing - qPCR is more sensitive than sequencing for a rare mutant allele in a mixed sample.
