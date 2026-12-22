---
layout: default
title: Bisoprolol Fumarate
parent: Model Prediction Only (L5)
nav_order: 132
evidence_level: L5
indication_count: 4
drugbank_id: DB00612
monitor_inn: "Bisoprolol"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "Braddock syndrome"]
last_modified_at: 2026-12-22
description: "Bisoprolol Fumarate: predicted new indication Malignant hypertensive renal disease (evidence level L5). In Canada: at least 20 DINs"
---

# Bisoprolol Fumarate
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **4** 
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

## Bisoprolol Fumarate: Malignant hypertensive renal disease
{: .text-alpha }

## One-Sentence Summary

Bisoprolol fumarate is a selective beta-1 adrenergic blocker marketed in Canada in many generic products.
The TxGNN model predicts it may be relevant to **malignant hypertensive renal disease** with a score of **0.9994**.
No clinical trials and no publications directly support this prediction, so it rests on the model output alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Malignant hypertensive renal disease |
| TxGNN Prediction Score | 0.9994 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs on record: at least 20) |
| Number of DINs | at least 20 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for bisoprolol fumarate: "BISOPROLOL FUMARATE is a beta 1 -selective (cardioselective) adrenoceptor blocking agent without significant membrane stabilizing activity or intrinsic sympathomimetic activity in its therapeutic dosage range. Cardioselectivity is not absolute, however, and at higher doses (≥ 20 mg) bisoprolol fumarate also inhibits beta 2 -adrenoceptors, chiefly located in the bronchial and vascular musculature; to retain selectivity it is therefore important to use the lowest effective dose." ([DailyMed: bisoprolol fumarate prescribing information, ANI Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6517d564-ea55-4084-a8ab-34fea548c24e), label version 2026-11-11; accessed 2026-12-21.) Bisoprolol is generally known as a selective beta-1 adrenergic antagonist. It lowers blood pressure by reducing heart rate, cardiac output and renin release.

This gives a plausible theoretical link to hypertensive kidney disease, since dampening the renin-angiotensin axis could help blood pressure control. However, the link is theoretical only. Malignant hypertension with kidney involvement usually requires rapid parenteral treatment and therapy aimed at the renin-angiotensin system or vasodilators. Bisoprolol is not a recognised therapy for this condition. The high score is a model prediction and has not been tested in any study supplied for this report.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available.

---

## Canada Market Information

At least 20 valid single-ingredient licences were found, and the list may be partial. Main examples:

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02256134 | APO-BISOPROLOL | BISOPROLOL FUMARATE | Marketed |
| 02256177 | APO-BISOPROLOL | BISOPROLOL FUMARATE | Marketed |
| 02267470 | TEVA-BISOPROLOL | BISOPROLOL FUMARATE | Marketed |
| 02267489 | TEVA-BISOPROLOL | BISOPROLOL FUMARATE | Marketed |
| 02306999 | PRO-BISOPROLOL - 5 | BISOPROLOL FUMARATE | Marketed |
| 02307006 | PRO-BISOPROLOL - 10 | BISOPROLOL FUMARATE | Marketed |
| 02391589 | BISOPROLOL | BISOPROLOL FUMARATE | Marketed |
| 02391597 | BISOPROLOL | BISOPROLOL FUMARATE | Marketed |
| 02465612 | MINT-BISOPROLOL | BISOPROLOL FUMARATE | Marketed |
| 02465620 | MINT-BISOPROLOL | BISOPROLOL FUMARATE | Marketed |
| 02494035 | SANDOZ BISOPROLOL TABLETS | BISOPROLOL FUMARATE | Marketed |
| 02494043 | SANDOZ BISOPROLOL TABLETS | BISOPROLOL FUMARATE | Marketed |
| 02495570 | BISOPROLOL TABLETS | BISOPROLOL FUMARATE | Marketed |
| 02518791 | JAMP BISOPROLOL | BISOPROLOL FUMARATE | Marketed |
| 02518805 | JAMP BISOPROLOL | BISOPROLOL FUMARATE | Marketed |
| 02521156 | AG-BISOPROLOL | BISOPROLOL FUMARATE | Marketed |
| 02541394 | PRZ-BISOPROLOL | BISOPROLOL FUMARATE | Marketed |
| 02541408 | PRZ-BISOPROLOL | BISOPROLOL FUMARATE | Marketed |
| 02544245 | SANDOZ BISOPROLOL TABLETS | BISOPROLOL FUMARATE | Marketed |
| 02544253 | SANDOZ BISOPROLOL TABLETS | BISOPROLOL FUMARATE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

The data contain only part of the DINs for this ingredient; the list may be incomplete.

<!-- licenses:end -->

---

## Safety Considerations

Please refer to the package insert for safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by the model score. No trial or publication studies bisoprolol in malignant hypertensive renal disease, and this condition is normally managed with other treatment approaches.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from Health Canada
- Mechanism of action data (for example from DrugBank)
- Any clinical or preclinical study that directly examines bisoprolol in malignant hypertensive renal disease
- A documented biological rationale for use in this acute, severe setting

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism-of-action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: bisoprolol fumarate prescribing information, ANI Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6517d564-ea55-4084-a8ab-34fea548c24e) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

