---
layout: default
title: Alfacalcidol
parent: Model Prediction Only (L5)
nav_order: 31
evidence_level: L5
indication_count: 3
monitor_inn: "ALFACALCIDOL"
predicted_indications: ["craniofacial conodysplasia", "acromesomelic dysplasia, Campailla Martinelli type", "renal tubular acidosis"]
last_modified_at: 2026-11-24
description: "Alfacalcidol: predicted new indication Craniofacial conodysplasia (evidence level L5). Approved use: Hyperparathyroidism, osteitis fibrosa, hypoparathyroidism…"
---

# Alfacalcidol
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

## Alfacalcidol: From Hyperparathyroidism and Related Bone-Mineral Disorders to Craniofacial Conodysplasia
{: .text-alpha }

## One-Sentence Summary

Alfacalcidol is an active vitamin D analog.
The TxGNN model predicts it may be effective for **craniofacial conodysplasia**, an ultra-rare skeletal dysplasia.
This prediction rests on the model alone, with **0 clinical trials** and **0 publications** supporting it.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Hyperparathyroidism, osteitis fibrosa, hypoparathyroidism, renal osteodystrophy (relations recorded in the knowledge graph; no licence indication text is available) |
| Predicted New Indication | Craniofacial conodysplasia |
| TxGNN Prediction Score | 0.9955 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 6 of 6) |
| Number of DINs | 6 (marketed: 6) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of alfacalcidol as: Vitamin D receptor agonist ([ChEMBL CHEMBL1601669 (alfacalcidol): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1601669), CC BY-SA 3.0; accessed 2026-11-19.) Alfacalcidol is a pre-activated (1-alpha-hydroxylated) vitamin D analog. It is converted in the liver to calcitriol, the active form of vitamin D. It regulates calcium and phosphate balance and bone mineralization.

A link to a skeletal disorder such as craniofacial conodysplasia is biologically plausible, but it is speculative and unvalidated. No study in the data compiled for this report examines this disease. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

Two other model predictions were also reviewed, but neither changes this assessment. Acromesomelic dysplasia, Campailla Martinelli type, also has no supporting studies. Renal tubular acidosis has only case reports describing alfacalcidol used within regimens for osteomalacia caused by the condition. That evidence concerns a complication, not the acidification defect itself.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available.

---

## Canada Market Information

The DINs in the table below are single-ingredient products; the table shows the current status of each in the DPD. Dosage form and approved-indication text are not available in the data compiled for this report.

<!-- review:begin ca-lic-20261201s-alfacalcidol-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All 6 authorisations are valid single-ingredient products." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-alfacalcidol-1 -->

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00474517 | ONE-ALPHA | ALFACALCIDOL | Marketed |
| 00474525 | ONE-ALPHA | ALFACALCIDOL | Marketed |
| 02240329 | ONE-ALPHA | ALFACALCIDOL | Marketed |
| 02242502 | ONE-ALPHA | ALFACALCIDOL | Marketed |
| 02533316 | SANDOZ ALFACALCIDOL | ALFACALCIDOL | Marketed |
| 02533324 | SANDOZ ALFACALCIDOL | ALFACALCIDOL | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

## Safety Considerations

Please refer to the package insert for safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by the TxGNN model score, with no clinical trials, no publications and no validated mechanism for craniofacial conodysplasia. The evidence level is L5. Alfacalcidol is marketed in Canada, but the data compiled for this report contain no licence indication text or safety label data.

**To proceed, the following is needed:**
- Health Canada product monograph warnings, contraindications and approved indications, which are required before any safety screening
- Mechanism of action data for alfacalcidol
- A literature and registry search for any direct study of vitamin D analogs in craniofacial conodysplasia
- A mechanistic rationale linking vitamin D signalling to the pathology of this dysplasia
- If the renal tubular acidosis prediction is pursued, a separate evaluation of RTA-associated osteomalacia, with monitoring for hypercalciuria and nephrocalcinosis

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not currently available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1601669 (alfacalcidol): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1601669) |
| 2026-12-01 | „All 6 authorisations are valid single-ingredient products.“ → „The DINs in the table below are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

