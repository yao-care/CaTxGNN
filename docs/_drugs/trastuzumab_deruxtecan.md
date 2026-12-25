---
layout: default
title: Trastuzumab Deruxtecan
parent: Model Prediction Only (L5)
nav_order: 933
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Trastuzumab Deruxtecan: predicted new indication Drug-induced osteoporosis (evidence level L5). Approved use: Not available in the compiled data"
monitor_inn: "Trastuzumab deruxtecan"
predicted_indications: ["drug-induced osteoporosis"]
---

# Trastuzumab Deruxtecan
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **1** 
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

## Trastuzumab Deruxtecan: From HER2-Directed Cancer Therapy to Drug-Induced Osteoporosis
{: .text-alpha }

## One-Sentence Summary

Trastuzumab deruxtecan is a HER2-directed antibody-drug conjugate listed in the Health Canada Drug Product Database (DPD) as ENHERTU. The approved indication text was not available in the data compiled for this report.
The TxGNN model (deep learning) predicts it may be effective for **drug-induced osteoporosis**, but **no clinical trials and no publications** currently support this prediction. The score comes from the model and may reflect similarities the model learned between related diseases, not biological evidence.

<!-- review:begin ca-lic-20261201s-trastuzumab_deruxtecan-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Trastuzumab deruxtecan is a HER2-directed antibody-drug conjugate marketed in Canada as ENHERTU." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-trastuzumab_deruxtecan-1 -->

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not available in the compiled data (the Canadian license record has no indication text) |
| Predicted New Indication | Drug-induced osteoporosis |
| TxGNN Prediction Score | 0.9931 |
| Evidence Level | L5 (model prediction only) |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for trastuzumab deruxtecan: "Fam-trastuzumab deruxtecan-nxki is a HER2-directed antibody-drug conjugate. The antibody is a humanized anti-HER2 IgG1. The small molecule, DXd, is a topoisomerase I inhibitor attached to the antibody by a cleavable linker." ([DailyMed: Enhertu (fam-trastuzumab deruxtecan-nxki) prescribing information, Daiichi Sankyo Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7e67e73e-ddf4-4e4d-8b50-09d7514910b6), label version 2026-05-15; accessed 2026-11-19.) Based on general knowledge, trastuzumab deruxtecan is a HER2-directed antibody-drug conjugate that delivers a topoisomerase I inhibitor payload to HER2-expressing cells. Its use is in HER2-expressing cancers, notably breast cancer.

The prediction is difficult to justify mechanistically. No plausible link between a HER2-targeted cytotoxic conjugate and bone metabolism or drug-induced bone loss is evident. The high score (rank 11,995 in the model's ordering) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. It should not be read as evidence of benefit.

---

## Clinical Trial Evidence

Currently no related clinical trials registered for drug-induced osteoporosis.

---

## Literature Evidence

Currently no related literature available for drug-induced osteoporosis.

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02514400 | ENHERTU | TRASTUZUMAB DERUXTECAN | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-trastuzumab_deruxtecan-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for ENHERTU (DIN 02514400), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> ENHERTU (trastuzumab deruxtecan for injection) is indicated for:
> HER2-Positive Early Breast Cancer
> • the neoadjuvant treatment of adult patients with HER2-positive (IHC 3+ or ISH+) locally advanced Stage II (high-risk) or Stage III breast cancer, followed by THP (a taxane, trastuzumab, and pertuzumab) (see 14 Clinical Trials).
> • as monotherapy for the treatment of adult patients with high risk HER2-positive (IHC 3+ or ISH+) breast cancer who have residual invasive disease after neoadjuvant taxane- based chemotherapy and HER2-targeted treatment (trastuzumab-based treatment) (see 14 Clinical Trials).

Source: [ENHERTU — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00087117.PDF), section 1 INDICATIONS; DIN 02514400; product monograph date 2026-12-21; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-trastuzumab_deruxtecan-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Antibody-drug conjugate with a cytotoxic topoisomerase I inhibitor payload (targeted therapy delivering a cytotoxic agent) |
| Myelosuppression Risk | Please refer to the package insert warnings and precautions |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Please refer to the package insert warnings and precautions; haematological parameters and respiratory status are generally relevant |
| Handling Protection | Follow institutional cytotoxic drug handling regulations |

---

## Safety Considerations

- **Drug Interactions**: The interaction query found 42 interacting drugs in total. Examples flagged as **Major** include deferiprone, samarium (153Sm) lexidronam, adalimumab, baricitinib, certolizumab pegol, cladribine, leflunomide, and natalizumab. Examples flagged as **Moderate** include palifermin, strontium chloride Sr-89, roflumilast, chloramphenicol, alefacept, alemtuzumab, anakinra, azathioprine, canakinumab, dimethyl fumarate, and niraparib. Many involve immunosuppressive or myelosuppressive agents.
- **Respiratory risk**: The retrieved literature includes case reports of interstitial lung disease and pneumonitis associated with this drug, which is relevant to any airway-related use.
- **Other reported adverse events**: Case reports describe reversible Fanconi syndrome and dermatomyositis with interstitial pneumonia.

Please refer to the package insert for full warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction for drug-induced osteoporosis has no clinical, literature, or mechanistic support (Evidence Level L5). A systemic cytotoxic ADC with known serious toxicities, including lung toxicity, offers an unfavourable risk-benefit profile for a non-oncologic bone condition.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Mechanism of action data and the approved indication text for the Canadian license
- Preclinical or mechanistic evidence linking the drug to bone metabolism
- A risk-benefit assessment justifying systemic cytotoxic exposure in a non-oncology population
- Any registered trials or published studies for the predicted indication

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Enhertu (fam-trastuzumab deruxtecan-nxki) prescribing information, Daiichi Sankyo Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7e67e73e-ddf4-4e4d-8b50-09d7514910b6) |
| 2026-12-01 | „Trastuzumab deruxtecan is a HER2-directed antibody-drug conjugate marketed in Canada as E…“ → „Trastuzumab deruxtecan is a HER2-directed antibody-drug conjugate listed in the Health Ca…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for ENHERTU added as a quotation | Added a sourced section | [ENHERTU — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00087117.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

