---
layout: default
title: Labetalol Hydrochloride
parent: Model Prediction Only (L5)
nav_order: 615
evidence_level: L5
indication_count: 3
drugbank_id: DB00598
monitor_inn: "Labetalol"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism"]
last_modified_at: 2026-12-22
description: "Labetalol Hydrochloride: predicted new indication Malignant hypertensive renal disease (evidence level L5). In Canada: 11 DINs (10 marketed)"
---

# Labetalol Hydrochloride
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

## Labetalol Hydrochloride: Malignant hypertensive renal disease
{: .text-alpha }

## One-Sentence Summary

Labetalol hydrochloride is a combined alpha-1 and non-selective beta-adrenergic blocker that lowers blood pressure.
The TxGNN model predicts it may be useful for **malignant hypertensive renal disease**, with a score of **0.9908**.
However, **no clinical trials and no publications** directly studying this disease were found, so the prediction rests on the model alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Malignant hypertensive renal disease |
| TxGNN Prediction Score | 0.9908 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 10 of 11; cancelled: 1) |
| Number of DINs | 11 (marketed: 10) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for labetalol hydrochloride: "Labetalol hydrochloride combines both selective, competitive, alpha1‑adrenergic blocking and nonselective, competitive, beta‑adrenergic blocking activity. The ratios of alpha- to beta‑blockade have been estimated to be approximately 1:3 and 1:7 following oral and intravenous (IV) administration, respectively." ([DailyMed: labetalol hydrochloride prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e2e50571-d8c1-43e7-b90f-877ba1c35c9b), label version 2026-08-31; accessed 2026-12-21.) Based on general pharmacology, labetalol blocks alpha-1 receptors (causing vasodilation) and beta receptors (reducing heart rate and cardiac output). Together these effects lower blood pressure, and the drug is widely used in hypertensive emergencies.

Malignant hypertension damages the kidney through severely elevated blood pressure. Controlling blood pressure could therefore plausibly limit renal injury. This makes the prediction biologically sensible.

Two caveats apply. First, no study in the compiled data evaluates labetalol in this kidney condition, so the link cannot be verified. Second, the indication is arguably an extension of the drug's existing antihypertensive use rather than true repurposing. The high score (0.9908) is a computational output only.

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
| 02106272 | TRANDATE | LABETALOL HYDROCHLORIDE | Marketed |
| 02106280 | TRANDATE | LABETALOL HYDROCHLORIDE | Marketed |
| 02231689 | LABETALOL HYDROCHLORIDE INJECTION USP | LABETALOL HYDROCHLORIDE | Marketed |
| 02243538 | APO-LABETALOL | LABETALOL HYDROCHLORIDE | Marketed |
| 02243539 | APO-LABETALOL | LABETALOL HYDROCHLORIDE | Marketed |
| 02385120 | LABETALOL HYDROCHLORIDE INJECTION USP | LABETALOL HYDROCHLORIDE | Marketed |
| 02457040 | LABETALOL HYDROCHLORIDE INJECTION | LABETALOL HYDROCHLORIDE | Marketed |
| 02489406 | RIVA-LABETALOL | LABETALOL HYDROCHLORIDE | Marketed |
| 02489414 | RIVA-LABETALOL | LABETALOL HYDROCHLORIDE | Marketed |
| 02541505 | LABETALOL HYDROCHLORIDE INJECTION USP | LABETALOL HYDROCHLORIDE | Marketed |
| 02391090 | LABETALOL HYDROCHLORIDE INJECTION USP | LABETALOL HYDROCHLORIDE | Cancelled post market |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

Ten of the 11 licences are valid and one is cancelled. The table lists five of them.

---

## Safety Considerations

Please refer to the package insert for safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by the TxGNN model. No clinical trials or publications address malignant hypertensive renal disease directly, so the evidence level is L5.

**To proceed, the following is needed:**
- Clinical or observational studies of labetalol in malignant hypertensive renal disease
- Mechanism-of-action data (for example from DrugBank)
- Package insert warnings and contraindications from Health Canada, needed for safety screening
- Confirmation of how the indication differs from labetalol's existing antihypertensive use

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism-of-action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: labetalol hydrochloride prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e2e50571-d8c1-43e7-b90f-877ba1c35c9b) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

