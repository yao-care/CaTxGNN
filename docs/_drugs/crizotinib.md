---
layout: default
title: Crizotinib
parent: Model Prediction Only (L5)
nav_order: 227
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Crizotinib: predicted new indication Fibromatosis, gingival (evidence level L5). Approved use: Non-small cell lung carcinoma / lung cancer"
monitor_inn: "CRIZOTINIB"
predicted_indications: ["fibromatosis, gingival", "fibroma of lung", "hamartoma of lung", "lung benign neoplasm", "pulmonary sulcus neoplasm", "lung germ cell tumor", "inclusion body myopathy with early-onset Paget disease with or without frontotemporal dementia", "junctional epidermolysis bullosa", "Leukomelanoderma-infantilism-intellectual disability-hypodontia-hypotrichosis syndrome"]
---

# Crizotinib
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

## Crizotinib: From Non-Small Cell Lung Cancer to Fibromatosis, Gingival
{: .text-alpha }

## One-Sentence Summary

Crizotinib is a targeted kinase inhibitor, originally used to treat non-small cell lung carcinoma (ALK-positive and ROS1-positive disease).
The TxGNN model predicts it may be effective for **gingival fibromatosis** (score 0.9981), but **no clinical trials and no publications** currently support this prediction.
It is a computational signal only and should be treated as a hypothesis.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Non-small cell lung carcinoma / lung cancer (the Canadian licence records list no indication text) |
| Predicted New Indication | Fibromatosis, gingival |
| TxGNN Prediction Score | 0.9981 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for crizotinib: "Crizotinib is an inhibitor of receptor tyrosine kinases including ALK, Hepatocyte Growth Factor Receptor (HGFR, c-Met), ROS1 (c-ros), and Recepteur d'Origine Nantais (RON). Translocations can affect the ALK gene resulting in the expression of oncogenic fusion proteins." ([DailyMed: Xalkori (crizotinib) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2a51b0de-47d6-455e-a94c-d2c737b04ff7), label version 2026-10-29; accessed 2026-11-19.) From the published literature, crizotinib is an ATP-competitive small-molecule inhibitor of the receptor tyrosine kinases ALK, ROS1 and c-MET. It is approved for ALK-rearranged and ROS1-rearranged non-small cell lung cancer.

Gingival fibromatosis is a benign overgrowth of gum connective tissue. It is not an ALK-, ROS1- or MET-driven malignancy, and the data show no plausible link between these targets and this condition. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence, and it has no clinical or literature support. The prediction should be regarded as speculative.

Other lower-ranked predictions have some indirect evidence. Examples are lung germ cell tumor, where two broad ALK-altered tumor trials exist, and lung hilum carcinoma, where case reports in ROS1/ALK-positive lung adenocarcinoma overlap with the existing lung cancer indication. These do not change the assessment for the top-ranked indication.

---

## Clinical Trial Evidence

Currently no related clinical trials registered for gingival fibromatosis.

---

## Literature Evidence

Currently no related literature available for gingival fibromatosis.

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02384256 | XALKORI | CRIZOTINIB | Marketed |
| 02384264 | XALKORI | CRIZOTINIB | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The DINs in the table above are single-ingredient products; the table shows the current status of each in the DPD.

<!-- review:begin ca-lic-20261201s-crizotinib-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Both licences are valid single-ingredient products. None are cancelled." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-crizotinib-1 -->

---

<!-- review:begin ca-lsmpc-20261225-crizotinib-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for XALKORI (DIN 02384256), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> XALKORI (crizotinib) is indicated for
> • use as monotherapy in patients with anaplastic lymphoma kinase (ALK)-positive locally advanced (not amenable to curative therapy) or metastatic non-small cell lung cancer (NSCLC).

Source: [XALKORI — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00070448.PDF), section 1 INDICATIONS; DIN 02384256; product monograph date 2023-04-17; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-crizotinib-1 -->

<!-- review:begin ca-lsmpcfr-20261225-crizotinib-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for XALKORI (DIN 02384256), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> XALKORI (crizotinib) est indiqué :
>  en monothérapie chez les patients atteints d’un cancer du poumon non à petites cellules (CPNPC) localement avancé (pour lequel il n’existe aucun traitement curatif) ou métastatique ALK (anaplastic lymphoma kinase)-positif;

Source: [XALKORI — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00070621.PDF), section 1 INDICATIONS (French product monograph); DIN 02384256; product monograph date 2023-04-17; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-crizotinib-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (tyrosine kinase inhibitor) |
| Myelosuppression Risk | Please refer to the package insert warnings and precautions |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Liver function tests, ECG and heart rate (case reports describe QT prolongation, bradycardia and fatal liver failure), CBC |
| Handling Protection | Please refer to the package insert warnings and precautions |

---

## Safety Considerations

- **Drug Interactions**: The interaction query returned 100 interacting drugs. Among those listed, the following are classified as **Major**: clarithromycin, cisapride, dolasetron, eliglustat and granisetron. Moderate interactions include famotidine, metformin, loperamide, bupropion, aprepitant, dexamethasone and budesonide.
- **Reported toxicities in the literature (case reports)**: fatal fulminant liver failure, combined cardiac toxicities (bradycardia, QT prolongation, ventricular rhythm, pericarditis), sick sinus syndrome, erythema multiforme and erosive esophagitis.

Please refer to the package insert for warnings and contraindications, as these were not available in the data compiled for this report.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
- The prediction has the highest score but no clinical trials, no literature and no plausible mechanistic link between ALK/ROS1/MET inhibition and gingival fibromatosis. Known serious toxicities (hepatic, cardiac) are difficult to justify for a benign condition without supporting evidence.

**To proceed, the following is needed:**
- Mechanism of action data (for example from DrugBank) to assess whether any pathway overlaps with gingival fibromatosis
- Health Canada package insert warnings and contraindications, which are required for safety screening
- Preclinical evidence (for example fibroblast or gingival tissue models) showing a biological effect of crizotinib
- A risk-benefit assessment for a benign indication, including route and formulation considerations
- Consideration of other predictions with some indirect evidence, such as lung germ cell tumor, as alternative candidates for further evaluation

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Xalkori (crizotinib) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2a51b0de-47d6-455e-a94c-d2c737b04ff7) |
| 2026-12-01 | „Both licences are valid single-ingredient products. None are cancelled.“ → „The DINs in the table above are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for XALKORI added as a quotation | Added a sourced section | [XALKORI — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00070448.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for XALKORI added as a quotation | Added a sourced section | [XALKORI — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00070621.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

