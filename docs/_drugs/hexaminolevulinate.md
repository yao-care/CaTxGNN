---
layout: default
title: Hexaminolevulinate
parent: Model Prediction Only (L5)
nav_order: 450
drugbank_id: DB06261
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "Hexaminolevulinate"
predicted_indications: ["bronchitis"]
description: "Hexaminolevulinate: predicted new indication Bronchitis (evidence level L5). In Canada: 1 DIN (1 marketed)"
---

# Hexaminolevulinate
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

## Hexaminolevulinate: Bronchitis
{: .text-alpha }

## One-Sentence Summary

Hexaminolevulinate (HAL) is a photosensitizer precursor listed in the Health Canada Drug Product Database (DPD) as CYSVIEW. The TxGNN model predicts it may be useful for **bronchitis**, where it would act as a fluorescence imaging agent rather than a treatment. Currently **3 clinical trials** (1 completed, 1 terminated, 1 withdrawn) and **4 publications** (including 1 RCT) support this direction.

<!-- review:begin ca-lic-20261201s-hexaminolevulinate-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Hexaminolevulinate (HAL) is a photosensitizer precursor marketed in Canada as CYSVIEW." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-hexaminolevulinate-1 -->

Note: the Canadian license data compiled for this report does not list an approved indication, so the bladder imaging use is taken from the general description of the product, not from the license text.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Bronchitis |
| TxGNN Prediction Score | 0.9906 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold (research question: supports diagnostic imaging, not therapy) |

Note: the top-ranked TxGNN prediction is bronchitis (0.9906), but it has no clinical trials or literature (L5) and no plausible biological rationale.

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for hexaminolevulinate: "Hexaminolevulinate is an ester of the heme precursor, aminolevulinic acid. After bladder instillation, hexaminolevulinate enters the bladder mucosa and is proposed to enter the intracellular space of mucosal cells where it is used as a precursor in the formation of the photoactive intermediate protoporphyrin IX (PpIX) and other photoactive porphyrins (PAPs)." ([DailyMed: Cysview (hexaminolevulinate hydrochloride) prescribing information, Photocure Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5aeed40d-6841-4adf-8940-f51d439fdfa3), label version 2026-06-03; accessed 2026-11-19.) Based on known information, HAL is a precursor of protoporphyrin IX (PpIX). Neoplastic tissue accumulates PpIX preferentially, and under blue light it emits red fluorescence. This is the same principle behind its marketed use in bladder cancer imaging.

Colonic epithelium is a different tissue, but the same mechanism may apply. Neoplastic and pre-malignant colonic lesions can accumulate PpIX, so fluorescence colonoscopy could help detect lesions that white light misses. Laboratory work also shows that HAL-based photodynamic therapy induces apoptosis in a human colon carcinoma cell line, which hints at a possible therapeutic role.

The supported use is **diagnostic imaging**, not treatment. Evidence for a therapeutic use is limited to in vitro work.

---

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00285701](https://clinicaltrials.gov/study/NCT00285701) | Phase 1/2 | Completed | 38 | Dose-finding study of local and oral HAL for fluorescence endoscopy to detect pre-malignant and malignant colonic lesions |
| [NCT01344902](https://clinicaltrials.gov/study/NCT01344902) | Phase 1/2 | Terminated | 13 | Dose-finding study of oral HAL imaging in patients at risk of colonic neoplasia; stopped early, so limited data |
| [NCT03272659](https://clinicaltrials.gov/study/NCT03272659) | Phase 2 | Withdrawn | 0 | Pilot correlating colorectal cancer specimen pathology with HAL fluorescence; no patients enrolled |

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [20066590](https://pubmed.ncbi.nlm.nih.gov/20066590/) | 2010 | RCT | Endoscopy | Compared HAL fluorescence colonoscopy with white light endoscopy for detecting colorectal neoplastic lesions, and assessed safety |
| [18197583](https://pubmed.ncbi.nlm.nih.gov/18197583/) | 2008 | Prospective clinical study | Endoscopy | Feasibility and dose-finding of local HAL sensitization for fluorescence detection of precancerous colonic lesions |
| [15332045](https://pubmed.ncbi.nlm.nih.gov/15332045/) | 2004 | Pilot clinical study | Gastrointestinal Endoscopy | Feasibility, safety, dose finding and efficacy of HAL photodetection in rectal adenoma and cancer |
| [16566715](https://pubmed.ncbi.nlm.nih.gov/16566715/) | 2006 | In vitro study | J Environ Pathol Toxicol Oncol | HAL-mediated photodynamic therapy induced apoptosis in human colon carcinoma cells (320DM) |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02436639 | CYSVIEW | HEXAMINOLEVULINATE HYDROCHLORIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-hexaminolevulinate-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for CYSVIEW (DIN 02436639), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> CYSVIEW (hexaminolevulinate hydrochloride) is indicated for:
> As an adjunct to white-light cystoscopy in the diagnosis and follow up of non-muscle invasive bladder cancer, including carcinoma in situ (CIS), in patients with known or suspected bladder cancer to increase tumor detection.

Source: [CYSVIEW — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00075018.PDF), section 1 INDICATIONS; DIN 02436639; product monograph date 2024-03-21; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-hexaminolevulinate-1 -->

<!-- review:begin ca-lsmpcfr-20261225-hexaminolevulinate-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for CYSVIEW (DIN 02436639), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Cysview (chlorhydrate d'hexaminolévulinate) est indiqué :
> Comme un adjuvant à la cystoscopie en lumière blanche dans le diagnostic et le suivi du cancer de la vessie sans envahissement musculaire, incluant le carcinome in situ (CIS), pour augmenter la détection des tumeurs chez les patients avec cancer de la vessie confirmé ou soupçonné.

Source: [CYSVIEW — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00075266.PDF), section 1 INDICATIONS (French product monograph); DIN 02436639; product monograph date 2024-03-21; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-hexaminolevulinate-1 -->

## Safety Considerations

- **Drug Interactions**: One interaction is recorded. **Valrubicin** is rated **Major** (DDInter).

Please refer to the package insert for other safety information, including warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Mechanism of action data from DrugBank
- Review of the full RCT results (PMID 20066590) for detection rates versus white light endoscopy
- Confirmation of the approved indication and dosage form for CYSVIEW (DIN 02436639)
- Assessment of route compatibility: the colonic studies used oral or local (enema) administration, while the marketed product is used for bladder imaging
- Larger confirmatory studies with a defined diagnostic endpoint, and a safety review of the Valrubicin interaction

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Cysview (hexaminolevulinate hydrochloride) prescribing information, Photocure Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5aeed40d-6841-4adf-8940-f51d439fdfa3) |
| 2026-12-01 | „Hexaminolevulinate (HAL) is a photosensitizer precursor marketed in Canada as CYSVIEW.“ → „Hexaminolevulinate (HAL) is a photosensitizer precursor listed in the Health Canada Drug …“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for CYSVIEW added as a quotation | Added a sourced section | [CYSVIEW — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00075018.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for CYSVIEW added as a quotation | Added a sourced section | [CYSVIEW — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00075266.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

