---
layout: default
title: Indacaterol
parent: Model Prediction Only (L5)
nav_order: 477
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Indacaterol: predicted new indication Nephrogenic syndrome of inappropriate antidiuresis (evidence level L5). Approved use: Obstructive airway disease"
monitor_inn: "INDACATEROL"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis", "headache disorder", "trigeminal autonomic cephalalgia", "paratenonitis", "calcific tendinitis", "hypertrichosis (disease)", "bronchial disease", "myositis", "anaphylaxis", "Ambras type hypertrichosis universalis congenita"]
---

# Indacaterol
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **10** 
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

## Indacaterol: From Obstructive Airway Disease (COPD/Asthma) to Nephrogenic Syndrome of Inappropriate Antidiuresis
{: .text-alpha }

## One-Sentence Summary

Indacaterol is an inhaled, once-daily, ultra-long-acting beta2-agonist (ultra-LABA), used as a bronchodilator for obstructive airway disease.
The TxGNN model predicts it may be effective for **nephrogenic syndrome of inappropriate antidiuresis (NSIAD)** with a very high score,
but **no clinical trials and no publications** support this prediction, so it remains a model output only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Obstructive airway disease (COPD and asthma, based on the published literature; the Health Canada licence records compiled for this report contain no indication text) |
| Predicted New Indication | Nephrogenic syndrome of inappropriate antidiuresis |
| TxGNN Prediction Score | 0.9954 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 5 of 5) |
| Number of DINs | 5 (marketed: 5) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Indacaterol is a beta2-adrenergic agonist. It relaxes bronchial smooth muscle by activating beta2-receptors and raising intracellular cAMP. This description relies on the drug class and the published literature. ChEMBL (EMBL-EBI) records the mechanism of action of indacaterol as: Beta-2 adrenergic receptor agonist ([ChEMBL CHEMBL1789842 (indacaterol maleate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1789842), CC BY-SA 3.0; accessed 2026-12-01.)

NSIAD is caused by gain-of-function variants in the vasopressin V2 receptor (AVPR2), which also signals through cAMP. This shared second messenger is the only visible link the model may be picking up on. It is not a therapeutic rationale: boosting cAMP signaling would, in theory, increase rather than reduce water-retention signaling. The very high score is therefore not supported by any mechanistic or clinical evidence. It comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

## Clinical Trial Evidence

Currently no related clinical trials registered for this predicted indication.

## Literature Evidence

Currently no related literature available for this predicted indication.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02418282 | ULTIBRO BREEZHALER | GLYCOPYRRONIUM (GLYCOPYRRONIUM BROMIDE); INDACATEROL (INDACATEROL MALEATE) | Marketed |
| 02498685 | ATECTURA BREEZHALER | INDACATEROL (INDACATEROL ACETATE); MOMETASONE FUROATE | Marketed |
| 02498693 | ATECTURA BREEZHALER | INDACATEROL (INDACATEROL ACETATE); MOMETASONE FUROATE | Marketed |
| 02498707 | ATECTURA BREEZHALER | INDACATEROL (INDACATEROL ACETATE); MOMETASONE FUROATE | Marketed |
| 02501244 | ENERZAIR BREEZHALER | GLYCOPYRRONIUM (GLYCOPYRRONIUM BROMIDE); INDACATEROL (INDACATEROL ACETATE); MOMETASONE FUROATE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The table above lists each DIN with its current status in the DPD. Dosage form, manufacturer and approved indication text were not available in the records compiled for this report.

<!-- review:begin ca-lic-20261201s-indacaterol-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All five authorisations are currently valid, and none are cancelled." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-indacaterol-1 -->

## Safety Considerations

- **Disease associations from the knowledge graph** (these come from model-derived drug-disease contraindication links, not from label text): hypertension and hypertensive disorder, long QT syndrome (including familial), sudden cardiac arrest, heart conduction disease, coronary artery disease, epilepsy, hyperglycaemia, diabetes mellitus, diabetic ketoacidosis, potassium deficiency, and thyrotoxicosis, hyperthyroidism and Graves disease.
- **Drug interactions:** 100 interactions were identified. The ones reviewed include:
  - *Moderate:* epinephrine, isometheptene, clarithromycin, famotidine, and several antidiabetic agents (metformin, pioglitazone, acarbose, alogliptin, albiglutide, saxagliptin, canagliflozin, dapagliflozin, chlorpropamide).
  - *Minor:* corticosteroids (hydrocortisone, dexamethasone, triamcinolone, beclomethasone, betamethasone, budesonide) and aprepitant.

For label-based warnings and contraindications, please refer to the package insert.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a model score alone, with no trials or publications. The mechanistic link is unfavourable, because beta2-agonism acting through cAMP could in theory worsen the cAMP-driven water retention in NSIAD. The same applies to the other nine top-ranked predictions: none has clinical evidence. One of them, bronchial disease (rank 7), has substantial Phase 3 support, but it largely restates the drug's existing marketed use rather than representing new repurposing.

**To proceed, the following is needed:**
- A plausible pharmacological rationale, for example preclinical work in AVPR2 gain-of-function models.
- Any clinical or case-level evidence in NSIAD.
- The Health Canada package insert, to complete the label-based warnings and contraindications.
- A safety assessment for the cardiovascular, metabolic and electrolyte risks noted above, especially in the population affected by NSIAD.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | „All five authorisations are currently valid, and none are cancelled.“ → „The table above lists each DIN with its current status in the DPD.“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-01 | "Detailed mechanism-of-action data were not available in the drug database records compiled for this report, so this description relies on the drug class and the published literature" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1789842 (indacaterol maleate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1789842) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

