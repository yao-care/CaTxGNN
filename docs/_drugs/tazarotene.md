---
layout: default
title: Tazarotene
parent: Model Prediction Only (L5)
nav_order: 883
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
monitor_inn: "TAZAROTENE"
predicted_indications: ["seborrheic dermatitis", "seborrheic keratosis", "vulvar inverted follicular keratosis"]
description: "Tazarotene: predicted new indication Seborrheic dermatitis (evidence level L5). In Canada: 2 DINs (2 marketed)"
---

# Tazarotene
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

## Tazarotene: Seborrheic dermatitis
{: .text-alpha }

## One-Sentence Summary

Tazarotene is a topical retinoid originally used to treat psoriasis, parapsoriasis, and acne.
The TxGNN model predicts it may be effective for **seborrheic dermatitis**,
but **no clinical trials and no publications** currently support this specific prediction, so it remains a computational hypothesis.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Seborrheic dermatitis |
| TxGNN Prediction Score | 0.9979 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for tazarotene: "Tazarotene is a retinoid prodrug which is converted to its active form, the carboxylic acid of tazarotene, by deesterification. Tazarotenic acid binds to all three members of the retinoic acid receptor (RAR) family: RARα, RARβ, and RARγ, but shows relative selectivity for RARβ, and RARγ and may modify gene expression." ([DailyMed: Tazorac (tazarotene) prescribing information, Almirall, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4e4e4b81-420e-4492-8a74-80b692a80057), label version 2026-11-04; accessed 2026-11-19.) Based on general knowledge, tazarotene is a topical retinoid prodrug converted to tazarotenic acid, which selectively binds retinoic acid receptors RAR-beta and RAR-gamma. This helps normalise keratinocyte differentiation and reduces skin-cell overgrowth and inflammation.

Psoriasis and seborrheic dermatitis are both scaling, inflammatory skin conditions with some shared features, such as excess growth of the outer skin layer. This is the main reason the prediction is plausible.

There are important limits, however. Seborrheic dermatitis is also driven by *Malassezia* yeast colonisation and the local immune response, which retinoids do not directly target. Retinoid-related irritation could also make the condition worse, since it often affects sensitive facial areas. The very high TxGNN score is a computational output only and is not backed by clinical evidence here.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for seborrheic dermatitis.

*For reference:* for the second-ranked prediction, **seborrheic keratosis** (TxGNN score 0.9951, evidence level L4), two publications were found. Whether tazarotene was actually studied in them could not be confirmed from the information available.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [36215682](https://pubmed.ncbi.nlm.nih.gov/36215682/) | 2023 | Systematic review | J Dermatolog Treat | Reviewed the efficacy and safety of topical treatments for seborrheic keratoses (26 reports included); tazarotene-specific results not confirmed |
| [15090020](https://pubmed.ncbi.nlm.nih.gov/15090020/) | 2004 | Comparative study | Int J Dermatol | Compared standard cryosurgery with topical calcipotriene, tazarotene, and imiquimod for seborrheic keratoses; results not available in the data provided |

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02499967 | DUOBRII | HALOBETASOL PROPIONATE; TAZAROTENE | Marketed |
| 02517868 | ARAZLO | TAZAROTENE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-tazarotene-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for ARAZLO (DIN 02517868), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> ARAZLO™ (tazarotene lotion), is indicated for:
> • For the topical treatment of acne vulgaris in patients 10 years of age and older.

Source: [ARAZLO — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082613.PDF), section 1 INDICATIONS; DIN 02517868; product monograph date 2025-11-28; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-tazarotene-1 -->

<!-- review:begin ca-lsmpcfr-20261225-tazarotene-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for ARAZLO (DIN 02517868), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> ARAZLOMC (lotion de tazarotène), est indiqué pour :
> • le traitement topique de l’acné vulgaire chez les patients âgés de 10 ans et plus.

Source: [ARAZLO — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00083270.PDF), section 1 INDICATIONS (French product monograph); DIN 02517868; product monograph date 2025-11-28; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-tazarotene-1 -->

## Safety Considerations

- **Knowledge-graph contraindication signals** (not label text): photoparoxysmal response, photosensitivity disease, sunburn.
- **Drug Interactions**: 25 potential interactions were identified, all with an unclassified severity level. Examples include:
  - Doxycycline and minocycline
  - Adapalene and tretinoin (other retinoids)
  - Clobetasol and tacrolimus (other topical agents)
  - Omeprazole, citalopram, duloxetine, diclofenac, and others

Please refer to the package insert for full warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction for seborrheic dermatitis relies solely on a model score, with no clinical trials or publications (evidence level L5). The mechanism is only partly plausible, and skin irritation is a concern in the affected areas.

**To proceed, the following is needed:**
- Obtain and review the Health Canada package inserts for warnings and contraindications
- Add detailed mechanism of action data
- Search for clinical or preclinical studies of tazarotene in seborrheic dermatitis
- Review the full text of the two seborrheic keratosis publications to see whether tazarotene data exist, as this is a possible alternative direction
- Assess tolerability in sensitive facial skin and the photosensitivity-related signals

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Tazorac (tazarotene) prescribing information, Almirall, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4e4e4b81-420e-4492-8a74-80b692a80057) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for ARAZLO added as a quotation | Added a sourced section | [ARAZLO — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082613.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for ARAZLO added as a quotation | Added a sourced section | [ARAZLO — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00083270.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

