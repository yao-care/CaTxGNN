---
layout: default
title: Canakinumab
parent: Model Prediction Only (L5)
nav_order: 150
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Canakinumab: predicted new indication Hepatic infarction (evidence level L5). Approved use: Gout, cryopyrin-associated periodic syndrome…"
monitor_inn: "Canakinumab"
predicted_indications: ["hepatic infarction", "hepatic veno-occlusive disease", "peliosis hepatis", "syndrome with combined immunodeficiency", "periodic fever-infantile enterocolitis-autoinflammatory syndrome", "extracutaneous mastocytoma", "Blau syndrome", "monosomy X", "liver angiosarcoma"]
---

# Canakinumab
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

## Canakinumab: From Gout and Periodic Fever Syndromes to Hepatic Infarction
{: .text-alpha }

## One-Sentence Summary

Canakinumab is an interleukin-1β (IL-1β) antibody, originally used for autoinflammatory conditions such as cryopyrin-associated periodic syndrome (CAPS), familial Mediterranean fever and juvenile arthritis.
The TxGNN model predicts it may be effective for **hepatic infarction**.
**No clinical trials and no publications** currently support this specific prediction, so it is a computational signal only.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Gout, cryopyrin-associated periodic syndrome, systemic-onset juvenile idiopathic arthritis, juvenile idiopathic arthritis, mevalonate kinase deficiency, familial Mediterranean fever (the Canadian licence text is not available, so these come from the model's knowledge base) |
| Predicted New Indication | Hepatic infarction |
| TxGNN Prediction Score | 0.9986 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for canakinumab: "Canakinumab is a human monoclonal anti-human IL-1β antibody of the IgG1/κ isotype. Canakinumab binds to human IL-1β and neutralizes its activity by blocking its interaction with IL-1 receptors, but it does not bind IL-1α or IL-1 receptor antagonist (IL-1ra)." ([DailyMed: Ilaris (canakinumab) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7d271f3b-e4f9-4d80-8dcf-28d49123f80e), label version 2026-06-08; accessed 2026-11-19.) Based on known information, canakinumab is a monoclonal antibody directed at the IL-1β pathway. Its efficacy in autoinflammatory diseases is established, and mechanistically it may be applicable to inflammation-driven conditions.

The only link to hepatic infarction is speculative. IL-1β-driven inflammation may contribute to ischemic tissue injury, and blocking it could dampen that injury. Nothing in the data compiled for this report tests this idea. The high score is a model output, not evidence of benefit.

The original indications are immune-mediated inflammatory diseases. Hepatic infarction is a vascular and ischemic liver injury. The similarity between the two is not yet established.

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
| 02460351 | ILARIS | CANAKINUMAB | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The DINs in the table above are single-ingredient products; the table shows the current status of each in the DPD. Dosage form and approved indication text are not available in the compiled data.

<!-- review:begin ca-lic-20261201s-canakinumab-1 -->

> **Review correction (2026-12-01)**: Originally stated: "The licence is valid and single-ingredient." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-canakinumab-1 -->

---

<!-- review:begin ca-lsmpc-20261225-canakinumab-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for ILARIS (DIN 02460351), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> ILARIS® (canakinumab) is an interleukin-1 beta (IL-1β) inhibitor indicated for the treatment of the following autoinflammatory Periodic Fever Syndromes.

Source: [ILARIS — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080999.PDF), section 1 INDICATIONS; DIN 02460351; product monograph date 2025-06-19; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-canakinumab-1 -->

<!-- review:begin ca-lsmpcfr-20261225-canakinumab-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for ILARIS (DIN 02460351), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> ILARISMD (canakinumab) est un inhibiteur de l’interleukine-1 bêta (IL-1β) indiqué dans le traitement des syndromes auto-inflammatoires de fièvre périodique suivants.

Source: [ILARIS — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00081161.PDF), section 1 INDICATIONS (French product monograph); DIN 02460351; product monograph date 2025-06-19; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-canakinumab-1 -->

## Safety Considerations

- **Drug Interactions**: 100 interactions are recorded, and the main ones are listed below.
  - **Moderate**:
    - Corticosteroids: hydrocortisone, prednisone, prednisolone, dexamethasone, betamethasone, budesonide, triamcinolone.
    - Anticoagulants: warfarin, apixaban, rivaroxaban, dicoumarol.
    - Statin: simvastatin.
    - Radiopharmaceuticals and related agents: ibritumomab tiuxetan, tositumomab, iobenguane (I-131).
  - **Minor**: zinc salts (acetate, gluconate, sulfate).

Warning and contraindication data from the product label are not available. Please refer to the package insert for these.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on the model score alone, with no trials, no publications and only a speculative mechanism. This is the lowest evidence level (L5), so it cannot support a repurposing decision now.

**To proceed, the following is needed:**
- Mechanism of action data and a mechanistic case for IL-1β involvement in hepatic ischemic injury
- Preclinical or case-level evidence of canakinumab effect in hepatic infarction
- Package insert warnings and contraindications from Health Canada, for safety screening
- A review of the other predictions, since several have more support. For example, the autosomal dominant familial Mediterranean fever prediction (rank 6) has three completed Phase 3 trials and several systematic reviews. However, it overlaps with an already listed indication and is therefore largely confirmatory.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Ilaris (canakinumab) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7d271f3b-e4f9-4d80-8dcf-28d49123f80e) |
| 2026-12-01 | „The licence is valid and single-ingredient.“ → „The DINs in the table above are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for ILARIS added as a quotation | Added a sourced section | [ILARIS — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080999.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for ILARIS added as a quotation | Added a sourced section | [ILARIS — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00081161.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

