---
title: "Mass analysers and MS criteria"
aliases: ["Mass analysers and MS criteria"]
tags: [biomed, topic]
type: topic
subject: Introduction to Biomedicine
part_of: "Protein Detection - Mass Spectrometry and Proteomics (Lab Techniques 8)"
kind: lecture
semester: Autumn
summary: "Time of flight, the quadrupole, and the three things that define instrument quality"
source: "Laboratory Techniques Lecture 8: Protein detection methods - mass spectrometry and proteomics (Dr Maria Vardakou)"
cssclasses: [subject-biomed, page-topic]
created: 2026-12-05
updated: 2026-12-05
---
# Mass analysers and MS criteria

> [!path] [[Introduction to Biomedicine]] › [[Protein Detection - Mass Spectrometry and Proteomics (Lab Techniques 8)]]

*Source: Laboratory Techniques Lecture 8: Protein detection methods - mass spectrometry and proteomics (Dr Maria Vardakou), slides 30-36*

## Time of Flight (TOF)
> [!key] How TOF works
> **Source → drift region (flight tube) → detector**, with an accelerating voltage V.
>
> - **Ions are formed in pulses**
> - **The drift region is field free**
> - It **measures the time for ions to reach the detector**
> - **Small ions reach the detector before large ones**
>
> The physics: all ions are given the **same kinetic energy** by the accelerating voltage, and since KE = ½mv², a **larger mass means a lower velocity**. So flight time encodes mass.
>
> **Pulsed ion formation is required** because you need a **start time** to measure flight time from — which is why **MALDI pairs naturally with TOF**: the laser flash provides the pulse.

## Quadrupole
> [!key] How a quadrupole works
> - **Has four parallel metal rods**
> - **Lets one mass pass through at a time**
> - **Can scan through all masses** (**mass scanning mode**) **or sit at one fixed mass** (**single mass transmission mode**)
>
> The two modes matter later: **scanning** surveys everything present, while **single mass transmission** is what allows one **precursor ion** to be selected for tandem MS.

> [!key] MS criteria
> Three questions to ask of any instrument:
>
> 1. **Mass accuracy** — **how accurate is the mass measurement?**
> 2. **Resolution** — **how well separated are the peaks from each other?**
> 3. **Sensitivity** — **how small an amount can be analysed?**
>
> These are distinct and partly in tension. **Accuracy** is whether the number is right; **resolution** is whether two nearby species appear as two peaks; **sensitivity** is whether you see anything at all. An instrument can be excellent at one and poor at another, which is why the choice of analyser depends on the question.

## Questions
> [!question]- How does a time-of-flight analyser determine mass?
> Ions are formed in pulses and accelerated into a field-free drift region; the instrument measures the time to reach the detector, and small ions arrive before large ones.

> [!question]- Why do lighter ions arrive first in TOF?
> All ions receive the same kinetic energy from the accelerating voltage, and since KE = half m v squared, a larger mass gives a lower velocity.

> [!question]- Why must ions be formed in pulses for TOF, and which ion source suits it?
> A start time is needed to measure flight time from. MALDI pairs naturally with TOF because the laser flash provides the pulse.

> [!question]- Describe a quadrupole analyser and its two modes.
> Four parallel metal rods that let one mass pass at a time. In mass scanning mode it scans through all masses; in single mass transmission mode it sits at one fixed mass.

> [!question]- Why does single mass transmission mode matter for tandem MS?
> It allows one precursor ion to be selected out of a mixture for fragmentation.

> [!question]- Name the three MS criteria and define each.
> Mass accuracy - how accurate the measurement is; resolution - how well separated the peaks are; sensitivity - how small an amount can be analysed.
