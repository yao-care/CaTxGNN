---
layout: default
title: Trastuzumab
parent: Model Prediction Only (L5)
nav_order: 932
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-25
monitor_inn: "TRASTUZUMAB"
predicted_indications: ["malignant cutaneous granular cell skin tumor", "ectomesenchymoma", "human herpesvirus 8-related tumor", "middle ear neuroendocrine tumor", "kidney pelvis sarcomatoid transitional cell carcinoma", "prostatic urethra urothelial carcinoma"]
description: "Trastuzumab: predicted new indication Malignant cutaneous granular cell skin tumor (evidence level L5). In Canada: 16 DINs (16 marketed)"
---

# Trastuzumab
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

## Trastuzumab: Malignant cutaneous granular cell skin tumor
{: .text-alpha }

## One-Sentence Summary

Trastuzumab is a HER2-targeted antibody originally used to treat HER2-positive breast carcinoma.
The TxGNN model predicts it may be effective for **malignant cutaneous granular cell skin tumor**, the highest-ranked prediction with meaningful evidence.
It is supported by **12 clinical trials** and **20 publications**. However, this is largely a subset of the already-approved HER2-positive use rather than a true new indication.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Malignant cutaneous granular cell skin tumor |
| TxGNN Prediction Score | 0.9948 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 16 of 16) |
| Number of DINs | 16 (marketed: 16) |
| Recommended Decision | Proceed with Guardrails |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for trastuzumab: "The HER2 (or c-erbB2) proto-oncogene encodes a transmembrane receptor protein of 185 kDa, which is structurally related to the epidermal growth factor receptor. Trastuzumab products have been shown, in both in vitro assays and in animals, to inhibit the proliferation of human tumor cells that overexpress HER2." ([DailyMed: Ogivri (trastuzumab-dkst) prescribing information, Biocon Biologics Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b6465b44-a6dd-f99c-d009-6851cf05169c), label version 2026-06-26; accessed 2026-11-19.) From the available evidence, trastuzumab binds the extracellular domain of HER2, blocks HER2 signalling and mediates antibody-dependent cellular cytotoxicity (ADCC).

HER2-positive tumours are often also progesterone-receptor (PR) positive, so this prediction largely overlaps with the approved HER2-positive breast cancer use. The evidence applies to HER2-positive disease with PR positivity. It does not support use in PR-positive/HER2-negative disease, where benefit is limited to HER2-low settings with the different agent trastuzumab deruxtecan.

The model's other breast-related predictions follow the same pattern. PR-negative disease (rank 3) is also an approved-use subset, since HER2-positive/hormone-receptor-negative tumours are a core responder group. The "normal breast-like" subtype (rank 1) is generally HER2-negative, so its mechanistic link is weak. Luminal A or B (rank 4) is plausible only for HER2-positive luminal B.

Predictions ranked 5 to 10 (rare skin, neuroendocrine, viral-related and urothelial tumours) rest on the model score alone, with no trial or literature support.

---

## Clinical Trial Evidence

Trials for progesterone-receptor positive breast cancer (up to 10 shown, ordered by relevance):

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT01275677](https://clinicaltrials.gov/study/NCT01275677) | Phase 3 | Completed | 3270 | Adjuvant chemotherapy with or without trastuzumab in node-positive or high-risk node-negative breast cancer; the strongest direct evidence |
| [NCT01750073](https://clinicaltrials.gov/study/NCT01750073) | Phase 2 | Completed | 92 | Neoadjuvant paclitaxel and cyclophosphamide with or without trastuzumab |
| [NCT00194779](https://clinicaltrials.gov/study/NCT00194779) | Phase 2 | Completed | 50 | Neoadjuvant chemotherapy regimen in HER2-positive breast cancer (hormone receptor negative or positive); small, single-arm |
| [NCT04334330](https://clinicaltrials.gov/study/NCT04334330) | Phase 2 | Unknown | 34 | Palbociclib, trastuzumab, pyrotinib and fulvestrant for brain metastases from ER/PR-positive, HER2-positive disease |
| [NCT02260531](https://clinicaltrials.gov/study/NCT02260531) | Phase 2 | Completed | 36 | Cabozantinib alone or with trastuzumab in breast cancer with brain metastases; exploratory |
| [NCT00134680](https://clinicaltrials.gov/study/NCT00134680) | Phase 2 | Completed | 33 | Letrozole plus trastuzumab in ErbB2-positive, ER and/or PR-positive metastatic breast cancer |
| [NCT04886531](https://clinicaltrials.gov/study/NCT04886531) | Phase 2 | Recruiting | 30 | Pre-operative neratinib, endocrine therapy and trastuzumab in ER-positive, HER2-positive cancers |
| [NCT02152943](https://clinicaltrials.gov/study/NCT02152943) | Phase 1 | Completed | 37 | Everolimus, letrozole and trastuzumab in hormone-receptor-positive, HER2-positive cancers |
| [NCT04629846](https://clinicaltrials.gov/study/NCT04629846) | Phase 3 | Completed | 517 | Pertuzumab biosimilar QL1209 plus trastuzumab and docetaxel versus reference pertuzumab in HER2-positive, ER/PR-negative breast cancer |
| [NCT00053339](https://clinicaltrials.gov/study/NCT00053339) | Phase 3 | Withdrawn | 0 | Trastuzumab with or without tamoxifen in hormone-receptor-positive, HER2-positive stage IV disease; no participants enrolled, so no data |

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [32353342](https://pubmed.ncbi.nlm.nih.gov/32353342/) | 2020 | RCT (Phase 2) | Lancet Oncol | monarcHER: abemaciclib plus trastuzumab with or without fulvestrant versus trastuzumab plus chemotherapy in HR-positive, HER2-positive advanced breast cancer |
| [27179402](https://pubmed.ncbi.nlm.nih.gov/27179402/) | 2016 | RCT follow-up (Phase 2) | Lancet Oncol | NeoSphere 5-year analysis of neoadjuvant pertuzumab and trastuzumab in HER2-positive breast cancer |
| [28945833](https://pubmed.ncbi.nlm.nih.gov/28945833/) | 2017 | RCT (Phase 2) | Ann Oncol | WSG-ADAPT HER2+/HR-: 12 weeks of neoadjuvant trastuzumab and pertuzumab with or without paclitaxel |
| [15894097](https://pubmed.ncbi.nlm.nih.gov/15894097/) | 2005 | Meta-analysis | Lancet | EBCTCG overview of chemotherapy and hormonal therapy effects on recurrence and 15-year survival in early breast cancer |
| [41780642](https://pubmed.ncbi.nlm.nih.gov/41780642/) | 2026 | RCT (different agent) | Ann Oncol | DESTINY-Breast06: trastuzumab deruxtecan in HR-positive, HER2-low/-ultralow metastatic breast cancer |
| [35640077](https://pubmed.ncbi.nlm.nih.gov/35640077/) | 2022 | Guideline | J Clin Oncol | ASCO guideline update on systemic therapy for advanced HER2-positive breast cancer |
| [31410192](https://pubmed.ncbi.nlm.nih.gov/31410192/) | 2019 | Cohort/multiomics | Theranostics | Molecular features and trastuzumab responsiveness of ER-positive, PR-positive, HER2-positive (triple-positive) breast cancer |
| [21151204](https://pubmed.ncbi.nlm.nih.gov/21151204/) | 2011 | Review | Nat Rev Clin Oncol | Combining anti-HER2 therapy with aromatase inhibitors in HER2-positive, hormone-receptor-positive disease |
| [39631485](https://pubmed.ncbi.nlm.nih.gov/39631485/) | 2024 | Review | Pharmacol Res | Targeted and cytotoxic inhibitors in breast cancer, organised by HER2, HR, ER and PR status |
| [40339592](https://pubmed.ncbi.nlm.nih.gov/40339592/) | 2025 | Phase 2a, single-arm | Lancet Oncol | Zanidatamab plus palbociclib and fulvestrant in HR-positive, HER2-positive metastatic breast cancer (different agent) |

---

## Canada Market Information

The table below lists each DIN with its current status in the DPD. Dosage form and approved-indication text are not available in the data compiled for this report.

<!-- review:begin ca-lic-20261106-trastuzumab-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Health Canada lists 15 valid single-ingredient licences." Removed: it described the products as single-ingredient or combination products in a way that did not match the Health Canada DPD data (the Health Canada Drug Product Database as of 2026-11-06). Revised 2026-11-24: the number of DINs and any reference to the earlier licence table, which showed only some of the DINs, were removed from the corrected sentence; the Quick Overview and the table under Canada Market Information show the current number and status of DINs. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261106-trastuzumab-1 -->

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02240692 | HERCEPTIN | TRASTUZUMAB | Marketed |
| 02405024 | PERJETA-HERCEPTIN | PERTUZUMAB; TRASTUZUMAB | Marketed |
| 02474425 | OGIVRI | TRASTUZUMAB | Marketed |
| 02474433 | OGIVRI | TRASTUZUMAB; WATER | Marketed |
| 02480697 | HERCEPTIN SC | TRASTUZUMAB | Marketed |
| 02480794 | HERZUMA | TRASTUZUMAB | Marketed |
| 02483467 | TRAZIMERA | TRASTUZUMAB | Marketed |
| 02483475 | TRAZIMERA | TRASTUZUMAB | Marketed |
| 02496690 | KANJINTI | TRASTUZUMAB | Marketed |
| 02506211 | HERZUMA | TRASTUZUMAB | Marketed |
| 02512912 | PHESGO | PERTUZUMAB; TRASTUZUMAB | Marketed |
| 02512920 | PHESGO | PERTUZUMAB; TRASTUZUMAB | Marketed |
| 02518244 | KANJINTI | TRASTUZUMAB | Marketed |
| 02524317 | ONTRUZANT | TRASTUZUMAB | Marketed |
| 02524325 | ONTRUZANT | TRASTUZUMAB | Marketed |
| 02550989 | ADHEROZA | TRASTUZUMAB | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

Other licences include further TRAZIMERA, HERZUMA, OGIVRI, KANJINTI and ONTRUZANT presentations, plus PHESGO and PERJETA-HERCEPTIN.

---

<!-- review:begin ca-lsmpc-20261225-trastuzumab-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for HERCEPTIN (DIN 02240692), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Early Breast Cancer (EBC)

Source: [HERCEPTIN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080472.PDF), section 1 INDICATIONS; DIN 02240692; product monograph date 2025-05-02; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-trastuzumab-1 -->

<!-- review:begin ca-lsmpcfr-20261225-trastuzumab-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for HERCEPTIN (DIN 02240692), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Cancer du sein au stade précoce

Source: [HERCEPTIN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080667.PDF), section 1 INDICATIONS (French product monograph); DIN 02240692; product monograph date 2025-05-02; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-trastuzumab-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (HER2-directed monoclonal antibody), not a conventional cytotoxic |
| Myelosuppression Risk | Low as a single agent; haematological toxicity is mainly driven by combined chemotherapy |
| Emetogenicity Classification | Low |
| Monitoring Items | Cardiac function (LVEF) before and during treatment; CBC and liver and renal function when combined with chemotherapy |
| Handling Protection | Please refer to the package insert warnings and precautions |

---

## Safety Considerations

- **Cardiotoxicity**: the literature on adjuvant trastuzumab trials raises questions about the reversibility of trastuzumab-related cardiac toxicity (PMID 17687157), so LVEF monitoring is a key guardrail.
- **Drug Interactions**: 94 interactions are recorded. Major-level interactions include deferiprone, samarium (153Sm) lexidronam, adalimumab and baricitinib. Moderate-level interactions include paclitaxel, warfarin, dicoumarol, azathioprine, alemtuzumab, anakinra and zidovudine, among others.

Package insert warnings and contraindications were not available. Please refer to the package insert for the full safety information.

---

## Conclusion and Next Steps

**Decision: Proceed with Guardrails**

**Rationale:**
The strongest support is a completed Phase 3 adjuvant trial (n=3270) plus randomized Phase 2 data in HER2-positive, hormone-receptor-positive disease. However, this is essentially an approved HER2-positive use, not a new indication, and it does not extend to HER2-negative PR-positive disease. The other predictions (rank 1 "normal breast-like", rank 4 luminal A/B, ranks 5 to 10) should stay on Hold or as research questions.

**To proceed, the following is needed:**
- Confirmation of HER2 positivity before treatment, with use limited to HER2-positive disease
- LVEF monitoring plan and consideration of endocrine therapy combinations
- Health Canada package insert warnings and contraindications (currently a blocking data gap)
- Detailed mechanism of action data from DrugBank
- A second completed Phase 3 trial focused on the HR-positive/HER2-positive subgroup, if a separate indication claim is intended

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "single-ingredient"; revised 2026-11-24 to remove the DIN count and the reference to the earlier licence table | Corrected (revised 2026-11-24; earlier version kept in the record) | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Ogivri (trastuzumab-dkst) prescribing information, Biocon Biologics Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b6465b44-a6dd-f99c-d009-6851cf05169c) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for HERCEPTIN added as a quotation | Added a sourced section | [HERCEPTIN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080472.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for HERCEPTIN added as a quotation | Added a sourced section | [HERCEPTIN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080667.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

