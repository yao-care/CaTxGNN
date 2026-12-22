---
layout: default
title: Thyroid
parent: Model Prediction Only (L5)
nav_order: 1081
evidence_level: L5
indication_count: 6
drugbank_id: DB09100
monitor_inn: "Thyroid, porcine"
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "Raynaud disease", "atrophoderma vermiculata", "ulerythema ophryogenesis", "Prinzmetal angina"]
last_modified_at: 2026-12-22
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

THYROID is a thyroid hormone preparation that holds valid Health Canada licences as a single-ingredient product.
The TxGNN model predicts it may be relevant to **migraine disorder**, but the data compiled for this report contain **no clinical trials and no publications** on this prediction.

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

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for thyroid: "The steps in the synthesis of the thyroid hormones are controlled by thyrotropin (Thyroid Stimulating Hormone, TSH) secreted by the anterior pituitary. This hormone’s secretion is in turn controlled by a feedback mechanism effected by the thyroid hormones themselves and by thyrotropin releasing hormone (TRH), a tripeptide of hypothalamic origin." ([DailyMed: Amerithroid (thyroid) prescribing information, Oliva Therapeutics, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=03e79049-65b2-4f47-9c98-7ebb324cbc14), label version 2026-05-13; accessed 2026-12-21.) No mechanistic link between thyroid hormone and migraine is established in the data compiled for this report.

The high score is a computational prediction only. Thyroid hormone (levothyroxine/liothyronine) is not an established migraine therapy. Some observational literature associates hypothyroidism with headache, but that would concern correcting a hormone deficiency rather than a true repurposing effect, and it is not supported by the supplied data.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00023949 | THYROID | THYROID | Marketed |
| 00023957 | THYROID | THYROID | Marketed |
| 00023965 | THYROID | THYROID | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

## Safety Considerations

Please refer to the package insert for safety information.

No drug-interaction records were found in the data compiled for this report. Note that thyroid hormone can raise heart rate and myocardial oxygen demand, so cardiovascular tolerability needs attention in any new-use setting.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a model score alone. There are no clinical trials or publications studying migraine disorder with this drug, no established mechanism, and the package insert safety information has not been reviewed.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Mechanism of action data and an analysis of a plausible link to migraine pathophysiology
- Any clinical or observational studies directly examining thyroid hormone in migraine
- Route and dosage-form compatibility assessment, since dosage forms are not recorded in the local data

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

