---
layout: default
title: Teprotumumab
parent: Model Prediction Only (L5)
nav_order: 895
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Teprotumumab: predicted new indication Monosomy X (evidence level L5). Approved use: Endocrine exophthalmos (thyroid eye disease)"
monitor_inn: "Teprotumumab"
predicted_indications: ["monosomy X", "esophageal varices without bleeding", "esophageal varices with bleeding", "mixed gonadal dysgenesis", "mitochondrial oxidative phosphorylation disorder due to nuclear DNA anomalies", "Turner syndrome due to structural X chromosome anomalies", "mosaic monosomy X", "sex chromosome disorder of sex development", "varicose disease", "X chromosome number anomaly"]
---

# Teprotumumab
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

## Teprotumumab: From Endocrine Exophthalmos to Monosomy X
{: .text-alpha }

## One-Sentence Summary

Teprotumumab is an antibody originally used to treat endocrine exophthalmos (thyroid eye disease).
The TxGNN model predicts it may be effective for **monosomy X (Turner syndrome)**,
but **no clinical trials and no publications** currently support this direction, so it is a model prediction only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Endocrine exophthalmos (thyroid eye disease) |
| Predicted New Indication | Monosomy X |
| TxGNN Prediction Score | 0.9979 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for teprotumumab: "Teprotumumab-trbw's mechanism of action in patients with Thyroid Eye Disease has not been fully characterized. Teprotumumab-trbw binds to IGF-1R and blocks its activation and signaling." ([DailyMed: Tepezza (teprotumumab) prescribing information, Horizon Therapeutics USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3e6c54a1-cefd-4a5b-a855-ab9f268b6cce), label version 2026-09-28; accessed 2026-11-19.) Based on known information, teprotumumab is an antibody that inhibits the insulin-like growth factor 1 receptor (IGF-1R), and it is established for thyroid eye disease.

Monosomy X (Turner syndrome) is associated with short stature and altered growth-axis signalling, so a loose connection to the IGF-1 pathway is conceivable. However, IGF-1R blockade would be expected to worsen rather than improve growth deficits. Standard care for Turner syndrome is growth hormone and estrogen replacement, which works in the opposite direction.

The very high TxGNN score (0.9979) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. The prediction should be treated as a hypothesis only.

### Other Predicted Indications

All other predictions also have no clinical trials or literature (all L5, Hold):

| Rank | Predicted Indication | TxGNN Score | Comment |
|------|------|------|------|
| 2 | Esophageal varices without bleeding | 0.9964 | No clear mechanistic link to IGF-1R inhibition |
| 3 | Esophageal varices with bleeding | 0.9964 | Identical score to rank 2, suggesting a shared ontology-driven prediction |
| 4 | Mixed gonadal dysgenesis | 0.9950 | Likely reflects proximity to other sex chromosome disorders |
| 5 | Mitochondrial oxidative phosphorylation disorder due to nuclear DNA anomalies | 0.9944 | No evidence that antibody blockade corrects a primary genetic defect |
| 6 | Turner syndrome due to structural X chromosome anomalies | 0.9937 | Same rationale as monosomy X |
| 7 | Mosaic monosomy X | 0.9937 | Turner syndrome variant |
| 8 | Sex chromosome disorder of sex development | 0.9934 | Broad parent category |
| 9 | Varicose disease | 0.9933 | Speculative link via vascular remodelling |
| 10 | X chromosome number anomaly | 0.9932 | Broad category, score from the TxGNN model (deep learning); may reflect learned similarities between related diseases, not biological evidence |

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02557061 | TEPEZZA | TEPROTUMUMAB | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-teprotumumab-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for TEPEZZA (DIN 02557061), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> TEPEZZA® (teprotumumab for injection) is indicated in adults for the treatment of moderate to severe active Thyroid Eye Disease (TED).

Source: [TEPEZZA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080354.PDF), section 1 INDICATIONS; DIN 02557061; product monograph date 2025-04-17; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-teprotumumab-1 -->

<!-- review:begin ca-lsmpcfr-20261225-teprotumumab-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for TEPEZZA (DIN 02557061), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> TEPEZZAMD (téprotumumab pour injection) est indiqué chez l’adulte pour le traitement de l’ophtalmopathie thyroïdienne modérée à sévère en phase active.

Source: [TEPEZZA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080528.PDF), section 1 INDICATIONS (French product monograph); DIN 02557061; product monograph date 2025-04-17; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-teprotumumab-1 -->

## Safety Considerations

- **Drug Interactions**: 45 interactions were identified in total, all of the 20 listed being rated Moderate. They are concentrated among glucose-lowering drugs, including:
  - Metformin, pioglitazone, acarbose
  - GLP-1 receptor agonists (semaglutide, dulaglutide, exenatide, albiglutide)
  - DPP-4 inhibitors (alogliptin, linagliptin, saxagliptin)
  - SGLT2 inhibitors (canagliflozin, dapagliflozin, empagliflozin, ertugliflozin)
  - Sulfonylureas (glimepiride, glipizide, glyburide, chlorpropamide, acetohexamide)
  - Human insulin

  Blood glucose monitoring would be needed in patients on these agents.

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on model output alone, with no clinical trials or publications. The mechanism also points the wrong way, since IGF-1R inhibition would be expected to impair growth rather than help in Turner syndrome. Nothing in the data compiled for this report supports moving forward.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Detailed mechanism of action data (for example from DrugBank)
- Preclinical or mechanistic studies showing a plausible benefit of IGF-1R blockade in monosomy X
- Specific approved indication text for the Canadian product

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Tepezza (teprotumumab) prescribing information, Horizon Therapeutics USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3e6c54a1-cefd-4a5b-a855-ab9f268b6cce) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for TEPEZZA added as a quotation | Added a sourced section | [TEPEZZA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080354.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for TEPEZZA added as a quotation | Added a sourced section | [TEPEZZA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080528.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

