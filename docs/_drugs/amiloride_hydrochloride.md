---
layout: default
title: Amiloride Hydrochloride
parent: Model Prediction Only (L5)
nav_order: 53
evidence_level: L5
indication_count: 5
drugbank_id: DB00594
monitor_inn: "Amiloride"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "Braddock syndrome", "chronic pulmonary heart disease"]
last_modified_at: 2026-12-22
description: "Amiloride Hydrochloride: predicted new indication Malignant hypertensive renal disease (evidence level L5). In Canada: 2 DINs (2 marketed)"
---

# Amiloride Hydrochloride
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

## Amiloride Hydrochloride: Malignant hypertensive renal disease
{: .text-alpha }

## One-Sentence Summary

Amiloride hydrochloride is a potassium-sparing diuretic that blocks the epithelial sodium channel in the kidney.
The TxGNN model predicts it may be relevant to **malignant hypertensive renal disease**, but **no clinical trials and no publications** were found for this prediction, so the evidence rests on the model score alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Malignant hypertensive renal disease |
| TxGNN Prediction Score | 0.9982 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for amiloride hydrochloride: "Amiloride HCl is a potassium-conserving (antikaliuretic) drug that possesses weak (compared with thiazide diuretics) natriuretic, diuretic, and antihypertensive activity. These effects have been partially additive to the effects of thiazide diuretics in some clinical studies." ([DailyMed: amiloride hydrochloride prescribing information, Kesin Pharma Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5eedadbd-9be9-b920-e063-6394a90afa68), label version 2026-11-11; accessed 2026-12-21.) Based on general pharmacology, amiloride blocks the epithelial sodium channel (ENaC) in the distal nephron. This reduces sodium reabsorption and may lower blood pressure, and amiloride is commonly used as a potassium-sparing adjunct alongside other antihypertensive or diuretic therapy.

This gives a plausible but general link to a hypertension-related kidney disease. Malignant hypertensive nephropathy, however, is driven by severe blood pressure elevation, endothelial injury and activation of the renin-angiotensin-aldosterone system (RAAS). Nothing in the compiled data links amiloride to this condition specifically. In addition, potassium-sparing diuretics carry a risk of hyperkalaemia in patients with impaired kidney function, which is a particular concern in this disease setting.

The score is high (0.9982), but it is a model output and not evidence of benefit.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00784400 | AA-AMILZIDE | AMILORIDE HYDROCHLORIDE; HYDROCHLOROTHIAZIDE | Marketed |
| 02249510 | MIDAMOR | AMILORIDE HYDROCHLORIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

## Safety Considerations

Please refer to the package insert for safety information. Beyond that, one general point is relevant to this prediction: potassium-sparing diuretics can cause hyperkalaemia, and the risk rises in kidney impairment, which is the setting of the predicted indication.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a very high model score but no supporting clinical trials or publications, so the evidence level is L5. The mechanism is only generally plausible, and the hyperkalaemia risk in kidney disease is a specific concern.

**To proceed, the following is needed:**
- Mechanism of action data for amiloride and a mechanistic analysis specific to malignant hypertensive nephropathy
- Literature and trial searches directly targeting amiloride in this condition
- Package insert warnings and contraindications, which are currently missing, for safety screening
- A hyperkalaemia and renal function monitoring plan if the prediction is pursued

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: amiloride hydrochloride prescribing information, Kesin Pharma Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5eedadbd-9be9-b920-e063-6394a90afa68) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

