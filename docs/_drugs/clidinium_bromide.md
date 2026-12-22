---
layout: default
title: Clidinium Bromide
parent: Model Prediction Only (L5)
nav_order: 229
evidence_level: L5
indication_count: 9
drugbank_id: DB00771
monitor_inn: "Clidinium"
predicted_indications: ["cauda equina syndrome", "obsolete neurogenic bladder (disease)", "gastroduodenitis", "myasthenia gravis with thymus hyperplasia", "myasthenia, limb-girdle, autoimmune", "neonatal myasthenia gravis", "autoimmune disease of peripheral nervous system", "disease of receptor activity", "large intestine disease"]
last_modified_at: 2026-12-22
description: "Clidinium Bromide: predicted new indication Cauda equina syndrome (evidence level L5). In Canada: 1 DIN (1 marketed)"
---

# Clidinium Bromide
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

## Clidinium Bromide: Cauda equina syndrome
{: .text-alpha }

## One-Sentence Summary

Clidinium bromide is a quaternary antimuscarinic (anticholinergic) agent that, in the data compiled for this report, appears only within a combination product on the Canadian market.
The TxGNN model predicts it may be relevant to **cauda equina syndrome**, but **no clinical trials and no publications** directly study this disease, so this is a model prediction only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Cauda equina syndrome |
| TxGNN Prediction Score | 0.9993 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of clidinium bromide as: Muscarinic acetylcholine receptor M3 antagonist; Muscarinic acetylcholine receptor M1 antagonist ([ChEMBL CHEMBL1200950 (clidinium bromide): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200950), CC BY-SA 3.0; accessed 2026-12-21.) Based on its drug class, clidinium is a quaternary antimuscarinic: it blocks muscarinic receptors on smooth muscle, and its quaternary structure limits penetration into the central nervous system.

Cauda equina syndrome results from compression of the lower spinal nerve roots and often causes bladder and bowel dysfunction. A theoretical link is symptomatic: reducing detrusor and gut smooth muscle activity could ease neurogenic bladder or bowel symptoms. It would not treat the underlying nerve compression, which requires urgent decompression.

This link is theoretical. No clinical trials or literature support the use of clidinium in this condition, and the score alone does not demonstrate efficacy.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for cauda equina syndrome.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00115630 | LIBRAX | CHLORDIAZEPOXIDE HYDROCHLORIDE; CLIDINIUM BROMIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

This is a combination product; its licence does not describe how clidinium alone is approved or marketed. The product's dosage form and indication text are not recorded in the local data.

## Safety Considerations

Please refer to the package insert for safety information. No drug interaction records were found in the data compiled for this report.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on the model score alone. No clinical trial or publication studies clidinium in cauda equina syndrome, and the plausible benefit is limited to symptom control, not treatment of the underlying nerve compression.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from Health Canada (currently missing and blocking safety screening)
- Mechanism of action data from DrugBank
- Any clinical or preclinical evidence of clidinium for neurogenic bladder or bowel symptoms in cauda equina syndrome
- Assessment of route and formulation compatibility, since clidinium is currently available only as part of a combination product

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism of action data is not available for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1200950 (clidinium bromide): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200950) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

