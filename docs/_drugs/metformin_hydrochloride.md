---
layout: default
title: Metformin Hydrochloride
parent: Model Prediction Only (L5)
nav_order: 705
evidence_level: L5
indication_count: 5
drugbank_id: DB00331
monitor_inn: "Metformin"
predicted_indications: ["focal stiff limb syndrome", "classic stiff person syndrome", "opsismodysplasia", "thiamine-responsive dysfunction syndrome", "drug-induced localized lipodystrophy"]
last_modified_at: 2026-12-22
description: "Metformin Hydrochloride: predicted new indication Focal stiff limb syndrome (evidence level L5). In Canada: at least 20 DINs"
---

# Metformin Hydrochloride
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

## Metformin Hydrochloride: Focal stiff limb syndrome
{: .text-alpha }

## One-Sentence Summary

Metformin hydrochloride is a biguanide-class drug with many single-ingredient licences in Canada.
The TxGNN model predicts it may be related to **局部僵硬肢體症候群 (focal stiff limb syndrome)**, with a score of **0.9945**.
Currently there are **no clinical trials** and **no publications** in the data compiled for this report supporting this direction, so the prediction rests on the computational model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Focal stiff limb syndrome |
| TxGNN Prediction Score | 0.9945 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs on record: at least 18; dormant: 1; cancelled: 1) |
| Number of DINs | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for metformin hydrochloride: "Metformin is an antihyperglycemic agent which improves glucose tolerance in patients with type 2 diabetes mellitus, lowering both basal and postprandial plasma glucose. Metformin decreases hepatic glucose production, decreases intestinal absorption of glucose, and improves insulin sensitivity by increasing peripheral glucose uptake and utilization." ([DailyMed: Metformin Hydrochloride Extended Release (metformin hydrochloride) prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=14f3091c-f243-4364-b433-727c7d4ef8d5), label version 2026-07-07; accessed 2026-12-21.) Metformin is generally known to activate AMPK, inhibit mitochondrial complex I and reduce hepatic gluconeogenesis, but these actions have no recognised connection to focal stiff limb syndrome, which is thought to be an autoimmune disorder of central GABAergic inhibition (for example anti-GAD65 or anti-amphiphysin antibodies).

No mechanistic link is established. The same score (0.9945) is shared with classic stiff person syndrome, which suggests the prediction reflects a shared disease-node association in the model rather than an independent signal. Any speculative link, such as immunomodulatory AMPK/mTOR effects, is unsupported by evidence compiled here. The prediction should therefore be treated as a hypothesis only.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

The licence records carry no dosage form or indication text. Up to 5 main authorisations are listed.

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02099233 | GLUCOPHAGE | METFORMIN HYDROCHLORIDE | Marketed |
| 02239081 | RIVA-METFORMIN | METFORMIN HYDROCHLORIDE | Marketed |
| 02242783 | RIVA-METFORMIN | METFORMIN HYDROCHLORIDE | Marketed |
| 02246821 | SANDOZ METFORMIN FC | METFORMIN HYDROCHLORIDE | Marketed |
| 02257734 | TEVA-METFORMIN | METFORMIN HYDROCHLORIDE | Marketed |
| 02268493 | GLUMETZA | METFORMIN HYDROCHLORIDE | Marketed |
| 02305062 | APO-METFORMIN ER | METFORMIN HYDROCHLORIDE | Marketed |
| 02385341 | METFORMIN FC | METFORMIN HYDROCHLORIDE | Marketed |
| 02385368 | METFORMIN FC | METFORMIN HYDROCHLORIDE | Marketed |
| 02494418 | AG-METFORMIN | METFORMIN HYDROCHLORIDE | Marketed |
| 02514486 | METFORMIN TABLETS | METFORMIN HYDROCHLORIDE | Marketed |
| 02534673 | PRZ-METFORMIN | METFORMIN HYDROCHLORIDE | Marketed |
| 02536439 | NRA-METFORMIN | METFORMIN HYDROCHLORIDE | Marketed |
| 02547775 | M-METFORMIN | METFORMIN HYDROCHLORIDE | Marketed |
| 02550504 | MAR-METFORMIN XR | METFORMIN HYDROCHLORIDE | Marketed |
| 02550512 | MAR-METFORMIN XR | METFORMIN HYDROCHLORIDE | Marketed |
| 02552027 | TARO-METFORMIN XR | METFORMIN HYDROCHLORIDE | Marketed |
| 02558793 | METFORMIN ER | METFORMIN HYDROCHLORIDE | Marketed |
| 02520311 | PMSC-METFORMIN | METFORMIN HYDROCHLORIDE | Dormant |
| 02162849 | GLUCOPHAGE | METFORMIN HYDROCHLORIDE | Cancelled post market |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

The data contain only part of the DINs for this ingredient; the list may be incomplete.

<!-- licenses:end -->

## Safety Considerations

Please refer to the package insert for safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a model score, with no clinical trials, no publications and no established mechanistic link to focal stiff limb syndrome. Evidence is insufficient to advance.

**To proceed, the following is needed:**
- Mechanism of action data for metformin and a plausible biological link to the autoimmune GABAergic pathology of this condition
- Preclinical or clinical studies that directly address focal stiff limb syndrome
- Health Canada package insert warnings and contraindications, to complete safety screening
- Review of safety in this population, including lactic acidosis risk and comorbid autoimmune diabetes

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism of action data is not currently available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Metformin Hydrochloride Extended Release (metformin hydrochloride) prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=14f3091c-f243-4364-b433-727c7d4ef8d5) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

