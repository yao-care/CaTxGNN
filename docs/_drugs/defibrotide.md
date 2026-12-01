---
layout: default
title: Defibrotide
parent: Model Prediction Only (L5)
nav_order: 257
evidence_level: L5
indication_count: 10
monitor_inn: "DEFIBROTIDE"
predicted_indications: ["pseudo-von Willebrand disease", "primary release disorder of platelets", "Glanzmann thrombasthenia", "thrombotic thrombocytopenic purpura", "Scott syndrome", "bleeding diathesis due to a collagen receptor defect", "hemorrhagic disorder due to a constitutional thrombocytopenia", "congenital factor V deficiency", "fetal and neonatal alloimmune thrombocytopenia", "thrombocytopenic purpura"]
last_modified_at: 2026-11-24
description: "Defibrotide: predicted new indication pseudo-von Willebrand disease (evidence level L5). In Canada: 1 DIN (1 marketed)"
---

# Defibrotide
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

## Defibrotide: Endothelial-protective, profibrinolytic oligonucleotide → pseudo-von Willebrand disease
{: .text-alpha }

## One-Sentence Summary

Defibrotide is an endothelial-protective, profibrinolytic oligonucleotide mixture listed in the Health Canada Drug Product Database (DPD).
The TxGNN model predicts it may be effective for **pseudo-von Willebrand disease**, but **no clinical trials and no publications** currently support this direction, so the prediction rests on the model score alone.

<!-- review:begin ca-lic-20261201s-defibrotide-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Defibrotide is an endothelial-protective, profibrinolytic oligonucleotide mixture marketed in Canada under a single licence." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-defibrotide-1 -->

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | pseudo-von Willebrand disease |
| TxGNN Prediction Score | 0.9991 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for defibrotide: "The mechanism of action of defibrotide sodium has not been fully elucidated. In vitro, defibrotide sodium enhances the enzymatic activity of plasmin to hydrolyze fibrin clots. Studies evaluating the pharmacological effects of defibrotide sodium on endothelial cells (ECs) were conducted primarily in the human microvascular endothelial cell line." ([DailyMed: Defitelio (defibrotide sodium) prescribing information, Jazz Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2c3db989-d7ad-41ed-9ebf-698dcf6c24ec), label version 2025-07-01; accessed 2026-11-19.) Defibrotide is generally described as an endothelial-protective agent that reduces endothelial activation and prothrombotic signalling and enhances fibrinolysis.

Pseudo-von Willebrand disease (platelet-type von Willebrand disease) is a bleeding disorder caused by a gain-of-function change in platelet glycoprotein Ib-alpha. A mechanistic link between defibrotide and this platelet receptor abnormality is not supported by the available data. The high model score is therefore a computational signal only.

There is also a safety concern. Defibrotide has antithrombotic and profibrinolytic activity, and using it in a patient with a bleeding disorder could plausibly worsen bleeding.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02465981 | DEFITELIO | DEFIBROTIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

## Safety Considerations

- **Drug Interactions**: 100 interacting drugs were identified in the interaction screening; examples of those rated Major include:
  - Acetylsalicylic acid
  - Deferasirox
  - Abciximab
  - Acalabrutinib
  - Fondaparinux
  - Alteplase
  - Anagrelide
  - Ibritumomab tiuxetan
  - Tositumomab

  Moderate-rated examples include ibuprofen, ketorolac, celecoxib, fluvoxamine, omega-3 fatty acids, fenfluramine, dexfenfluramine and sibutramine. Many of these are agents that affect platelets or coagulation, which is relevant to a bleeding disorder.
- **Bleeding risk**: Given its antithrombotic and fibrinolytic activity, defibrotide is a concern in any disease that is already hemorrhagic. Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no supporting trials or literature, no plausible mechanistic link to the platelet receptor defect in this disease has been identified, and the drug's bleeding-related pharmacology raises a safety concern. The evidence level is L5 (model prediction only).

**To proceed, the following is needed:**
- Mechanistic data showing a plausible link between defibrotide and the platelet glycoprotein Ib-alpha abnormality
- Package insert warnings and contraindications from Health Canada
- Detailed mechanism of action data
- Any preclinical or clinical study directly addressing this disease
- A bleeding-risk assessment before any consideration of use in this population

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Defitelio (defibrotide sodium) prescribing information, Jazz Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2c3db989-d7ad-41ed-9ebf-698dcf6c24ec) |
| 2026-12-01 | „Defibrotide is an endothelial-protective, profibrinolytic oligonucleotide mixture markete…“ → „Defibrotide is an endothelial-protective, profibrinolytic oligonucleotide mixture listed …“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

