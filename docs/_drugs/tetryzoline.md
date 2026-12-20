---
layout: default
title: Tetryzoline
parent: Model Prediction Only (L5)
nav_order: 904
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-15
monitor_inn: "Tetryzoline"
predicted_indications: ["nasal cavity disease"]
description: "Tetryzoline: predicted new indication Nasal cavity disease (evidence level L5). In Canada: 10 DINs (9 marketed)"
---

# Tetryzoline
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

## Tetryzoline: Nasal cavity disease
{: .text-alpha }

## One-Sentence Summary

Tetryzoline is a topical vasoconstrictor. It is marketed in Canada in eye-drop products.
The TxGNN model predicts it may be effective for **nasal cavity disease**, with a very high score, but there are currently **0 clinical trials** and **0 publications** supporting this direction.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Nasal cavity disease |
| TxGNN Prediction Score | 0.9998 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 9 of 10; cancelled: 1) |
| Number of DINs | 10 (marketed: 9) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Currently, detailed mechanism of action data is not available. Based on known information, tetryzoline belongs to the imidazoline class of alpha-adrenergic agonists and works as a topical vasoconstrictor. It narrows blood vessels in the mucosa, which reduces redness, swelling and congestion.

That effect fits conditions of the nasal cavity, such as rhinitis and nasal congestion. The score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. It may be an extension of an existing indication rather than a truly new repurposing opportunity.

This mechanistic link is inferred from the drug class, not from evidence supplied for this report. The high TxGNN score is a computational prediction only.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

The table below lists each DIN with its current status in the DPD. Dosage form and approved indication text are not available in the data compiled for this report.

<!-- review:begin ca-lic-20261106-tetryzoline-1 -->

> **Review correction (2026-11-24)**: Originally stated: "All 10 licences are valid single-ingredient products." Removed: it described the products as single-ingredient or combination products in a way that did not match the Health Canada DPD data (the Health Canada Drug Product Database as of 2026-11-06). Revised 2026-11-24: the number of DINs and any reference to the earlier licence table, which showed only some of the DINs, were removed from the corrected sentence; the Quick Overview and the table under Canada Market Information show the current number and status of DINs. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261106-tetryzoline-1 -->

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 01942425 | VISINE ORIGINAL | TETRAHYDROZOLINE HYDROCHLORIDE | Marketed |
| 02273446 | ORIGINAL EYE DROPS | TETRAHYDROZOLINE HYDROCHLORIDE | Marketed |
| 02290596 | ALLERGY EYE DROPS | TETRAHYDROZOLINE HYDROCHLORIDE; ZINC SULFATE | Marketed |
| 02301687 | CLEAR EYES TRIPLE ACTION RELIEF | POLYVINYL ALCOHOL; POVIDONE; TETRAHYDROZOLINE HYDROCHLORIDE | Marketed |
| 02338602 | VISINE MULTI-SYMPTOM | TETRAHYDROZOLINE HYDROCHLORIDE; ZINC SULFATE | Marketed |
| 02344319 | ADVANCED RELIEF EYE DROPS | DEXTRAN 70; POLYETHYLENE GLYCOL 400; POVIDONE; TETRAHYDROZOLINE HYDROCHLORIDE | Marketed |
| 02448955 | 8-SYMPTOM RELIEF | TETRAHYDROZOLINE HYDROCHLORIDE; ZINC SULFATE | Marketed |
| 02518201 | RED EYE TRIPLE ACTION | POLYETHYLENE GLYCOL 400; TETRAHYDROZOLINE HYDROCHLORIDE | Marketed |
| 02518228 | RED EYE WORKPLACE | POLYETHYLENE GLYCOL 400; TETRAHYDROZOLINE HYDROCHLORIDE | Marketed |
| 02144093 | VISINE FOR ALLERGY 3 SYMPTOM RELIEF | TETRAHYDROZOLINE HYDROCHLORIDE; ZINC SULFATE | Cancelled post market |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The product names suggest the Canadian products are ophthalmic (eye-drop) formulations. A nasal or pharyngeal use would therefore likely need a different route of administration, and route compatibility has not yet been assessed.

## Safety Considerations

- **Knowledge-graph contraindication signals** (not label text): diabetes mellitus, diabetic ketoacidosis, cardiovascular disease, heart disease, hyperthyroidism, Graves disease, thyrotoxicosis. These are consistent with the systemic effects of alpha-adrenergic agonists, but they should be confirmed against the official product labelling.
- **Drug interactions**: No interaction records were found.

For full warnings and contraindications, please refer to the package insert.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a model score and a drug-class argument, with no clinical trials or publications behind it (Evidence Level L5). The package insert safety information is missing, which blocks safety screening. The Canadian products are eye drops, so route compatibility with a nasal or throat use is unresolved.

**To proceed, the following is needed:**
- Download and review the Health Canada package insert for warnings and contraindications
- Obtain mechanism of action data (for example from DrugBank)
- Confirm approved indications and dosage forms for the Canadian licences
- Assess route compatibility (ophthalmic vs. nasal or oropharyngeal use)
- Search for clinical and literature evidence of tetryzoline in nasal congestion or rhinitis
- Clarify whether the predicted indications are genuinely new or already covered by existing nasal or cold-symptom uses

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "single-ingredient"; revised 2026-11-24 to remove the DIN count and the reference to the earlier licence table | Corrected (revised 2026-11-24; earlier version kept in the record) | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

