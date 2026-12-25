---
layout: default
title: Bevacizumab
parent: Model Prediction Only (L5)
nav_order: 112
evidence_level: L5
indication_count: 10
monitor_inn: "Bevacizumab"
predicted_indications: ["epiglottis neoplasm", "benign neoplasm of tongue", "tumor of testis and paratestis", "benign neoplasm of hypopharynx", "benign neoplasm of floor of mouth", "cervical neuroblastoma", "cystic neoplasm", "nasal cavity inverting papilloma", "mesenchymoma", "schwannoma of jugular foramen"]
last_modified_at: 2026-11-24
description: "Bevacizumab: predicted new indication epiglottis neoplasm (evidence level L5). In Canada: 13 DINs (13 marketed)"
---

# Bevacizumab
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **10** 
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

## Bevacizumab: anti-VEGF-A monoclonal antibody → epiglottis neoplasm
{: .text-alpha }

## One-Sentence Summary

Bevacizumab is a monoclonal antibody that neutralizes VEGF-A and inhibits tumour angiogenesis.
The TxGNN model predicts it may be effective for **epiglottis neoplasm**, with a prediction score of **0.9990**.
No clinical trials or publications were retrieved for this specific disease, so the prediction currently rests on the model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | epiglottis neoplasm |
| TxGNN Prediction Score | 0.9990 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 13 of 13) |
| Number of DINs | 13 (marketed: 13) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Bevacizumab binds and neutralizes VEGF-A, which reduces the formation of new blood vessels that tumours need to grow. This description reflects the general, well-known action of the drug. According to the Mechanism of Action section of the US FDA-approved prescribing information for bevacizumab: "Bevacizumab products bind VEGF and prevent the interaction of VEGF to its receptors (Flt-1 and KDR) on the surface of endothelial cells. The interaction of VEGF with its receptors leads to endothelial cell proliferation and new blood vessel formation in in vitro models of angiogenesis." ([DailyMed: Vegzelma (bevacizumab-adcd) prescribing information, CELLTRION USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4cdcccda-7b9a-49d0-ac50-f4605a3c0ebe), label version 2026-08-21; accessed 2026-11-19.)

Neoplasms of the head and neck region, including the epiglottis, depend on angiogenesis like many other solid tumours. This offers a plausible, but generic, mechanistic rationale for the prediction. No study retrieved for this report examines bevacizumab in epiglottis neoplasm, so the link has not been tested in the data available here.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02270994 | AVASTIN | BEVACIZUMAB | Marketed |
| 02470748 | MVASI | BEVACIZUMAB | Marketed |
| 02470756 | MVASI | BEVACIZUMAB | Marketed |
| 02489430 | ZIRABEV | BEVACIZUMAB | Marketed |
| 02489449 | ZIRABEV | BEVACIZUMAB | Marketed |
| 02520729 | BAMBEVI | BEVACIZUMAB | Marketed |
| 02520737 | BAMBEVI | BEVACIZUMAB | Marketed |
| 02522160 | ABEVMY | BEVACIZUMAB | Marketed |
| 02522179 | ABEVMY | BEVACIZUMAB | Marketed |
| 02522829 | AYBINTIO | BEVACIZUMAB | Marketed |
| 02522837 | AYBINTIO | BEVACIZUMAB | Marketed |
| 02534177 | VEGZELMA | BEVACIZUMAB | Marketed |
| 02534185 | VEGZELMA | BEVACIZUMAB | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The DINs in the table above are single-ingredient products; the table shows the current status of each in the DPD.

<!-- review:begin ca-lic-20261201s-bevacizumab-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All 13 licences in the local data are valid single-ingredient authorizations." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-bevacizumab-1 -->

<!-- review:begin ca-lsmpc-20261225-bevacizumab-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for AVASTIN (DIN 02270994), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> AVASTIN (bevacizumab for injection) is indicated for:
> • Metastatic Colorectal Cancer (mCRC)
> - Avastin in combination with fluoropyrimidine-based chemotherapy is indicated for first-line treatment of patients with metastatic carcinoma of the colon or rectum.
> - Consideration should be given to current standard of care guidelines for colorectal cancer.
> - See Drug-Drug Interactions for further information on the use of Avastin in combination with irinotecan.
> - Please refer to the Product Monographs for irinotecan, 5-fluorouracil and leucovorin for additional information on these products, and specifically DOSING AND ADMINISTRATION for guidance on dose adjustments.
> • Locally Advanced, Metastatic or Recurrent Non-Small Cell Lung Cancer (NSCLC)
> - Avastin, in combination with carboplatin/paclitaxel chemotherapy regimen, is indicated for treatment of patients with unresectable advanced, metastatic or recurrent non- squamous non-small cell lung cancer.

Source: [AVASTIN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00071938.PDF), section 1 INDICATIONS; DIN 02270994; product monograph date 2023-08-04; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-bevacizumab-1 -->

<!-- review:begin ca-lsmpcfr-20261225-bevacizumab-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for AVASTIN (DIN 02270994), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> AVASTIN (bevacizumab pour injection) est indiqué pour :
> • Cancer colorectal métastatique (CCRm)
> - Avastin est indiqué en association avec une chimiothérapie à base de fluoropyrimidine dans le traitement de première intention du carcinome métastatique du côlon ou du rectum.
> - Il faut tenir compte des lignes directrices actuelles sur le niveau de diligence à respecter dans le traitement du cancer colorectal.
> - Veuillez consulter la section Interactions médicament-médicament pour obtenir plus de renseignements sur l’emploi de Avastin en association avec l’irinotécan.
> - Pour plus d’information sur l’irinotécan, le 5-fluorouracile et la leucovorine, veuillez consulter les monographies respectives, plus précisément la section POSOLOGIE ET ADMINISTRATION pour des recommandations sur les ajustements posologiques.
> • Cancer du poumon non à petites cellules (CPNPC) localement avancé, métastatique ou récidivant

Source: [AVASTIN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00073570.PDF), section 1 INDICATIONS (French product monograph); DIN 02270994; product monograph date 2023-08-04; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-bevacizumab-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (anti-VEGF monoclonal antibody), not a conventional cytotoxic |
| Myelosuppression Risk | Please refer to the package insert warnings and precautions |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Blood pressure, urine protein, signs of bleeding, gastrointestinal perforation and wound-healing problems; please also refer to the package insert |
| Handling Protection | Please refer to the package insert warnings and precautions |

## Safety Considerations

- **Drug Interactions**: 22 interactions were recorded. Major-level interactions include deferiprone, samarium (153Sm) lexidronam, panitumumab, sunitinib and thalidomide. Moderate-level interactions include bisphosphonates (alendronic acid, risedronic acid, etidronic acid, ibandronate, pamidronic acid, tiludronic acid), filgrastim, pegfilgrastim, sargramostim, palifermin, idelalisib, romosozumab, strontium chloride Sr-89, radium Ra 223 dichloride and monobasic sodium phosphate (P32).

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is high, but no clinical trials or publications directly address epiglottis neoplasm, so the evidence level is L5 and the mechanistic rationale is only generic.

**To proceed, the following is needed:**
- Searches for direct clinical or preclinical studies of bevacizumab in epiglottis and laryngeal neoplasms
- Mechanism-of-action data and package insert warnings and contraindications from Health Canada
- A safety review of the major drug interactions, particularly with other anti-angiogenic and targeted agents

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-20 | "Detailed mechanism-of-action data are not available in the data compiled for this report, so this description reflects the general, well-known action of the drug" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt (revised 2026-11-20; earlier version kept in the record) | [DailyMed: Vegzelma (bevacizumab-adcd) prescribing information, CELLTRION USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4cdcccda-7b9a-49d0-ac50-f4605a3c0ebe) |
| 2026-12-01 | „All 13 licences in the local data are valid single-ingredient authorizations.“ → „The DINs in the table above are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for AVASTIN added as a quotation | Added a sourced section | [AVASTIN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00071938.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for AVASTIN added as a quotation | Added a sourced section | [AVASTIN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00073570.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

