---
layout: default
title: Ceritinib
parent: Model Prediction Only (L5)
nav_order: 174
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Ceritinib: predicted new indication fibromatosis, gingival (evidence level L5). Approved use: Non-small cell lung cancer (ALK-positive)"
monitor_inn: "CERITINIB"
predicted_indications: ["fibromatosis, gingival", "fibroma of lung", "hamartoma of lung", "lung benign neoplasm", "pulmonary sulcus neoplasm", "lung germ cell tumor", "inclusion body myopathy with early-onset Paget disease with or without frontotemporal dementia", "Leukomelanoderma-infantilism-intellectual disability-hypodontia-hypotrichosis syndrome", "junctional epidermolysis bullosa"]
---

# Ceritinib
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

## Ceritinib: From Non-Small Cell Lung Cancer to fibromatosis, gingival
{: .text-alpha }

## One-Sentence Summary

Ceritinib is an oral ALK/ROS1 kinase inhibitor, originally used to treat ALK-positive non-small cell lung cancer.
The TxGNN model (deep learning) predicts it may be effective for **gingival fibromatosis**, but this is a model-based prediction only.
There are **0 clinical trials** and **0 publications** supporting this specific indication, so the evidence is very weak.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Non-small cell lung cancer (ALK-positive) |
| Predicted New Indication | Gingival fibromatosis |
| TxGNN Prediction Score | 0.9986 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for ceritinib: "Ceritinib is a kinase inhibitor. Targets of ceritinib inhibition identified in either biochemical or cellular assays at clinically relevant concentrations include ALK, insulin-like growth factor 1 receptor (IGF-1R), insulin receptor (InsR), and ROS1." ([DailyMed: Zykadia (ceritinib) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fff5d805-4ffd-4e8e-8e63-6f129697563e), label version 2026-10-28; accessed 2026-11-19.) Based on known information, ceritinib is a kinase inhibitor targeting ALK and ROS1, and its efficacy in ALK-rearranged non-small cell lung cancer has been established.

No mechanistic link has been identified between ALK/ROS1 inhibition and gingival fibromatosis, which is a benign overgrowth of gum tissue. The very high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological or clinical evidence. The prediction should be treated as a hypothesis only.

Other predicted indications in the top 10 fall into three groups:
- **Lung tumours** (lung hilum carcinoma, pulmonary sulcus neoplasm): these are likely subsets of the already approved NSCLC indication rather than true new uses.
- **Benign or rare lung and other tumours** (fibroma of lung, hamartoma of lung, lung benign neoplasm, lung germ cell tumour): no direct evidence supports benefit.
- **Unrelated genetic disorders** (e.g. junctional epidermolysis bullosa, VCP-related inclusion body myopathy): no known link to ALK inhibition.

## Clinical Trial Evidence

Currently no related clinical trials registered for gingival fibromatosis.

## Literature Evidence

Currently no related literature available for gingival fibromatosis.

For context, the literature retrieved for other predicted indications mainly covers ceritinib in its approved NSCLC use. This includes the ASCEND-4 phase 3 randomised trial ([PMID 28126333](https://pubmed.ncbi.nlm.nih.gov/28126333/), Lancet, 2017), which compared first-line ceritinib with platinum-based chemotherapy in ALK-rearranged NSCLC. It does not support the predicted new indication.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02436779 | ZYKADIA | CERITINIB | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-ceritinib-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for ZYKADIA (DIN 02436779), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> ZYKADIA® (ceritinib) as monotherapy is indicated for:
> • the first-line treatment of adult patients with anaplastic lymphoma kinase (ALK)-positive locally advanced (not amenable to curative therapy) or metastatic non-small cell lung cancer (NSCLC)
> • the treatment of adult patients with ALK-positive locally advanced (not amenable to curative therapy) or metastatic NSCLC who have progressed on or who were intolerant to crizotinib

Source: [ZYKADIA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082721.PDF), section 1 INDICATIONS; DIN 02436779; product monograph date 2025-12-10; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-ceritinib-1 -->

<!-- review:begin ca-lsmpcfr-20261225-ceritinib-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for ZYKADIA (DIN 02436779), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> ZYKADIAMD (céritinib) en monothérapie est indiqué pour :
> • le traitement de première intention des patients adultes atteints d’un cancer du poumon non à petites cellules (CPNPC) ALK (anaplastic lymphoma kinase)-positif, localement avancé (pour lequel il n’existe aucun traitement curatif) ou métastatique;
> • le traitement des patients adultes atteints d’un CPNPC ALK-positif localement avancé (pour lequel il n’existe aucun traitement curatif) ou métastatique qui a évolué malgré l’emploi du crizotinib ou lorsque ce médicament n’a pas été toléré.

Source: [ZYKADIA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082977.PDF), section 1 INDICATIONS (French product monograph); DIN 02436779; product monograph date 2025-12-10; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-ceritinib-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (ALK/ROS1 tyrosine kinase inhibitor) |
| Myelosuppression Risk | Please refer to the package insert warnings and precautions |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Please refer to the package insert; literature flags QT prolongation, hypersensitivity/interstitial lung disease, and renal effects of ALK inhibitors as areas for monitoring |
| Handling Protection | Please refer to the package insert warnings and precautions |

## Safety Considerations

**Drug Interactions** (100 interactions recorded; examples shown):
- **Major**: triamcinolone, budesonide
- **Moderate**: acid-suppressing drugs (famotidine, ranitidine, omeprazole, rabeprazole), other corticosteroids (dexamethasone, hydrocortisone, betamethasone), diabetes drugs (metformin, pioglitazone, alogliptin, acarbose, canagliflozin, albiglutide), aprepitant, loperamide, bisacodyl

A published study has specifically assessed the interaction between ceritinib and proton pump inhibitors ([PMID 28424965](https://pubmed.ncbi.nlm.nih.gov/28424965/)).

Literature also flags QT prolongation with tyrosine kinase inhibitors including ceritinib, and a case of ceritinib hypersensitivity with diffuse infiltrative lung disease. Please refer to the package insert for full warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a score from the TxGNN model (deep learning), which may reflect similarities the model learned between related diseases, not biological evidence. There are no clinical trials or publications for gingival fibromatosis, and no plausible mechanistic link to ALK/ROS1 inhibition. Ceritinib also carries substantial safety and interaction burdens, which are hard to justify for a benign condition.

**To proceed, the following is needed:**
- Mechanism of action data and a biological rationale connecting ALK/ROS1 signalling to gingival fibromatosis
- Preclinical or case-level evidence in the proposed indication
- Health Canada package insert warnings and contraindications
- A benefit-risk assessment, given the safety profile in a benign condition
- Evaluation of whether the lung-tumour predictions (hilum carcinoma, pulmonary sulcus neoplasm) are already covered by the approved NSCLC indication

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Zykadia (ceritinib) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fff5d805-4ffd-4e8e-8e63-6f129697563e) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for ZYKADIA added as a quotation | Added a sourced section | [ZYKADIA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082721.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for ZYKADIA added as a quotation | Added a sourced section | [ZYKADIA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082977.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

