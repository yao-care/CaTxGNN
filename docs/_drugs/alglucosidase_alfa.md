---
layout: default
title: Alglucosidase Alfa
parent: Model Prediction Only (L5)
nav_order: 33
evidence_level: L5
indication_count: 8
last_modified_at: 2026-11-24
description: "Alglucosidase Alfa: predicted new indication Adult polyglucosan body disease (evidence level L5). Approved use: Glycogen storage disease (Pompe disease)"
monitor_inn: "ALGLUCOSIDASE ALFA"
predicted_indications: ["adult polyglucosan body disease", "congenital entropion", "congenital ectropion", "congenital Horner syndrome (disease)", "ptosis-vocal cord paralysis syndrome", "camptodactyly, myopia, and fibrosis of the medial rectus muscle of eye", "epiblepharon", "ptosis-strabismus-ectopic pupils syndrome"]
---

# Alglucosidase Alfa
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **8** 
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

## Alglucosidase Alfa: From Glycogen Storage Disease to Adult Polyglucosan Body Disease
{: .text-alpha }

## One-Sentence Summary

Alglucosidase alfa is a recombinant enzyme originally used to treat glycogen storage disease (Pompe disease).
The TxGNN model predicts it may be effective for **adult polyglucosan body disease**,
but **no clinical trials and no publications** currently support this direction, so it should be treated as a research question only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Glycogen storage disease (Pompe disease) |
| Predicted New Indication | Adult polyglucosan body disease |
| TxGNN Prediction Score | 0.9947 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for alglucosidase alfa: "Pompe disease (acid maltase deficiency, glycogen storage disease type II, GSD II, glycogenosis type II) is an inherited disorder of glycogen metabolism caused by the absence or marked deficiency of the lysosomal enzyme GAA. Alglucosidase alfa provides an exogenous source of GAA." ([DailyMed: Lumizyme (alglucosidase alfa) prescribing information, Genzyme Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d6bfbc45-2d34-439e-8aad-59ee2d53d4df), label version 2025-01-10; accessed 2026-11-19.) Based on known information, alglucosidase alfa is a recombinant form of acid alpha-glucosidase (GAA). It breaks down glycogen inside lysosomes, and its use in glycogen storage disease is established.

Adult polyglucosan body disease (APBD) is caused by deficiency of the glycogen branching enzyme (GBE1). This leads to buildup of poorly branched, insoluble polyglucosan in neural tissue. The only plausible link is that both conditions involve abnormal glycogen metabolism.

The link is weak for two reasons. First, the primary defect in APBD is in the cytosolic branching step, not in lysosomal glycogen breakdown. Second, the enzyme has limited ability to cross the blood-brain barrier, so reaching affected nerve tissue is doubtful. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

The other top-ranked predictions are also weak:
- **Glycogen branching enzyme deficiency (neuromuscular and fatal perinatal forms):** these are GSD type IV, where the missing enzyme is not the one this drug supplies. The association is at disease-class level only.
- **Eyelid, ocular and other rare congenital syndromes** (congenital entropion, ectropion, Horner syndrome, ptosis-related syndromes, epiblepharon and others): there is no plausible mechanistic connection, and these are most likely TxGNN model (deep learning) artifacts.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02284863 | MYOZYME | ALGLUCOSIDASE ALFA | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-alglucosidase_alfa-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for MYOZYME (DIN 02284863), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> MYOZYME (alglucosidase alfa for injection) is indicated for:
> • use in patients with Pompe’s Disease (acid alpha-glucosidase \[GAA\] deficiency).

Source: [MYOZYME — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00078034.PDF), section 1 INDICATIONS; DIN 02284863; product monograph date 2024-12-11; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-alglucosidase_alfa-1 -->

<!-- review:begin ca-lsmpcfr-20261225-alglucosidase_alfa-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for MYOZYME (DIN 02284863), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> MYOZYME (alglucosidase alpha pour injection) est indiqué pour :
> • les patients atteints de la maladie de Pompe (déficit en alglucosidase alpha \[GAA\]).

Source: [MYOZYME — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00078162.PDF), section 1 INDICATIONS (French product monograph); DIN 02284863; product monograph date 2024-12-11; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-alglucosidase_alfa-1 -->

## Safety Considerations

Please refer to the package insert for safety information. No warnings, contraindications or drug interaction records were available in the data compiled for this report.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on model scoring (L5). The mechanism does not address the primary enzyme defect in APBD, brain penetration is doubtful, and there are no trials or publications.

**To proceed, the following is needed:**
- Mechanism of action data and a mechanistic analysis showing whether lysosomal GAA replacement could affect polyglucosan accumulation
- Preclinical evidence (for example, in a GBE1-deficient model) showing the enzyme reaches affected neural tissue and reduces polyglucosan
- Health Canada package insert warnings and contraindications
- Route and formulation compatibility assessment for the proposed indication
- A literature and trial search specific to APBD

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Lumizyme (alglucosidase alfa) prescribing information, Genzyme Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d6bfbc45-2d34-439e-8aad-59ee2d53d4df) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for MYOZYME added as a quotation | Added a sourced section | [MYOZYME — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00078034.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for MYOZYME added as a quotation | Added a sourced section | [MYOZYME — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00078162.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

