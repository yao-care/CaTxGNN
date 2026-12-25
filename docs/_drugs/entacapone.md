---
layout: default
title: Entacapone
parent: Model Prediction Only (L5)
nav_order: 331
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "ENTACAPONE"
predicted_indications: ["PLA2G6-associated neurodegeneration", "Rasmussen subacute encephalitis", "myelitis", "paralysis agitans, juvenile, of Hunt", "transaldolase deficiency", "lethal infantile mitochondrial myopathy", "Lewy body dementia", "fructose-1,6-bisphosphatase deficiency", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "progressive supranuclear palsy-corticobasal syndrome"]
description: "Entacapone: predicted new indication PLA2G6-associated neurodegeneration (evidence level L5). In Canada: 8 DINs (8 marketed)"
---

# Entacapone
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

## Entacapone: PLA2G6-associated neurodegeneration
{: .text-alpha }

## One-Sentence Summary

Entacapone is a COMT inhibitor originally used to treat Parkinson disease and related parkinsonian syndromes.
The TxGNN model predicts it may be effective for **PLA2G6-associated neurodegeneration**,
but **no clinical trials and no publications** currently support this specific prediction, so it rests on the model score alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | PLA2G6-associated neurodegeneration |
| TxGNN Prediction Score | 0.9976 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 8 of 8) |
| Number of DINs | 8 (marketed: 8) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for entacapone: "Entacapone is a selective and reversible inhibitor of COMT. In mammals, COMT is distributed throughout various organs with the highest activities in the liver and kidney. COMT also occurs in the heart, lung, smooth and skeletal muscles, intestinal tract, reproductive organs, various glands, adipose tissue, skin, blood cells, and neuronal tissues, especially in glial cells." ([DailyMed: entacapone prescribing information, Rising Pharma Holdings, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ee02a04a-4b42-4cfa-8d9d-b1459c0ee9fd), label version 2026-02-16; accessed 2026-11-19.) Based on what is known, entacapone is a catechol-O-methyltransferase (COMT) inhibitor used alongside levodopa. By slowing levodopa breakdown, it prolongs the levodopa effect in Parkinson disease.

PLA2G6-associated neurodegeneration includes dystonia-parkinsonism presentations. This overlaps with the motor features of Parkinson disease, so symptomatic dopaminergic modulation is plausible. However, entacapone only extends the action of levodopa. It does not address the underlying lipid-metabolism and neurodegenerative pathology of this disease. The high score of 0.9976 comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

## Clinical Trial Evidence

Currently no related clinical trials registered for PLA2G6-associated neurodegeneration.

## Literature Evidence

Currently no related literature available for PLA2G6-associated neurodegeneration.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02305933 | STALEVO | CARBIDOPA; ENTACAPONE; LEVODOPA | Marketed |
| 02305941 | STALEVO | CARBIDOPA; ENTACAPONE; LEVODOPA | Marketed |
| 02305968 | STALEVO | CARBIDOPA; ENTACAPONE; LEVODOPA | Marketed |
| 02337827 | STALEVO | CARBIDOPA; ENTACAPONE; LEVODOPA | Marketed |
| 02337835 | STALEVO | CARBIDOPA; ENTACAPONE; LEVODOPA | Marketed |
| 02375559 | TEVA-ENTACAPONE | ENTACAPONE | Marketed |
| 02380005 | SANDOZ ENTACAPONE | ENTACAPONE | Marketed |
| 02535939 | MINT-ENTACAPONE | ENTACAPONE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lic-20261201s-entacapone-1 -->

> **Review correction (2026-12-01)**: Originally stated: "No licences have been cancelled." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-entacapone-1 -->

The table above lists each DIN with its current status in the DPD.

<!-- review:begin ca-lic-20261106-entacapone-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Eight valid single-ingredient licences are on record in total; the five above are shown." Removed: it described the products as single-ingredient or combination products in a way that did not match the Health Canada DPD data (the Health Canada Drug Product Database as of 2026-11-06). Revised 2026-11-24: the number of DINs and any reference to the earlier licence table, which showed only some of the DINs, were removed from the corrected sentence; the Quick Overview and the table under Canada Market Information show the current number and status of DINs. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261106-entacapone-1 -->

<!-- review:begin ca-lsmpc-20261225-entacapone-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for TEVA-ENTACAPONE (DIN 02375559), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> TEVA-ENTACAPONE (entacapone) is indicated as an adjunct to levodopa/carbidopa or levodopa/ benserazide preparations to treat patients with idiopathic Parkinson’s Disease who experience the signs and symptoms of end-of-dose “wearing-off” (see CLINICAL PHARMACOLOGY: Clinical Trials).
> Entacapone’s effectiveness has not been systematically evaluated in patients with idiopathic Parkinson’s Disease who do not experience end-of-dose “wearing-off”.

Source: [TEVA-ENTACAPONE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00028127.PDF), section 1 INDICATIONS; DIN 02375559; product monograph date 2014-11-03; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-entacapone-1 -->

<!-- review:begin ca-lsmpcfr-20261225-entacapone-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for SANDOZ ENTACAPONE (DIN 02380005), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Sandoz Entacapone est indiqué à titre d’adjuvant à l'association lévodopa-carbidopa ou lévodopa-bensérazide dans le traitement de la maladie de Parkinson idiopathique caractérisée par l'épuisement de l'effet thérapeutique en fin de dose (voir la section MODE D’ACTION ET PHARMACOLOGIE CLINIQUE, Essais cliniques).

Source: [SANDOZ ENTACAPONE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00024179.PDF), section 1 INDICATIONS (French product monograph); DIN 02380005; product monograph date 2014-01-21; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-entacapone-1 -->

## Safety Considerations

- **Contraindications flagged in the knowledge graph (not label text):** The graph links entacapone to contraindications in several groups.
  - Neurological and autonomic: multiple system atrophy, orthostatic hypotension, postural orthostatic tachycardia syndrome, drug-induced dyskinesia, epilepsy.
  - Psychiatric: psychotic disorders, schizoaffective disorder, anxiety disorder, mental disorder.
  - Organ disease: liver disease, kidney disease, gallbladder disease, peptic ulcer disease.
  - Eye: open-angle and angle-closure glaucoma.
  - Cardiovascular: myocardial infarction, coronary thrombosis, sudden cardiac arrest, heart conduction disease.
  - Other: diabetes mellitus, diabetic ketoacidosis, melanoma, hemoglobinopathy, diarrheal disease.
- **Drug Interactions:** 82 interactions were identified in total. The ones reviewed are mostly moderate-level.
  - Moderate: epinephrine (including ophthalmic and topical forms), morphine (including liposomal), dronabinol, opium, nabilone, metoclopramide, iron.
  - Severity not classified: pantoprazole, omeprazole, lansoprazole, doxycycline, metformin, atropine, lactulose, prednisone, simvastatin, potassium chloride.
- **Context:** Liver safety would be a particular concern in a fragile paediatric population, where this condition often presents.

Please refer to the package insert for official warnings and contraindications, as label text was not available.

## Other Predicted Indications Reviewed

| Rank | Predicted Indication | Score | Evidence Level | Note |
|---|---|---|---|---|
| 1 | PLA2G6-associated neurodegeneration | 0.9976 | L5 | Dystonia-parkinsonism overlap; no trials or literature |
| 2 | Rasmussen subacute encephalitis | 0.9973 | L5 | Immune-mediated; no clear mechanistic link |
| 3 | Myelitis | 0.9963 | L5 | No known mechanistic link |
| 4 | Paralysis agitans, juvenile, of Hunt | 0.9960 | L5 | Close to the original indication, but possibly an ontology-proximity effect |
| 5 | Transaldolase deficiency | 0.9943 | L5 | Metabolic disorder; no plausible link |
| 6 | Lethal infantile mitochondrial myopathy | 0.9928 | L5 | No mechanism; hepatic safety concern |
| 7 | Lewy body dementia | 0.9925 | L5 | Shared alpha-synuclein and dopaminergic pathology; preclinical studies only |
| 8 | Fructose-1,6-bisphosphatase deficiency | 0.9922 | L5 | No mechanistic link |
| 9 | Polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis | 0.9906 | L5 | Structural developmental defect |
| 10 | Progressive supranuclear palsy-corticobasal syndrome | 0.9904 | L5 | Tauopathies respond poorly to levodopa-based therapy |

Two lower-ranked predictions have a small amount of related material:

- **Lewy body dementia:** [NCT04246437](https://clinicaltrials.gov/study/NCT04246437) is a Phase 1 [18F]F-DOPA imaging study in autonomic failure. It is a diagnostic study that does not test entacapone, so relevance is tangential. Two preclinical papers are on record: [39259788](https://pubmed.ncbi.nlm.nih.gov/39259788/) (2024, Science Advances, iPSC organoid model) and [23913715](https://pubmed.ncbi.nlm.nih.gov/23913715/) (2013, J Neurosci Res, in vitro work on antiparkinsonian agents and oligomer formation).
- **Progressive supranuclear palsy-corticobasal syndrome:** [NCT02994719](https://clinicaltrials.gov/study/NCT02994719) is an observational gait analysis study with no entacapone intervention.

Neither provides direct evidence of efficacy.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The PLA2G6-associated neurodegeneration prediction has a high model score but no supporting trials or literature (Evidence Level L5). Entacapone would at most offer symptomatic benefit, and its safety profile has not been reviewed against this population.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from Health Canada, which are currently missing and block safety screening
- Detailed mechanism-of-action data for entacapone
- Literature or case-level evidence of entacapone, or levodopa combinations, used in PLA2G6-associated dystonia-parkinsonism
- A safety assessment for paediatric and hepatic risk in this population
- A closer look at the Lewy body dementia direction, which has the most plausible biological link among the ten predictions, as a possible research question

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "single-ingredient"; revised 2026-11-24 to remove the DIN count and the reference to the earlier licence table | Corrected (revised 2026-11-24; earlier version kept in the record) | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-11-19 | "Detailed mechanism-of-action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: entacapone prescribing information, Rising Pharma Holdings, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ee02a04a-4b42-4cfa-8d9d-b1459c0ee9fd) |
| 2026-12-01 | „No licences have been cancelled.“ → removed | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for TEVA-ENTACAPONE added as a quotation | Added a sourced section | [TEVA-ENTACAPONE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00028127.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for SANDOZ ENTACAPONE added as a quotation | Added a sourced section | [SANDOZ ENTACAPONE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00024179.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

