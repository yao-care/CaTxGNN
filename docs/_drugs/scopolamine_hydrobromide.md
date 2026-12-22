---
layout: default
title: Scopolamine Hydrobromide
parent: Model Prediction Only (L5)
nav_order: 995
evidence_level: L5
indication_count: 6
drugbank_id: DB00747
monitor_inn: "Scopolamine"
predicted_indications: ["cauda equina syndrome", "obsolete neurogenic bladder (disease)", "papillary conjunctivitis", "atopic conjunctivitis", "rosacea conjunctivitis", "vernal conjunctivitis"]
last_modified_at: 2026-12-22
description: "Scopolamine Hydrobromide: predicted new indication Cauda equina syndrome (evidence level L5). In Canada: 2 DINs (2 marketed)"
---

# Scopolamine Hydrobromide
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

## Scopolamine Hydrobromide: Cauda equina syndrome
{: .text-alpha }

## One-Sentence Summary

Scopolamine hydrobromide is a non-selective muscarinic antagonist (anticholinergic) that is currently authorised in Canada as an injection.
The TxGNN model predicts it may be relevant for **cauda equina syndrome**, with a prediction score of **0.9999**.
However, **no clinical trials and no publications** were found for this prediction, so it rests on the model output alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Cauda equina syndrome |
| TxGNN Prediction Score | 0.9999 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for scopolamine hydrobromide: "Scopolamine, a belladonna alkaloid, is an anticholinergic. Scopolamine acts: i) as a competitive inhibitor at postganglionic muscarinic receptor sites of the parasympathetic nervous system, and ii) on smooth muscles that respond to acetylcholine but lack cholinergic innervation." ([DailyMed: Transderm Scop (scopolamine) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b877a694-a1d0-4280-937a-a06820b12a88), label version 2025-06-10; accessed 2026-12-21.) Scopolamine is generally understood as a non-selective muscarinic antagonist, meaning it blocks acetylcholine signalling in smooth muscle, glands and the central nervous system.

A theoretical link to cauda equina syndrome would be reduced bladder detrusor activity, which might ease urinary symptoms. However, cauda equina syndrome is a surgical emergency caused by compression of the nerve roots at the base of the spine. An anticholinergic would not treat that underlying cause and could worsen urinary retention, which is already a feature of the condition.

The high prediction score (0.9999) is a computational output only. It should not be read as evidence of clinical benefit.

Other lower-ranked model predictions in the data, such as obsolete neurogenic bladder, papillary conjunctivitis, atopic conjunctivitis, rosacea conjunctivitis and vernal conjunctivitis, also have no supporting trials or literature, and their mechanistic links are weak. They are not assessed further here.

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
| 02242810 | SCOPOLAMINE HYDROBROMIDE INJECTION | SCOPOLAMINE HYDROBROMIDE | Marketed |
| 02242811 | SCOPOLAMINE HYDROBROMIDE INJECTION | SCOPOLAMINE HYDROBROMIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

Both licences are valid single-ingredient products.

---

## Safety Considerations

Please refer to the package insert for safety information.

Scopolamine is a centrally penetrant anticholinergic, and effects such as sedation and cognitive impairment are generally expected with this drug class. In the setting of cauda equina syndrome, worsening urinary retention is a particular concern.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by a model score. There are no clinical trials or publications for cauda equina syndrome, and the mechanism argues against benefit, since an anticholinergic does not address nerve root compression and may aggravate urinary retention.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications
- Mechanism of action data (for example from DrugBank)
- Any clinical or preclinical studies directly addressing cauda equina syndrome
- An expert clinical review of whether anticholinergic effects on bladder function would be harmful in this condition

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Transderm Scop (scopolamine) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b877a694-a1d0-4280-937a-a06820b12a88) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

