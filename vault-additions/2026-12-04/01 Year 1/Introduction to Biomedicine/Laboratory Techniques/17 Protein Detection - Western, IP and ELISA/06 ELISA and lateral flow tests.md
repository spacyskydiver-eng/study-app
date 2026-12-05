---
title: "ELISA and lateral flow tests"
aliases: ["ELISA and lateral flow tests"]
tags: [biomed, topic]
type: topic
subject: Introduction to Biomedicine
part_of: "Protein Detection: Western, IP and ELISA (Lab Techniques 7)"
kind: lecture
semester: Autumn
summary: "The quantitative immunoassay, and how a pregnancy test and a COVID test work"
source: "Laboratory Techniques Lecture 7: Protein detection methods - western blotting, immunoprecipitation and ELISA (Dr Maria Vardakou). Berg, Tymoczko, Gatto & Stryer, Biochemistry 8e, Chapter 8"
cssclasses: [subject-biomed, page-topic]
created: 2026-12-05
updated: 2026-12-05
---
# ELISA and lateral flow tests

> [!path] [[Introduction to Biomedicine]] › [[Protein Detection: Western, IP and ELISA (Lab Techniques 7)]]

*Source: Laboratory Techniques Lecture 7: Protein detection methods - western blotting, immunoprecipitation and ELISA (Dr Maria Vardakou). Berg, Tymoczko, Gatto & Stryer, Biochemistry 8e, Chapter 8, slides 17-23*

> [!key] ELISA
> **Enzyme-Linked Immunosorbent Assay.**
>
> - **Widely used as an analytical method** in **both research and clinical diagnostic laboratories**
> - **A quantitative measure of the concentration of a specific protein**
> - **Many samples can be analysed simultaneously** — **96-well plates** (or **384** or **1536**)
> - **Colour reaction measured in a specialised spectrophotometer: a microplate reader**

**A standard curve is constructed** from **varying concentrations of purified protein** — e.g. **IL-5 (interleukin-5)** — and the **concentration in the test sample is read from the standard curve**.

- **Uses of ELISA are only limited by the availability of suitable antibodies**
- **Can be extremely sensitive — < 1 pg/ml**
- **The same principles can be used in other formats**

> [!warning] Why ELISA quantifies and a western does not, really
> A western blot gives you a **band**, whose intensity is only roughly proportional to amount. An ELISA is run **against a standard curve of known concentrations in the same plate**, so an unknown is read off as an **actual concentration**. That is why ELISA is the clinical assay and the western is the research one.

## Sandwich format: the pregnancy test
> [!example] Detection of human chorionic gonadotropin (hCG)
> **Needs 2 different antibodies against hCG** — **two monoclonals, or one monoclonal and one polyclonal**.
>
> - **Capture antibody immobilised to the test strip**: **Test** line is **anti-hCG**; **Control** line is **goat anti-mouse IgG**
> - **Mouse anti-hCG labelled with a coloured conjugate, pre-dried on the test strip**
> - **Urine washes the colour-labelled anti-hCG antibody down the test strip**, and **if hCG is present it will also bind to it**
>
> | Line | What happens |
> | --- | --- |
> | **Positive** | **Colour-labelled hCG:anti-hCG complex binds to the immobilised anti-hCG** → **pink or blue colour** |
> | **Negative** | **No binding → no colour** |
> | **Control** | **Colour-labelled anti-hCG, with or without bound hCG, binds the immobilised goat anti-mouse IgG** → colour **if the test has worked correctly** |
>
> The **control line is the clever part**: it catches the labelled mouse antibody **regardless** of whether hCG is present, so it confirms the conjugate dissolved and flowed. A missing control line means the **test** is invalid, not that the result is negative.
>
> **Two different antibodies are needed** because the sandwich requires the antigen to be bound at **two separate epitopes at once** — one by the capture antibody and one by the labelled antibody.

## COVID-19 tests
> [!example] Two different targets
> **SARS-CoV-2 Rapid Antigen Test** — a **chromatographic immunoassay for the qualitative detection of specific antigens of SARS-CoV-2 present in the human nasopharynx**. Reagents: **mAb anti-COVID-19 antibody-gold conjugate**, **chicken IgY-gold conjugate**, **mAb anti-COVID-19 antibody**, **mAb anti-chicken IgY**. The chicken IgY pair is the **control** line — the same trick as goat anti-mouse IgG above.
>
> **Elecsys Anti-SARS-CoV-2** — an **immunoassay for the qualitative detection of antibodies (including IgG) against SARS-CoV-2**. It **uses a recombinant protein representing the nucleocapsid (N) antigen in a double-antigen sandwich assay format**, which **favours detection of high affinity antibodies**.
>
> The distinction is worth holding onto: the **antigen test** asks *is the virus here now*, the **antibody test** asks *has this person been exposed*. Same immunoassay principle, opposite orientation — in one the antibody is the reagent, in the other it is the analyte.

## Questions
> [!question]- What does ELISA stand for, and what is its key advantage?
> Enzyme-Linked Immunosorbent Assay. It gives a quantitative measure of a specific protein’s concentration, read against a standard curve.

> [!question]- Why is ELISA quantitative where a western blot is not really?
> An ELISA is run against a standard curve of known concentrations in the same plate, so an unknown reads off as an actual concentration, whereas a blot gives a band whose intensity is only roughly proportional to amount.

> [!question]- How sensitive can an ELISA be, and what limits its uses?
> Below 1 picogram per ml. Its uses are limited only by the availability of suitable antibodies.

> [!question]- Why does a sandwich ELISA need two different antibodies?
> The antigen must be bound at two separate epitopes simultaneously - one by the immobilised capture antibody and one by the labelled antibody.

> [!question]- Explain how a pregnancy test works.
> Mouse anti-hCG labelled with a coloured conjugate is pre-dried on the strip. Urine washes it down; if hCG is present it binds. The complex is then captured by immobilised anti-hCG at the test line, giving colour. A separate control line of goat anti-mouse IgG captures the labelled antibody regardless.

> [!question]- What does the control line prove, and what does its absence mean?
> That the conjugate dissolved and flowed, so the test ran correctly. A missing control line means the test is invalid, not that the result is negative.

> [!question]- Contrast the SARS-CoV-2 antigen test with the Elecsys antibody test.
> The antigen test detects viral antigen in the nasopharynx - is the virus here now. The Elecsys test detects antibodies including IgG against SARS-CoV-2, using a recombinant nucleocapsid antigen in a double-antigen sandwich - has this person been exposed. In one the antibody is the reagent, in the other the analyte.

> [!question]- What is the chicken IgY in a lateral flow COVID test for?
> It forms the control line, paired with anti-chicken IgY - the same role as goat anti-mouse IgG in a pregnancy test.
