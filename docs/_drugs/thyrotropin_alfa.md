---
layout: default
title: Thyrotropin Alfa
parent: Model Prediction Only (L5)
nav_order: 911
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Thyrotropin Alfa: predicted new indication Migraine disorder (evidence level L5). Approved use: Not stated in the available Canadian license data"
monitor_inn: "Thyrotropin alfa"
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "Raynaud disease", "atrophoderma vermiculata", "ulerythema ophryogenesis", "pulmonary hypertension", "kyphoscoliotic heart disease", "postural orthostatic tachycardia syndrome", "hyperthyroidism"]
---

# Thyrotropin Alfa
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

## Thyrotropin alfa: From Its Original Use to Migraine Disorder
{: .text-alpha }

## One-Sentence Summary

Thyrotropin alfa (Thyrogen) is a recombinant thyroid-stimulating hormone (TSH) listed in the Health Canada Drug Product Database (DPD), but the data compiled for this report do not state its approved indication.
The TxGNN model predicts it may be effective for **migraine disorder**, but there are **0 clinical trials** and **0 publications** supporting this direction.
The prediction rests on the TxGNN model (deep learning) score alone, which may reflect similarities the model learned between related diseases, not biological evidence.

<!-- review:begin ca-lic-20261201s-thyrotropin_alfa-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Thyrotropin alfa (Thyrogen) is a recombinant thyroid-stimulating hormone (TSH) that is marketed in Canada, but the data compiled for this report do not state its approved indication." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-thyrotropin_alfa-1 -->

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the available Canadian license data |
| Predicted New Indication | Migraine disorder |
| TxGNN Prediction Score | 0.9998 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for thyrotropin alfa: "Thyrotropin (TSH) is a pituitary hormone that stimulates the thyroid gland to produce thyroid hormone. Binding of thyrotropin alfa to TSH receptors on normal thyroid epithelial cells or on well-differentiated thyroid cancer tissue stimulates iodine uptake and organification, and synthesis and secretion of thyroglobulin (Tg), triiodothyronine (T3) and thyroxine (T4)." ([DailyMed: Thyrogen (thyrotropin alfa) prescribing information, Genzyme Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b52dfa36-f90b-4e19-9b5e-26db9d04df2b), label version 2023-02-24; accessed 2026-11-19.) Thyrotropin alfa is a recombinant form of human TSH, so it would be expected to act by stimulating the TSH receptor on thyroid tissue. The indication text for its Canadian license is also empty, so the original indication cannot be confirmed from the data compiled for this report.

No established mechanism links TSH receptor stimulation to migraine. The very high TxGNN score (0.9998, rank 691) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not clinical or mechanistic evidence. The lack of any trial or publication means the prediction is a hypothesis only.

The other top predictions are similarly unsupported. Several are subtypes or variants of migraine (migraine with brainstem aura), which probably inherit the same model signal rather than add independent evidence. Others, such as Raynaud disease, pulmonary hypertension and postural orthostatic tachycardia syndrome, have only speculative, indirect links. The prediction of hyperthyroidism is biologically implausible, since TSH receptor stimulation would be expected to worsen it.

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
| 02246016 | THYROGEN | THYROTROPIN ALFA | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

## Safety Considerations

- **Drug Interactions**: The interaction screening completed and found 45 interactions in total. The 20 listed in the data compiled for this report are all rated Moderate. They are almost all with glucose-lowering drugs, including:
  - Metformin
  - Acarbose
  - Sulfonylureas (glimepiride, glipizide, glyburide, chlorpropamide, acetohexamide)
  - DPP-4 inhibitors (alogliptin, saxagliptin)
  - SGLT2 inhibitors (canagliflozin, dapagliflozin, empagliflozin, ertugliflozin)
  - GLP-1 receptor agonists (albiglutide, dulaglutide, exenatide, semaglutide)
  - Insulins (human, aspart)

  Blood glucose control may need closer monitoring in patients using these drugs.
- **Theoretical concern**: Exogenous TSH can transiently raise thyroid hormone levels and heart rate. This is relevant to the predicted indications of postural orthostatic tachycardia syndrome and hyperthyroidism, where it could cause harm rather than benefit.

Please refer to the package insert for warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by a model score, with no clinical trials, publications or established mechanism. The original indication and mechanism of action are also missing from the data compiled for this report, and the package insert safety information has not been reviewed.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- The approved indication and the dosage form for DIN 02246016
- Mechanism of action data, for example from DrugBank
- A literature and trial search to find any link between thyroid or TSH signalling and migraine
- A mechanistic rationale for why TSH receptor agonism could help migraine, which is currently absent

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Thyrogen (thyrotropin alfa) prescribing information, Genzyme Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b52dfa36-f90b-4e19-9b5e-26db9d04df2b) |
| 2026-12-01 | „Thyrotropin alfa (Thyrogen) is a recombinant thyroid-stimulating hormone (TSH) that is ma…“ → „Thyrotropin alfa (Thyrogen) is a recombinant thyroid-stimulating hormone (TSH) listed in …“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

