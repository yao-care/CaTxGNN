---
layout: default
title: Deoxycholic Acid
parent: Model Prediction Only (L5)
nav_order: 260
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
description: "Deoxycholic Acid: predicted new indication autosomal dominant familial hematuria-retinal arteriolar tortuosity-contractures syndrome (evidence level L5). Approved use: Not available in the compiled data"
monitor_inn: "DEOXYCHOLIC ACID"
predicted_indications: ["autosomal dominant familial hematuria-retinal arteriolar tortuosity-contractures syndrome", "brain small vessel disease 1 with or without ocular anomalies", "diabetic nephropathy"]
---

# Deoxycholic Acid
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **3** 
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

## Deoxycholic Acid: From an Unspecified Original Indication to autosomal dominant familial hematuria-retinal arteriolar tortuosity-contractures syndrome
{: .text-alpha }

## One-Sentence Summary

Deoxycholic acid is a secondary bile acid with cell-membrane-disrupting (cytolytic) activity, listed in the Health Canada Drug Product Database (DPD) as a single-ingredient product (BELKYRA). The approved indication text is not available in the data compiled for this report.
The TxGNN model gives its highest-ranked predictions to two rare COL4A1-related vascular disorders, but these have no supporting studies. The most actionable lead is **diabetic nephropathy**, which has **0 clinical trials** and **4 publications**, all indirect (bile acid metabolism studies, none testing deoxycholic acid as a treatment).

<!-- review:begin ca-lic-20261201s-deoxycholic_acid-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Deoxycholic acid is a secondary bile acid with cell-membrane-disrupting (cytolytic) activity, marketed in Canada as a single-ingredient product (BELKYRA)." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-deoxycholic_acid-1 -->

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not available in the compiled data (the Canadian license record has no indication text) |
| Predicted New Indication | Autosomal dominant familial hematuria-retinal arteriolar tortuosity-contractures syndrome (rank 1); diabetic nephropathy is the only prediction with literature (rank 3) |
| TxGNN Prediction Score | 0.9949 (rank 1); 0.9932 for diabetic nephropathy (rank 3) |
| Evidence Level | L5 for rank 1 (model prediction only); L4 for diabetic nephropathy |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for deoxycholic acid: "KYBELLA is a cytolytic drug, which when injected into submental fat - in patients with moderate to severe convexity or fullness associated with submental fat - physically destroys the cell membrane causing lysis." ([DailyMed: Kybella (deoxycholic acid) prescribing information, Kythera Biopharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fe431ed4-ea6f-4e99-b4bc-ec25ae7b8553), label version 2026-09-11; accessed 2026-11-19.) Deoxycholic acid is a secondary bile acid with known cytolytic, membrane-disrupting activity. Because the original indication is not recorded in the compiled data, the link between its established use and the predicted indications cannot be assessed.

**Rank 1 and rank 2 predictions (COL4A1-related disorders).** The top prediction is a rare monogenic disorder of the vascular basement membrane (collagen IV), and rank 2 (brain small vessel disease 1 with or without ocular anomalies) is also COL4A1-related. No known pathway connects deoxycholic acid to this pathology. The two high scores (both 0.9949) come from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

**Rank 3 prediction (diabetic nephropathy).** The retrieved publications link altered bile acid metabolism to diabetic kidney disease. Bile acid signalling through FXR and TGR5 is plausibly relevant to renal inflammation, lipid handling and fibrosis. None of the publications tests deoxycholic acid as a treatment. It may be a biomarker or pathway participant, and whether its effect is protective or harmful is unresolved. Its role as a cytolytic injectable agent also raises a safety question for systemic use.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Literature exists only for diabetic nephropathy (rank 3). Ranks 1 and 2 have no publications.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [39384774](https://pubmed.ncbi.nlm.nih.gov/39384774/) | 2024 | Clinical observational | Nutrition & Diabetes | Metabolomic profiling of bile acids in patients with diabetic kidney disease, showing step-wise changes in bile acid metabolism as the disease progresses |
| [38377553](https://pubmed.ncbi.nlm.nih.gov/38377553/) | 2024 | Preclinical | ACS Biomaterials Science & Engineering | Nanoparticles absorbed through the intestine to reduce oxidative stress and vasoconstriction in diabetic nephropathy |
| [36996678](https://pubmed.ncbi.nlm.nih.gov/36996678/) | 2023 | Preclinical | Biomedicine & Pharmacotherapy | Relaxin showed renoprotective effects in diabetic mice, accompanied by increased bile acid levels |
| [33378964](https://pubmed.ncbi.nlm.nih.gov/33378964/) | 2021 | Preclinical | Biomedicine & Pharmacotherapy | QiDiTangShen granules altered gut microbiome composition and improved bile acid profiles in a diabetic nephropathy mouse model |

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02443910 | BELKYRA | DEOXYCHOLIC ACID | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-deoxycholic_acid-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for BELKYRA (DIN 02443910), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> BELKYRA® (deoxycholic acid injection) is indicated for:
> • Improvement in the appearance of moderate to severe convexity or fullness associated with submental fat (SMF) in adults.

Source: [BELKYRA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080653.PDF), section 1 INDICATIONS; DIN 02443910; product monograph date 2025-05-27; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-deoxycholic_acid-1 -->

<!-- review:begin ca-lsmpcfr-20261225-deoxycholic_acid-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for BELKYRA (DIN 02443910), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> BELKYRA® (acide déoxycholique pour injection) est indiqué pour :
> • améliorer l’apparence de la convexité ou de la rondeur modérée ou importante associée à la graisse sous-mentonnière chez les adultes.

Source: [BELKYRA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080877.PDF), section 1 INDICATIONS (French product monograph); DIN 02443910; product monograph date 2025-05-27; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-deoxycholic_acid-1 -->

## Safety Considerations

**Drug Interactions**: 67 interactions were identified. The 20 listed in the compiled data are all rated Moderate, and most involve agents that affect bleeding or clotting:
- Antiplatelet agents: acetylsalicylic acid, clopidogrel, cilostazol, abciximab, cangrelor, caplacizumab
- Anticoagulants: apixaban, betrixaban, dalteparin, fondaparinux, danaparoid, argatroban, bivalirudin, desirudin, antithrombin III human
- Thrombolytics: alteplase, anistreplase
- Radiolabelled antibodies: ibritumomab tiuxetan, tositumomab, tositumomab (I-131)

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The top two predictions have no supporting studies and no plausible mechanism. The diabetic nephropathy prediction has only indirect, mostly preclinical evidence on bile acid metabolism, and none of it tests deoxycholic acid. The package insert safety data and the original indication are also missing, which blocks safety screening.

**To proceed, the following is needed:**
- Health Canada package insert (warnings, contraindications and approved indication)
- Mechanism of action data for deoxycholic acid (for example, from DrugBank)
- Studies directly testing deoxycholic acid, or its FXR/TGR5 signalling, in diabetic kidney disease models
- A safety assessment of systemic exposure, given the drug's cytolytic activity and its route of administration
- Route compatibility assessment for the predicted indications (currently pending)

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Kybella (deoxycholic acid) prescribing information, Kythera Biopharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fe431ed4-ea6f-4e99-b4bc-ec25ae7b8553) |
| 2026-12-01 | „Deoxycholic acid is a secondary bile acid with cell-membrane-disrupting (cytolytic) activ…“ → „Deoxycholic acid is a secondary bile acid with cell-membrane-disrupting (cytolytic) activ…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for BELKYRA added as a quotation | Added a sourced section | [BELKYRA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080653.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for BELKYRA added as a quotation | Added a sourced section | [BELKYRA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080877.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

