---
layout: default
title: Anti-Inhibitor Coagulant Complex
parent: Model Prediction Only (L5)
nav_order: 64
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Anti-Inhibitor Coagulant Complex: predicted new indication Glanzmann thrombasthenia (evidence level L5). Approved use: Not available in the data compiled for this report"
monitor_inn: "ANTI-INHIBITOR COAGULANT COMPLEX"
predicted_indications: ["Glanzmann thrombasthenia", "primary release disorder of platelets"]
---

# Anti-Inhibitor Coagulant Complex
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

## Anti-Inhibitor Coagulant Complex: From an Unspecified Original Indication to Glanzmann Thrombasthenia
{: .text-alpha }

## One-Sentence Summary

Anti-inhibitor coagulant complex (marketed in Canada as FEIBA NF) is a plasma-derived coagulation product, but the data compiled for this report do not list an approved indication.
The TxGNN model predicts it may be effective for **Glanzmann thrombasthenia**,
yet **no clinical trials and no publications** currently support this direction, so it rests on a computational prediction alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not available in the data compiled for this report |
| Predicted New Indication | Glanzmann thrombasthenia |
| TxGNN Prediction Score | 0.9931 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for anti-inhibitor coagulant complex: "The mechanism of action of FEIBA is still the subject of scientific discussion. FEIBA contains multiple components, mainly non-activated factors II, IX, X and mainly activated factor VII. These factors can interact with plasma coagulation factors and platelets to increase the impaired thrombin generation of hemophilia patients with inhibitors, leading to hemostasis." ([DailyMed: Feiba (anti-inhibitor coagulant complex) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=752604e5-4ea2-44f4-83ed-1569373f6412), label version 2025-11-27; accessed 2026-11-19.) Based on general coagulation biology, anti-inhibitor coagulant complex is an activated prothrombin complex concentrate. It contains vitamin K-dependent factors (II, VII, IX and X, including activated forms) that promote thrombin generation.

Glanzmann thrombasthenia is a platelet disorder in which platelets cannot aggregate because the GPIIb/IIIa receptor is defective or missing. A product that boosts thrombin generation may bypass this defect and help control bleeding. This is plausible mainly for patients who do not respond to platelet transfusion or who have developed anti-platelet antibodies.

This reasoning is a hypothesis. The high score (0.9931) is a computational prediction only. Real-world use, such as case reports of bypassing-agent therapy, is not captured in the data compiled for this report. The thrombotic risk known for activated prothrombin complex products has also not been weighed against the potential benefit.

A second prediction, **primary release disorder of platelets** (score 0.9922), follows a similar bypass logic. It also has no supporting trials or publications.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02202581 | FEIBA NF | ANTI-INHIBITOR COAGULANT COMPLEX | Marketed |
| 02353903 | FEIBA NF | ANTI-INHIBITOR COAGULANT COMPLEX | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-anti-inhibitor_coagulant_complex-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for FEIBA NF (DIN 02202581), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> FEIBA NF (Anti-Inhibitor Coagulant Complex) is indicated for:
> • Use in Hemophilia A and B patients with inhibitors for:
> • Control of spontaneous bleeding episodes
> • Surgical interventions
> • Routine prophylaxis to prevent or reduce the frequency of bleeding episodes in adults and children older than 6 years of age.

Source: [FEIBA NF — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00076301.PDF), section 1 INDICATIONS; DIN 02202581; product monograph date 2024-07-11; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-anti-inhibitor_coagulant_complex-1 -->

<!-- review:begin ca-lsmpcfr-20261225-anti-inhibitor_coagulant_complex-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for FEIBA NF (DIN 02202581), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> FEIBA NF (complexe coagulant anti-inhibiteur) est indiqué :
> • chez les patients atteints d’hémophilie A et B associée à la présence d’inhibiteurs pour :
> • la maîtrise des épisodes hémorragiques spontanés;
> • les interventions chirurgicales;
> • la prophylaxie systématique pour prévenir ou réduire la fréquence des épisodes hémorragiques chez les adultes et les enfants âgés de plus de 6 ans.

Source: [FEIBA NF — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00076608.PDF), section 1 INDICATIONS (French product monograph); DIN 02202581; product monograph date 2024-07-11; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-anti-inhibitor_coagulant_complex-1 -->

## Safety Considerations

- **Drug Interactions** (5 interactions found):
  - **Major:** Aminocaproic acid, Aprotinin, Emicizumab, Tranexamic acid
  - **Moderate:** Coagulation factor VIIa (recombinant human)

  The major interactions involve antifibrinolytic agents and emicizumab. Combining these with a pro-coagulant product may raise thrombotic risk, so such combinations need careful review.

For warnings and contraindications, please refer to the package insert.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a plausible mechanistic basis, but there are no clinical trials or publications, and the evidence level is L5 (model prediction only). Label-based safety information is missing, and several major drug interactions are flagged. The thrombotic risk in this patient population has not been assessed.

**To proceed, the following is needed:**
- Health Canada package insert warnings, contraindications and approved indications (needed before safety screening)
- Mechanism of action data from DrugBank
- A literature search for case reports or off-label use of bypassing agents in Glanzmann thrombasthenia and platelet release disorders
- A comparison with standard management (platelet transfusion, recombinant factor VIIa, antifibrinolytics, desmopressin)
- A thrombotic risk-benefit assessment, including the interaction risks listed above

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available from the source database" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Feiba (anti-inhibitor coagulant complex) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=752604e5-4ea2-44f4-83ed-1569373f6412) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for FEIBA NF added as a quotation | Added a sourced section | [FEIBA NF — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00076301.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for FEIBA NF added as a quotation | Added a sourced section | [FEIBA NF — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00076608.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

