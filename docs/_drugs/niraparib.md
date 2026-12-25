---
layout: default
title: Niraparib
parent: Model Prediction Only (L5)
nav_order: 654
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Niraparib: predicted new indication Epiglottis neoplasm (evidence level L5). Approved use: Malignant epithelial tumour of the ovary"
monitor_inn: "Niraparib"
predicted_indications: ["epiglottis neoplasm", "cystic neoplasm", "benign neoplasm of hypopharynx", "benign neoplasm of tongue", "benign neoplasm of floor of mouth", "cervical neuroblastoma", "tumor of testis and paratestis", "pre-malignant neoplasm", "inner ear neoplasm", "schwannoma of jugular foramen"]
---

# Niraparib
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

## Niraparib: From Ovarian and Peritoneal Cancer to Epiglottis Neoplasm
{: .text-alpha }

## One-Sentence Summary

Niraparib is a PARP inhibitor originally used for malignant epithelial tumours of the ovary and primary peritoneal carcinoma.
The TxGNN model's top-ranked prediction is **Epiglottis Neoplasm**, but there are **0 clinical trials** and **0 publications** supporting it, so this is a model-only prediction.
The most evidence-backed signal among the top 10 predictions is for **Cystic Neoplasm** (rank 2), which is supported by **3 clinical trials** and **10 publications**, all centred on serous gynaecological carcinomas. These are reported below as a secondary finding.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Malignant epithelial tumour of the ovary; primary peritoneal carcinoma (the Canadian licence records contain no indication text) |
| Predicted New Indication | Epiglottis neoplasm |
| TxGNN Prediction Score | 0.9999 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 3 of 3) |
| Number of DINs | 3 (marketed: 3) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for niraparib: "Niraparib is an inhibitor of PARP enzymes, including PARP-1 and PARP-2, that play a role in DNA repair. In vitro studies have shown that niraparib-induced cytotoxicity may involve inhibition of PARP enzymatic activity and increased formation of PARP-DNA complexes resulting in DNA damage, apoptosis, and cell death." ([DailyMed: Zejula (niraparib) prescribing information, GlaxoSmithKline LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b7f675e2-159c-490c-b6f4-3f16d9492b7d), label version 2026-07-28; accessed 2026-11-19.) Based on general knowledge, niraparib is a PARP1/2 inhibitor. It acts through synthetic lethality in tumours with homologous recombination deficiency (HRD), and its efficacy in ovarian and peritoneal cancers is established.

For epiglottis neoplasm, nothing in the compiled data supports this mechanism. The score of 0.9999 comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. No trials, publications or similarity analysis with the original indications back it up. The prediction should therefore be treated as a hypothesis, not as evidence of benefit.

The second-ranked prediction, cystic neoplasm, is more informative. This label is generic, and the supporting studies concern serous gynaecological carcinomas (endometrial serous carcinoma and high-grade serous ovarian carcinoma). These tumours share molecular features with ovarian cancer, such as chromosomal instability and frequent HRD. The link is therefore indirect and works through serous histology. The ovarian and peritoneal indications are already original indications, so the genuinely new signal is mainly endometrial serous carcinoma.

---

## Clinical Trial Evidence

No clinical trials are registered for epiglottis neoplasm (the primary prediction).

For the rank 2 prediction (cystic neoplasm), the following trials were identified:

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT04716686](https://clinicaltrials.gov/study/NCT04716686) | Phase 2 | Recruiting | 83 | Niraparib monotherapy as maintenance and recurrent treatment in endometrial serous carcinoma. No results yet. |
| [NCT04159155](https://clinicaltrials.gov/study/NCT04159155) | Phase 2/3 | Terminated | 11 | Canadian multi-arm, multi-stage trial of front-line and maintenance treatment in serous or p53-mutant endometrial cancer. Terminated early, so no interpretable efficacy data. |
| [NCT05289648](https://clinicaltrials.gov/study/NCT05289648) | Early Phase 1 | Withdrawn | 0 | Preoperative niraparib in high-grade endometrial cancer. Withdrawn with no participants, so no data. |

---

## Literature Evidence

No publications were found for epiglottis neoplasm.

For the rank 2 prediction (cystic neoplasm), the most relevant publications are:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [40473279](https://pubmed.ncbi.nlm.nih.gov/40473279/) | 2025 | Study protocol (Phase 2) | BMJ Open | Protocol for niraparib maintenance in stage III/IV, chemo-naïve recurrent or platinum-sensitive recurrent uterine serous carcinoma. |
| [42442041](https://pubmed.ncbi.nlm.nih.gov/42442041/) | 2026 | Cohort | Gynecologic Oncology | Real-world HRD testing in BRCA1/2 wild-type high-grade serous carcinoma, with MYC amplification explored as a surrogate marker. |
| [41323499](https://pubmed.ncbi.nlm.nih.gov/41323499/) | 2025 | Cohort | Pathology Oncology Research | Comprehensive genomic profiling for HRD to guide PARP inhibitor recommendations in ovarian cancer. |
| [42157333](https://pubmed.ncbi.nlm.nih.gov/42157333/) | 2026 | Cohort | Clinical Epigenetics | Nomogram based on HRR gene promoter methylation to predict PARP inhibitor efficacy in high-grade serous ovarian cancer. |
| [31466953](https://pubmed.ncbi.nlm.nih.gov/31466953/) | 2019 | Case report | BMJ Case Reports | Niraparib maintenance therapy in a patient with ovarian cancer and brain metastases. |
| [41520277](https://pubmed.ncbi.nlm.nih.gov/41520277/) | 2026 | Preclinical | Cancer Biology & Therapy | Carboplatin plus PARP inhibitor combination in high-grade serous carcinoma spheroids and organoids. |
| [34321239](https://pubmed.ncbi.nlm.nih.gov/34321239/) | 2021 | Preclinical | Cancer Research | Loss of RAD51C promoter methylation causes PARP inhibitor resistance in high-grade serous ovarian carcinoma. |
| [41465250](https://pubmed.ncbi.nlm.nih.gov/41465250/) | 2025 | Preclinical | International Journal of Molecular Sciences | Proteomic analysis of the poly-pharmacological effects of PARP inhibitors in high-grade serous ovarian cancer cells. |

These publications concern serous gynaecological cancers and PARP inhibitor biomarkers. None addresses epiglottis neoplasm.

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02530031 | ZEJULA | NIRAPARIB (NIRAPARIB TOSYLATE) | Marketed |
| 02538555 | AKEEGA | ABIRATERONE ACETATE; NIRAPARIB (NIRAPARIB TOSYLATE) | Marketed |
| 02538563 | AKEEGA | ABIRATERONE ACETATE; NIRAPARIB (NIRAPARIB TOSYLATE) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The table above lists each DIN with its current status in the DPD.

<!-- review:begin ca-lic-20261106-niraparib-1 -->

> **Review correction (2026-11-24)**: Originally stated: "All three licences are valid single-ingredient authorisations." Removed: it described the products as single-ingredient or combination products in a way that did not match the Health Canada DPD data (the Health Canada Drug Product Database as of 2026-11-06). Revised 2026-11-24: the number of DINs and any reference to the earlier licence table, which showed only some of the DINs, were removed from the corrected sentence; the Quick Overview and the table under Canada Market Information show the current number and status of DINs. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261106-niraparib-1 -->

---

<!-- review:begin ca-lsmpc-20261225-niraparib-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for ZEJULA (DIN 02530031), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> ZEJULA (niraparib capsules and tablets) is indicated:
> • as monotherapy for the maintenance treatment of female adult patients with advanced epithelial ovarian, fallopian tube, or primary peritoneal cancer who are in a complete or partial response to first-line platinum-based chemotherapy.
> • as monotherapy for the maintenance treatment of female adult patients with recurrent epithelial ovarian, fallopian tube, or primary peritoneal cancer who are in a complete or partial response to platinum-based chemotherapy.

Source: [ZEJULA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084423.PDF), section 1 INDICATIONS; DIN 02530031; product monograph date 2026-04-21; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-niraparib-1 -->

<!-- review:begin ca-lsmpcfr-20261225-niraparib-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for ZEJULA (DIN 02530031), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> ZEJULA (gélules et comprimés de niraparib) est indiqué :
>  en monothérapie pour le traitement d’entretien des patientes adultes atteintes d’un cancer épithélial de l’ovaire, d’un cancer des trompes de Fallope ou d’un cancer péritonéal primaire parvenu à un stade avancé, qui présentent une réponse complète ou partielle à une chimiothérapie de première intention à base de platine.

Source: [ZEJULA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084702.PDF), section 1 INDICATIONS (French product monograph); DIN 02530031; product monograph date 2026-04-21; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-niraparib-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (PARP inhibitor) |
| Myelosuppression Risk | Medium to high. Haematological toxicity is expected with PARP inhibitors, and there is a risk of myelodysplastic syndrome or acute myeloid leukaemia. |
| Emetogenicity Classification | Low to medium |
| Monitoring Items | Complete blood count, blood pressure, liver and renal function |
| Handling Protection | Please refer to the package insert warnings and precautions |

---

## Safety Considerations

- **Drug Interactions**: 100 interactions were recorded in the interaction database. The sample reviewed includes two **Major** interactions, with deferiprone and samarium (153Sm) lexidronam. Most others are **Moderate**, and many involve drugs affecting bleeding or clotting, such as acetylsalicylic acid, apixaban, alteplase, abciximab, bivalirudin, cilostazol and dipyridamole. Radiopharmaceuticals such as iobenguane (I-131), tositumomab and strontium chloride Sr-89 are also listed, along with ibritumomab tiuxetan, rolapitant and palifermin.

Warnings and contraindications from the Canadian package insert were not available for this report. Please refer to the package insert for these details.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The top-ranked prediction, epiglottis neoplasm, rests on a TxGNN model (deep learning) score alone, which may reflect similarities the model learned between related diseases, not biological evidence, with no trials or publications. For the ten predictions reviewed, only cystic neoplasm has supporting studies, and these are indirect (serous endometrial carcinoma). Most of that evidence is early or inconclusive: one Phase 2 trial is still recruiting, one was terminated early, and one was withdrawn. The remaining eight predictions, including the benign lesions, have no evidence, and the toxicity of a PARP inhibitor is hard to justify for them.

**To proceed, the following is needed:**
- Canadian package insert warnings and contraindications (a blocking gap for safety screening)
- Detailed mechanism of action data
- Results from NCT04716686 (endometrial serous carcinoma) before considering this as a research direction
- Any biological or clinical rationale for epiglottis neoplasm, such as HRD prevalence or preclinical data
- Approved indication text and dosage forms for the Canadian licences

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "single-ingredient"; revised 2026-11-24 to remove the DIN count and the reference to the earlier licence table | Corrected (revised 2026-11-24; earlier version kept in the record) | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Zejula (niraparib) prescribing information, GlaxoSmithKline LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b7f675e2-159c-490c-b6f4-3f16d9492b7d) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for ZEJULA added as a quotation | Added a sourced section | [ZEJULA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084423.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for ZEJULA added as a quotation | Added a sourced section | [ZEJULA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084702.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

