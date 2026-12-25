---
layout: default
title: Cabozantinib
parent: Model Prediction Only (L5)
nav_order: 144
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
description: "Cabozantinib: predicted new indication Liposarcoma (evidence level L5). Approved use: Renal cell carcinoma (nonpapillary, clear cell)"
monitor_inn: "Cabozantinib"
predicted_indications: ["liposarcoma", "ovarian myxoid liposarcoma", "amyotrophic lateral sclerosis", "bilateral parasagittal parieto-occipital polymicrogyria", "angiolipoma"]
---

# Cabozantinib
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **5** 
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

## Cabozantinib: From Renal Cell Carcinoma to Liposarcoma
{: .text-alpha }

## One-Sentence Summary

Cabozantinib is an oral multikinase inhibitor originally used to treat renal cell carcinoma and medullary thyroid carcinoma.
The TxGNN model predicts it may be effective for **liposarcoma**, but the support so far is early: **1 clinical trial** (Phase 2, in soft tissue sarcoma generally) and **1 publication** (Phase 1) are currently available.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Renal cell carcinoma (nonpapillary, clear cell); medullary thyroid carcinoma |
| Predicted New Indication | Liposarcoma |
| TxGNN Prediction Score | 0.9983 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 3 of 3) |
| Number of DINs | 3 (marketed: 3) |
| Recommended Decision | Hold (treat as a research question) |

The original indications are not listed in the Canadian license records compiled for this report, because those records contain no indication text.

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for cabozantinib: "In vitro biochemical and/or cellular assays have shown that cabozantinib inhibits the tyrosine kinase activity of MET, VEGFR-1, -2 and -3, AXL, RET, ROS1, TYRO3, MER, KIT, TRKB, FLT-3, and TIE-2. These receptor tyrosine kinases are involved in both normal cellular function and pathologic processes such as oncogenesis, metastasis, tumor angiogenesis, drug resistance, and maintenance of the tumor microenvironment." ([DailyMed: Cabometyx (cabozantinib) prescribing information, Exelixis, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3850cce2-6137-42e5-a792-d318c4a4b3b5), label version 2025-10-19; accessed 2026-11-19.) Based on the analysis in the data, cabozantinib inhibits MET, VEGFR2 and AXL. These kinases drive angiogenesis and tumour progression, and they are implicated in soft tissue sarcomas.

Cabozantinib's activity in renal cell carcinoma is well established. Liposarcoma is a soft tissue sarcoma subtype, so a mechanistic link is plausible. However, the available data are not specific to liposarcoma, and efficacy in this subtype remains unknown.

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT05836571](https://clinicaltrials.gov/study/NCT05836571) | Phase 2 | Active, not recruiting | 66 | Randomized comparison of ipilimumab + nivolumab alone versus combined with cabozantinib in advanced soft tissue sarcoma. Liposarcoma is probably among the enrolled histologies, but no results are posted. |

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [41770651](https://pubmed.ncbi.nlm.nih.gov/41770651/) | 2026 | Phase 1 trial | American Journal of Clinical Oncology | Evaluated the safety of neoadjuvant cabozantinib with concurrent radiation therapy in extremity sarcomas. Cabozantinib shows activity in several soft tissue sarcoma subtypes, but combining it with radiation raised concern about fistula or perforation. |

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02480824 | CABOMETYX | CABOZANTINIB (CABOZANTINIB MALATE) | Marketed |
| 02480832 | CABOMETYX | CABOZANTINIB (CABOZANTINIB MALATE) | Marketed |
| 02480840 | CABOMETYX | CABOZANTINIB (CABOZANTINIB MALATE) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-cabozantinib-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for CABOMETYX (DIN 02480824), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Renal Cell Carcinoma (RCC)
> CABOMETYX (cabozantinib) is indicated for the treatment of advanced RCC:
> • In treatment-naïve adults with intermediate or poor risk.
> • In adult patients who have received prior therapy.

Source: [CABOMETYX — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082807.PDF), section 1 INDICATIONS; DIN 02480824; product monograph date 2025-12-16; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-cabozantinib-1 -->

<!-- review:begin ca-lsmpcfr-20261225-cabozantinib-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for CABOMETYX (DIN 02480824), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Adénocarcinome rénal
> CABOMETYX (cabozantinib) est indiqué pour le traitement de l’adénocarcinome rénal avancé :
> • chez les adultes n’ayant jamais été traités dont la maladie est associée à un risque pronostique intermédiaire ou mauvais;
> • chez les adultes qui ont reçu un traitement antérieur.

Source: [CABOMETYX — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082991.PDF), section 1 INDICATIONS (French product monograph); DIN 02480824; product monograph date 2025-12-16; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-cabozantinib-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (multikinase inhibitor) |
| Myelosuppression Risk | Please refer to the package insert warnings and precautions |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Please refer to the package insert; routine monitoring typically includes CBC, liver and renal function, and blood pressure |
| Handling Protection | Please refer to the package insert warnings and precautions |

## Safety Considerations

- **Drug Interactions**: The interaction screen found 100 interacting drugs in total. The 20 reviewed include:
  - **Major**: acetylsalicylic acid, cisapride, clarithromycin, dolasetron, granisetron, levofloxacin
  - **Moderate**: loperamide, aprepitant, dexamethasone, bisacodyl, castor oil, clotrimazole, fenfluramine, dexfenfluramine, lactulose, lactitol, glycerin, glycerol phenylbutyrate, magnesium citrate
  - **Minor**: fidaxomicin

  Several of the major interactions involve drugs that prolong the QT interval or affect CYP3A4 metabolism. Concomitant use needs a pharmacist's review.

Warnings and contraindications from the Canadian package insert were not available in the data compiled for this report. Please refer to the package insert for safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The only evidence for liposarcoma is a Phase 2 trial in soft tissue sarcoma overall (no results posted) and a Phase 1 safety study. Neither shows efficacy specific to liposarcoma. The package insert safety data are also missing, which blocks the safety screening step. The TxGNN score is high (0.9983), but the evidence supports further investigation rather than clinical adoption.

**To proceed, the following is needed:**
- Results from NCT05836571, especially the liposarcoma subgroup
- Liposarcoma-specific efficacy data (e.g., a dedicated Phase 2 trial)
- Health Canada package insert warnings and contraindications
- Detailed mechanism of action data
- A review of the interaction risks listed above

## Other Predicted Indications Worth Noting

The same prediction list contains candidates with stronger evidence than liposarcoma:

- **Unclassified renal cell carcinoma** (L2, Proceed with Guardrails): Several Phase 2 trials (e.g., NCT04413123, NCT03635892, NCT03541902) and published Phase 2 results (PMID 35298296, 38782695) in non-clear cell RCC support activity. Unclassified RCC is a heterogeneous subgroup and no Phase 3 evidence exists.
- **Renal carcinoma** (L1, Proceed with Guardrails): This is the approved indication family. Phase 3 trials (METEOR, CheckMate 9ER, CONTACT-03, COSMIC-313) support benefit, so it is on-label use rather than true repurposing.
- **Low-evidence predictions** (ovarian myxoid liposarcoma, RCC associated with neuroblastoma, amyotrophic lateral sclerosis, polymicrogyria, angiolipoma): No trials or literature were found, and the recommendation is Hold.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Cabometyx (cabozantinib) prescribing information, Exelixis, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3850cce2-6137-42e5-a792-d318c4a4b3b5) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for CABOMETYX added as a quotation | Added a sourced section | [CABOMETYX — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082807.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for CABOMETYX added as a quotation | Added a sourced section | [CABOMETYX — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082991.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

