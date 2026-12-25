---
layout: default
title: Epirubicin
parent: Model Prediction Only (L5)
nav_order: 337
drugbank_id: DB00445
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
monitor_inn: "Epirubicin"
predicted_indications: ["primary pulmonary lymphoma", "well-differentiated fetal adenocarcinoma of the lung", "small cell lung carcinoma", "pulmonary blastoma", "lung mixed small cell and squamous cell carcinoma", "myeloid leukemia", "upper aerodigestive tract neoplasm"]
description: "Epirubicin: predicted new indication Primary pulmonary lymphoma (evidence level L5). In Canada: 1 DIN (1 marketed)"
---

# Epirubicin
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

## Epirubicin: Primary pulmonary lymphoma
{: .text-alpha }

## One-Sentence Summary

Epirubicin is an anthracycline chemotherapy drug that damages cancer cell DNA by inhibiting topoisomerase II.
The TxGNN model predicts it may be useful for **primary pulmonary lymphoma**, but **no clinical trials** are registered and no study found tests epirubicin in this disease, so the evidence level is **L5** (model prediction only).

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

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for epirubicin: "Epirubicin is an anthracycline cytotoxic agent. Although it is known that anthracyclines can interfere with a number of biochemical and biological functions within eukaryotic cells, the precise mechanisms of epirubicin's cytotoxic and/or antiproliferative properties have not been completely elucidated." ([DailyMed: Ellence (epirubicin hydrochloride) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0a03c798-a652-4895-b29c-3b521a89ba42), label version 2026-07-24; accessed 2026-11-19.) Epirubicin belongs to the anthracycline class (a topoisomerase II inhibitor and DNA intercalator), and drugs of this class are used in some lymphoma regimens, such as CEOP and VEBEP. This gives a plausible biological link to lymphoid malignancies, including primary pulmonary lymphoma.

The link is indirect, however. The modern standard for diffuse large B-cell lymphoma is built on doxorubicin (R-CHOP, Pola-R-CHP), not epirubicin, and epirubicin has not been specifically evaluated in primary pulmonary lymphoma. The high model score should therefore be treated as a hypothesis, not as evidence of benefit.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

None of the retrieved publications tests epirubicin in primary pulmonary lymphoma. The most relevant items are listed below.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [7686469](https://pubmed.ncbi.nlm.nih.gov/7686469/) | 1993 | Review | Drugs | General review of epirubicin pharmacology and use in cancer chemotherapy; not specific to lung lymphoma |
| [39192408](https://pubmed.ncbi.nlm.nih.gov/39192408/) | 2024 | Cohort | Zhongguo Shi Yan Xue Ye Xue Za Zhi | Retrospective single-centre analysis of primary extranodal DLBCL in the rituximab era |
| [40728626](https://pubmed.ncbi.nlm.nih.gov/40728626/) | 2025 | Cohort | Annals of Hematology | Pola-R-CHP (doxorubicin-based) in first-line DLBCL, 117 patients retrospectively |
| [10526668](https://pubmed.ncbi.nlm.nih.gov/10526668/) | 1999 | Cohort | The Cancer Journal from Scientific American | VEBEP plus involved-field radiotherapy in advanced Hodgkin's disease |
| [1866500](https://pubmed.ncbi.nlm.nih.gov/1866500/) | 1991 | Case report | Revista de Investigacion Clinica | Case of primary non-Hodgkin's lymphoma of the lung |
| [36237246](https://pubmed.ncbi.nlm.nih.gov/36237246/) | 2022 | Case report | Translational Cancer Research | Pleural MALT lymphoma, misdiagnosis case report and review |

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02324091 | EPIRUBICIN FOR INJECTION | EPIRUBICIN HYDROCHLORIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-epirubicin-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for EPIRUBICIN HYDROCHLORIDE INJECTION (DIN 02324091), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Epirubicin hydrochloride has been used successfully as a single agent and in combination with other chemotherapeutic agents to produce regression in a variety of tumour types such as lymphoma, lung, cancer of the breast, ovary and stomach.

Source: [EPIRUBICIN HYDROCHLORIDE INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084439.PDF), section 1 INDICATIONS; DIN 02324091; product monograph date 2026-04-24; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-epirubicin-1 -->

<!-- review:begin ca-lsmpcfr-20261225-epirubicin-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for EPIRUBICIN HYDROCHLORIDE INJECTION (DIN 02324091), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Le chlorhydrate d’épirubicine a été employé avec succès seul ou en association avec d’autres agents chimiothérapeutiques en vue d’obtenir la régression de divers types de tumeurs comme le lymphome et les cancers du poumon, du sein, de l’ovaire et de l’estomac.
> L’emploi de CHLORHYDRATE D’ÉPIRUBICINE INJECTABLE (chlorhydrate d’épirubicine) est recommandé dans le traitement du cancer du sein métastatique.

Source: [EPIRUBICIN HYDROCHLORIDE INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084772.PDF), section 1 INDICATIONS (French product monograph); DIN 02324091; product monograph date 2026-04-24; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-epirubicin-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Conventional cytotoxic (anthracycline) |
| Myelosuppression Risk | High (myelosuppression is a recognised dose-limiting effect of anthracyclines) |
| Emetogenicity Classification | Moderate |
| Monitoring Items | CBC with differential, liver and renal function, cardiac function |
| Handling Protection | Must follow cytotoxic drug handling regulations |

## Safety Considerations

- **Drug Interactions**: 100 interactions were found in the interaction database. Major-level interactions in the listed results include cimetidine and dolasetron. Many others are moderate, for example acarbose, famotidine, pioglitazone, loperamide, bupropion, clarithromycin, levofloxacin and naltrexone.

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a high model score alone (evidence level L5). No trial is registered and no study directly tests epirubicin in primary pulmonary lymphoma. Doxorubicin-based regimens remain the standard for related lymphomas.

**To proceed, the following is needed:**
- Disease-specific clinical or preclinical data on epirubicin in primary pulmonary lymphoma
- Mechanism-of-action data and package insert warnings and contraindications
- A comparison with current standard lymphoma regimens, including cardiotoxicity and secondary leukaemia risk

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Ellence (epirubicin hydrochloride) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0a03c798-a652-4895-b29c-3b521a89ba42) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for EPIRUBICIN HYDROCHLORIDE INJECTION added as a quotation | Added a sourced section | [EPIRUBICIN HYDROCHLORIDE INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084439.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for EPIRUBICIN HYDROCHLORIDE INJECTION added as a quotation | Added a sourced section | [EPIRUBICIN HYDROCHLORIDE INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084772.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

