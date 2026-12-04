---
title: "Fluorescence in nucleic acid work, and FRET"
aliases: ["Fluorescence in nucleic acid work, and FRET"]
tags: [biochem, topic]
type: topic
subject: Biological Chemistry
part_of: "Biological Spectroscopy II"
kind: lecture
semester: Year-long
summary: "Ethidium bromide, automated sequencing with fluorescent ddNTPs, and resonance energy transfer"
source: "Biological Spectroscopy II (Dr David Swainsbury)"
cssclasses: [subject-biochem, page-topic]
created: 2026-12-04
updated: 2026-12-04
---
# Fluorescence in nucleic acid work, and FRET

> [!path] [[Biological Chemistry]] › [[Biological Spectroscopy II]]

*Source: Biological Spectroscopy II (Dr David Swainsbury), slides 36-41*

## Visualising DNA in gels
**Nucleic acid bases are only weakly fluorescent.** **Ethidium bromide** and other **intercalating fluorophores** are used to visualise DNA in **agarose gels**. It is a **general label — not sequence specific**.

## Automated DNA sequencing
Automated sequencing uses **fluorescently labelled dideoxynucleotides (ddNTPs)** to **terminate primer extension reactions**, combined with **capillary electrophoresis**.

> [!key] Why a ddNTP terminates the chain
> A normal **dNTP has the 3′-OH required for chain elongation**. A **ddNTP has no 3′-OH**, so **the chain terminates** once it is incorporated. Each ddNTP carries a **different fluorescent tag** with a different λ_em.

Reading the result:

- Labelled products are **separated by size** using capillary electrophoresis
- The **fluorescence emission of each molecule** ending in a sequence-specific ddNTP (A, T, G or C) is measured **at the end of the capillary tube**
- The trace is ordered with the **smallest fragments to the left**, so the sequence reads **5′ → 3′**
- **The colour of each peak identifies the dideoxy terminator incorporated at that site**

## Förster Resonance Energy Transfer
> [!key] FRET
> If **two fluorophores are close in space**, energy can transfer between them in a **radiationless** process.
>
> Energy transfer depends primarily on:
> 1. **Distance**
> 2. **Spectral overlap** between **donor emission** and **acceptor absorbance**
>
> The closer the fluorophores, the **faster and more efficient** the transfer.
> - **No FRET over 10 nm**
> - **Below 2.5 nm, FRET is almost 100% efficient**

That steep distance dependence is what makes FRET a **molecular ruler**.

> [!example] Two applications
> **Watching proteins interact in live cells** — **CFP** and **YFP** brought together by **calmodulin (CaM) binding Ca²⁺**. With no Ca²⁺ there is no complex and no FRET: exciting CFP at **433 nm** gives CFP emission at **476 nm**. Add Ca²⁺, the complex forms, FRET occurs, and exciting at 433 nm now gives **YFP emission at 527 nm**.
>
> **Light-harvesting in photosynthesis** — energy transfers over **tens of nanometres within picoseconds** to reaction centres.

## Questions
> [!question]- Why is ethidium bromide needed to see DNA in a gel?
> Nucleic acid bases are only weakly fluorescent. Ethidium bromide is an intercalating fluorophore that labels DNA generally, though not sequence-specifically.

> [!question]- Why does a ddNTP terminate chain extension?
> It lacks the 3-prime OH required for chain elongation.

> [!question]- How does a sequencing trace tell you the base at each position?
> Each ddNTP carries a different fluorescent tag, so the colour of each peak identifies which terminator was incorporated there.

> [!question]- Which direction does a sequencing trace read, and why?
> 5-prime to 3-prime, because fragments are separated by size with the smallest to the left.

> [!question]- What two factors determine FRET efficiency?
> The distance between the fluorophores, and the spectral overlap between donor emission and acceptor absorbance.

> [!question]- Give the distance limits for FRET.
> There is no FRET beyond 10 nm, and below 2.5 nm it is almost 100% efficient.

> [!question]- Describe the CFP-YFP calcium sensor.
> Calmodulin binding Ca2+ brings CFP and YFP together. Without Ca2+ there is no complex and exciting CFP at 433 nm gives CFP emission at 476 nm. With Ca2+ the complex forms, FRET occurs, and excitation at 433 nm instead gives YFP emission at 527 nm.

> [!question]- Why is FRET called a molecular ruler?
> Because its efficiency falls off so steeply with distance over the 2.5-10 nm range that the signal reports on separation.
