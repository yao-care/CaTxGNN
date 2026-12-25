---
layout: default
title: Adapalene
parent: Model Prediction Only (L5)
nav_order: 25
evidence_level: L5
indication_count: 1
monitor_inn: "ADAPALENE"
predicted_indications: ["zinc, elevated plasma"]
last_modified_at: 2026-11-24
description: "Adapalene: predicted new indication zinc, elevated plasma (evidence level L5). In Canada: 10 DINs (10 marketed)"
---

# Adapalene
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **1** 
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

## Adapalene: topical retinoid (RAR-β/γ agonist) → zinc, elevated plasma
{: .text-alpha }

## One-Sentence Summary

Adapalene is a topical retinoid used on the skin. The TxGNN model predicts it may be relevant to **elevated plasma zinc**, but **no clinical trials and no publications** currently support this direction, so it rests on a model prediction alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | zinc, elevated plasma |
| TxGNN Prediction Score | 0.9951 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 10 of 10) |
| Number of DINs | 10 (marketed: 10) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for adapalene: "Adapalene binds to specific retinoic acid nuclear receptors but does not bind to cytosolic receptor protein. Biochemical and pharmacological profile studies have demonstrated that adapalene is a modulator of cellular differentiation, keratinization, and inflammatory processes." ([DailyMed: Differin (adapalene) prescribing information, Galderma Laboratories, L.P.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a0031324-92a6-4c11-90e2-c2818f7278ec), label version 2023-12-27; accessed 2026-11-19.) From general pharmacology, adapalene is a topical retinoid that selectively binds retinoic acid receptors (RAR-β and RAR-γ) and modulates keratinocyte differentiation and inflammation.

Elevated plasma zinc (hyperzincemia) is a biochemical state, typically caused by excess zinc intake, certain genetic variants, or altered zinc-binding protein levels. No known pathway links RAR signalling to systemic zinc homeostasis in a way that would support therapeutic use. The high score of 0.9951 most likely reflects network proximity in the model (for example shared zinc- or retinoid-related gene and protein associations) rather than biological or clinical validity. Adapalene is also applied topically with low systemic absorption, so an effect on plasma zinc is improbable. The prediction should be treated as a weak, unvalidated hypothesis.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02148749 | DIFFERIN | ADAPALENE | Marketed |
| 02231592 | DIFFERIN | ADAPALENE | Marketed |
| 02274000 | DIFFERIN XP | ADAPALENE | Marketed |
| 02365871 | TACTUPUMP | ADAPALENE; BENZOYL PEROXIDE | Marketed |
| 02446235 | TACTUPUMP FORTE | ADAPALENE; BENZOYL PEROXIDE | Marketed |
| 02456923 | TARO-ADAPALENE/BENZOYL PEROXIDE | ADAPALENE; BENZOYL PEROXIDE | Marketed |
| 02489007 | SANDOZ ADAPALENE / BENZOYL PEROXIDE | ADAPALENE; BENZOYL PEROXIDE | Marketed |
| 02505053 | TARO-ADAPALENE/BENZOYL PEROXIDE FORTE | ADAPALENE; BENZOYL PEROXIDE | Marketed |
| 02517205 | SANDOZ ADAPALENE / BENZOYL PEROXIDE FORTE | ADAPALENE; BENZOYL PEROXIDE | Marketed |
| 02550423 | CABTREO | ADAPALENE; BENZOYL PEROXIDE; CLINDAMYCIN PHOSPHATE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The table above lists each DIN with its current status in the DPD.

<!-- review:begin ca-lic-20261201s-adapalene-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Ten valid licences are on record." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-adapalene-1 -->

<!-- review:begin ca-lsmpc-20261225-adapalene-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for DIFFERIN (DIN 02148749), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> DIFFERIN (adapalene) topical cream, gel and lotion, and DIFFERIN XP ( adapalene) topical gel are indicated for:
>  Treatment of acne vulgaris in patients 12 years of age and older.

Source: [DIFFERIN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00063048.PDF), section 1 INDICATIONS; DIN 02148749; product monograph date 2021-09-28; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-adapalene-1 -->

<!-- review:begin ca-lsmpcfr-20261225-adapalene-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for DIFFERIN (DIN 02148749), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> La crème, le gel et la lotion topiques DIFFERIN (adapalène) et le gel topique DIFFERIN XP (adapalène) sont indiqués pour :
> • le traitement de l’acné vulgaire chez les patients âgés de 12 ans et plus.

Source: [DIFFERIN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00063234.PDF), section 1 INDICATIONS (French product monograph); DIN 02148749; product monograph date 2021-09-28; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-adapalene-1 -->

## Safety Considerations

- **Drug Interactions**: 58 potential interactions were identified in the interaction database, all with an unspecified severity level. Examples include doxycycline, minocycline, tetracycline, metronidazole, prednisone, triamcinolone, budesonide, ibuprofen and fluconazole.

Please refer to the package insert for further safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a high model score but no supporting clinical trials or literature, no plausible mechanistic link between retinoid receptor signalling and plasma zinc, and minimal systemic exposure from topical use.

**To proceed, the following is needed:**
- Any study directly addressing adapalene and plasma zinc levels
- Mechanism-of-action data and a plausible biological pathway
- Package insert warnings and contraindications from Health Canada
- Evidence on systemic absorption and route compatibility for a systemic condition

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data for adapalene are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Differin (adapalene) prescribing information, Galderma Laboratories, L.P.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a0031324-92a6-4c11-90e2-c2818f7278ec) |
| 2026-12-01 | „Ten valid licences are on record.“ → „The table above lists each DIN with its current status in the DPD.“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for DIFFERIN added as a quotation | Added a sourced section | [DIFFERIN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00063048.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for DIFFERIN added as a quotation | Added a sourced section | [DIFFERIN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00063234.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

