---
layout: default
title: Moroctocog Alfa
parent: Model Prediction Only (L5)
nav_order: 631
evidence_level: L5
indication_count: 8
last_modified_at: 2026-11-24
description: "Moroctocog Alfa: predicted new indication Primary release disorder of platelets (evidence level L5). Approved use: Hemophilia"
monitor_inn: "MOROCTOCOG ALFA"
predicted_indications: ["primary release disorder of platelets", "pseudo-von Willebrand disease", "Glanzmann thrombasthenia", "acquired coagulation factor deficiency", "Scott syndrome", "bleeding diathesis due to a collagen receptor defect", "hemorrhagic disorder due to a constitutional thrombocytopenia", "flood factor deficiency"]
---

# Moroctocog Alfa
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

## Moroctocog Alfa: From Hemophilia to Primary Release Disorder of Platelets
{: .text-alpha }

## One-Sentence Summary

Moroctocog alfa is a recombinant (B-domain deleted) factor VIII product, originally used to treat hemophilia, including the symptomatic form in female carriers.
The TxGNN model predicts it may be effective for **primary release disorder of platelets**, but **no clinical trials and no publications** currently support this direction.
The prediction rests on model output alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Hemophilia; symptomatic form of hemophilia in female carriers |
| Predicted New Indication | Primary release disorder of platelets |
| TxGNN Prediction Score | 0.9997 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 6 of 6) |
| Number of DINs | 6 (marketed: 6) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of moroctocog alfa as: Coagulation factor VIII exogenous protein ([ChEMBL CHEMBL2109137 (moroctocog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2109137), CC BY-SA 3.0; accessed 2026-11-19.) Based on known information, moroctocog alfa is a recombinant factor VIII that replaces the missing clotting factor in hemophilia A, and its efficacy there is the basis for its marketed use.

The predicted new indication is a primary platelet function defect, in which platelets fail to release their granule contents properly. Factor VIII activity in these patients is normally intact, so factor VIII replacement does not address the underlying defect. The very high TxGNN score (0.9997) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

**Other predictions considered (all L5, all Hold):**

| Predicted Indication | TxGNN Score | Mechanistic Plausibility |
|------|------|------|
| Pseudo-von Willebrand disease | 0.9997 | Weak. Platelet GPIbα gain-of-function defect. Factor VIII is carried by VWF, so there is an indirect link only. |
| Glanzmann thrombasthenia | 0.9996 | Weak. Integrin αIIbβ3 defect. Standard therapy is platelet transfusion or recombinant factor VIIa. |
| Acquired coagulation factor deficiency | 0.9988 | Most plausible. Factor VIII could in principle treat an acquired deficiency, but inhibitory autoantibodies (acquired hemophilia A) often neutralize it, and the category also includes deficiencies of other factors. |
| Scott syndrome | 0.9986 | Weak. Defective platelet phosphatidylserine exposure with normal factor VIII levels. |
| Bleeding diathesis due to a collagen receptor defect | 0.9973 | Weak. Platelet-intrinsic defect. |
| Hemorrhagic disorder due to a constitutional thrombocytopenia | 0.9972 | Weak. Bleeding stems from low platelet count, not factor VIII deficiency. |
| "Flood factor deficiency" | 0.9911 | Cannot be assessed. The term is not a recognized standard name and the entity needs clarification. |

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02309483 | XYNTHA | MOROCTOCOG ALFA | Marketed |
| 02309491 | XYNTHA | MOROCTOCOG ALFA | Marketed |
| 02374064 | XYNTHA SOLOFUSE | MOROCTOCOG ALFA | Marketed |
| 02374072 | XYNTHA SOLOFUSE | MOROCTOCOG ALFA | Marketed |
| 02374080 | XYNTHA SOLOFUSE | MOROCTOCOG ALFA | Marketed |
| 02374099 | XYNTHA SOLOFUSE | MOROCTOCOG ALFA | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lic-20261124b-moroctocog_alfa-1 -->

> **Review correction (2026-11-24)**: Originally stated: "A sixth license (DIN 02374064, XYNTHA SOLOFUSE) is also valid." Removed: it referred to the earlier licence table, which showed only some of the DINs (for example "the sixth", "the remaining …", "shown here"). The table under Canada Market Information is now generated from the Health Canada DPD data and lists every DIN in the data with its current status. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261124b-moroctocog_alfa-1 -->

The DINs in the table above are single-ingredient products; the table shows the current status of each in the DPD.

<!-- review:begin ca-lic-20261201s-moroctocog_alfa-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All six licenses are single-ingredient products with valid status and none are cancelled." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-moroctocog_alfa-1 -->

<!-- review:begin ca-lsmpc-20261225-moroctocog_alfa-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for XYNTHA (DIN 02309483), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Xyntha, Antihemophilic Factor (Recombinant) \[BDDrFVIII\] is indicated for:
>  the control and prevention of hemorrhagic episodes

Source: [XYNTHA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00068559.PDF), section 1 INDICATIONS; DIN 02309483; product monograph date 2022-11-17; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-moroctocog_alfa-1 -->

<!-- review:begin ca-lsmpcfr-20261225-moroctocog_alfa-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for XYNTHA (DIN 02309483), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Le facteur antihémophilique recombinant (BDDrFVIII) Xyntha est indiqué pour :
> • le traitement et la prévention des hémorragies;
> • la prophylaxie régulière ou périopératoire chez les patients atteints d’hémophilie A (déficit congénital en facteur VIII).

Source: [XYNTHA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00068671.PDF), section 1 INDICATIONS (French product monograph); DIN 02309483; product monograph date 2022-11-17; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-moroctocog_alfa-1 -->

## Safety Considerations

No drug interactions were found in the data compiled for this report, and no disease-specific contraindications were recorded from the knowledge graph.

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by a TxGNN model (deep learning) score, with no clinical trials or publications. Primary platelet release disorder is a platelet-intrinsic defect with normal factor VIII activity, so there is no clear mechanistic reason for factor VIII replacement to help. Among the other predicted indications, acquired coagulation factor deficiency is the most plausible but still lacks any supporting evidence.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Mechanism of action data (for example from DrugBank) to support a mechanistic-link analysis
- Dosage form and approved indication text for the Canadian licenses
- Clarification of the ambiguous "flood factor deficiency" entry
- Any clinical or preclinical evidence for factor VIII in the predicted conditions, with priority on acquired coagulation factor deficiency
- Route-of-administration compatibility assessment

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL2109137 (moroctocog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2109137) |
| 2026-11-24 | Removed: "A sixth license (DIN 02374064, XYNTHA SOLOFUSE) is also valid." | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-01 | „All six licenses are single-ingredient products with valid status and none are cancelled.“ → „The DINs in the table above are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for XYNTHA added as a quotation | Added a sourced section | [XYNTHA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00068559.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for XYNTHA added as a quotation | Added a sourced section | [XYNTHA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00068671.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

