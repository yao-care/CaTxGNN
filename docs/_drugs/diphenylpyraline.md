---
layout: default
title: Diphenylpyraline
parent: Model Prediction Only (L5)
nav_order: 290
drugbank_id: DB01146
evidence_level: L5
indication_count: 1
monitor_inn: "Diphenylpyraline"
predicted_indications: ["nasal cavity disease"]
last_modified_at: 2026-12-01
description: "Diphenylpyraline: predicted new indication Nasal cavity disease (evidence level L5). Approved use: Allergic rhinitis"
---

# Diphenylpyraline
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

## Diphenylpyraline: From Allergic Rhinitis to Nasal Cavity Disease
{: .text-alpha }

## One-Sentence Summary

Diphenylpyraline is a first-generation antihistamine.
The TxGNN model predicts it may be effective for **nasal cavity disease**, but there are currently **0 clinical trials** and **0 publications** supporting this prediction. The prediction is based on the model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Allergic rhinitis (relation recorded in the knowledge graph; the Canadian licence records contain no indication text) |
| Predicted New Indication | Nasal cavity disease |
| TxGNN Prediction Score | 0.9915 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Number of approvals | 2 (marketed: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of diphenylpyraline as: Histamine H1 receptor antagonist ([ChEMBL CHEMBL1564 (diphenylpyraline hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1564), CC BY-SA 3.0; accessed 2026-12-01.) Based on known information, diphenylpyraline belongs to the first-generation H1-antihistamine class. These drugs block histamine H1 receptors and have anticholinergic effects that can reduce nasal secretions. This class pharmacology has not been verified from the data compiled for this report.

Allergic rhinitis, vasomotor rhinitis, pharyngitis and the common cold are mostly nasal or upper airway conditions. "Nasal cavity disease" is a broad parent category. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. It does not point to a new indication or a distinct disease subtype.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00299561 | CREO-RECTAL ADULTES/ADULTS | CAMPHOR; DIPHENYLPYRALINE HYDROCHLORIDE; GUAIACOL CARBONATE | Marketed |
| 00299596 | CREO-RECTAL ENFANTS/CHILDREN | CAMPHOR; DIPHENYLPYRALINE HYDROCHLORIDE; GUAIACOL CARBONATE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The table above lists each DIN with its current status in the DPD. The product names suggest a rectal route, which may not suit nasal indications. The compiled data does not confirm the route, and route compatibility has not been assessed.

<!-- review:begin ca-lic-20261106-diphenylpyraline-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Both licences are valid and for single-ingredient products." Removed: it described the products as single-ingredient or combination products in a way that did not match the Health Canada DPD data (the Health Canada Drug Product Database as of 2026-11-06). Revised 2026-11-24: the number of DINs and any reference to the earlier licence table, which showed only some of the DINs, were removed from the corrected sentence; the Quick Overview and the table under Canada Market Information show the current number and status of DINs. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261106-diphenylpyraline-1 -->

## Safety Considerations

- **Conditions recorded as contraindications in the knowledge graph** (these come from graph relations, not label text): hypertensive disorder, hypertension, peptic ulcer disease, benign prostatic hyperplasia, ocular hypertension, angle-closure glaucoma, closed-angle glaucoma, hyperthyroidism, Graves disease, thyrotoxicosis, bladder neck obstruction.
- **Drug Interactions**: The interaction query returned no records.

Please refer to the package insert for label warnings and contraindications, as these were not available in the compiled data.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by the model score. No trials or publications address this disease, so the evidence level is L5. "Nasal cavity disease" is a broad category that overlaps with conditions already recorded for the drug, so it is not a clearly new indication.

**To proceed, the following is needed:**
- Health Canada package insert warnings, contraindications and approved indication text (a blocking gap for safety screening)
- Mechanism of action data
- A more specific disease target than the broad "nasal cavity disease" category
- Confirmation of the dosage forms and routes of the marketed products, and their compatibility with nasal use
- Any clinical or literature evidence that directly studies the predicted disease

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "and for single-ingredient products"; revised 2026-11-24 to remove the DIN count and the reference to the earlier licence table | Corrected (revised 2026-11-24; earlier version kept in the record) | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-01 | "Detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1564 (diphenylpyraline hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1564) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

