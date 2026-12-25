---
layout: default
title: Ramucirumab
parent: Model Prediction Only (L5)
nav_order: 793
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "Ramucirumab"
predicted_indications: ["uterine ligament adenocarcinoma", "endocervical carcinoma", "adenoid cystic carcinoma of the cervix uteri", "uterine ligament serous adenocarcinoma", "signet ring cell variant cervical mucinous adenocarcinoma", "cervical adenosquamous carcinoma, glassy cell variant", "uterine ligament endometrioid adenocarcinoma", "uterine ligament clear cell adenocarcinoma", "uterine ligament mucinous adenocarcinoma", "intestinal variant cervical mucinous adenocarcinoma"]
description: "Ramucirumab: predicted new indication Uterine ligament adenocarcinoma (evidence level L5). In Canada: 1 DIN (1 marketed)"
---

# Ramucirumab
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

## Ramucirumab: Uterine ligament adenocarcinoma
{: .text-alpha }

## One-Sentence Summary

Ramucirumab was originally used to treat cancers including non-small cell lung carcinoma, gastric adenocarcinoma and hepatocellular carcinoma.
The TxGNN model predicts it may be effective for **uterine ligament adenocarcinoma**, but the data compiled for this report contain **no clinical trials and no publications** for this indication, so the prediction rests on the model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Uterine ligament adenocarcinoma |
| TxGNN Prediction Score | 0.9995 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for ramucirumab: "Ramucirumab is a VEGFR2 antagonist that specifically binds VEGFR2 and blocks binding of VEGFR ligands, VEGF-A, VEGF-C, and VEGF-D. As a result, ramucirumab inhibits ligand-stimulated activation of VEGFR2, thereby inhibiting ligand-induced proliferation, and migration of human endothelial cells. Ramucirumab inhibited angiogenesis in an in vivo animal model." ([DailyMed: Cyramza (ramucirumab) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c6080942-dee6-423e-b688-1272c2ae90d4), label version 2026-06-09; accessed 2026-11-19.) Ramucirumab is generally described as a VEGFR2 antagonist, a class of anti-angiogenic drugs. Its efficacy has been established in gastric, lung and liver cancers, and mechanistically it may be applicable to other adenocarcinomas that depend on new blood vessel growth.

The high score most likely reflects similarities the TxGNN model (deep learning) learned between the new indication and already-approved adenocarcinoma indications (gastric, lung), not biological evidence or any disease-specific data. No drug-specific data exist for this rare tumor, so the mechanistic link remains a hypothesis.

Other top-ranked predictions are mostly gynaecological adenocarcinomas, all scored about 99.94–0.9995:
- Endocervical carcinoma
- Adenoid cystic carcinoma of the cervix uteri
- Uterine ligament serous, endometrioid, clear cell and mucinous adenocarcinomas
- Signet ring cell variant cervical mucinous adenocarcinoma
- Cervical adenosquamous carcinoma, glassy cell variant
- Intestinal variant cervical mucinous adenocarcinoma

Two of these (signet ring and intestinal variants) resemble gastrointestinal adenocarcinoma histology, which may partly explain their scores. For endocervical carcinoma, another anti-VEGF drug (bevacizumab) has Phase 3 support, but that is a class-level rationale and is not evidence for ramucirumab. None of these predictions has ramucirumab-specific trials or literature in the compiled data.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02443805 | CYRAMZA | RAMUCIRUMAB | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-ramucirumab-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for CYRAMZA (DIN 02443805), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> CYRAMZA® (ramucirumab) is indicated for:
> • Gastric Cancer – CYRAMZA (ramucirumab) as a single agent or in combination with paclitaxel is indicated for the treatment of patients with advanced or metastatic gastric cancer or gastro-esophageal junction adenocarcinoma, with disease progression on or after prior platinum and fluoropyrimidine chemotherapy.

Source: [CYRAMZA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00067328.PDF), section 1 INDICATIONS; DIN 02443805; product monograph date 2022-06-09; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-ramucirumab-1 -->

<!-- review:begin ca-lsmpcfr-20261225-ramucirumab-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for CYRAMZA (DIN 02443805), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> CYRAMZA® (ramucirumab) est indiqué pour le traitement du :
>  Cancer gastrique : CYRAMZA (ramucirumab) en monothérapie ou en association avec le paclitaxel est indiqué dans le traitement des patients atteints d’un cancer gastrique ou d’un adénocarcinome de la jonction gastro-œsophagienne au stade avancé ou métastatique, lorsque la maladie évolue pendant ou après une chimiothérapie à base de platine et de fluoropyrimidine.

Source: [CYRAMZA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00066373.PDF), section 1 INDICATIONS (French product monograph); DIN 02443805; product monograph date 2022-06-09; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-ramucirumab-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (monoclonal antibody against VEGFR2), not a conventional cytotoxic agent |
| Myelosuppression Risk | Please refer to the package insert warnings and precautions |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Please refer to the package insert warnings and precautions |
| Handling Protection | Please refer to the package insert warnings and precautions |

## Safety Considerations

**Drug Interactions:** The interaction screening completed and returned 100 interacting drugs. The first 20 reviewed include:
- **Major:**
  - Acetylsalicylic acid
  - Deferasirox
  - Ibritumomab tiuxetan
  - Tositumomab and Tositumomab (I-131)
  - Antithrombotic and anticoagulant agents: abciximab, alteplase, antithrombin III human, apixaban, betrixaban, bivalirudin, cangrelor, caplacizumab, cilostazol, clopidogrel, dalteparin, defibrotide
- **Moderate:** Dexfenfluramine, fenfluramine, sibutramine

Most major interactions involve drugs that affect clotting or platelet function, so combining them with ramucirumab warrants attention to bleeding risk. The remaining interacting drugs were not reviewed here.

For warnings and contraindications, please refer to the package insert.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a very high model score (0.9995), but there are no clinical trials or publications for uterine ligament adenocarcinoma, so evidence is at the lowest level (L5). The score likely reflects similarity to approved adenocarcinoma indications rather than disease-specific data.

**To proceed, the following is needed:**
- Ramucirumab-specific preclinical or clinical data for this tumour, including a literature and trial registry search
- Detailed mechanism of action data
- Package insert warnings and contraindications from Health Canada, and the approved indication text for the licence
- Assessment of whether this rare tumour can realistically support a clinical study, or whether a more common gynaecological indication such as endocervical carcinoma should be prioritised

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Cyramza (ramucirumab) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c6080942-dee6-423e-b688-1272c2ae90d4) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for CYRAMZA added as a quotation | Added a sourced section | [CYRAMZA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00067328.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for CYRAMZA added as a quotation | Added a sourced section | [CYRAMZA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00066373.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

