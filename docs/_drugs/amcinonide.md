---
layout: default
title: Amcinonide
parent: Model Prediction Only (L5)
nav_order: 46
evidence_level: L5
indication_count: 7
monitor_inn: "AMCINONIDE"
predicted_indications: ["vulvar inverted follicular keratosis", "hypertrophic lichen planus", "lichen planus pigmentosus", "annular atrophic lichen planus", "lichen planus pemphigoides", "primary cutaneous B-cell lymphoma", "2-hydroxyethyl methacrylate sensitization"]
last_modified_at: 2026-11-24
description: "Amcinonide: predicted new indication vulvar inverted follicular keratosis (evidence level L5). In Canada: 1 DIN (1 marketed)"
---

# Amcinonide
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

## Amcinonide: Potent topical corticosteroid → vulvar inverted follicular keratosis
{: .text-alpha }

## One-Sentence Summary

Amcinonide is a potent topical corticosteroid used for inflammatory skin conditions.
The TxGNN model predicts it may be effective for **vulvar inverted follicular keratosis**, with a score of 0.9982.
There are currently **no clinical trials and no publications** supporting this specific direction, so this is a model prediction only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | vulvar inverted follicular keratosis |
| TxGNN Prediction Score | 0.9982 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of amcinonide as: Glucocorticoid receptor agonist ([ChEMBL CHEMBL1200732 (amcinonide): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200732), CC BY-SA 3.0; accessed 2026-11-19.) Based on its drug class, it is a potent (class II) topical corticosteroid. Drugs of this class reduce local inflammation and are widely used for inflammatory and proliferative skin disorders.

Inverted follicular keratosis is a benign keratinocytic lesion, which is related to other benign keratinocytic conditions where amcinonide-type corticosteroids are used. This similarity is likely what drives the model's prediction.

However, inverted follicular keratosis is typically managed by excision, and no clinical or literature evidence exists for amcinonide in this condition. The mechanistic link is therefore speculative.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02246714 | TARO-AMCINONIDE | AMCINONIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-amcinonide-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for TARO-AMCINONIDE (DIN 02246714), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> TARO-AMCINONIDE (amcinonide) is a high potency topical corticosteroid indicated for the relief of inflammatory and pruritic manifestations of corticosteroid-responsive dermatoses for a maximum duration of 5 days on the face, axillae, scrotum and scalp and a maximum of 3 weeks on the body.
> Geriatrics (> 65 years of age): Safety and effectiveness of amcinonide in geriatric patients over 65 years of age have not been established (see WARNINGS AND PRECAUTIONS, Special Populations, Geriatrics (> 65 years of age)).

Source: [TARO-AMCINONIDE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00033485.PDF), section 1 INDICATIONS; DIN 02246714; product monograph date 2016-01-15; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-amcinonide-1 -->

<!-- review:begin ca-lsmpcfr-20261225-amcinonide-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for TARO-AMCINONIDE (DIN 02246714), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> TARO-AMCINONIDE (amcinonide) est un corticostéroïde topique très puissant indiqué pour le soulagement des manifestations inflammatoires et prurigineuses des dermatoses corticosensibles pendant un maximum de 5 jours sur le visage, les aisselles, le scrotum et le cuir chevelu, et pendant un maximum de 3 semaines sur les autres parties du corps.
> Personnes âgées (> 65 ans) : L’innocuité et l’efficacité de l’amcinonide chez les patients âgés de plus de 65 ans n’ont pas été établies (voir MISES EN GARDE ET PRÉCAUTIONS, Populations particulières, Personnes âgées (> 65 ans)).

Source: [TARO-AMCINONIDE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00033749.PDF), section 1 INDICATIONS (French product monograph); DIN 02246714; product monograph date 2016-01-15; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-amcinonide-1 -->

## Safety Considerations

- **Drug Interactions**: 44 potential interactions were identified, and the entries reviewed are all minor. They mainly involve glucose-lowering drugs (for example metformin, pioglitazone, sitagliptin, empagliflozin, semaglutide) and insulins, because corticosteroids can raise blood glucose.

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is high (0.9982), but no clinical trial or publication studies this disease, so the evidence level is L5. Inverted follicular keratosis is usually treated surgically, which weakens the rationale for a topical corticosteroid.

**To proceed, the following is needed:**
- A systematic literature review for topical corticosteroid use in inverted follicular keratosis
- Mechanism of action data for amcinonide
- Health Canada package insert warnings and contraindications
- Review of the higher-ranked, better-supported lichen planus predictions as alternative candidates

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not currently available for amcinonide" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1200732 (amcinonide): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200732) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for TARO-AMCINONIDE added as a quotation | Added a sourced section | [TARO-AMCINONIDE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00033485.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for TARO-AMCINONIDE added as a quotation | Added a sourced section | [TARO-AMCINONIDE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00033749.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

