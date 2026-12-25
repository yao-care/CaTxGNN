---
layout: default
title: Tamoxifen
parent: Model Prediction Only (L5)
nav_order: 880
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
description: "Tamoxifen: predicted new indication Mammary Paget disease (evidence level L5). Approved use: Female breast carcinoma, invasive ductal breast carcinoma…"
monitor_inn: "Tamoxifen"
predicted_indications: ["mammary Paget disease", "Ehrlich tumor carcinoma", "botryoid-type embryonal rhabdomyosarcoma of the vagina"]
---

# Tamoxifen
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

## Tamoxifen: From Female Breast Carcinoma to Mammary Paget Disease
{: .text-alpha }

## One-Sentence Summary

Tamoxifen is an estrogen receptor-modulating drug, originally used to treat female breast carcinoma (including invasive ductal carcinoma and ductal adenocarcinoma of the breast).
The TxGNN model predicts it may be effective for **Mammary Paget Disease**, but only **1 clinical trial** (which does not test tamoxifen for this condition) and **10 publications** (mostly case reports and case series) are available.
The evidence for this specific prediction is weak, so this report also notes the stronger candidate among the ten predictions: **breast carcinoma in situ**.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Female breast carcinoma, invasive ductal breast carcinoma, breast ductal adenocarcinoma (approved indication text is not available in the Canadian licence records) |
| Predicted New Indication | Mammary Paget disease |
| TxGNN Prediction Score | 0.9969 |
| Evidence Level | L5 (for the lead prediction) |
| Canada Market Status | Marketed (marketed DINs: 4 of 4) |
| Number of DINs | 4 (marketed: 4) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for tamoxifen: "Tamoxifen is an estrogen agonist/antagonist. Tamoxifen competes with estrogen for binding to the estrogen receptor, which can result in a decrease in estrogen receptor signaling-dependent growth in breast tissue. Tamoxifen has demonstrated antitumor activity against human breast cancer cell lines xenografted in mice." ([DailyMed: Soltamox (tamoxifen citrate) prescribing information, Mayne Pharma](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e6ff055-590c-41e6-9530-1fdf04cdbd02), label version 2021-11-29; accessed 2026-11-19.) Based on known information, tamoxifen is an estrogen receptor antagonist in breast tissue, and its efficacy in hormone-receptor-positive breast cancer is well established.

Mammary Paget disease is usually accompanied by an underlying ductal carcinoma in situ (DCIS) or invasive breast carcinoma, many of which are hormone-receptor-driven. Estrogen receptor blockade is therefore plausibly relevant. However, this is largely an extension of the existing breast cancer indication rather than true repurposing. No dedicated tamoxifen trial exists for Paget disease.

---

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00002920](https://clinicaltrials.gov/study/NCT00002920) | Phase 3 | Completed | 313 | Medroxyprogesterone vs observation to prevent endometrial disorder in postmenopausal women taking tamoxifen (including those with Paget's disease of the nipple). It does not test tamoxifen efficacy for Paget disease. |

For the stronger candidate, breast carcinoma in situ, key trials include:

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT01357772](https://clinicaltrials.gov/study/NCT01357772) | Phase 3 | Active, not recruiting | 500 | Placebo-controlled trial of low-dose tamoxifen (5 mg/day) in breast intraepithelial neoplasia (TAM-01) |
| [NCT06982313](https://clinicaltrials.gov/study/NCT06982313) | N/A | Completed | 1545 | Long-term follow-up and pooled analysis of low-dose tamoxifen in DCIS and high-risk lesions |
| [NCT00072462](https://clinicaltrials.gov/study/NCT00072462) | Phase 3 | Completed | 2980 | IBIS-II DCIS: tamoxifen vs anastrozole after surgery for DCIS |
| [NCT00053898](https://clinicaltrials.gov/study/NCT00053898) | Phase 3 | Completed | 3104 | Anastrozole vs tamoxifen in postmenopausal DCIS after lumpectomy with radiation |
| [NCT00003857](https://clinicaltrials.gov/study/NCT00003857) | Phase 3 | Completed | 636 | Tamoxifen alone vs tamoxifen plus radiation in good-risk DCIS |
| [NCT04046159](https://clinicaltrials.gov/study/NCT04046159) | Phase 3 | Unknown | 810 | Radiotherapy vs low-dose tamoxifen after breast-conserving surgery in low-risk ER-positive DCIS |

---

## Literature Evidence

For mammary Paget disease (lead prediction):

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [25759627](https://pubmed.ncbi.nlm.nih.gov/25759627/) | 2014 | Meta-analysis (cohort) | Breast Care | Local recurrence after mastectomy vs breast-conserving surgery for Paget's disease; total recurrence 20-40% |
| [1648987](https://pubmed.ncbi.nlm.nih.gov/1648987/) | 1991 | Review | Br J Surg | 48 women with Paget's disease of the nipple; tamoxifen used in one case |
| [14965622](https://pubmed.ncbi.nlm.nih.gov/14965622/) | 2001 | Case report | Breast | Extensive nipple Paget's disease; response achieved with tamoxifen, plus radiation therapy |
| [34463889](https://pubmed.ncbi.nlm.nih.gov/34463889/) | 2022 | Case report | Invest New Drugs | Hormone receptor-positive metastatic extramammary Paget disease treated successfully with tamoxifen |
| [16277886](https://pubmed.ncbi.nlm.nih.gov/16277886/) | 2005 | Case report | Clin Breast Cancer | Paget's disease of the nipple as local recurrence after breast conservation |
| [17319355](https://pubmed.ncbi.nlm.nih.gov/17319355/) | 2006 | Case series | Niger J Clin Pract | 8 cases of nipple-areola Paget's disease among 240 breast cancer patients |

For breast carcinoma in situ (stronger candidate):

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [36917758](https://pubmed.ncbi.nlm.nih.gov/36917758/) | 2023 | RCT | J Clin Oncol | 10-year follow-up of TAM-01: low-dose tamoxifen reduces recurrence in breast noninvasive neoplasia |
| [30973790](https://pubmed.ncbi.nlm.nih.gov/30973790/) | 2019 | RCT | J Clin Oncol | Low-dose tamoxifen (5 mg/day) vs placebo to prevent local and contralateral recurrence |
| [9747868](https://pubmed.ncbi.nlm.nih.gov/9747868/) | 1998 | RCT | J Natl Cancer Inst | NSABP P-1: tamoxifen for breast cancer prevention |
| [25023044](https://pubmed.ncbi.nlm.nih.gov/25023044/) | 2014 | Systematic review | Breast | Cochrane meta-analysis of postoperative tamoxifen for DCIS |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00812390 | APO-TAMOX TAB 20MG | TAMOXIFEN (TAMOXIFEN CITRATE) | Marketed |
| 00812404 | APO-TAMOX TAB 10MG | TAMOXIFEN (TAMOXIFEN CITRATE) | Marketed |
| 00851965 | TEVA-TAMOXIFEN | TAMOXIFEN (TAMOXIFEN CITRATE) | Marketed |
| 00851973 | TEVA-TAMOXIFEN | TAMOXIFEN (TAMOXIFEN CITRATE) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-tamoxifen-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for APO-TAMOX TAB 20MG (DIN 00812390), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> APO-TAMOX (tamoxifen tablets) is indicated for:
> • the adjuvant treatment of early breast cancer in women with estrogen receptor positive tumours.
> • the treatment of women with hormone responsive locally advanced/ metastatic breast cancer.

Source: [APO-TAMOX TAB 20MG — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00081612.PDF), section 1 INDICATIONS; DIN 00812390; product monograph date 2025-09-02; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-tamoxifen-1 -->

<!-- review:begin ca-lsmpcfr-20261225-tamoxifen-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for APO-TAMOX TAB 20MG (DIN 00812390), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> APO-TAMOX (comprimés de tamoxifène) est indiqué :
> • dans le traitement adjuvant du cancer du sein de stade précoce chez les femmes dont les tumeurs présentent des récepteurs des œstrogènes;
> • comme traitement chez les femmes dont le cancer du sein hormonosensible est localement avancé ou métastatique.

Source: [APO-TAMOX TAB 20MG — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00081771.PDF), section 1 INDICATIONS (French product monograph); DIN 00812390; product monograph date 2025-09-02; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-tamoxifen-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Hormonal (endocrine) therapy, a selective estrogen receptor modulator; not a conventional cytotoxic agent |
| Myelosuppression Risk | Low. However, knowledge-graph data list thrombocytopenia and leukopenia as contraindication-related conditions, so blood counts should be monitored |
| Emetogenicity Classification | Low |
| Monitoring Items | CBC, liver function, calcium, gynaecological assessment (endometrial risk), thromboembolic symptoms |
| Handling Protection | Please refer to the package insert warnings and precautions |

---

## Safety Considerations

- **Conditions flagged in contraindication data (from a knowledge graph, not label text)**: thrombocytopenia, hypercalcaemia, nephrocalcinosis, phosphorus metabolism disease, stroke and cerebrovascular disorders, cerebral infarction, pulmonary embolism, leukopenia, vision disorder, blindness.
- **Drug Interactions**: 100 interactions are recorded. Major-level examples include bupropion, cimetidine, lorcaserin, dolasetron, eliglustat, cisapride, dexfenfluramine and fenfluramine. Moderate-level examples include famotidine, loperamide, aprepitant, dexamethasone, clarithromycin, granisetron and levofloxacin.
- For the DCIS and ER-positive candidates, the evidence review also highlights endometrial cancer, venous thromboembolism and hot flashes as monitoring priorities.

Official package insert warnings and contraindications for Canada were not available. Please refer to the package insert for complete safety information.

---

## Conclusion and Next Steps

**Decision: Hold** (for mammary Paget disease)

**Rationale:**
The lead prediction rests on case reports, case series and recurrence studies, with no tamoxifen-specific trial. It is essentially an extension of the existing breast cancer indication. Of the ten predictions, only two have Phase 3 support (L1): **breast carcinoma in situ** (TAM-01, NSABP B-24 and IBIS-II) and **ER-positive breast cancer**. Both are guideline-supported or core indications that overlap with the approved scope, so they are closer to label extension or dose optimisation than novel repurposing, and both merit Proceed with Guardrails. Hormone-resistant breast cancer (L3) is a research question only. Basal-like breast cancer, the murine Ehrlich tumour, sebaceous breast carcinoma and vaginal rhabdomyosarcoma have little or no clinical support, and some conflict with the drug's biology.

**To proceed, the following is needed:**
- Canadian package insert warnings and contraindications (a blocking gap for safety screening)
- Detailed mechanism of action data from DrugBank
- Hormone receptor (ER) status confirmation of Paget disease and its underlying carcinoma, ideally in a prospective or registry study
- For DCIS, a restriction to ER-positive disease, consideration of low-dose regimens, and monitoring for endometrial cancer and thromboembolism
- A CYP2D6 and drug interaction review before use

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Soltamox (tamoxifen citrate) prescribing information, Mayne Pharma](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e6ff055-590c-41e6-9530-1fdf04cdbd02) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for APO-TAMOX TAB 20MG added as a quotation | Added a sourced section | [APO-TAMOX TAB 20MG — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00081612.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for APO-TAMOX TAB 20MG added as a quotation | Added a sourced section | [APO-TAMOX TAB 20MG — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00081771.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

