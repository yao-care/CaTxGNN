---
layout: default
title: Esculin
parent: Model Prediction Only (L5)
nav_order: 350
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Esculin: predicted new indication Amenorrhea (evidence level L5). Approved use: Not specified in the available data"
monitor_inn: "ESCULIN"
predicted_indications: ["amenorrhea (disease)"]
---

# Esculin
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

## Esculin: From an Unspecified Original Indication to Amenorrhea
{: .text-alpha }

## One-Sentence Summary

Esculin is a coumarin glucoside found in products listed in the Health Canada Drug Product Database (DPD), but the data compiled for this report do not specify an original approved indication.
The TxGNN model predicts it may be effective for **amenorrhea**, but there are currently **0 clinical trials** and **0 publications** supporting this direction.
This is a computational prediction only.

<!-- review:begin ca-lic-20261201s-esculin-1 -->

> **Review correction (2026-12-01)**: Originally stated: "found in three products authorised in Canada," Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-esculin-1 -->

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not specified in the available data |
| Predicted New Indication | Amenorrhea |
| TxGNN Prediction Score | 0.9921 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 3 of 3) |
| Number of DINs | 3 (marketed: 3) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Currently, detailed mechanism of action data is not available. Esculin is a coumarin glucoside (a derivative of esculetin) with reported antioxidant and anti-inflammatory properties. No original indication is listed in the data compiled for this report.

Nothing in the available data connects these properties to the hormonal or hypothalamic-pituitary-ovarian pathways involved in amenorrhea. The only support for this prediction is the high TxGNN score (0.9921), which comes from a network-based computation. Any mechanistic link would be speculation and would need independent validation.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02226383 | TEVA-PROCTOSONE | DIBUCAINE HYDROCHLORIDE; ESCULIN; FRAMYCETIN SULFATE; HYDROCORTISONE (HYDROCORTISONE ACETATE) | Marketed |
| 02247322 | PROCTOL OINTMENT | DIBUCAINE HYDROCHLORIDE; ESCULIN; FRAMYCETIN SULFATE; HYDROCORTISONE | Marketed |
| 02247882 | PROCTOL SUPPOSITORIES | DIBUCAINE HYDROCHLORIDE; ESCULIN; FRAMYCETIN SULFATE; HYDROCORTISONE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The table above lists each DIN with its current status in the DPD. Their names suggest rectal or anorectal use, which is not obviously aligned with amenorrhea. Route compatibility has not yet been assessed.

<!-- review:begin ca-lic-20261106-esculin-1 -->

> **Review correction (2026-11-24)**: Originally stated: "All three products are valid single-ingredient authorisations." Removed: it described the products as single-ingredient or combination products in a way that did not match the Health Canada DPD data (the Health Canada Drug Product Database as of 2026-11-06). Revised 2026-11-24: the number of DINs and any reference to the earlier licence table, which showed only some of the DINs, were removed from the corrected sentence; the Quick Overview and the table under Canada Market Information show the current number and status of DINs. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261106-esculin-1 -->

## Safety Considerations

Please refer to the package insert for safety information. No drug-interaction records were found in the data compiled for this report.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a model score. There are no clinical trials, no publications, no mechanism data and no documented original indication. The marketed products also appear to be rectal or topical formulations, which have no evident link to amenorrhea.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Mechanism of action data from DrugBank
- Approved indication text for the three Canadian products
- A plausible biological link between esculin and the pathways involved in amenorrhea, supported by preclinical or literature evidence
- An assessment of route and formulation compatibility with the proposed use

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "single-ingredient"; revised 2026-11-24 to remove the DIN count and the reference to the earlier licence table | Corrected (revised 2026-11-24; earlier version kept in the record) | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-01 | „found in three products authorised in Canada,“ → „found in products listed in the Health Canada Drug Product Database (DPD),“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

