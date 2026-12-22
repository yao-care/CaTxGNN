---
layout: default
title: Pentosan Polysulfate Sodium
parent: Model Prediction Only (L5)
nav_order: 851
evidence_level: L5
indication_count: 3
drugbank_id: DB00686
monitor_inn: "Pentosan polysulfate"
predicted_indications: ["primary release disorder of platelets", "Glanzmann thrombasthenia", "pseudo-von Willebrand disease"]
last_modified_at: 2026-12-22
description: "Pentosan Polysulfate Sodium: predicted new indication Primary release disorder of platelets (evidence level L5). In Canada: 1 DIN (1 marketed)"
---

# Pentosan Polysulfate Sodium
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

## Pentosan Polysulfate Sodium: Primary release disorder of platelets
{: .text-alpha }

## One-Sentence Summary

Pentosan polysulfate sodium is a semi-synthetic, heparin-like sulfated polysaccharide with weak anticoagulant and fibrinolytic activity.
The TxGNN model predicts it for **primary release disorder of platelets**, but this rests only on a model score, with **no clinical trials and no publications** supporting the direction.
Mechanistically the prediction looks implausible and may carry a bleeding-safety concern.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Primary release disorder of platelets |
| TxGNN Prediction Score | 0.9971 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for pentosan polysulfate sodium: "The mechanism of action of pentosan polysulfate sodium in interstitial cystitis is not known." ([DailyMed: Elmiron (pentosan polysulfate sodium) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f0ba651e-3d8a-11df-8fbe-119855d89593), label version 2024-09-18; accessed 2026-12-21.) From general pharmacology, pentosan polysulfate is a heparin-like sulfated polysaccharide with weak anticoagulant and fibrinolytic effects, and it can impair platelet function and cause bleeding.

A primary platelet release disorder is a defect in platelet function. Treating it with an agent that itself affects haemostasis has no clear biological rationale. The high score (0.9971) more likely reflects a statistical association in the model, possibly linked to the drug's haemostatic adverse effects, than a therapeutic benefit. Using an anticoagulant-like agent here could worsen bleeding risk.

The model also listed two other platelet or von Willebrand-related bleeding disorders with similarly high scores, and they raise the same concerns. The data compiled for this report contain no study supporting the main prediction.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02029448 | ELMIRON | PENTOSAN POLYSULFATE SODIUM | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

## Safety Considerations

Please refer to the package insert for safety information.

Note that, from general pharmacology, a heparin-like agent may increase bleeding risk, which is especially relevant in a patient population that already has impaired platelet function.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by a model score, with no trials or publications on this disease (evidence level L5). The proposed mechanism is biologically implausible and the safety direction is unfavorable.

**To proceed, the following is needed:**
- Any preclinical or clinical evidence that directly studies this drug in primary platelet release disorders
- Mechanism of action data and a mechanistic rationale for platelet-function correction
- Health Canada package insert warnings and contraindications for a formal safety review
- A bleeding-risk assessment specific to patients with platelet-function disorders

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Elmiron (pentosan polysulfate sodium) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f0ba651e-3d8a-11df-8fbe-119855d89593) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

