---
layout: default
title: Thyroid
parent: Model Prediction Only (L5)
nav_order: 1080
evidence_level: L5
indication_count: 6
drugbank_id: DB09100
monitor_inn: "Thyroid, porcine"
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "Raynaud disease", "atrophoderma vermiculata", "ulerythema ophryogenesis", "Prinzmetal angina"]
last_modified_at: 2026-12-23
description: "Thyroid: predicted new indication Migraine disorder (evidence level L5). In Canada: 3 DINs (3 marketed)"
---

# Thyroid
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

## Thyroid: Migraine disorder
{: .text-alpha }

## One-Sentence Summary

Thyroid is a thyroid hormone preparation (desiccated thyroid) that is currently marketed in Canada.
The TxGNN model predicts it may be useful for **migraine disorder**, with a prediction score of **0.9991**.
No clinical trials or publications in the data compiled for this report support this direction, so the evidence is **model prediction only**.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Migraine disorder |
| TxGNN Prediction Score | 0.9991 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 3 of 3) |
| Number of DINs | 3 (marketed: 3) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for thyroid: "The steps in the synthesis of the thyroid hormones are controlled by thyrotropin (Thyroid Stimulating Hormone, TSH) secreted by the anterior pituitary. This hormone’s secretion is in turn controlled by a feedback mechanism effected by the thyroid hormones themselves and by thyrotropin releasing hormone (TRH), a tripeptide of hypothalamic origin." ([DailyMed: Amerithroid (thyroid) prescribing information, Oliva Therapeutics, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=03e79049-65b2-4f47-9c98-7ebb324cbc14), label version 2026-05-13; accessed 2026-12-21.) Thyroid is a desiccated thyroid preparation that supplies thyroid hormones (T3 and T4). This report therefore cannot support the prediction with a documented mechanism.

Thyroid hormones influence metabolic rate, vascular tone and neuronal excitability, including serotonergic signalling. Hypothyroidism is also epidemiologically associated with headache. These links could plausibly connect the drug to migraine, but they are hypothetical. No trial or publication in the compiled data tests them.

The prediction may also reflect correction of underlying thyroid dysfunction rather than a direct anti-migraine effect. The score of 0.9991 comes from the model only and should not be read as clinical evidence.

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
| 00023949 | THYROID | THYROID | Marketed |
| 00023957 | THYROID | THYROID | Marketed |
| 00023965 | THYROID | THYROID | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

All three records are single-ingredient products. Dosage form and indication text are not recorded in the local data.

---

## Safety Considerations

Please refer to the package insert for safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The only support for migraine disorder is a model prediction (L5). No clinical trial or publication directly studies this drug in migraine, and no mechanism or safety data are available to justify moving forward.

**To proceed, the following is needed:**
- A systematic literature search for thyroid hormone use in migraine, including studies in patients with and without thyroid dysfunction
- Mechanism of action data for the product
- Safety information (warnings, contraindications, interactions) from the Health Canada package inserts, which are not yet available for review
- Product details for each Canadian licence, including dosage form and labelled use
- A pilot or exploratory clinical study, if the literature review shows a credible signal. It should separate any effect from correction of hypothyroidism, with cardiovascular safety monitoring.

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Amerithroid (thyroid) prescribing information, Oliva Therapeutics, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=03e79049-65b2-4f47-9c98-7ebb324cbc14) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

