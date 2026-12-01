---
layout: default
title: Cobicistat
parent: Model Prediction Only (L5)
nav_order: 219
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
description: "Cobicistat: predicted new indication Simian immunodeficiency virus infection (evidence level L5). Approved use: HIV infection / AIDS"
monitor_inn: "COBICISTAT"
predicted_indications: ["simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
---

# Cobicistat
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

## Cobicistat: From HIV Infection to Simian Immunodeficiency Virus Infection
{: .text-alpha }

## One-Sentence Summary

Cobicistat is a pharmacokinetic booster (a CYP3A inhibitor) originally used in HIV infection and AIDS treatment regimens.
The TxGNN model predicts it may be effective for **simian immunodeficiency virus infection**,
but there are currently **0 clinical trials** and **0 publications** supporting this direction, so the prediction rests on model output alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | HIV infection / AIDS |
| Predicted New Indication | Simian immunodeficiency virus infection |
| TxGNN Prediction Score | 0.9992 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 4 of 4) |
| Number of DINs | 4 (marketed: 4) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for cobicistat: "Cobicistat is a mechanism-based inhibitor of cytochrome P450 3A (CYP3A). Inhibition of CYP3A-mediated metabolism by cobicistat increases the systemic exposure of CYP3A substrates atazanavir and darunavir." ([DailyMed: Tybost (cobicistat) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3784c35c-e87f-410c-900b-8fd6313c6010), label version 2026-02-10; accessed 2026-11-19.) Based on known information, cobicistat is a CYP3A inhibitor used as a pharmacokinetic booster. It has no intrinsic antiviral activity. It raises blood levels of co-administered antiretrovirals that are CYP3A substrates. Its role in HIV treatment is therefore supportive, not directly antiviral.

Simian immunodeficiency virus (SIV) is a lentivirus closely related to HIV, so a conceptual link to the approved HIV indication exists. The high score (0.9992) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. Any benefit would depend on pairing cobicistat with a suitable antiretroviral, and SIV is mainly a veterinary or preclinical-model indication rather than a human therapeutic target.

Two other predictions were also generated:
- **Feline acquired immunodeficiency syndrome** (score 0.9992): This has the same score as SIV, which comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. It is veterinary, and any use would need species-specific pharmacokinetic validation.
- **Neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter** (score 0.9991): No plausible link to CYP3A inhibition is evident. The score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02397137 | STRIBILD | COBICISTAT; ELVITEGRAVIR; EMTRICITABINE; TENOFOVIR DISOPROXIL FUMARATE | Marketed |
| 02426501 | PREZCOBIX | COBICISTAT; DARUNAVIR (DARUNAVIR ETHANOLATE) | Marketed |
| 02449498 | GENVOYA | COBICISTAT; ELVITEGRAVIR; EMTRICITABINE; TENOFOVIR ALAFENAMIDE (TENOFOVIR ALAFENAMIDE HEMIFUMARATE) | Marketed |
| 02473720 | SYMTUZA | COBICISTAT; DARUNAVIR (DARUNAVIR ETHANOLATE); EMTRICITABINE; TENOFOVIR ALAFENAMIDE (TENOFOVIR ALAFENAMIDE HEM… | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The table above lists each DIN with its current status in the DPD.

<!-- review:begin ca-lic-20261201s-cobicistat-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All four authorizations are currently valid." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-cobicistat-1 -->

## Safety Considerations

- **Drug Interactions**: The interaction screening returned 100 interactions in total. This is a large burden, consistent with strong CYP3A inhibition. The first 20 listed include:
  - **Major**: loperamide, triamcinolone, cisapride, budesonide
  - **Moderate**: hydrocortisone, betamethasone, dexamethasone (including nasal and ophthalmic forms), aprepitant, clotrimazole, clarithromycin, metoclopramide, repaglinide, fenfluramine, dexfenfluramine, prednisolone (ophthalmic), budesonide (nasal), hydrocortisone (ophthalmic)
  - **Minor**: prucalopride

  The large interaction burden is an added concern for any new population, especially pediatric or neurological patients.

Please refer to the package insert for other safety information, including warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by the model score, with no clinical trials or publications. Cobicistat has no antiviral activity of its own, and the top two predicted indications are veterinary or preclinical-model diseases outside the scope of human repurposing. The third prediction has no biological rationale.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from Health Canada (a blocking gap for safety screening)
- Detailed mechanism of action data
- Independent mechanistic or preclinical evidence for any predicted indication
- For SIV or feline indications, species-specific pharmacokinetic validation and a defined co-administered antiretroviral
- A review of the high-scoring rare neurodevelopmental prediction for biological plausibility before any further work

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Tybost (cobicistat) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3784c35c-e87f-410c-900b-8fd6313c6010) |
| 2026-12-01 | „All four authorizations are currently valid.“ → „The table above lists each DIN with its current status in the DPD.“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

