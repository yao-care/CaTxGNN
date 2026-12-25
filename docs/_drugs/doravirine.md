---
layout: default
title: Doravirine
parent: Model Prediction Only (L5)
nav_order: 299
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
description: "Doravirine: predicted new indication Feline acquired immunodeficiency syndrome (evidence level L5). Approved use: HIV infectious disease"
monitor_inn: "DORAVIRINE"
predicted_indications: ["feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
---

# Doravirine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **3** 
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

## Doravirine: From HIV Infection to Feline Acquired Immunodeficiency Syndrome
{: .text-alpha }

## One-Sentence Summary

Doravirine is an antiviral originally used to treat HIV infection and AIDS.
The TxGNN model predicts it may be effective for **feline acquired immunodeficiency syndrome**,
but there are currently **0 clinical trials** and **0 publications** directly supporting this prediction, so it rests on model prediction alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | HIV infectious disease; AIDS |
| Predicted New Indication | Feline acquired immunodeficiency syndrome |
| TxGNN Prediction Score | 0.9993 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for doravirine: "Doravirine is an antiretroviral drug. […] Doravirine is a pyridinone non-nucleoside reverse transcriptase inhibitor of HIV-1 and inhibits HIV-1 replication by non-competitive inhibition of HIV-1 reverse transcriptase (RT). The inhibitory concentration at 50% (IC 50 ) of doravirine for RNA-dependent DNA polymerization of recombinant wild-type HIV-1 RT in a biochemical assay was 12.2±2.0 nM (n=3)." ([DailyMed: Pifeltro (doravirine) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ff06e5cc-f47a-4779-816b-0e5b13e88a25), label version 2026-07-09; accessed 2026-11-19.) Based on known information, doravirine is a non-nucleoside reverse transcriptase inhibitor (NNRTI) that acts against HIV-1. Its efficacy in HIV infection and AIDS is established, and the prediction is that it may be applicable to a related lentiviral disease.

Feline immunodeficiency virus (FIV) is a lentivirus related to HIV, so a mechanism targeting reverse transcriptase is conceivable. However, NNRTIs are generally poorly active against FIV because its reverse transcriptase differs structurally from that of HIV-1. No supporting data were available to resolve this question.

The high TxGNN score (0.9993) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. It is not independent evidence of efficacy.

**Other predictions:**
- **Simian immunodeficiency virus infection** (score 0.9993): SIV is closely related to HIV, so a rationale is plausible. The only linked publication concerns a different drug (islatravir), and SIV infection is mainly an animal research model rather than a human clinical indication.
- **Neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter** (score 0.9991): No plausible mechanistic link was identified. This is a rare genetic disorder with no viral target, and the score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for feline acquired immunodeficiency syndrome.

For the second-ranked prediction (SIV infection), one review was linked, but it does not study doravirine:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [31658118](https://pubmed.ncbi.nlm.nih.gov/31658118/) | 2020 | Review | Current Opinion in HIV and AIDS | Discusses islatravir, a different reverse transcriptase translocation inhibitor, for HIV-1 treatment and prevention. No direct evidence for doravirine. |

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02481545 | PIFELTRO | DORAVIRINE | Marketed |
| 02482592 | DELSTRIGO | DORAVIRINE; LAMIVUDINE; TENOFOVIR DISOPROXIL FUMARATE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-doravirine-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for PIFELTRO (DIN 02481545), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> PIFELTRO® (doravirine) is indicated, in combination with other antiretroviral medicinal products, for the treatment of HIV-1 infection in adults and pediatric patients 12 years of age and older and weighing at least 35kg without past or present evidence of viral resistance to doravirine.

Source: [PIFELTRO — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00087009.PDF), section 1 INDICATIONS; DIN 02481545; product monograph date 2026-12-11; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-doravirine-1 -->

## Safety Considerations

**Drug Interactions:** 59 interactions were identified. Examples among those listed:
- **Major:** Dexamethasone, Lumacaftor
- **Moderate:** Glycerol phenylbutyrate, Metreleptin, Troglitazone, Deferasirox, Praziquantel, Griseofulvin
- **Minor:** Aprepitant, Cimetidine, Clarithromycin, Clotrimazole, Miconazole, Cobicistat, Ticagrelor, Ivacaftor, Zafirlukast, Chloramphenicol, Erythromycin, Fluconazole

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by the TxGNN model score (evidence level L5), with no clinical trials or directly relevant literature. The mechanistic rationale is also weak: NNRTIs are generally poorly active against FIV, and feline and simian immunodeficiency are veterinary or animal-model conditions rather than human indications.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications, which are required for safety screening
- Detailed mechanism of action data for doravirine
- Preclinical data on doravirine activity against FIV or SIV reverse transcriptase
- Clarification of whether a veterinary or animal-model indication is relevant to the intended repurposing programme
- A review of the major interactions (dexamethasone, lumacaftor) if the drug is developed further

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Pifeltro (doravirine) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ff06e5cc-f47a-4779-816b-0e5b13e88a25) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for PIFELTRO added as a quotation | Added a sourced section | [PIFELTRO — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00087009.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

