---
layout: default
title: Guselkumab
parent: Model Prediction Only (L5)
nav_order: 446
evidence_level: L5
indication_count: 8
last_modified_at: 2026-12-15
monitor_inn: "GUSELKUMAB"
predicted_indications: ["drug-induced osteoporosis", "severe nonproliferative diabetic retinopathy", "diabetic retinopathy", "renal osteodystrophy", "congenital hypotrichosis with juvenile macular dystrophy", "primary release disorder of platelets", "Glanzmann thrombasthenia", "non-renal secondary hyperparathyroidism"]
description: "Guselkumab: predicted new indication Drug-induced osteoporosis (evidence level L5). In Canada: 6 DINs (6 marketed)"
---

# Guselkumab
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **8** 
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

## Guselkumab: Drug-induced osteoporosis
{: .text-alpha }

## One-Sentence Summary

Guselkumab is an IL-23 p19 inhibitor marketed in Canada as TREMFYA, with psoriasis as an established use.
The TxGNN model predicts it may be effective for **drug-induced osteoporosis**, but this is a model prediction only, with **0 clinical trials** and **0 publications** currently supporting this direction.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Drug-induced osteoporosis |
| TxGNN Prediction Score | 0.9984 |
| Evidence Level | L5 (model prediction only) |
| Canada Market Status | Marketed (marketed DINs: 6 of 6) |
| Number of DINs | 6 (marketed: 6) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Guselkumab selectively blocks the p19 subunit of IL-23. This cytokine drives Th17 cell differentiation and the IL-17/IL-22 inflammatory axis, which is central to psoriatic plaque development. IL-23/IL-17 signaling has also been implicated in bone remodeling, which is the only conceptual bridge to osteoporosis.

The data compiled for this report do not support a direct link between IL-23 inhibition and drug-induced osteoporosis. No trials, publications, or similarity analysis to the original indication are available. The high TxGNN score (0.9984) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. At this stage the prediction is a hypothesis only.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02469758 | TREMFYA | GUSELKUMAB | Marketed |
| 02487314 | TREMFYA ONE-PRESS | GUSELKUMAB | Marketed |
| 02559145 | TREMFYA | GUSELKUMAB | Marketed |
| 02559153 | TREMFYA I.V. | GUSELKUMAB | Marketed |
| 02566877 | TREMFYA | GUSELKUMAB | Marketed |
| 02570890 | TREMFYA | GUSELKUMAB | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The DINs in the table above are single-ingredient products; the table shows the current status of each in the DPD. Dosage form and approved indication details are not available in the data compiled for this report.

<!-- review:begin ca-lic-20261201s-guselkumab-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All five authorizations are valid single-ingredient products." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-guselkumab-1 -->

<!-- review:begin ca-lsmpc-20261225-guselkumab-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for TREMFYA (DIN 02469758), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Plaque Psoriasis
> TREMFYA (guselkumab injection) is indicated for:
> • the treatment of adult patients with moderate-to-severe plaque psoriasis who are candidates for systemic therapy or phototherapy.

Source: [TREMFYA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085777.PDF), section 1 INDICATIONS; DIN 02469758; product monograph date 2026-08-14; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-guselkumab-1 -->

<!-- review:begin ca-lsmpcfr-20261225-guselkumab-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for TREMFYA (DIN 02469758), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Psoriasis en plaques
> TREMFYA (injection de guselkumab) est indiqué pour :
>  le traitement du psoriasis en plaques modéré à grave chez les adultes qui sont candidats à un traitement systémique ou à une photothérapie.

Source: [TREMFYA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086071.PDF), section 1 INDICATIONS (French product monograph); DIN 02469758; product monograph date 2026-08-14; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-guselkumab-1 -->

## Safety Considerations

- **Drug Interactions:** 100 interactions are recorded. The most notable are listed below.
  - **Major:** adalimumab.
  - **Moderate:** warfarin, apixaban, rivaroxaban, dicoumarol, simvastatin, tacrolimus, theophylline, aminophylline, oxtriphylline, roflumilast, nifedipine, lidocaine, fentanyl, hydrocodone, and the tetanus toxoid vaccine.
  - **Minor:** zinc salts (sulfate, acetate, gluconate, chloride).

For warnings and contraindications, please refer to the package insert.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a model score alone, with no clinical trials, no literature, and no clear mechanistic link between IL-23 blockade and drug-induced osteoporosis. Evidence is at the lowest level (L5).

For context, the same analysis found far better-supported predictions for this drug:
- **Psoriasis** (L1, Proceed with Guardrails): this is already an approved use, so it confirms existing use rather than repurposing.
- **Ulcerative colitis** (L1, Proceed with Guardrails): supported by Phase 2b/3 (QUASAR) and Phase 3 (ASTRO) trials.

These two are better candidates for further evaluation than drug-induced osteoporosis.

**To proceed, the following is needed:**
- Preclinical or mechanistic evidence linking IL-23/IL-17 signaling to bone loss in drug-induced osteoporosis
- A literature review for any clinical or observational signal on bone outcomes in patients treated with IL-23 inhibitors
- Package insert warnings and contraindications for the Canadian products
- Detailed mechanism of action data and a similarity analysis against the original indication
- Confirmation of the approved indication text for each DIN

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | „All five authorizations are valid single-ingredient products.“ → „The DINs in the table above are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for TREMFYA added as a quotation | Added a sourced section | [TREMFYA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085777.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for TREMFYA added as a quotation | Added a sourced section | [TREMFYA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086071.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

