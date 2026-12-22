---
layout: default
title: Clidinium
parent: Model Prediction Only (L5)
nav_order: 205
drugbank_id: DB00771
evidence_level: L5
indication_count: 9
monitor_inn: "Clidinium"
predicted_indications: ["cauda equina syndrome", "obsolete neurogenic bladder (disease)", "gastroduodenitis", "myasthenia gravis with thymus hyperplasia", "myasthenia, limb-girdle, autoimmune", "neonatal myasthenia gravis", "autoimmune disease of peripheral nervous system", "disease of receptor activity", "large intestine disease"]
last_modified_at: 2026-11-24
description: "Clidinium: predicted new indication cauda equina syndrome (evidence level L5). In Canada: 1 DIN (1 marketed)"
---

# Clidinium
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **9** 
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

## Clidinium: quaternary antimuscarinic → cauda equina syndrome (cauda equina syndrome)
{: .text-alpha }

## One-Sentence Summary

Clidinium is a quaternary antimuscarinic (anticholinergic) drug, listed in the Health Canada Drug Product Database (DPD) under the brand LIBRAX.
The TxGNN model predicts it may be useful for **cauda equina syndrome** (score 0.9993), but there are **0 clinical trials** and **0 publications** that study this disease directly.
This is a model prediction only, and the anticholinergic action could worsen urinary retention, a common feature of the condition.

<!-- review:begin ca-lic-20261201s-clidinium-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Clidinium is a quaternary antimuscarinic (anticholinergic) drug, marketed in Canada under the brand LIBRAX." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-clidinium-1 -->

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | cauda equina syndrome (cauda equina syndrome) |
| TxGNN Prediction Score | 0.9993 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of clidinium as: Muscarinic acetylcholine receptor M3 antagonist; Muscarinic acetylcholine receptor M1 antagonist ([ChEMBL CHEMBL1200950 (clidinium bromide): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200950), CC BY-SA 3.0; accessed 2026-12-01.) Clidinium is known as a quaternary antimuscarinic, which blocks muscarinic receptors and reduces smooth-muscle contraction and secretions.

A theoretical link to cauda equina syndrome would run through reduced detrusor overactivity in bladder dysfunction that follows nerve-root involvement. This link is speculative. The condition commonly involves urinary retention, and an anticholinergic could make that worse, so the prediction may be unsafe rather than helpful.

The score is high, but a score alone is not clinical evidence. No trial or publication supports this use.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available.

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00115630 | LIBRAX | CHLORDIAZEPOXIDE HYDROCHLORIDE; CLIDINIUM BROMIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

## Safety Considerations

- **Conditions flagged as possible contraindications in the data compiled for this report** (these are database relations, not label text): hypertension, gastric ulcer, anxiety and neurotic disorders, porphyria, kidney disease, liver disease, gallbladder disease, psychotic disorders, benign prostatic hyperplasia, coronary artery disease, sleep apnea syndromes, angle-closure glaucoma, myasthenia gravis and other neuromuscular junction diseases, and lung disease.
- **Drug Interactions**: 100 interactions were found. Examples at moderate level include:
  - Opioids: fentanyl, alfentanil, codeine, dihydrocodeine, hydrocodone, tramadol
  - Other anticholinergic or antimuscarinic agents: aclidinium, hyoscyamine, amitriptyline, amantadine
  - Other agents: ethanol, loperamide, botulinum toxin type A, phenylephrine, acebutolol, acetylcholine, acrivastine, phenyltoloxamine
- Minor-level examples: acetaminophen, hydrochlorothiazide.

Package insert warnings and contraindications were not available. Please refer to the package insert for full safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a model score only. No trial or publication addresses cauda equina syndrome, so the evidence level is L5. The anticholinergic effect may worsen urinary retention, which raises a safety concern.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications
- Mechanism-of-action data
- A safety assessment of anticholinergic effects on bladder emptying in nerve-root compression
- Any clinical or case-level evidence in this condition before further evaluation

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | „Clidinium is a quaternary antimuscarinic (anticholinergic) drug, marketed in Canada under…“ → „Clidinium is a quaternary antimuscarinic (anticholinergic) drug, listed in the Health Can…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-01 | "Detailed mechanism-of-action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1200950 (clidinium bromide): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200950) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

