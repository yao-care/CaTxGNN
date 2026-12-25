---
layout: default
title: Sorafenib
parent: Model Prediction Only (L5)
nav_order: 863
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
monitor_inn: "SORAFENIB"
predicted_indications: ["liposarcoma", "ovarian myxoid liposarcoma", "female breast carcinoma", "renal pelvis carcinoma", "vulva sarcoma", "dermatofibrosarcoma protuberans"]
description: "Sorafenib: predicted new indication Liposarcoma (evidence level L5). In Canada: 1 DIN (1 marketed)"
---

# Sorafenib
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

## Sorafenib: Liposarcoma
{: .text-alpha }

## One-Sentence Summary

Sorafenib is an oral multikinase inhibitor (RAF/MEK/ERK, VEGFR, PDGFR, KIT) listed in the Health Canada Drug Product Database (DPD) as NEXAVAR.
The TxGNN model predicts it may be relevant to **liposarcoma**, with a score of 0.9982.
The evidence level is **L5**: the one registered trial and the literature address soft tissue sarcoma in general or other cell types, and none tests sorafenib in liposarcoma itself.

<!-- review:begin ca-lic-20261201s-sorafenib-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Sorafenib is an oral multikinase inhibitor (RAF/MEK/ERK, VEGFR, PDGFR, KIT) marketed in Canada as NEXAVAR." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-sorafenib-1 -->

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Liposarcoma |
| TxGNN Prediction Score | 0.9982 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for sorafenib: "Sorafenib is a kinase inhibitor that decreases tumor cell proliferation in vitro. Sorafenib was shown to inhibit multiple intracellular (c-CRAF, BRAF and mutant BRAF) and cell surface kinases (KIT, FLT- 3, RET, RET/PTC, VEGFR-1, VEGFR- 2, VEGFR- 3, and PDGFR-ß)." ([DailyMed: Nexavar (sorafenib) prescribing information, Bayer HealthCare Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b50667e4-5ebc-4968-a646-d605058dbef0), label version 2023-08-28; accessed 2026-11-19.) From known pharmacology, sorafenib inhibits the RAF/MEK/ERK pathway as well as VEGFR and PDGFR, so it acts on both tumour-cell signalling and tumour blood supply.

Angiogenesis and MAPK signalling are plausible drivers in soft tissue sarcomas, which gives a theoretical basis for testing sorafenib in liposarcoma. Preclinical work in nerve sheath tumour cells and dedifferentiated liposarcoma cell lines suggests the pathway is relevant. However, the clinical signal comes from a mixed soft tissue sarcoma population and is not specific to liposarcoma. For that reason the prediction is a research hypothesis, not an established use.

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00217620](https://clinicaltrials.gov/study/NCT00217620) | Phase 2 | Completed | 51 | Single-arm trial of sorafenib in advanced soft tissue sarcomas; mixed histologies, liposarcoma only a subset; not randomized |

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [21751200](https://pubmed.ncbi.nlm.nih.gov/21751200/) | 2012 | Phase 2 trial (SWOG S0505) | Cancer | Phase 2 intergroup trial of sorafenib in advanced soft tissue sarcomas |
| [24554062](https://pubmed.ncbi.nlm.nih.gov/24554062/) | 2014 | Phase 1 trial | Ann Surg Oncol | Neoadjuvant radiotherapy plus sorafenib in locally advanced extremity soft tissue sarcoma |
| [22987955](https://pubmed.ncbi.nlm.nih.gov/22987955/) | 2012 | Review | Ann Oncol | Histology-driven therapy of soft tissue sarcomas |
| [24712007](https://pubmed.ncbi.nlm.nih.gov/24712007/) | 2014 | Review | Magy Onkol | Treatment of soft tissue sarcomas by histological subtype |
| [18413802](https://pubmed.ncbi.nlm.nih.gov/18413802/) | 2008 | Preclinical | Mol Cancer Ther | Sorafenib inhibited growth and MAPK signalling in nerve sheath tumour cells; dedifferentiated liposarcoma cell lines were also studied |
| [23416162](https://pubmed.ncbi.nlm.nih.gov/23416162/) | 2013 | Preclinical | Am J Pathol | Dedifferentiated liposarcoma xenograft models; response to PI3K pathway inhibition |

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02284227 | NEXAVAR | SORAFENIB (SORAFENIB TOSYLATE) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-sorafenib-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for NEXAVAR (DIN 02284227), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> NEXAVAR® (sorafenib tablets) is indicated for:
> • treatment of patients with unresectable hepatocellular carcinoma (HCC)

Source: [NEXAVAR — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080756.PDF), section 1 INDICATIONS; DIN 02284227; product monograph date 2025-06-05; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-sorafenib-1 -->

<!-- review:begin ca-lsmpcfr-20261225-sorafenib-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for NEXAVAR (DIN 02284227), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> NEXAVAR® (comprimés de sorafenib) est indiqué pour :
> • le traitement du carcinome hépatocellulaire (CHC) non résécable

Source: [NEXAVAR — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080932.PDF), section 1 INDICATIONS (French product monograph); DIN 02284227; product monograph date 2025-06-05; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-sorafenib-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (multikinase inhibitor) |
| Myelosuppression Risk | Please refer to the package insert warnings and precautions |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Please refer to the package insert warnings and precautions; typically blood counts, liver and renal function, and blood pressure |
| Handling Protection | Please refer to the package insert warnings and precautions |

## Safety Considerations

- **Drug Interactions**: 100 interactions were found in the interaction screen. Examples of those rated Major or Moderate include dolasetron (Major), and clarithromycin, levofloxacin, dexamethasone, famotidine, loperamide, palonosetron and naltrexone (Moderate).

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
No study tests sorafenib in liposarcoma itself. The available trial and publications cover soft tissue sarcoma in general or non-liposarcoma cells, so the evidence level is L5. The high TxGNN score alone is not enough to move forward.

**To proceed, the following is needed:**
- Liposarcoma-specific clinical data, such as subgroup results from the soft tissue sarcoma trials
- Detailed mechanism of action data
- Package insert warnings and contraindications from Health Canada
- A review of the interaction profile against likely co-medications

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Nexavar (sorafenib) prescribing information, Bayer HealthCare Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b50667e4-5ebc-4968-a646-d605058dbef0) |
| 2026-12-01 | „Sorafenib is an oral multikinase inhibitor (RAF/MEK/ERK, VEGFR, PDGFR, KIT) marketed in C…“ → „Sorafenib is an oral multikinase inhibitor (RAF/MEK/ERK, VEGFR, PDGFR, KIT) listed in the…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for NEXAVAR added as a quotation | Added a sourced section | [NEXAVAR — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080756.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for NEXAVAR added as a quotation | Added a sourced section | [NEXAVAR — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080932.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

