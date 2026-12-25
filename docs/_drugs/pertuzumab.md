---
layout: default
title: Pertuzumab
parent: Model Prediction Only (L5)
nav_order: 725
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
monitor_inn: "Pertuzumab"
predicted_indications: ["ectomesenchymoma", "malignant cutaneous granular cell skin tumor", "human herpesvirus 8-related tumor", "middle ear neuroendocrine tumor", "prostatic urethra urothelial carcinoma", "kidney pelvis sarcomatoid transitional cell carcinoma"]
description: "Pertuzumab: predicted new indication Ectomesenchymoma (evidence level L5). In Canada: 4 DINs (4 marketed)"
---

# Pertuzumab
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

## Pertuzumab: Ectomesenchymoma
{: .text-alpha }

## One-Sentence Summary

Pertuzumab is an anti-HER2 antibody originally used to treat HER2-positive breast carcinoma.
The TxGNN model predicts it may be effective for **ectomesenchymoma**,
with **1 clinical trial** and **20 publications** currently supporting this direction.
Most of this evidence reflects use in the already-approved HER2-positive population, so it is better described as a subgroup of the current indication than a true new indication.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Ectomesenchymoma |
| TxGNN Prediction Score | 0.9971 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 4 of 4) |
| Number of DINs | 4 (marketed: 4) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for pertuzumab: "Pertuzumab targets the extracellular dimerization domain (Subdomain II) of the human epidermal growth factor receptor 2 protein (HER2) and, thereby, blocks ligand-dependent heterodimerization of HER2 with other HER family members, including EGFR, HER3, and HER4. As a result, pertuzumab inhibits ligand-initiated intracellular signaling through two major signal pathways, mitogen-activated protein (MAP) kinase, and phosphoinositide 3-kinase (PI3K)." ([DailyMed: Perjeta (pertuzumab) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=17f85d17-ab71-4f5b-9fe3-0b8c822f69ff), label version 2026-04-30; accessed 2026-11-19.) Based on the rationale compiled, pertuzumab binds a specific region (subdomain II) of HER2 and prevents HER2 from pairing with HER3. This pairing normally drives the PI3K/AKT and MAPK growth signalling pathways, so blocking it dampens tumour growth signals.

In breast cancer, many HER2-positive tumours also carry hormone receptors (ER and/or PR). Laboratory and clinical work suggests that the HER2 and hormone-receptor pathways communicate with each other. This is why pertuzumab is combined with trastuzumab and endocrine therapy in studies such as WSG-TP-II and PERTAIN.

An important caveat: the benefit applies to the HER2-positive subset of PR-positive tumours. Having PR-positive status alone does not make a tumour a pertuzumab target. This prediction is therefore largely a subpopulation of the approved HER2-positive indication, not a true repurposing opportunity.

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT04629846](https://clinicaltrials.gov/study/NCT04629846) | Phase 3 | Completed | 517 | Randomized, double-blind equivalence trial of pertuzumab biosimilar QL1209 vs reference pertuzumab, each with trastuzumab and docetaxel, in early or locally advanced HER2-positive, ER/PR-negative breast cancer. It is a biosimilar comparison and does not establish a new indication. |

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [38906970](https://pubmed.ncbi.nlm.nih.gov/38906970/) | 2024 | RCT | British Journal of Cancer | Phase III equivalence trial of the QL1209 pertuzumab biosimilar vs reference pertuzumab in neoadjuvant HER2-positive, ER/PR-negative breast cancer |
| [42150145](https://pubmed.ncbi.nlm.nih.gov/42150145/) | 2026 | RCT | Journal of Clinical Oncology | WSG TP-II survival analysis: neoadjuvant trastuzumab + pertuzumab plus endocrine therapy vs chemotherapy in HR+/HER2+ early breast cancer |
| [28945833](https://pubmed.ncbi.nlm.nih.gov/28945833/) | 2017 | RCT | Annals of Oncology | WSG-ADAPT HER2+/HR- phase II: 12 weeks of dual blockade with or without weekly paclitaxel |
| [35640077](https://pubmed.ncbi.nlm.nih.gov/35640077/) | 2022 | Guideline | Journal of Clinical Oncology | ASCO guideline update on systemic therapy for advanced HER2-positive breast cancer |
| [27179402](https://pubmed.ncbi.nlm.nih.gov/27179402/) | 2016 | Cohort | The Lancet Oncology | NeoSphere 5-year analysis: progression-free and disease-free survival and safety of neoadjuvant pertuzumab + trastuzumab |
| [41401771](https://pubmed.ncbi.nlm.nih.gov/41401771/) | 2026 | RCT | ESMO Open | Phase III equivalence trial of the pertuzumab biosimilar TQB2440 in HER2-positive, ER/PgR-negative early or locally advanced breast cancer |
| [27057657](https://pubmed.ncbi.nlm.nih.gov/27057657/) | 2016 | Review | Cancer Treatment Reviews | Overview of HR+/HER2+ breast cancer and the crosstalk between hormone-receptor and HER2 pathways |
| [40983817](https://pubmed.ncbi.nlm.nih.gov/40983817/) | 2025 | Review | Breast Cancer | Signalling pathway interactions and clinical translation in HR+/HER2+ breast cancer |
| [41387082](https://pubmed.ncbi.nlm.nih.gov/41387082/) | 2026 | Retrospective cohort | The Breast | Adjuvant ovarian function suppression and aromatase inhibitors in premenopausal HR+/HER2+ patients |
| [30922805](https://pubmed.ncbi.nlm.nih.gov/30922805/) | 2019 | Phase IIIb | Clinical Breast Cancer | SAPPHIRE: pertuzumab with subcutaneous trastuzumab and a taxane in HER2-positive metastatic breast cancer |

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02405016 | PERJETA | PERTUZUMAB | Marketed |
| 02405024 | PERJETA-HERCEPTIN | PERTUZUMAB; TRASTUZUMAB | Marketed |
| 02512912 | PHESGO | PERTUZUMAB; TRASTUZUMAB | Marketed |
| 02512920 | PHESGO | PERTUZUMAB; TRASTUZUMAB | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The table above lists each DIN with its current status in the DPD. Dosage form and indication text were not available in the data compiled for this report.

<!-- review:begin ca-lic-20261106-pertuzumab-1 -->

> **Review correction (2026-11-24)**: Originally stated: "All four authorizations are valid single-ingredient licences." Removed: it described the products as single-ingredient or combination products in a way that did not match the Health Canada DPD data (the Health Canada Drug Product Database as of 2026-11-06). Revised 2026-11-24: the number of DINs and any reference to the earlier licence table, which showed only some of the DINs, were removed from the corrected sentence; the Quick Overview and the table under Canada Market Information show the current number and status of DINs. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261106-pertuzumab-1 -->

<!-- review:begin ca-lsmpc-20261225-pertuzumab-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for PERJETA (DIN 02405016), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Early Breast Cancer
> PERJETA (pertuzumab for injection) in combination with trastuzumab and chemotherapy is indicated for the:
> • neoadjuvant treatment of patients with HER2-positive, locally advanced, inflammatory, or early stage breast cancer (either >2 cm in diameter or node positive) (see 14 Clinical Trials Section).
> • adjuvant treatment of patients with HER2-positive early breast cancer with lymph node positive and/or hormone receptor negative disease (see 14 Clinical Trials section).

Source: [PERJETA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00083133.PDF), section 1 INDICATIONS; DIN 02405016; product monograph date 2026-01-08; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-pertuzumab-1 -->

<!-- review:begin ca-lsmpcfr-20261225-pertuzumab-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for PERJETA (DIN 02405016), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Cancer du sein au stade précoce
> PERJETA (pertuzumab pour injection), en association avec le trastuzumab et une chimiothérapie, est indiqué pour :
>  le traitement néoadjuvant des patients atteints d’un cancer du sein localement avancé, inflammatoire ou au stade précoce (d’un diamètre > 2 cm ou avec atteinte ganglionnaire) surexprimant HER2 (voir la section 14 ÉTUDES CLINIQUES);

Source: [PERJETA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00083338.PDF), section 1 INDICATIONS (French product monograph); DIN 02405016; product monograph date 2026-01-08; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-pertuzumab-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (HER2-directed monoclonal antibody), not a conventional cytotoxic |
| Myelosuppression Risk | Please refer to the package insert warnings and precautions (pertuzumab is usually given with taxane chemotherapy, which carries its own myelosuppression risk) |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Please refer to the package insert; cardiac function monitoring is commonly used with anti-HER2 therapy, and CBC, liver and renal function apply to the chemotherapy partners |
| Handling Protection | Please refer to the package insert warnings and precautions |

## Safety Considerations

**Drug Interactions** (2 records):
- **Idelalisib**: Moderate interaction level.
- **ERBB2 (HER2)**: This is a pharmacological target record, not a drug interaction. It confirms that pertuzumab acts on HER2 and is used for HER2-overexpressing breast cancer in combination with other agents.

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The evidence is strong for pertuzumab in HER2-positive breast cancer (Phase 3 and Phase 2 randomized data), but that is the already-approved indication. For PR-positive disease specifically, the benefit comes from the HER2-positive subset, and the only registered trial is a biosimilar equivalence study in PR-negative patients. This is a subgroup of the existing indication, not a distinct repurposing opportunity, and the score reflects model prediction rather than new clinical proof. The data pack also lacks label safety information and mechanism data, which blocks formal safety screening.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (currently missing; this blocks safety screening)
- Detailed mechanism of action data from DrugBank
- Analysis of whether PR status changes pertuzumab benefit within HER2-positive disease, for example the retrospective finding that PR status may be a stronger determinant of pertuzumab benefit than ER status (PMID 37723497)
- Confirmation of Canadian approved indication text and dosage forms for each DIN
- Clarification of whether this prediction represents any use beyond the current HER2-positive label

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "single-ingredient"; revised 2026-11-24 to remove the DIN count and the reference to the earlier licence table | Corrected (revised 2026-11-24; earlier version kept in the record) | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Perjeta (pertuzumab) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=17f85d17-ab71-4f5b-9fe3-0b8c822f69ff) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for PERJETA added as a quotation | Added a sourced section | [PERJETA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00083133.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for PERJETA added as a quotation | Added a sourced section | [PERJETA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00083338.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

