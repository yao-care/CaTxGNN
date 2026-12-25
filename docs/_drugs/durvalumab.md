---
layout: default
title: Durvalumab
parent: Model Prediction Only (L5)
nav_order: 310
evidence_level: L5
indication_count: 6
monitor_inn: "Durvalumab"
predicted_indications: ["uterine ligament adenocarcinoma", "endocervical carcinoma", "adenoid cystic carcinoma of the cervix uteri", "uterine ligament serous adenocarcinoma", "signet ring cell variant cervical mucinous adenocarcinoma", "intestinal variant cervical mucinous adenocarcinoma"]
last_modified_at: 2026-12-01
description: "Durvalumab: predicted new indication Uterine ligament adenocarcinoma (evidence level L5). Approved use: Transitional cell carcinoma"
---

# Durvalumab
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

## Durvalumab: From Transitional Cell Carcinoma to Uterine Ligament Adenocarcinoma
{: .text-alpha }

## One-Sentence Summary

Durvalumab is listed in the Health Canada Drug Product Database (DPD) as IMFINZI, and transitional cell carcinoma is listed as its original indication.
The TxGNN model's top-ranked prediction is **uterine ligament adenocarcinoma**, and **no clinical trials or publications** currently study this disease directly.
The evidence is therefore model prediction only (L5). The data compiled for this report show some research activity in a related disease, endocervical carcinoma (1 Phase 1 trial and 2 publications).

<!-- review:begin ca-lic-20261201s-durvalumab-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Durvalumab is marketed in Canada as IMFINZI, and transitional cell carcinoma is listed as its original indication." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-durvalumab-1 -->

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Transitional cell carcinoma (relation recorded in the knowledge graph; the Canadian licence record contains no indication text) |
| Predicted New Indication | Uterine ligament adenocarcinoma |
| TxGNN Prediction Score | 0.9992 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Number of approvals | 1 (marketed: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for durvalumab: "Expression of programmed cell death ligand-1 (PD-L1) can be induced by inflammatory signals (e.g., IFN-gamma) and can be expressed on both tumor cells and tumor-associated immune cells in the tumor microenvironment. PD-L1 blocks T-cell function and activation through interaction with PD-1 and CD80 (B7.1). […] Durvalumab is a human immunoglobulin G1 kappa (IgG1κ) monoclonal antibody that binds to PD-L1 and blocks the interaction of PD-L1 with PD-1 and CD80 (B7.1)." ([DailyMed: Imfinzi (durvalumab) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8baba4ea-2855-42fa-9bd9-5a7548d4cec3), label version 2026-08-31; accessed 2026-11-19.) Based on general knowledge, durvalumab is a PD-L1 immune checkpoint inhibitor. Blocking PD-L1 may restore anti-tumour T-cell activity in cancers with immune infiltration.

The link between the original indication (transitional cell carcinoma) and the predicted one (uterine ligament adenocarcinoma) is a shared checkpoint-blockade rationale. Plausibly, PD-L1 blockade could apply to gynaecologic adenocarcinomas with immune infiltration, but this is speculative. No study in the compiled data addresses this disease, and the mechanism cannot be verified from the data provided.

For context, the other predicted indications are mostly cervical or uterine-ligament tumours: endocervical carcinoma, adenoid cystic carcinoma of the cervix uteri, uterine ligament serous adenocarcinoma, and signet ring cell and intestinal variants of cervical mucinous adenocarcinoma. Only endocervical carcinoma has any related studies. The remaining predictions have no trials or literature.

## Clinical Trial Evidence

Currently no clinical trials are registered for uterine ligament adenocarcinoma.

For reference, one trial was found for the related predicted indication endocervical carcinoma. It does not study the top-ranked disease directly and is not counted toward its evidence level:

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT03452332](https://clinicaltrials.gov/study/NCT03452332) | Phase 1 | Completed | 20 | Hypofractionated radiotherapy with durvalumab and tremelimumab in recurrent or metastatic cervical, vaginal or vulvar cancer; early safety and feasibility study |

## Literature Evidence

Currently no related literature is available for uterine ligament adenocarcinoma.

For reference, the following publications relate to the predicted indication endocervical carcinoma and are not direct evidence for the top-ranked disease:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [37467967](https://pubmed.ncbi.nlm.nih.gov/37467967/) | 2023 | Review | Biomedical journal | Review of small cell neuroendocrine carcinoma of the cervix, a rare aggressive tumour with limited trial evidence |
| [42518016](https://pubmed.ncbi.nlm.nih.gov/42518016/) | 2026 | Nonrandomized clinical trial | Oncology and therapy | Phase I study of ceralasertib plus durvalumab in Chinese patients with advanced solid tumours |

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02468816 | IMFINZI | DURVALUMAB | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-durvalumab-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for IMFINZI (DIN 02468816), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Locally Advanced or Metastatic Urothelial Carcinoma
> IMFINZI® (durvalumab for injection) is indicated for:
> • the treatment of patients with locally advanced or metastatic urothelial carcinoma who:
> - have disease progression during or following platinum-containing chemotherapy
> - have disease progression within 12 months of neoadjuvant or adjuvant treatment with platinum-containing chemotherapy Marketing authorization with conditions was based on a promising tumour response rate and durability of response. An improvement in survival or disease-related symptoms has not been established (see 14 Clinical Trials).

Source: [IMFINZI — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086448.PDF), section 1 INDICATIONS; DIN 02468816; product monograph date 2026-10-19; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-durvalumab-1 -->

<!-- review:begin ca-lsmpcfr-20261225-durvalumab-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for IMFINZI (DIN 02468816), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Carcinome urothélial localement avancé ou métastatique
> IMFINZI® (durvalumab pour injection) est indiqué pour :
> • le traitement des patients atteints d’un carcinome urothélial localement avancé ou métastatique, dont :
> - la maladie a progressé durant ou après une chimiothérapie à base de sels de platine;
> - la maladie a progressé au cours des 12 mois suivant une chimiothérapie néoadjuvante ou adjuvante à base de sels de platine.

Source: [IMFINZI — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086623.PDF), section 1 INDICATIONS (French product monograph); DIN 02468816; product monograph date 2026-10-19; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-durvalumab-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Immunotherapy (PD-L1 checkpoint inhibitor, based on general knowledge) |
| Myelosuppression Risk | Please refer to the package insert warnings and precautions |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Please refer to the package insert warnings and precautions |
| Handling Protection | Please refer to the package insert warnings and precautions |

## Safety Considerations

- **Drug Interactions**: The interaction query completed with 81 records. The examples below come from the first 20 records returned.
  - **Major**: adalimumab
  - **Moderate**: corticosteroids (hydrocortisone, triamcinolone, dexamethasone, betamethasone, budesonide, prednisolone, prednisone, methylprednisolone, deflazacort), roflumilast, alefacept, alemtuzumab, anakinra, tetanus toxoid vaccine, anthrax vaccine
  - **Minor**: zinc salts (acetate, gluconate, sulfate, chloride)

  Corticosteroids and other immunosuppressants may counteract the immune-activating effect of checkpoint blockade, so combined use needs clinical review.

For warnings and contraindications, please refer to the package insert.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
No clinical trial or publication directly studies durvalumab in uterine ligament adenocarcinoma. The high TxGNN score (0.9992) is a computational prediction only, so the evidence level is L5.

**To proceed, the following is needed:**
- Direct clinical or preclinical evidence in uterine ligament adenocarcinoma, for example PD-L1 expression and immune infiltration profiling of this tumour type
- Detailed mechanism of action data
- Health Canada package insert warnings and contraindications, which are required before safety screening
- Approved indication text and dosage form for the IMFINZI licence
- Consideration of endocervical carcinoma as a better-supported alternative direction, since a Phase 1 trial with durvalumab exists there, though it is early-stage and small (n=20)

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Imfinzi (durvalumab) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8baba4ea-2855-42fa-9bd9-5a7548d4cec3) |
| 2026-12-01 | „Durvalumab is marketed in Canada as IMFINZI, and transitional cell carcinoma is listed as…“ → „Durvalumab is listed in the Health Canada Drug Product Database (DPD) as IMFINZI, and tra…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for IMFINZI added as a quotation | Added a sourced section | [IMFINZI — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086448.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for IMFINZI added as a quotation | Added a sourced section | [IMFINZI — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086623.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

