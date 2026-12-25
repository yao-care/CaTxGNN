---
layout: default
title: Cromolyn Sodium
parent: Model Prediction Only (L5)
nav_order: 258
evidence_level: L5
indication_count: 10
drugbank_id: DB01003
monitor_inn: "Cromoglicic acid"
predicted_indications: ["ulcerative proctosigmoiditis", "nocardiosis", "rosacea conjunctivitis", "cap polyposis", "cutaneous photosensitivity-lethal colitis syndrome", "undetermined colitis", "pneumocystosis", "osteoarthritis", "allergic urticaria", "neonatal inflammatory skin and bowel disease"]
last_modified_at: 2026-12-23
description: "Cromolyn Sodium: predicted new indication Ulcerative proctosigmoiditis (evidence level L5). In Canada: 2 DINs (2 marketed)"
---

# Cromolyn Sodium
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

## Cromolyn Sodium: Ulcerative proctosigmoiditis
{: .text-alpha }

## One-Sentence Summary

Cromolyn sodium is a mast cell stabilizer with two valid single-ingredient licences in Canada.
The TxGNN model predicts it may be effective for **ulcerative proctosigmoiditis**, but the data compiled for this report contain **no clinical trials and no publications** for this disease, so the support is the model prediction alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Ulcerative proctosigmoiditis |
| TxGNN Prediction Score | 0.9999 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for cromolyn sodium: "In vitro and in vivo animal studies have shown that cromolyn sodium inhibits the release of mediators from sensitized mast cells. Cromolyn sodium acts by inhibiting the release of histamine and leukotrienes (SRS-A) from the mast cell." ([DailyMed: Gastrocrom (cromolyn sodium) prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=00623958-a8fe-47d1-a0d2-0aa4e2f7966e), label version 2024-06-26; accessed 2026-12-22.) Cromolyn is generally described as a mast cell stabilizer, meaning it limits the release of inflammatory mediators from mast cells.

Mast cell degranulation has been proposed to contribute to mucosal inflammation in ulcerative colitis, so a link to ulcerative proctosigmoiditis (inflammation of the rectum and sigmoid colon) is plausible. However, this link is unverified. No trials or publications were supplied for this disease, and wider literature that may exist cannot be credited here. The model score is the only support.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00500895 | NALCROM | CROMOLYN SODIUM | Marketed |
| 02009277 | CROMOLYN EYE DROPS | CROMOLYN SODIUM | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-cromolyn_sodium-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for NALCROM (DIN 00500895), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> NALCROM is indicated for:
>  The treatment of food allergy (where adequate investigations have been performed to determine sensitivity to one or more ingested allergens) in conjunction with restriction of main causative allergens.

Source: [NALCROM — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00078787.PDF), section 1 INDICATIONS; DIN 00500895; product monograph date 2025-03-05; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-cromolyn_sodium-1 -->

<!-- review:begin ca-lsmpcfr-20261225-cromolyn_sodium-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for NALCROM (DIN 00500895), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> NALCROM est indiqué pour :
> • le traitement des allergies alimentaires (chez les patients qui ont été soumis à des explorations allergologiques appropriées visant à déterminer la sensibilité à un ou à plusieurs allergènes ingérés) en association avec un régime d’éviction des principaux allergènes en cause.

Source: [NALCROM — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00078788.PDF), section 1 INDICATIONS (French product monograph); DIN 00500895; product monograph date 2025-03-05; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-cromolyn_sodium-1 -->

## Safety Considerations

Please refer to the package insert for safety information. No drug interaction records were found in the data compiled for this report.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is very high (0.9999), but there are no clinical trials or publications on ulcerative proctosigmoiditis, so the evidence level is L5. The mechanistic link through mast cells is plausible but unverified.

**To proceed, the following is needed:**
- A targeted literature and trial search on cromolyn (oral or rectal) in ulcerative colitis and proctosigmoiditis
- Mechanism of action data (MOA)
- Package insert warnings and contraindications from Health Canada
- Route and formulation compatibility assessment, since the current Canadian products may not suit colorectal delivery

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-22 | "Detailed mechanism of action data is not currently available for this drug" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Gastrocrom (cromolyn sodium) prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=00623958-a8fe-47d1-a0d2-0aa4e2f7966e) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for NALCROM added as a quotation | Added a sourced section | [NALCROM — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00078787.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for NALCROM added as a quotation | Added a sourced section | [NALCROM — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00078788.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

