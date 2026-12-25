---
layout: default
title: Danaparoid
parent: Model Prediction Only (L5)
nav_order: 245
drugbank_id: DB06754
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
description: "Danaparoid: predicted new indication Glanzmann thrombasthenia (evidence level L5). Approved use: Not available in the data compiled for this report (anticoagulant hep…"
monitor_inn: "Danaparoid"
predicted_indications: ["Glanzmann thrombasthenia", "primary release disorder of platelets", "pseudo-von Willebrand disease", "bleeding diathesis due to a collagen receptor defect", "hemorrhagic disorder due to a constitutional thrombocytopenia", "Scott syndrome"]
---

# Danaparoid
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

## Danaparoid: From Anticoagulation to Glanzmann Thrombasthenia (Prediction Not Supported)
{: .text-alpha }

## One-Sentence Summary

Danaparoid (listed in the Health Canada Drug Product Database as ORGARAN) is a heparinoid anticoagulant. The TxGNN model predicts it may be effective for **Glanzmann thrombasthenia**, a bleeding disorder, but there are **0 clinical trials** and **0 publications** supporting this. The prediction conflicts with the drug's pharmacology and is most likely a computational artifact.

<!-- review:begin ca-lic-20261201s-danaparoid-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Danaparoid (marketed in Canada as ORGARAN) is a heparinoid anticoagulant." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-danaparoid-1 -->

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not available in the data compiled for this report (anticoagulant heparinoid) |
| Predicted New Indication | Glanzmann thrombasthenia |
| TxGNN Prediction Score | 0.9988 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

Currently, detailed mechanism of action data is not available. Based on general pharmacology, danaparoid is an anticoagulant heparinoid whose effect comes mainly from anti-Xa activity through potentiation of antithrombin.

Glanzmann thrombasthenia is a bleeding disorder caused by absent or defective platelet integrin alpha-IIb/beta-3. Anticoagulation would be expected to **worsen** the bleeding tendency, not treat it. The high score (0.9988) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

The other five predicted indications show the same pattern. All are bleeding or platelet-function disorders where an anticoagulant would be counterproductive:

| Predicted Disease | TxGNN Score | Concern |
|------|------|------|
| Primary release disorder of platelets | 0.9988 | Platelet secretion defect; anticoagulant adds bleeding risk |
| Pseudo-von Willebrand disease | 0.9983 | GPIbα gain-of-function; anticoagulation expected to aggravate bleeding |
| Bleeding diathesis due to a collagen receptor defect | 0.9930 | Defect is in collagen-platelet signaling, not the coagulation cascade |
| Hemorrhagic disorder due to constitutional thrombocytopenia | 0.9930 | Danaparoid does not correct platelet count |
| Scott syndrome | 0.9928 | Impaired phosphatidylserine exposure; danaparoid further suppresses coagulation |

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
| 02129043 | ORGARAN | DANAPAROID SODIUM | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-danaparoid-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for ORGARAN (DIN 02129043), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> ORGARAN® (danaparoid sodium) is indicated for treatment of patients with an acute episode of Heparin-Induced Thrombocytopenia (HIT), and for prophylaxis in patients with a history of HIT.

Source: [ORGARAN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00043958.PDF), section 1 INDICATIONS; DIN 02129043; product monograph date 2018-02-09; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-danaparoid-1 -->

<!-- review:begin ca-lsmpcfr-20261225-danaparoid-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for ORGARAN (DIN 02129043), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> ORGARANMD (danaparoïde sodique) est indiqué pour traiter les patients présentant un épisode aigu de thrombocytopénie induite par l’héparine (TIH) et comme prophylaxie chez les patients qui ont des antécédents de TIH.

Source: [ORGARAN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00066749.PDF), section 1 INDICATIONS (French product monograph); DIN 02129043; product monograph date 2018-02-09; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-danaparoid-1 -->

## Safety Considerations

- **Drug Interactions**: The interaction screening returned 100 interacting drugs. The entries reviewed include many Major-level interactions, which are consistent with additive bleeding risk:
  - Antiplatelet and NSAID agents: acetylsalicylic acid, ibuprofen, ketorolac, abciximab
  - Thrombolytic: alteplase
  - Other Major-level interactions: deferasirox, acalabrutinib, trastuzumab emtansine, ibritumomab tiuxetan, tositumomab (I-131)
  - Moderate-level examples: celecoxib, amiloride, aliskiren, sugammadex
- **Disease-specific concern**: Because all predicted indications are bleeding disorders, use of danaparoid is potentially contraindicated in these conditions.

Please refer to the package insert for warnings and contraindications, which were not available in the data compiled for this report.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a model score. The drug's anticoagulant action runs opposite to what bleeding disorders require, and no trials or publications support the prediction. The safety risk is also plausible.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Mechanism of action data confirmed from DrugBank
- Original approved indication text for ORGARAN
- Any mechanistic or preclinical rationale showing how an anticoagulant could benefit these bleeding disorders. Without it, deprioritising this candidate and reviewing other predictions is advisable.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | „Danaparoid (marketed in Canada as ORGARAN) is a heparinoid anticoagulant.“ → „Danaparoid (listed in the Health Canada Drug Product Database as ORGARAN) is a heparinoid…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for ORGARAN added as a quotation | Added a sourced section | [ORGARAN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00043958.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for ORGARAN added as a quotation | Added a sourced section | [ORGARAN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00066749.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

