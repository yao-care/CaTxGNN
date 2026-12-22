---
layout: default
title: Epirubicin Hydrochloride
parent: Model Prediction Only (L5)
nav_order: 397
evidence_level: L5
indication_count: 7
drugbank_id: DB00445
monitor_inn: "Epirubicin"
predicted_indications: ["primary pulmonary lymphoma", "well-differentiated fetal adenocarcinoma of the lung", "small cell lung carcinoma", "pulmonary blastoma", "lung mixed small cell and squamous cell carcinoma", "myeloid leukemia", "upper aerodigestive tract neoplasm"]
last_modified_at: 2026-12-22
description: "Epirubicin Hydrochloride: predicted new indication Primary pulmonary lymphoma (evidence level L5). In Canada: 1 DIN (1 marketed)"
---

# Epirubicin Hydrochloride
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **7** 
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

## Epirubicin Hydrochloride: Primary pulmonary lymphoma
{: .text-alpha }

## One-Sentence Summary

Epirubicin hydrochloride is an anthracycline cytotoxic chemotherapy agent that is marketed in Canada. The TxGNN model predicts it may be useful for **primary pulmonary lymphoma**, with a prediction score of 0.9971. No clinical trials are registered for this disease, and the 6 retrieved publications are mostly general lymphoma literature, so the support is **limited**.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Primary pulmonary lymphoma |
| TxGNN Prediction Score | 0.9971 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for epirubicin hydrochloride: "Epirubicin is an anthracycline cytotoxic agent. Although it is known that anthracyclines can interfere with a number of biochemical and biological functions within eukaryotic cells, the precise mechanisms of epirubicin's cytotoxic and/or antiproliferative properties have not been completely elucidated." ([DailyMed: Ellence (epirubicin hydrochloride) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0a03c798-a652-4895-b29c-3b521a89ba42), label version 2026-07-24; accessed 2026-12-21.) Epirubicin is the 4' epimer of doxorubicin, an anthracycline that acts as a topoisomerase II poison and DNA intercalator. Other anthracyclines are core components of lymphoma regimens, and epirubicin itself has appeared in regimens such as CEOP and VEBEP. This gives a plausible class-level link to lymphoid malignancies.

The link is weaker than it first appears. The retrieved literature consists of a drug review, general lymphoma cohorts, and case reports. None of it is specific to epirubicin in primary pulmonary lymphoma. Current standard care for aggressive B-cell lymphomas is rituximab plus doxorubicin-based regimens (R-CHOP, Pola-R-CHP). The added value of epirubicin over these established options is therefore unclear.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [7686469](https://pubmed.ncbi.nlm.nih.gov/7686469/) | 1993 | Review | Drugs | Review of epirubicin pharmacology and use in cancer chemotherapy. It showed response rates and survival similar to doxorubicin regimens in several solid tumours. It is not specific to pulmonary lymphoma. |
| [10526668](https://pubmed.ncbi.nlm.nih.gov/10526668/) | 1999 | Cohort | The Cancer Journal from Scientific American | Pilot study of the intensive VEBEP regimen plus involved-field radiotherapy in advanced Hodgkin's disease. It is a general lymphoma study, not a pulmonary one. |
| [1866500](https://pubmed.ncbi.nlm.nih.gov/1866500/) | 1991 | Case report | Revista de Investigación Clínica | Single case of primary non-Hodgkin's lymphoma of the lung with pleural effusion. The available abstract does not show epirubicin use. |
| [36237246](https://pubmed.ncbi.nlm.nih.gov/36237246/) | 2022 | Case report | Translational Cancer Research | Misdiagnosed primary MALT lymphoma of the pleura. It concerns diagnosis, not epirubicin treatment. |
| [39192408](https://pubmed.ncbi.nlm.nih.gov/39192408/) | 2024 | Cohort | Zhongguo Shi Yan Xue Ye Xue Za Zhi | Retrospective analysis of primary extranodal DLBCL in the rituximab era. It describes clinical features and prognostic factors. |
| [40728626](https://pubmed.ncbi.nlm.nih.gov/40728626/) | 2025 | Cohort | Annals of Hematology | Retrospective series of 117 DLBCL patients given first-line Pola-R-CHP. It reflects current doxorubicin-based standard care, not epirubicin. |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02324091 | EPIRUBICIN FOR INJECTION | EPIRUBICIN HYDROCHLORIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Conventional cytotoxic (anthracycline class, topoisomerase II inhibitor) |
| Myelosuppression Risk | High (neutropenia is the main concern for this class) |
| Emetogenicity Classification | Moderate to high, depending on dose |
| Monitoring Items | CBC with differential, cardiac function (anthracycline cardiotoxicity is dose-dependent), liver and renal function |
| Handling Protection | Must follow cytotoxic drug handling regulations |

Please also refer to the package insert warnings and precautions. The classifications above are based on the drug class, not on product-specific data compiled for this report.

---

## Safety Considerations

Please refer to the package insert for safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a high model score, but there are no registered trials. The only disease-specific publication is a single case report that does not show epirubicin use, so the evidence level is L5. Established doxorubicin-based, rituximab-containing regimens already serve as standard care, and the added value of epirubicin is unclear.

**To proceed, the following is needed:**
- Epirubicin-specific clinical data in primary pulmonary lymphoma, such as case series or trials
- Mechanism of action data and a mechanistic comparison with doxorubicin-based standard regimens
- Package insert warnings and contraindications from Health Canada, so safety screening can be completed
- A cardiac and haematological safety monitoring plan if a study is considered

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Ellence (epirubicin hydrochloride) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0a03c798-a652-4895-b29c-3b521a89ba42) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

