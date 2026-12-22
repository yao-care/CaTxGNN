---
layout: default
title: Ibutilide Fumarate
parent: Model Prediction Only (L5)
nav_order: 545
evidence_level: L5
indication_count: 2
drugbank_id: DB00308
monitor_inn: "Ibutilide"
predicted_indications: ["rheumatoid arthritis", "nephrogenic syndrome of inappropriate antidiuresis"]
last_modified_at: 2026-12-22
description: "Ibutilide Fumarate: predicted new indication Rheumatoid arthritis (evidence level L5). In Canada: 1 DIN (1 marketed)"
---

# Ibutilide Fumarate
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **2** 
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

## Ibutilide Fumarate: Rheumatoid arthritis
{: .text-alpha }

## One-Sentence Summary

Ibutilide fumarate is an intravenous class III antiarrhythmic drug. The TxGNN model predicts it may be effective for **rheumatoid arthritis**, but **no clinical trials and no publications** were found to support this direction, so it is a computational prediction only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Rheumatoid arthritis |
| TxGNN Prediction Score | 0.9931 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for ibutilide fumarate: "CORVERT Injection prolongs action potential duration in isolated adult cardiac myocytes and increases both atrial and ventricular refractoriness in vivo, ie, class III electrophysiologic effects. Voltage clamp studies indicate that CORVERT, at nanomolar concentrations, delays repolarization by activation of a slow, inward current (predominantly sodium), rather than by blocking outward potassium currents, which is the mechanism by which most other class III antiarrhythmics act." ([DailyMed: Corvert (ibutilide fumarate) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2428969a-7431-4e94-9503-ad5c680e2ea4), label version 2024-01-25; accessed 2026-12-21.) Based on general pharmacology, ibutilide prolongs cardiac repolarization by blocking the delayed rectifier potassium current (IKr) and activating a slow inward sodium current.

No established link between this mechanism and the inflammatory or autoimmune pathways of rheumatoid arthritis is evident. Any connection would be speculative, for example through ion-channel effects on immune cells, and would need dedicated mechanistic validation. Because the mechanism data are missing, the predicted link cannot be cross-checked against curated sources.

The high TxGNN score (0.9931) is a computational output only. In addition, ibutilide's pro-arrhythmic risk (QT prolongation, torsades de pointes) and its intravenous, in-hospital use make it a poor fit for a chronic autoimmune condition.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02242470 | CORVERT | IBUTILIDE FUMARATE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

## Safety Considerations

Please refer to the package insert for safety information. No drug interaction records were found in the data compiled for this report.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a model score, with no clinical, literature, or mechanistic support. Ibutilide's proarrhythmic safety profile and intravenous-only use further weaken the case for a chronic autoimmune indication.

**To proceed, the following is needed:**
- Obtain the Health Canada package insert and review warnings and contraindications
- Obtain curated mechanism of action data
- Preclinical or mechanistic evidence linking IKr or ion-channel effects to rheumatoid arthritis pathways
- A benefit-risk assessment that addresses QT prolongation and torsades de pointes in a chronic-use setting

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Corvert (ibutilide fumarate) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2428969a-7431-4e94-9503-ad5c680e2ea4) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

