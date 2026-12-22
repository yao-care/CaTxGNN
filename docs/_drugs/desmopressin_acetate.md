---
layout: default
title: Desmopressin Acetate
parent: Model Prediction Only (L5)
nav_order: 303
evidence_level: L5
indication_count: 6
drugbank_id: DB00035
monitor_inn: "Desmopressin"
predicted_indications: ["congenital prothrombin deficiency", "inherited thrombophilia", "Glanzmann thrombasthenia", "primary release disorder of platelets", "Scott syndrome", "flood factor deficiency"]
last_modified_at: 2026-12-22
description: "Desmopressin Acetate: predicted new indication Congenital prothrombin deficiency (evidence level L5). In Canada: 10 DINs (10 marketed)"
---

# Desmopressin Acetate
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **6** 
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

## Desmopressin Acetate: Congenital prothrombin deficiency
{: .text-alpha }

## One-Sentence Summary

Desmopressin acetate is a synthetic vasopressin analogue that is currently marketed in Canada.
The TxGNN model predicts it may be relevant to **congenital prothrombin deficiency**, with a score of 0.9970.
No clinical trials and no publications were found for this prediction, so it rests on the model alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Congenital prothrombin deficiency |
| TxGNN Prediction Score | 0.9970 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 10 of 10) |
| Number of DINs | 10 (marketed: 10) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for desmopressin acetate: "Desmopressin acetate increases plasma levels of factor VIII activity in patients with hemophilia and von Willebrand's disease Type I. The antidiuretic effects of desmopressin acetate are mediated by stimulation of vasopressin 2 (V2) receptors, thereby increasing water re-absorption in the kidney, and hence reducing urine production. Desmopressin acetate is a replacement hormone for antidiuretic hormone in the treatment of central diabetes insipidus." ([DailyMed: Ddavp (desmopressin acetate) prescribing information, Ferring Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=651f6fee-a2c7-431b-8d5d-58b156c72244), label version 2022-09-28; accessed 2026-12-21.) Desmopressin is generally known to act through V2 receptor-mediated release of von Willebrand factor (VWF) and factor VIII (FVIII) from endothelial stores. This is why it is used in some bleeding disorders.

That mechanism does not obviously reach this prediction. Congenital prothrombin deficiency is a lack of factor II (prothrombin), and desmopressin has no known way of raising prothrombin levels. The condition is usually managed with prothrombin complex concentrates, so the biological link is weak.

It is a ranking signal, not evidence of efficacy, and it is not backed by any trial or publication in the data compiled for this report. Any benefit would be speculative until direct evidence appears.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available.

---

## Canada Market Information

All 10 listed Health Canada authorizations are single-ingredient products with valid status. The data compiled for this report does not include dosage form or indication text for them.

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00873993 | DDAVP INJ 4MCG/ML | DESMOPRESSIN ACETATE | Marketed |
| 02024179 | OCTOSTIM LIQ INJ. 15MCG/ML | DESMOPRESSIN ACETATE | Marketed |
| 02242465 | DESMOPRESSIN SPRAY | DESMOPRESSIN ACETATE | Marketed |
| 02284030 | APO-DESMOPRESSIN | DESMOPRESSIN ACETATE | Marketed |
| 02284049 | APO-DESMOPRESSIN | DESMOPRESSIN ACETATE | Marketed |
| 02284995 | DDAVP MELT | DESMOPRESSIN (DESMOPRESSIN ACETATE) | Marketed |
| 02285002 | DDAVP MELT | DESMOPRESSIN (DESMOPRESSIN ACETATE) | Marketed |
| 02304368 | PMS-DESMOPRESSIN | DESMOPRESSIN ACETATE (DESMOPRESSIN ACETATE TRIHYDRATE) | Marketed |
| 02304376 | PMS-DESMOPRESSIN | DESMOPRESSIN ACETATE (DESMOPRESSIN ACETATE TRIHYDRATE) | Marketed |
| 02513579 | BIPAZEN | DESMOPRESSIN ACETATE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

## Safety Considerations

Please refer to the package insert for safety information.

Desmopressin is generally known to carry a risk of hyponatremia and, rarely, thrombotic events. This matters particularly for a prothrombotic or coagulation-related condition. No drug interaction records were found in the data compiled for this report.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no supporting trials or publications (Evidence Level L5). The mechanism of desmopressin, which raises VWF and FVIII, does not address a prothrombin deficiency. Established treatments already exist for this condition.

**To proceed, the following is needed:**
- Direct clinical or preclinical evidence that desmopressin changes prothrombin levels or bleeding outcomes in congenital prothrombin deficiency
- Mechanism-of-action data for desmopressin, to assess any plausible link
- Safety information from the Health Canada package insert, including thrombotic and hyponatremia risk

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism-of-action data for desmopressin is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Ddavp (desmopressin acetate) prescribing information, Ferring Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=651f6fee-a2c7-431b-8d5d-58b156c72244) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

