---
layout: default
title: Phenazopyridine
parent: Model Prediction Only (L5)
nav_order: 726
drugbank_id: DB01438
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Phenazopyridine: predicted new indication Bronchitis (evidence level L5). Approved use: Not specified in the Canadian license data (the drug is known as a ur…"
monitor_inn: "Phenazopyridine"
predicted_indications: ["bronchitis"]
---

# Phenazopyridine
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

## Phenazopyridine: From Urinary Tract Symptom Relief to Bronchitis
{: .text-alpha }

## One-Sentence Summary

Phenazopyridine is a urinary tract analgesic listed in the Health Canada Drug Product Database (DPD) under the brand name PYRIDIUM. The TxGNN model predicts it may be effective for **bronchitis**, but the prediction is supported by **0 clinical trials** and **0 publications**. It is a TxGNN model (deep learning) prediction only.

<!-- review:begin ca-lic-20261201s-phenazopyridine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Phenazopyridine is a urinary tract analgesic marketed in Canada under the brand name PYRIDIUM." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-phenazopyridine-1 -->

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not specified in the Canadian license data (the drug is known as a urinary tract analgesic) |
| Predicted New Indication | Bronchitis |
| TxGNN Prediction Score | 0.9923 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of phenazopyridine as: Sodium channel alpha subunit blocker ([ChEMBL CHEMBL1201022 (phenazopyridine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201022), CC BY-SA 3.0; accessed 2026-12-01.) Phenazopyridine is generally understood to act locally on the urinary mucosa to relieve pain, burning and urgency, but its exact mechanism is not well characterized.

There is no established pharmacological link between this local urinary analgesic effect and bronchial inflammation or respiratory infection. The high TxGNN score (0.9923) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. The data compiled for this report contain no trials or publications on respiratory use. The prediction should therefore be treated as a hypothesis only, and its plausibility is weak.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available.

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00476714 | PYRIDIUM | PHENAZOPYRIDINE HYDROCHLORIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-phenazopyridine-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for PYRIDIUM (DIN 00476714), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Adults (≥18 years old)
> PYRIDIUM® (Phenazopyridine Hydrochloride) is indicated for the symptomatic relief of pain, burning, urgency, frequency, and other discomforts resulting from irritation of the mucosa of the lower urinary tract caused by infection, trauma, surgery, endoscopic procedures, or the passage of sounds or catheters.

Source: [PYRIDIUM — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00068318.PDF), section 1 INDICATIONS; DIN 00476714; product monograph date 2022-10-24; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-phenazopyridine-1 -->

<!-- review:begin ca-lsmpcfr-20261225-phenazopyridine-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for PYRIDIUM (DIN 00476714), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Adultes (≥18 ans)
> PYRIDIUM® (chlorhydrate de phénazopyridine) est indiqué dans le soulagement symptomatique de la douleur, des sensations de brûlure, de l’envie impérieuse d’uriner, de la pollakiurie et d’autres malaises provenant de l’irritation de la muqueuse des voies urinaires inférieures. Cette irritation peut être causée par une infection, une blessure, une intervention chirurgicale, une endoscopie ou par l’introduction de sondes ou de cathéters.

Source: [PYRIDIUM — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00068319.PDF), section 1 INDICATIONS (French product monograph); DIN 00476714; product monograph date 2022-10-24; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-phenazopyridine-1 -->

## Safety Considerations

**Contraindication signals from the knowledge graph** (these are drug–disease links from PrimeKG, not package insert text; they should be confirmed against the label):
- Liver and biliary: liver failure, liver disease, hepatic coma, hepatic encephalopathy, gallbladder disease
- Kidney and urinary: kidney disease, pyoureter, benign prostatic hyperplasia
- Blood: anemia (including macrocytic anemia), thrombocytopenia, neutropenia, agranulocytosis, other haematologic disease
- Porphyria: inherited porphyria, porphyrin metabolism disease, porphyria
- Cardiovascular: hypertension, hypertensive disorder, coronary artery disease
- Respiratory and sleep: chronic obstructive pulmonary disease (including severe early-onset COPD), obstructive sleep apnea, sleep apnea syndrome, congenital central hypoventilation syndrome, Haddad syndrome
- Psychiatric: anxiety disorder, neurotic disorder, dysthymic disorder, substance abuse/dependence

Several of these, particularly COPD and other respiratory conditions, are relevant to the proposed bronchitis use.

**Drug Interactions:** 24 interactions are recorded, 20 of them listed in detail. Two are rated Major:
- Nitrous acid
- Leflunomide

Moderate interactions include:
- Topical, ophthalmic and nasal local anaesthetics (lidocaine, benzocaine, cocaine, tetracaine, oxybuprocaine, cinchocaine)
- Naltrexone
- Methotrexate
- Interferon beta-1a and beta-1b
- Oncology agents (asparaginase, pegaspargase, brentuximab vedotin, clofarabine, idelalisib)

Package insert warnings and contraindications were not available for this report. Please refer to the package insert for full safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
- The prediction rests solely on a TxGNN model (deep learning) score. There are no clinical trials or publications, and no mechanistic basis for a respiratory effect.
- Many knowledge-graph contraindication signals, including respiratory disease, and the number of recorded interactions further argue against prioritization.

**To proceed, the following is needed:**
- Mechanism of action data and a testable mechanistic hypothesis linking the drug to bronchial inflammation or infection
- The Health Canada package insert (warnings, contraindications, approved indication and dosage form)
- Preclinical or observational evidence of any benefit in respiratory conditions
- A review of the knowledge-graph contraindications, particularly COPD and other respiratory disorders, against the label
- A confirmed route and formulation suitable for a respiratory indication, since none has been established

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | „Phenazopyridine is a urinary tract analgesic marketed in Canada under the brand name PYRI…“ → „Phenazopyridine is a urinary tract analgesic listed in the Health Canada Drug Product Dat…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-01 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1201022 (phenazopyridine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201022) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for PYRIDIUM added as a quotation | Added a sourced section | [PYRIDIUM — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00068318.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for PYRIDIUM added as a quotation | Added a sourced section | [PYRIDIUM — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00068319.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

