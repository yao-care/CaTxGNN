---
layout: default
title: Thyroid Porcine
parent: Model Prediction Only (L5)
nav_order: 910
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
monitor_inn: "Thyroid, porcine"
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "Raynaud disease", "atrophoderma vermiculata", "ulerythema ophryogenesis", "Prinzmetal angina"]
description: "Thyroid Porcine: predicted new indication Migraine disorder (evidence level L5). In Canada: 3 DINs (3 marketed)"
---

# Thyroid Porcine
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

## Thyroid Porcine: Migraine disorder
{: .text-alpha }

## One-Sentence Summary

Porcine thyroid is a natural thyroid hormone preparation (containing T3/T4) listed in the Health Canada Drug Product Database (DPD). The TxGNN model predicts it may be effective for **migraine disorder**, but there are currently **0 clinical trials** and **0 publications** supporting this direction, so the prediction rests on model output alone.

<!-- review:begin ca-lic-20261201s-thyroid_porcine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "that is marketed in Canada under three licences." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-thyroid_porcine-1 -->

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

Currently, detailed mechanism of action data is not available. Based on known information, porcine thyroid is a source of exogenous thyroid hormones (T3/T4) and is used to replace deficient thyroid hormone. Its mechanistic link to migraine is therefore indirect.

The only plausible connection is epidemiological: hypothyroidism has been reported as a comorbidity or risk factor for migraine and other headache disorders. Correcting thyroid deficiency might help in that subgroup, but no trial or publication in the data compiled for this report supports this. The high score (0.9991) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

Other top predictions show the same pattern:

- **Migraine with brainstem aura** and **migraine with or without aura, susceptibility to**: these inherit the general migraine prediction. The second is a genetic susceptibility entry rather than a treatable condition.
- **Raynaud disease** (0.9945): hypothyroidism can cause cold intolerance and vasospasm, but the link is indirect.
- **Atrophoderma vermiculata** and **ulerythema ophryogenesis**: rare follicular skin disorders with no plausible thyroid hormone mechanism. These appear to be TxGNN model (deep learning) artifacts.
- **Prinzmetal angina** (0.9910): thyroid hormone raises heart rate, oxygen demand and adrenergic sensitivity, so it could worsen coronary vasospasm. This is a safety concern.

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

<!-- review:begin ca-lsmpc-20261225-thyroid_porcine-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for THYROID (DIN 00023949), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Specific replacement therapy for decreased or absent thyroid function.

Source: [THYROID — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00067593.PDF), section 1 INDICATIONS; DIN 00023949; product monograph date 2022-10-04; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-thyroid_porcine-1 -->

<!-- review:begin ca-lsmpcfr-20261225-thyroid_porcine-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for THYROID (DIN 00023949), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Traitement substitutif spécifique de l’insuffisance thyroïdienne partielle ou totale.

Source: [THYROID — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00067594.PDF), section 1 INDICATIONS (French product monograph); DIN 00023949; product monograph date 2022-10-04; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-thyroid_porcine-1 -->

## Safety Considerations

- **Drug Interactions**: The interaction screening found 99 interacting drugs. The 20 listed in the data are all rated Moderate. They include:
  - Antidiabetic agents: acarbose, metformin, pioglitazone, alogliptin, albiglutide, dulaglutide, canagliflozin, dapagliflozin, empagliflozin, chlorpropamide and acetohexamide
  - Acid-suppressing drugs: omeprazole, rabeprazole and dexlansoprazole
  - Minerals and antacids: calcium phosphate, calcium acetate and magnesium oxide
  - Sympathomimetic agents: epinephrine, isometheptene and diethylpropion
- **Disease-specific cautions** (from the mechanistic review above):
  - Coronary vasospasm and ischaemic disease: thyroid hormone may worsen these and needs careful dosing.

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
All ten predictions are supported by model output only, with no clinical trials or publications (Evidence Level L5). The migraine link is indirect, and several other predictions are implausible or carry safety concerns (hyperthyroidism, Prinzmetal angina).

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Approved indication, dosage form and manufacturer details for the three licences
- Mechanism of action data
- A literature and trial search on thyroid status and migraine, to test whether any benefit is limited to patients with hypothyroidism
- A cardiovascular and drug-interaction risk assessment before any new-indication study

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | „that is marketed in Canada under three licences.“ → „listed in the Health Canada Drug Product Database (DPD).“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for THYROID added as a quotation | Added a sourced section | [THYROID — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00067593.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for THYROID added as a quotation | Added a sourced section | [THYROID — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00067594.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

