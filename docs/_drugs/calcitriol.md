---
layout: default
title: Calcitriol
parent: Model Prediction Only (L5)
nav_order: 148
evidence_level: L5
indication_count: 5
monitor_inn: "CALCITRIOL"
predicted_indications: ["obsolete vitamin D deficiency", "renal tubular acidosis", "acromesomelic dysplasia, Campailla Martinelli type", "craniofacial conodysplasia", "hereditary hypophosphatemic rickets"]
last_modified_at: 2026-11-25
description: "Calcitriol: predicted new indication obsolete vitamin D deficiency (evidence level L5). In Canada: 10 DINs (8 marketed, 1 dormant)"
---

# Calcitriol
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **5** 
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

## Calcitriol: active vitamin D hormone (vitamin D receptor agonist) → obsolete vitamin D deficiency
{: .text-alpha }

## One-Sentence Summary

Calcitriol is the active hormonal form of vitamin D and is marketed in Canada as a single-ingredient product.
The TxGNN model predicts it may be useful for **obsolete vitamin D deficiency**, with a prediction score of **0.9996**.
There are currently **no clinical trials and no publications** retrieved for this specific prediction, so it rests on model output alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | obsolete vitamin D deficiency |
| TxGNN Prediction Score | 0.9996 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 8 of 10; dormant: 1; cancelled: 1) |
| Number of DINs | 10 (marketed: 8) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for calcitriol: "Endogenous synthesis and catabolism of calcitriol, as well as physiological control mechanisms affecting these processes, play a critical role regulating the serum level of calcitriol. Physiological daily production is normally 0.5 to 1.0 mcg and is somewhat higher during periods of increased bone synthesis (eg, growth or pregnancy)." ([DailyMed: calcitriol prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=45f78bbe-4bbc-404d-a061-ead3db50908e), label version 2026-10-15; accessed 2026-11-19.) Calcitriol is, however, the biologically active form of vitamin D (1,25-dihydroxyvitamin D3). It acts through the vitamin D receptor to regulate calcium and phosphate handling. A biological link to vitamin D deficiency is therefore plausible, and this is likely why the model scores the prediction so highly.

Three points weaken the case:
- The disease term is flagged as **obsolete** in the disease vocabulary, so it may not correspond to a clearly defined current clinical condition.
- Calcitriol is already the activated hormone. Nutritional vitamin D deficiency is generally treated with native vitamin D (cholecalciferol or ergocalciferol) rather than calcitriol.
- No trials or literature were retrieved to show that calcitriol benefits patients with this condition.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

The table below lists each DIN with its current status in the DPD. Approved indication text and dosage forms are not recorded in the local data.

<!-- review:begin ca-lic-20261105-calcitriol-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Eight single-ingredient licences are currently valid. The main authorizations are listed below." Removed: the number or status of DINs stated here did not match the Health Canada DPD data (the Health Canada Drug Product Database as of 2026-11-05). The Quick Overview and the table under Canada Market Information show the current number and status of DINs. Revised 2026-11-24: the number of DINs and any reference to the earlier licence table, which showed only some of the DINs, were removed from the corrected sentence. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261105-calcitriol-1 -->

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00481815 | ROCALTROL | CALCITRIOL | Marketed |
| 00481823 | ROCALTROL | CALCITRIOL | Marketed |
| 02431637 | CALCITRIOL-ODAN | CALCITRIOL | Marketed |
| 02431645 | CALCITRIOL-ODAN | CALCITRIOL | Marketed |
| 02485710 | TARO-CALCITRIOL | CALCITRIOL | Marketed |
| 02485729 | TARO-CALCITRIOL | CALCITRIOL | Marketed |
| 02495899 | PMS-CALCITRIOL | CALCITRIOL | Marketed |
| 02495902 | PMS-CALCITRIOL | CALCITRIOL | Marketed |
| 02399334 | CALCITRIOL INJECTION USP | CALCITRIOL | Dormant |
| 02338572 | SILKIS | CALCITRIOL | Cancelled post market |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-calcitriol-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for ROCALTROL (DIN 00481815), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> ROCALTROL (calcitriol capsules) is indicated in the management of:
>  Hypocalcemia and osteodystrophy in patients with chronic renal failure undergoing dialysis.

Source: [ROCALTROL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00059786.PDF), section 1 INDICATIONS; DIN 00481815; product monograph date 2021-01-26; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-calcitriol-1 -->

<!-- review:begin ca-lsmpcfr-20261225-calcitriol-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for CALCITRIOL-ODAN (DIN 02431637), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> CALCITRIOL-ODAN (calcitriol) est indiqué dans le traitement des affections suivantes :
> • Hypocalcémie et ostéodystrophie chez les insuffisants rénaux chroniques soumis à la dialyse.
> • Hypocalcémie et ses manifestations cliniques associées à :
> • l’hypoparathyroïdie post chirurgicale,
> • l’hypoparathyroïdie idiopathique,
> • la pseudohypoparathyroïdie.
> • Rachitisme vitaminorésistant (hypophosphatémie familiale).

Source: [CALCITRIOL-ODAN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00044682.PDF), section 1 INDICATIONS (French product monograph); DIN 02431637; product monograph date 2014-09-23; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-calcitriol-1 -->

## Safety Considerations

- **Drug Interactions** (100 interacting drugs were identified; the main ones are listed):
  - **Major:** cholecalciferol, calcifediol and burosumab. Combining active or native vitamin D forms raises the risk of excess vitamin D effect and hypercalcaemia. Burosumab is a major interaction because it changes phosphate and vitamin D handling.
  - **Moderate:**
    - Thiazide diuretics (hydrochlorothiazide, chlorothiazide, chlorthalidone, bendroflumethiazide, benzthiazide) can raise calcium levels.
    - Enzyme-inducing anticonvulsants and barbiturates (carbamazepine, fosphenytoin, amobarbital, butabarbital, butalbital) can lower vitamin D activity.
    - Bile acid sequestrants (cholestyramine, colesevelam, colestipol) can reduce absorption.
    - Digoxin and digitoxin carry arrhythmia risk if calcium rises.
    - Aluminum hydroxide and topical calcipotriol also interact.

Package insert warnings and contraindications for the Canadian products were not available in the data compiled for this report. Please refer to the package insert for further safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The score is very high, but the prediction has no supporting trials or publications. The disease term is obsolete, and native vitamin D rather than calcitriol is the usual treatment for nutritional deficiency. This places it at evidence level L5.

**To proceed, the following is needed:**
- Clarification of which current, non-obsolete disease concept this prediction maps to
- Clinical or literature evidence directly studying calcitriol in that condition, including comparison against native vitamin D
- Mechanism-of-action data
- Package insert warnings and contraindications from Health Canada, to support a safety screen (hypercalcaemia and the interactions above)

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "Eight single-ingredient licences are currently valid"; revised 2026-11-24 to remove the DIN count and the reference to the earlier licence table | Corrected (revised 2026-11-24; earlier version kept in the record) | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-11-19 | "Detailed mechanism-of-action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: calcitriol prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=45f78bbe-4bbc-404d-a061-ead3db50908e) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for ROCALTROL added as a quotation | Added a sourced section | [ROCALTROL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00059786.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for CALCITRIOL-ODAN added as a quotation | Added a sourced section | [CALCITRIOL-ODAN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00044682.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

