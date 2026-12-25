---
layout: default
title: Docusate Sodium
parent: Model Prediction Only (L5)
nav_order: 347
evidence_level: L5
indication_count: 2
drugbank_id: DB11089
monitor_inn: "Docusate"
predicted_indications: ["Plummer-Vinson syndrome", "vitamin B12- and folate-independent constitutional megaloblastic anemia"]
last_modified_at: 2026-12-23
description: "Docusate Sodium: predicted new indication Plummer-Vinson syndrome (evidence level L5). In Canada: at least 20 DINs"
---

# Docusate Sodium
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **2** 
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

## Docusate Sodium: Plummer-Vinson syndrome
{: .text-alpha }

## One-Sentence Summary

Docusate sodium is a surfactant-type stool softener marketed in Canada.
The TxGNN model predicts it may be effective for **Plummer-Vinson syndrome**,
but **no clinical trials** and **no publications** in the data compiled for this report support this, and no plausible mechanism has been identified.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Plummer-Vinson syndrome |
| TxGNN Prediction Score | 0.9918 |
| Evidence Level | L5 (model prediction only) |
| Canada Market Status | Marketed (marketed DINs on record: at least 17; dormant: 1; cancelled: 2) |
| Number of DINs | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

On current information, this prediction does not appear reasonable.

ChEMBL (EMBL-EBI) records the mechanism of action of docusate sodium as: Surfactant laxative ([ChEMBL CHEMBL1477036 (docusate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1477036), CC BY-SA 3.0; accessed 2026-12-22.) From general pharmacology, docusate sodium is an anionic surfactant that softens stool and acts mainly inside the intestine.

Plummer-Vinson syndrome is characterized by iron-deficiency anaemia, difficulty swallowing and oesophageal webs. It is typically managed by replacing iron and, where needed, widening the oesophagus endoscopically. Docusate is not known to correct iron deficiency or change oesophageal webs. Any help with bowel side effects of oral iron would be supportive care, not treatment of the syndrome.

The TxGNN score is high, but this prediction sits at position 13,808 in the model's ranking. The score alone should not be read as a strong signal.

The only other prediction, **vitamin B12- and folate-independent constitutional megaloblastic anemia** (score 0.9915, L5), also lacks a plausible mechanism. Docusate has no known effect on DNA synthesis, nucleotide metabolism or red blood cell production.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00514888 | SELAX CAP 100MG | DOCUSATE SODIUM | Marketed |
| 00703494 | PMS-DOCUSATE SODIUM | DOCUSATE SODIUM | Marketed |
| 00716731 | TARO-DOCUSATE | DOCUSATE SODIUM | Marketed |
| 00870226 | RATIO-DOCUSATE SODIUM | DOCUSATE SODIUM | Marketed |
| 01994344 | SOFLAX CAPSULES 100MG | DOCUSATE SODIUM | Marketed |
| 02086018 | COLACE SYRUP | DOCUSATE SODIUM | Marketed |
| 02090163 | COLACE | DOCUSATE SODIUM | Marketed |
| 02106256 | COLACE CAPSULES | DOCUSATE SODIUM | Marketed |
| 02232969 | STOOL SOFTENER | DOCUSATE SODIUM | Marketed |
| 02238283 | SIROP DOCUSATE DE SODIUM U.S.P. 4MG/ML | DOCUSATE SODIUM | Marketed |
| 02281031 | STOOL SOFTENER | DOCUSATE SODIUM | Marketed |
| 02357305 | STOOL SOFTENER | DOCUSATE SODIUM | Marketed |
| 02426838 | DOCUSATE SODIUM | DOCUSATE SODIUM | Marketed |
| 02437317 | M-DOCUSATE SODIUM 100 MG | DOCUSATE SODIUM | Marketed |
| 02484226 | COLACE CLEAR | DOCUSATE SODIUM | Marketed |
| 02526492 | ENEMEEZ | DOCUSATE SODIUM | Marketed |
| 02536412 | STOOL SOFTENER CLEAR | DOCUSATE SODIUM | Marketed |
| 02245946 | JAMP-DOCUSATE SODIUM | DOCUSATE SODIUM | Dormant |
| 02247385 | SANDOZ DOCUSATE SODIUM | DOCUSATE SODIUM | Cancelled post market |
| 02530538 | NRA-DOCUSATE SODIUM | DOCUSATE SODIUM | Cancelled post market |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

The data contain only part of the DINs for this ingredient; the list may be incomplete.

<!-- licenses:end -->

Docusate sodium is marketed in Canada, with valid single-ingredient authorizations. The licence records available for this report are a partial list, and they do not include dosage forms or approved indication text.

<!-- review:begin ca-lsmpc-20261225-docusate_sodium-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for PMS-DOCUSATE SODIUM (DIN 00703494), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> In the management and prophylaxis of constipation due to hard, dry stools, when peristaltic stimulants are contraindicated and maximum ease of passage is desirable to avoid difficult or painful defecation.
> In patients who should not strain during defecation such as those with an episiotomy wound, painful thrombosed hemorrhoids, fissures or perianal abscesses, body wall and diaphragmatic hernias, anorectal stenosis, or postmyocardial infarction.

Source: [PMS-DOCUSATE SODIUM — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00057904.PDF), section 1 INDICATIONS; DIN 00703494; product monograph date 2012-02-14; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-docusate_sodium-1 -->

## Safety Considerations

Please refer to the package insert for safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on the model score alone, with no trials, no publications and no plausible biological link to the disease. Pursuing it is not justified at this time.

**To proceed, the following is needed:**
- Health Canada product monographs, to review warnings and contraindications. Safety screening cannot proceed without them.
- Detailed mechanism of action data, for example from DrugBank.
- A credible biological hypothesis linking docusate to iron deficiency or oesophageal web formation.
- A targeted search for preclinical or clinical evidence on this disease.
- If a hypothesis emerges, an assessment of whether oral forms are suitable for patients who have difficulty swallowing.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for PMS-DOCUSATE SODIUM added as a quotation | Added a sourced section | [PMS-DOCUSATE SODIUM — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00057904.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

