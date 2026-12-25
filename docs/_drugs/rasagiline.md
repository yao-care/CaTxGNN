---
layout: default
title: Rasagiline
parent: Model Prediction Only (L5)
nav_order: 797
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
description: "Rasagiline: predicted new indication PLA2G6-associated neurodegeneration (evidence level L5). Approved use: Parkinson disease (and related parkinsonian syndromes). The Canadian…"
monitor_inn: "RASAGILINE"
predicted_indications: ["PLA2G6-associated neurodegeneration", "Rasmussen subacute encephalitis", "myelitis", "paralysis agitans, juvenile, of Hunt", "transaldolase deficiency", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis"]
---

# Rasagiline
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

## Rasagiline: From Parkinson Disease to PLA2G6-Associated Neurodegeneration
{: .text-alpha }

## One-Sentence Summary

Rasagiline is a drug originally used to treat Parkinson disease and related parkinsonian syndromes.
The TxGNN model predicts it may be effective for **PLA2G6-associated neurodegeneration (PLAN)**, with a very high model score.
However, **no clinical trials and no publications** were found in the data compiled for this report, so the prediction rests on computation alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Parkinson disease (and related parkinsonian syndromes). The Canadian licence records do not include indication text. |
| Predicted New Indication | PLA2G6-associated neurodegeneration |
| TxGNN Prediction Score | 0.9971 |
| Evidence Level | L5 (model prediction only) |
| Canada Market Status | Marketed (marketed DINs: 8 of 8) |
| Number of DINs | 8 (marketed: 8) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for rasagiline: "AZILECT is a selective, irreversible MAO-B inhibitor indicated for the treatment of idiopathic Parkinson’s disease. The results of a clinical trial designed to examine the effects of AZILECT on blood pressure when it is administered with increasing doses of tyramine indicates the functional selectivity can be incomplete when healthy subjects ingest large amounts of tyramine while receiving recommended doses of AZILECT. […] In ex vivo animal studies in brain, liver, and intestinal tissues, rasagiline was shown to be a potent, irreversible monoamine oxidase type B (MAO-B) selective inhibitor." ([DailyMed: Azilect (rasagiline mesylate) prescribing information, Teva Neuroscience, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a40d0e73-3f9f-4b01-979d-402c9cdaeb60), label version 2020-06-30; accessed 2026-11-19.) Rasagiline is generally known as a MAO-B inhibitor, which raises dopaminergic tone. This is the basis of its use in Parkinson disease, and this general knowledge is not drawn from the compiled data.

PLAN includes infantile neuroaxonal dystrophy and PLA2G6-related dystonia-parkinsonism (PARK14). The parkinsonian features of PARK14 overlap with rasagiline's established indication, so a symptomatic dopaminergic benefit is plausible. Rasagiline has also been proposed to have neuroprotective and anti-apoptotic properties in preclinical models.

There are important limits. PLAN is driven by defects in lipid metabolism and membrane remodelling, with iron accumulation. No direct link between MAO-B inhibition and this underlying pathology has been established. The score of 0.9971 is a computational prediction only.

Other top-ranked predictions are also unsupported by trials or literature:

| Rank | Predicted Indication | Score | Comment |
|------|------|------|------|
| 2 | Rasmussen subacute encephalitis | 0.9956 | Only a speculative neuroprotection link; no evidence that MAO-B inhibition affects T-cell-mediated cortical damage |
| 3 | Myelitis | 0.9932 | Heterogeneous causes; no established mechanism |
| 4 | Paralysis agitans, juvenile, of Hunt | 0.9925 | Historical term for juvenile parkinsonism; likely scores high because it sits close to existing indications in the ontology, not because it is a novel finding |
| 5 | Transaldolase deficiency | 0.9919 | No plausible mechanistic link; liver involvement is a caution because rasagiline is metabolised in the liver |
| 6 | Polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis | 0.9901 | Structural developmental malformation; no plausible effect |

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
| 02284642 | AZILECT | RASAGILINE (RASAGILINE MESYLATE) | Marketed |
| 02284650 | AZILECT | RASAGILINE (RASAGILINE MESYLATE) | Marketed |
| 02404680 | APO-RASAGILINE | RASAGILINE (RASAGILINE MESYLATE) | Marketed |
| 02404699 | APO-RASAGILINE | RASAGILINE (RASAGILINE MESYLATE) | Marketed |
| 02418436 | TEVA-RASAGILINE | RASAGILINE (RASAGILINE MESYLATE) | Marketed |
| 02418444 | TEVA-RASAGILINE | RASAGILINE (RASAGILINE MESYLATE) | Marketed |
| 02491974 | JAMP RASAGILINE | RASAGILINE (RASAGILINE MESYLATE) | Marketed |
| 02491982 | JAMP RASAGILINE | RASAGILINE (RASAGILINE MESYLATE) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The DINs in the table above are single-ingredient products; the table shows the current status of each in the DPD.

<!-- review:begin ca-lic-20261201s-rasagiline-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Eight valid single-ingredient licences are on record. None are cancelled." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-rasagiline-1 -->

---

<!-- review:begin ca-lsmpc-20261225-rasagiline-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for AZILECT (DIN 02284642), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> AZILECT (rasagiline tablets) is indicated for:
>  the treatment of the signs and symptoms of idiopathic Parkinson’s disease as initial monotherapy, and as adjunct therapy to dopamine agonists or to levodopa.

Source: [AZILECT — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00064719.PDF), section 1 INDICATIONS; DIN 02284642; product monograph date 2022-02-10; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-rasagiline-1 -->

<!-- review:begin ca-lsmpcfr-20261225-rasagiline-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for AZILECT (DIN 02284642), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> AZILECT (comprimés de rasagiline) est indiqué pour :
>  le traitement des signes et des symptômes de la maladie de Parkinson idiopathique en monothérapie initiale ainsi que comme traitement d’appoint aux agonistes dopaminergiques ou à la lévodopa.

Source: [AZILECT — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00064909.PDF), section 1 INDICATIONS (French product monograph); DIN 02284642; product monograph date 2022-02-10; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-rasagiline-1 -->

## Safety Considerations

- **Contraindications suggested by the knowledge graph** (not label text, so these need verification against the package insert): hypertension and hypertensive disorder, multiple system atrophy, postural orthostatic tachycardia syndrome, orthostatic hypotension, drug-induced dyskinesia, epilepsy, bipolar disorder, major affective disorder, liver disease, gallbladder disease, melanoma, pheochromocytoma and related adrenal or paraganglioma tumours, and several cancers (duodenum, small intestine, heart, adrenal gland).
- **Drug interactions:** 100 interactions were found in total. The first 20 retrieved include two **Major** interactions, with **bupropion** and **morphine**. The rest are Moderate, including epinephrine, cimetidine, phentermine, diethylpropion, dronabinol, diphenoxylate, difenoxin, obeticholic acid, chlorpropamide, glimepiride, and multiple insulin products (aspart, degludec, detemir, glargine, glulisine, human isophane, human regular, and inhaled rapid-acting).
- **Relevance to the predicted indication:** transaldolase deficiency involves liver dysfunction, but that is a different predicted indication from the top one. For PLAN, the available data do not show specific safety information.

Package insert warnings and contraindications were not available, so please refer to the package insert for the complete safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is high, but there are no clinical trials or publications for PLAN. The mechanistic link is only plausible for the parkinsonian features, and not for the underlying lipid-metabolism and iron-accumulation pathology. Safety review also cannot proceed because the label warnings are missing.

**To proceed, the following is needed:**
- Obtain Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Obtain mechanism-of-action data from DrugBank
- Search for case reports, natural-history data, and preclinical studies of MAO-B inhibitors in PLAN or PARK14
- Compare PLAN with the original indications to determine whether any benefit would be symptomatic only (for example, parkinsonian features) or disease-modifying
- Assess route and formulation compatibility, and the suitability of rasagiline for paediatric patients, since dosage form and route data are currently missing
- Review the interaction with the major-level drugs (bupropion, morphine) and the knowledge-graph contraindications for a target population

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Azilect (rasagiline mesylate) prescribing information, Teva Neuroscience, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a40d0e73-3f9f-4b01-979d-402c9cdaeb60) |
| 2026-12-01 | „Eight valid single-ingredient licences are on record. None are cancelled.“ → „The DINs in the table above are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for AZILECT added as a quotation | Added a sourced section | [AZILECT — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00064719.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for AZILECT added as a quotation | Added a sourced section | [AZILECT — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00064909.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

