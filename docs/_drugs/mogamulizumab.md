---
layout: default
title: Mogamulizumab
parent: Model Prediction Only (L5)
nav_order: 628
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
description: "Mogamulizumab: predicted new indication Prostatic urethra urothelial carcinoma (evidence level L5). Approved use: Mycosis fungoides and variants"
monitor_inn: "Mogamulizumab"
predicted_indications: ["prostatic urethra urothelial carcinoma", "kidney pelvis sarcomatoid transitional cell carcinoma", "infiltrating bladder urothelial carcinoma sarcomatoid variant", "renal pelvis papillary urothelial carcinoma", "human herpesvirus 8-related tumor", "ectomesenchymoma", "malignant cutaneous granular cell skin tumor"]
---

# Mogamulizumab
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **7** 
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

## Mogamulizumab: From Cutaneous T-Cell Lymphoma to Prostatic Urethra Urothelial Carcinoma
{: .text-alpha }

## One-Sentence Summary

Mogamulizumab was originally used to treat cutaneous T-cell lymphomas, including mycosis fungoides and related variants.
The TxGNN model predicts it may be effective for **prostatic urethra urothelial carcinoma**,
but there are currently **0 clinical trials** and **0 publications** supporting this direction, so the prediction rests on the model alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Mycosis fungoides and variants; primary cutaneous T-cell lymphoma (approved indication text for the Canadian licence is not available) |
| Predicted New Indication | Prostatic urethra urothelial carcinoma |
| TxGNN Prediction Score | 0.9944 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for mogamulizumab: "Mogamulizumab-kpkc is a defucosylated, humanized IgG1 kappa monoclonal antibody that binds to CCR4, a G protein-coupled receptor for CC chemokines that is involved in the trafficking of lymphocytes to various organs. Non-clinical in vitro studies demonstrate mogamulizumab-kpkc binding targets a cell for antibody-dependent cellular cytotoxicity (ADCC) resulting in depletion of the target cells." ([DailyMed: Poteligeo (mogamulizumab-kpkc) prescribing information, Kyowa Kirin, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e53960ab-42a1-40d1-9c7d-eb013fe7f18f), label version 2026-03-02; accessed 2026-11-19.) Based on known information, mogamulizumab is an anti-CCR4 monoclonal antibody. It is understood to work through antibody-dependent cellular cytotoxicity, depleting CCR4-positive cells, including effector regulatory T cells (Tregs).

The possible link to urothelial carcinoma is that Treg depletion in the tumour microenvironment could enhance anti-tumour immunity. This is a hypothesis only. Whether urothelial tumours express CCR4 or contain a CCR4+ Treg-rich environment has not been established in the available data.

Other urothelial subtypes also score highly (for example, renal pelvis papillary urothelial carcinoma at 0.9937 and bladder sarcomatoid variant at 0.9940). This pattern suggests a model cluster effect rather than independent evidence. The score is a computational prediction, not clinical evidence.

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02527715 | POTELIGEO | MOGAMULIZUMAB | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-mogamulizumab-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for POTELIGEO (DIN 02527715), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> POTELIGEO (mogamulizumab for injection) is indicated for:
> • the treatment of adult patients with relapsed or refractory mycosis fungoides (MF) or Sézary syndrome (SS) after at least one prior systemic therapy

Source: [POTELIGEO — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00083115.PDF), section 1 INDICATIONS; DIN 02527715; product monograph date 2026-01-08; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-mogamulizumab-1 -->

<!-- review:begin ca-lsmpcfr-20261225-mogamulizumab-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for POTELIGEO (DIN 02527715), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> POTELIGEO (mogamulizumab pour injection) est indiqué pour :
> • le traitement de patients adultes atteints de mycosis fongoïde (MF) ou du syndrome de Sézary (SS) récidivant ou réfractaire qui ont déjà reçu au moins un traitement systémique.

Source: [POTELIGEO — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00083358.PDF), section 1 INDICATIONS (French product monograph); DIN 02527715; product monograph date 2026-01-08; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-mogamulizumab-1 -->

## Safety Considerations

**Drug Interactions**: 83 interactions were identified in the interaction screening. Examples of the main ones:
- **Major**: deferiprone, samarium (153Sm) lexidronam, adalimumab, baricitinib
- **Moderate**: strontium chloride Sr-89, roflumilast, chloramphenicol, zidovudine, alefacept, alemtuzumab, anakinra, azathioprine, canakinumab, anthrax vaccine, tetanus toxoid vaccine
- **Minor**: zinc salts (sulfate, acetate, gluconate, chloride)

Many of the listed interactions involve immunosuppressants or vaccines, so concurrent immune-modulating therapy would need careful review.

Please refer to the package insert for warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by the TxGNN model score. No clinical trials or publications exist for this indication, and the mechanistic link is hypothetical.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from Health Canada (a blocking gap for safety screening)
- Confirmed mechanism of action data (for example, from DrugBank)
- Preclinical evidence of CCR4 expression and CCR4+ Treg infiltration in urothelial tumours
- Any early-phase trial or literature evidence in urothelial carcinoma
- Approved indication text and dosage form for the Canadian licence

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Poteligeo (mogamulizumab-kpkc) prescribing information, Kyowa Kirin, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e53960ab-42a1-40d1-9c7d-eb013fe7f18f) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for POTELIGEO added as a quotation | Added a sourced section | [POTELIGEO — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00083115.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for POTELIGEO added as a quotation | Added a sourced section | [POTELIGEO — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00083358.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

