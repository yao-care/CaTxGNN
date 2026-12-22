---
layout: default
title: Verapamil Hydrochloride
parent: Model Prediction Only (L5)
nav_order: 1154
evidence_level: L5
indication_count: 6
drugbank_id: DB00661
monitor_inn: "Verapamil"
predicted_indications: ["obsolete bundle branch block", "malignant hypertensive renal disease", "pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "Braddock syndrome", "periodic paralysis with transient compartment-like syndrome"]
last_modified_at: 2026-12-22
description: "Verapamil Hydrochloride: predicted new indication Obsolete bundle branch block (evidence level L5). In Canada: 5 DINs (5 marketed)"
---

# Verapamil Hydrochloride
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

## Verapamil Hydrochloride: Obsolete bundle branch block
{: .text-alpha }

## One-Sentence Summary

Verapamil hydrochloride is a calcium channel blocker (class IV antiarrhythmic) that is marketed in Canada in several single-ingredient products.
The TxGNN model predicts it may be relevant to **obsolete bundle branch block**, with a prediction score of 0.9962.
However, **no clinical trials and no publications** directly support this prediction, so it remains a computational prediction only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Obsolete bundle branch block |
| TxGNN Prediction Score | 0.9962 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 5 of 5) |
| Number of DINs | 5 (marketed: 5) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for verapamil hydrochloride: "Essential hypertension: Verapamil exerts antihypertensive effects by decreasing systemic vascular resistance, usually without orthostatic decreases in blood pressure or reflex tachycardia; bradycardia (rate less than 50 beats/min) is uncommon (1.4%). During isometric or dynamic exercise, verapamil hydrochloride does not alter systolic cardiac function in patients with normal ventricular function." ([DailyMed: verapamil hydrochloride prescribing information, Preferred Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=af1249b0-e889-4f02-bdc2-54862de0545e), label version 2026-10-30; accessed 2026-12-21.) Based on general pharmacology, verapamil blocks L-type calcium channels and slows conduction through the atrioventricular (AV) node, which is why it is classed as a class IV antiarrhythmic.

That makes a link to cardiac conduction disorders conceivable. In practice, however, the effect points the wrong way: slowing conduction is generally unfavourable in bundle branch block, where conduction is already impaired. In addition, the disease term "obsolete bundle branch block" is flagged as obsolete, which suggests a nomenclature or ontology artefact rather than a distinct clinical condition.

The high score (0.9962) is therefore a computational output only. It should not be read as evidence that verapamil would help this condition.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00782483 | AA-VERAP | VERAPAMIL HYDROCHLORIDE | Marketed |
| 00782491 | AA-VERAP | VERAPAMIL HYDROCHLORIDE | Marketed |
| 01907123 | ISOPTIN SR | VERAPAMIL HYDROCHLORIDE | Marketed |
| 02166739 | VERAPAMIL HYDROCHLORIDE INJECTION USP | VERAPAMIL HYDROCHLORIDE | Marketed |
| 02210347 | MYLAN-VERAPAMIL SR | VERAPAMIL HYDROCHLORIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

## Safety Considerations

Please refer to the package insert for safety information. Note that verapamil slows AV nodal conduction, which is a relevant concern in any conduction disorder.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a model score. There are no trials or publications for this disease, the disease term is obsolete, and verapamil's conduction-slowing effect is generally unfavourable in bundle branch block.

**To proceed, the following is needed:**
- Clarification of whether the "obsolete bundle branch block" term maps to a current, clinically defined condition
- Mechanism of action data and an assessment of whether the pharmacology supports benefit rather than harm
- Any clinical or observational studies directly addressing verapamil in this condition
- Package insert warnings and contraindications from Health Canada for safety screening

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: verapamil hydrochloride prescribing information, Preferred Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=af1249b0-e889-4f02-bdc2-54862de0545e) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

