---
layout: default
title: Clobetasone
parent: Model Prediction Only (L5)
nav_order: 210
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Clobetasone: predicted new indication Primary cutaneous T-cell lymphoma (evidence level L5). Approved use: Not stated in the Canadian license record (the single product is mark…"
monitor_inn: "Clobetasone"
predicted_indications: ["primary cutaneous T-cell lymphoma", "Sezary syndrome", "primary cutaneous B-cell lymphoma", "granulomatous slack skin disease", "Crohn's colitis", "adrenocortical insufficiency", "primary cutaneous T-cell non-Hodgkin lymphoma", "nephrotic syndrome", "cystic teratoma", "spinal cord dermoid cyst"]
---

# Clobetasone
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **10** 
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

## Clobetasone: From Topical Corticosteroid Use to Primary Cutaneous T-Cell Lymphoma
{: .text-alpha }

## One-Sentence Summary

Clobetasone is a moderate-potency topical corticosteroid, listed in the Health Canada Drug Product Database (DPD) in a medicated cream for eczema care.
The TxGNN model predicts it may be useful for **primary cutaneous T-cell lymphoma**, with a very high score.
However, **no clinical trials and no publications** were found in the data compiled for this report, so the prediction rests on model output and class-level reasoning only.

<!-- review:begin ca-lic-20261201s-clobetasone-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Clobetasone is a moderate-potency topical corticosteroid, marketed in Canada in a medicated cream for eczema care." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-clobetasone-1 -->

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the Canadian license record (the product is an eczema-care medicated cream) |
| Predicted New Indication | Primary cutaneous T-cell lymphoma |
| TxGNN Prediction Score | 0.9997 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

<!-- review:begin ca-lic-20261201s-clobetasone-2 -->

> **Review correction (2026-12-01)**: Originally stated: "(the single product is marketed as an eczema-care medicated cream)" Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-clobetasone-2 -->

---

## Why is This Prediction Reasonable?

Detailed mechanism of action data is not currently available for this drug. Based on known information, clobetasone is a topical corticosteroid. Drugs in this class act through the glucocorticoid receptor to produce anti-inflammatory and immunosuppressive effects.

Topical corticosteroids are used as skin-directed therapy in early-stage mycosis fungoides, the most common subtype of cutaneous T-cell lymphoma (CTCL). This gives a plausible symptom-control link between clobetasone and CTCL. Primary cutaneous T-cell non-Hodgkin lymphoma (rank 7) overlaps largely with this prediction and carries the same rationale.

Important caveats apply. There is no clobetasone-specific trial or publication in the compiled data, and the TxGNN score is a computational prediction only. Other predictions with high scores are weaker:
- **Sezary syndrome:** a leukemic, systemic CTCL variant that needs systemic therapy, so a topical steroid is unlikely to be disease-modifying.
- **Primary cutaneous B-cell lymphoma and granulomatous slack skin disease:** these look like class-level or disease-group associations without supporting data.
- **Crohn's colitis, adrenocortical insufficiency, nephrotic syndrome:** these reflect the glucocorticoid class. Clobetasone is a topical dermatological product, not suited to gastrointestinal delivery, systemic replacement or systemic exposure.
- **Cystic teratoma and spinal cord dermoid cyst:** no plausible mechanism; the scores come from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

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
| 02214415 | SPECTRO ECZEMACARE MEDICATED CREAM | CLOBETASONE BUTYRATE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-clobetasone-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for SPECTRO ECZEMACARE MEDICATED CREAM (DIN 02214415), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Spectro EczemaCare Medicated Cream (clobetasone butyrate) is indicated for:
> • Treatment and control of small patches of eczema and dermatitis including atopic eczema and irritant and allergic contact dermatitis.

Source: [SPECTRO ECZEMACARE MEDICATED CREAM — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00076956.PDF), section 1 INDICATIONS; DIN 02214415; product monograph date 2024-09-05; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-clobetasone-1 -->

<!-- review:begin ca-lsmpcfr-20261225-clobetasone-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for SPECTRO ECZEMACARE MEDICATED CREAM (DIN 02214415), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> La Crème médicamenteuse Spectro EczemaCare (butyrate de clobétasone) est indiquée pour :
> • Le traitement et la maîtrise des petites plaques d’eczéma et de dermatite, y compris l’eczéma atopique et la dermatite de contact irritative et allergique.

Source: [SPECTRO ECZEMACARE MEDICATED CREAM — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00077132.PDF), section 1 INDICATIONS (French product monograph); DIN 02214415; product monograph date 2024-09-05; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-clobetasone-1 -->

## Safety Considerations

Please refer to the package insert for safety information.

No drug interaction records were found for clobetasone, and the knowledge graph lists no contraindicated diseases. Note that this reflects a lack of data, not proof of safety. As a general class consideration noted in the data, extensive topical use can suppress the HPA axis.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The TxGNN score is very high, but the evidence level is L5: there are no clinical trials or publications. The most plausible indication, early-stage CTCL (mycosis fungoides) as skin-directed therapy, is a research question rather than an evidence-backed option. The product's own indication and safety label data are also missing.

**To proceed, the following is needed:**
- Health Canada package insert (warnings, contraindications and approved indication) for the licensed product
- Mechanism of action data for clobetasone
- A literature and trial search focused on topical corticosteroids in early-stage mycosis fungoides and CTCL
- Route and formulation compatibility assessment (topical use versus the disease's required route)
- Safety assessment for extensive or long-term topical use, including HPA-axis suppression

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | „Clobetasone is a moderate-potency topical corticosteroid, marketed in Canada in a medicat…“ → „Clobetasone is a moderate-potency topical corticosteroid, listed in the Health Canada Dru…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-01 | „(the single product is marketed as an eczema-care medicated cream)“ → „(the product is an eczema-care medicated cream)“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for SPECTRO ECZEMACARE MEDICATED CREAM added as a quotation | Added a sourced section | [SPECTRO ECZEMACARE MEDICATED CREAM — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00076956.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for SPECTRO ECZEMACARE MEDICATED CREAM added as a quotation | Added a sourced section | [SPECTRO ECZEMACARE MEDICATED CREAM — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00077132.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

