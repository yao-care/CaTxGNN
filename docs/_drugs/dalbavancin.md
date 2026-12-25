---
layout: default
title: Dalbavancin
parent: Model Prediction Only (L5)
nav_order: 243
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Dalbavancin: predicted new indication Postinfectious vasculitis (evidence level L5). Approved use: Skin disease caused by infection"
monitor_inn: "DALBAVANCIN"
predicted_indications: ["postinfectious vasculitis", "post-bacterial disorder", "post-infectious syndrome", "infective urethral stricture", "Chagas cardiomyopathy", "infection-related hemolytic uremic syndrome", "otitis externa", "ophthalmic herpes zoster", "infectious mononucleosis", "orbital cellulitis"]
---

# Dalbavancin
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **10** 
{: .fs-6 .fw-300 }

---

## Table of Contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

<div id="pharmacist" markdown="1">

## Pharmacist Assessment Report

</div>

## Dalbavancin: From Skin Infection to Postinfectious Vasculitis
{: .text-alpha }

## One-Sentence Summary

Dalbavancin is an antibiotic originally used to treat skin disease caused by infection.
The TxGNN model predicts it may be effective for **postinfectious vasculitis**,
but **no clinical trials and no publications** currently support this direction, so it is a model prediction only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Skin disease caused by infection |
| Predicted New Indication | Postinfectious vasculitis |
| TxGNN Prediction Score | 0.9976 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for dalbavancin: "Dalbavancin is an antibacterial drug. […] Dalbavancin, a semisynthetic lipoglycopeptide, interferes with cell wall synthesis by binding to the D-alanyl-D-alanine terminus of the stem pentapeptide in nascent cell wall peptidoglycan, thus preventing cross-linking. Dalbavancin is bactericidal in vitro against Staphylococcus aureus and Streptococcus pyogenes at concentrations similar to those sustained throughout treatment in humans treated according to the recommended dosage regimen." ([DailyMed: Dalvance (dalbavancin) prescribing information, Allergan, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4b4674d8-4d1e-4728-8465-d42ada33fa5c), label version 2025-01-13; accessed 2026-11-19.) Based on general pharmacology, dalbavancin is a lipoglycopeptide antibiotic that inhibits bacterial cell wall synthesis and is active against Gram-positive organisms. Its efficacy in infection-related skin disease is the basis of its original use.

Postinfectious vasculitis is largely immune-mediated rather than an active bacterial infection. Antibacterial activity therefore has no clear direct link to this condition, unless a persistent Gram-positive infection is the trigger. The high TxGNN score most likely comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

**Other predictions reviewed:** The nine other predicted indications were also examined, and all are supported by model scores only (no trials or literature):

| Predicted Indication | Score | Assessment |
|------|------|------|
| Post-bacterial disorder | 0.9976 | Non-specific category; antibacterial action would not address sequelae after the pathogen has cleared |
| Post-infectious syndrome | 0.9976 | Generic category with no defined mechanism |
| Infective urethral stricture | 0.9974 | Fibrotic and anatomical; an antibiotic would not reverse the stricture |
| Chagas cardiomyopathy | 0.9972 | Parasitic cause; no plausible mechanism. The score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence |
| Infection-related hemolytic uremic syndrome | 0.9972 | Mostly Gram-negative STEC; antibiotics generally not recommended |
| Otitis externa | 0.9970 | Often Pseudomonas, which is not covered; topical therapy is standard |
| Ophthalmic herpes zoster | 0.9925 | Viral cause; no antiviral activity |
| Infectious mononucleosis | 0.9916 | Viral (EBV); antibacterial therapy not indicated |
| Orbital cellulitis | 0.9902 | Most plausible: typically S. aureus (including MRSA) and streptococci, which dalbavancin covers, and close to its approved skin and soft-tissue infection use. Orbital tissue penetration and polymicrobial etiology remain uncertain. Flagged as a research question |

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02480522 | XYDALBA | DALBAVANCIN (DALBAVANCIN HYDROCHLORIDE) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-dalbavancin-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for XYDALBA (DIN 02480522), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> XYDALBA (dalbavancin for injection) is indicated for:
> • treatment of adults and pediatric patients aged 3 months and older with acute bacterial skin and skin structure infections (ABSSSI), caused by susceptible isolates of the following gram-positive microorganisms: Staphylococcus aureus (including methicillin- susceptible and methicillin-resistant strains), Streptococcus pyogenes, Streptococcus agalactiae, Streptococcus dysgalactiae, Streptococcus anginosus group (including Streptococcus anginosus, Streptococcus intermedius, Streptococcus constellatus) and Enterococcus faecalis (vancomycin susceptible strains).

Source: [XYDALBA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084567.PDF), section 1 INDICATIONS; DIN 02480522; product monograph date 2026-05-01; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-dalbavancin-1 -->

<!-- review:begin ca-lsmpcfr-20261225-dalbavancin-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for XYDALBA (DIN 02480522), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> XYDALBA (dalbavancine pour injection) est indiqué pour :
> • le traitement des adultes et des enfants âgés de 3 mois et plus atteints d’infections bactériennes aiguës de la peau et des structures cutanées (acute bacterial skin and skin structure infections, ABSSSI), causées par des isolats sensibles à cet antibiotique des microorganismes à Gram positif suivants : Staphylococcus aureus (y compris les souches sensibles et les souches résistantes à la méthicilline), Streptococcus pyogenes, Streptococcus agalactiae, Streptococcus dysgalactiae, Streptococcus anginosus (groupe) (y compris Streptococcus anginosus, Streptococcus intermedius, Streptococcus constellatus) et Enterococcus faecalis (souches sensibles à la vancomycine).

Source: [XYDALBA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084568.PDF), section 1 INDICATIONS (French product monograph); DIN 02480522; product monograph date 2026-05-01; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-dalbavancin-1 -->

## Safety Considerations

**Drug Interactions** (3 moderate-level interactions recorded):
- Picosulfuric acid (Moderate)
- Ethinylestradiol (Moderate)
- Mycophenolic acid (Moderate)

For warnings and contraindications, please refer to the package insert. Label-based safety information was not available for this report.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a model score (L5) with no trials or literature, and the mechanism is weak because postinfectious vasculitis is largely immune-mediated. Among the ten predictions, orbital cellulitis is the only one with a plausible link, and it merits a research question rather than clinical adoption.

**To proceed, the following is needed:**
- Mechanism of action data
- Warnings and contraindications from the Health Canada package insert, needed before any safety screening
- Approved indication text, dosage form, and manufacturer details for the Canadian licence
- For orbital cellulitis: pharmacokinetic review of orbital tissue penetration and case-level literature review
- Evidence of a persistent Gram-positive trigger if postinfectious vasculitis is pursued

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Dalvance (dalbavancin) prescribing information, Allergan, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4b4674d8-4d1e-4728-8465-d42ada33fa5c) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for XYDALBA added as a quotation | Added a sourced section | [XYDALBA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084567.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for XYDALBA added as a quotation | Added a sourced section | [XYDALBA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084568.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

