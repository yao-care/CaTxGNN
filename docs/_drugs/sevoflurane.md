---
layout: default
title: Sevoflurane
parent: Model Prediction Only (L5)
nav_order: 847
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Sevoflurane: predicted new indication Prinzmetal angina (evidence level L5). Approved use: Not stated in the Health Canada licence data compiled for this report…"
monitor_inn: "SEVOFLURANE"
predicted_indications: ["Prinzmetal angina", "Tourette syndrome", "fibromyalgia", "tendinitis", "idiopathic granulomatous myositis", "myositis fibrosa", "nephrogenic syndrome of inappropriate antidiuresis", "trichotillomania", "migraine disorder", "inclusion body myositis"]
---

# Sevoflurane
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

## Sevoflurane: From General Anesthesia to Prinzmetal Angina
{: .text-alpha }

## One-Sentence Summary

Sevoflurane is a volatile (inhaled) anesthetic listed in the Health Canada Drug Product Database (DPD). The TxGNN model predicts it may be effective for **Prinzmetal angina**, but the prediction rests on the model score alone: **no clinical trials** and **no publications** were found for this indication.

<!-- review:begin ca-lic-20261201s-sevoflurane-1 -->

> **Review correction (2026-12-01)**: Originally stated: "marketed in Canada under three licences." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-sevoflurane-1 -->

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the Health Canada licence data compiled for this report (sevoflurane is a general anesthetic) |
| Predicted New Indication | Prinzmetal angina |
| TxGNN Prediction Score | 0.9978 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 3 of 3) |
| Number of DINs | 3 (marketed: 3) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of sevoflurane as: Glycine receptor (alpha-1/beta) positive modulator; GABA-A receptor; anion channel positive allosteric modulator; Potassium channel subfamily K member 10 opener; Potassium channel subfamily K member 18 opener ([ChEMBL CHEMBL1200694 (sevoflurane): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200694), CC BY-SA 3.0; accessed 2026-11-19.) Based on known information, sevoflurane is a volatile anesthetic used to induce and maintain general anesthesia. Its mechanistic relevance to Prinzmetal angina is theoretical only.

Volatile anesthetics have some vasodilatory and calcium-channel-modulating effects that could relate to coronary vasospasm, the cause of Prinzmetal angina. However, no trials or literature support this link. Sevoflurane is a short-term, inhaled, hospital-administered anesthetic, not a chronic anti-anginal therapy, so its practical fit with this condition is poor.

The high score (0.9978) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. It should not be read as clinical evidence.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available.

For context, the other predicted indications in the data also have little support. The strongest literature signal was for tendinitis (9 articles) and was limited to perioperative anesthesia studies in which sevoflurane served as the anesthetic or comparator, not as a treatment. Fibromyalgia, migraine disorder and inclusion body myositis each had a single case report or cohort study about anesthetic management. Six other predictions (Tourette syndrome, idiopathic granulomatous myositis, myositis fibrosa, nephrogenic syndrome of inappropriate antidiuresis, trichotillomania and Prinzmetal angina itself) had no evidence at all.

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02172763 | SEVORANE AF | SEVOFLURANE | Marketed |
| 02265974 | SEVOFLURANE | SEVOFLURANE | Marketed |
| 02307766 | SEVOFLURANE | SEVOFLURANE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-sevoflurane-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for SEVORANE AF (DIN 02172763), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> SEVORANE AF (sevoflurane) is indicated for:
>  induction and maintenance of general anesthesia in adult and pediatric patients for inpatient and outpatient surgery.

Source: [SEVORANE AF — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00060974.PDF), section 1 INDICATIONS; DIN 02172763; product monograph date 2021-05-13; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-sevoflurane-1 -->

<!-- review:begin ca-lsmpcfr-20261225-sevoflurane-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for SEVORANE AF (DIN 02172763), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> SEVORANE AF (sévoflurane) est indiqué :
>  pour l’induction et le maintien de l’anesthésie générale chez les adultes et les enfants en chirurgie, qu’ils soient hospitalisés ou non.

Source: [SEVORANE AF — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00061718.PDF), section 1 INDICATIONS (French product monograph); DIN 02172763; product monograph date 2021-05-13; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-sevoflurane-1 -->

## Safety Considerations

- **Disease-related cautions (knowledge graph, not label text)**: The TxGNN knowledge graph links sevoflurane with contraindication edges for epilepsy, kidney disease, liver disease, gallbladder disease, pyoureter, hypotensive disorder, malignant hyperthermia of anesthesia, exercise-induced malignant hyperthermia, pseudotumor cerebri, intracranial hypertension, Duchenne muscular dystrophy, Becker muscular dystrophy, muscular dystrophy and proteinuria. Hypotension is relevant to any cardiovascular use.
- **Drug Interactions**: 100 interactions were identified. Major interactions include **epinephrine**, **dolasetron** and **cisapride**. Moderate interactions include famotidine, loperamide, morphine, clarithromycin, levofloxacin, ondansetron, palonosetron, exenatide and several bowel-preparation laxatives (bisacodyl, picosulfuric acid, polyethylene glycol, sodium sulfate, lactitol, lactulose, castor oil). Metronidazole is a minor interaction.

Warnings and contraindications from the Canadian package insert were not available for this report. Please refer to the package insert for these.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a model score, with no clinical trials or publications for Prinzmetal angina. Sevoflurane's short-term inhaled use does not fit a chronic anti-anginal role, and the knowledge graph flags hypotension-related cautions.

**To proceed, the following is needed:**
- Mechanism of action data and a specific, testable hypothesis for coronary vasospasm
- Preclinical or early clinical evidence of benefit in Prinzmetal angina
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Approved indication text and dosage form for each DIN
- A feasibility assessment of whether an inhaled anesthetic could be delivered in a way suited to this condition

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1200694 (sevoflurane): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200694) |
| 2026-12-01 | „marketed in Canada under three licences.“ → „listed in the Health Canada Drug Product Database (DPD).“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for SEVORANE AF added as a quotation | Added a sourced section | [SEVORANE AF — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00060974.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for SEVORANE AF added as a quotation | Added a sourced section | [SEVORANE AF — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00061718.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

