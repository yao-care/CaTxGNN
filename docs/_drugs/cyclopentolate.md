---
layout: default
title: Cyclopentolate
parent: Model Prediction Only (L5)
nav_order: 231
drugbank_id: DB00979
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
monitor_inn: "Cyclopentolate"
predicted_indications: ["cauda equina syndrome", "obsolete neurogenic bladder (disease)", "irritable bowel syndrome"]
description: "Cyclopentolate: predicted new indication Cauda equina syndrome (evidence level L5). In Canada: 3 DINs (3 marketed)"
---

# Cyclopentolate
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **3** 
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

## Cyclopentolate: Cauda equina syndrome
{: .text-alpha }

## One-Sentence Summary

Cyclopentolate is a topical anticholinergic eye medication, originally used to produce cycloplegia (temporary paralysis of the eye's focusing muscle).
The TxGNN model predicts it may be effective for **cauda equina syndrome**,
but **no clinical trials and no publications** currently support this direction. The prediction rests on the model score and class-level reasoning alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Cauda equina syndrome |
| TxGNN Prediction Score | 0.9954 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 3 of 3) |
| Number of DINs | 3 (marketed: 3) |
| Recommended Decision | Hold |

Two other predictions were also generated: obsolete neurogenic bladder (0.9940) and irritable bowel syndrome (0.9927). Both are also L5 and Hold.

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for cyclopentolate: "This anticholinergic preparation blocks the responses of the sphincter muscle of the iris and the accommodative muscle of the ciliary body to cholinergic stimulation, producing pupillary dilation (mydriasis) and paralysis of accommodation (cycloplegia). It acts rapidly, but has a shorter duration than atropine." ([DailyMed: Cyclogyl (cyclopentolate hydrochloride) prescribing information, Alcon Laboratories, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1d008c76-7210-4ace-90fa-7cd22762e12e), label version 2024-06-25; accessed 2026-11-19.) Based on known information, cyclopentolate is a topical muscarinic antagonist (anticholinergic) used for cycloplegia and mydriasis. Its efficacy in the eye is established, and mechanistically the same receptor blockade may be applicable to conditions where muscarinic signalling drives symptoms.

The proposed link to cauda equina syndrome is through neurogenic bladder dysfunction, a major feature of the condition. Antimuscarinic agents reduce detrusor overactivity and are used for neurogenic bladder. However, the primary treatment for cauda equina syndrome is urgent surgical decompression, so any drug role would be limited to symptom management. Cyclopentolate is formulated as an ophthalmic solution with no established systemic use for this purpose, and the mechanism is inferred rather than demonstrated.

The related predictions follow the same class-level logic:
- **Neurogenic bladder:** Antimuscarinics such as oxybutynin and tolterodine are standard therapy, so the mechanism is plausible. However, better-characterized, bladder-selective alternatives exist. The disease term is also flagged as obsolete in the ontology, which weakens interpretability.
- **Irritable bowel syndrome:** Antispasmodics such as dicyclomine and hyoscyamine are used for cramping. Cyclopentolate has no GI-targeted pharmacokinetic data, and systemic anticholinergic effects (dry mouth, constipation, CNS effects) limit feasibility.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00252506 | CYCLOGYL | CYCLOPENTOLATE HYDROCHLORIDE | Marketed |
| 00626627 | ODAN-CYCLOPENTOLATE | CYCLOPENTOLATE HYDROCHLORIDE | Marketed |
| 02148382 | MINIMS CYCLOPENTOLATE HYDROCHLORIDE | CYCLOPENTOLATE HYDROCHLORIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The DINs in the table above are single-ingredient products; the table shows the current status of each in the DPD.

<!-- review:begin ca-lic-20261201s-cyclopentolate-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All three authorizations are valid single-ingredient products. None are cancelled." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-cyclopentolate-1 -->

<!-- review:begin ca-lsmpc-20261225-cyclopentolate-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for CYCLOGYL (DIN 00252506), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> CYCLOGYL\* (cyclopentolate hydrochloride ophthalmic solution, USP) is used to produce mydriasis and cycloplegia.
> Geriatrics (> 65 years of age):
> Evidence from clinical studies and experience suggests that use in the geriatric population may be associated with differences in safety or effectiveness (see WARNINGS AND PRECAUTIONS, Special Populations, Geriatrics).

Source: [CYCLOGYL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00058057.PDF), section 1 INDICATIONS; DIN 00252506; product monograph date 2020-09-11; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-cyclopentolate-1 -->

<!-- review:begin ca-lsmpcfr-20261225-cyclopentolate-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for CYCLOGYL (DIN 00252506), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> CYCLOGYL\* (solution ophtalmique de chlorhydrate de cyclopentolate, USP) est utilisé pour produire une mydriase et une cycloplégie.
> Personnes âgées (plus de 65 ans) :
> Les observations des études cliniques et l’expérience suggèrent que l’utilisation du médicament chez les personnes âgées peut s’accompagner de différences en termes d’innocuité et d’efficacité (voir MISES EN GARDE ET PRÉCAUTIONS, Populations particulières, Personnes âgées).

Source: [CYCLOGYL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00058945.PDF), section 1 INDICATIONS (French product monograph); DIN 00252506; product monograph date 2020-09-11; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-cyclopentolate-1 -->

## Safety Considerations

- **Disease-level contraindication signals (from the knowledge graph, not label text):** The knowledge graph links cyclopentolate to contraindication with the following conditions:
  - **Cardiovascular:** hypertension, heart disease, cardiovascular disease, coronary artery disease, sudden cardiac arrest, heart conduction disease, arteriosclerosis, atherosclerosis
  - **Metabolic/endocrine:** diabetes mellitus, diabetic ketoacidosis, hyperthyroidism, Graves disease, thyrotoxicosis
  - **Eye:** angle-closure glaucoma, closed-angle glaucoma
  - **Urological:** benign prostatic hyperplasia
  - **Neurological:** brain injury, brain disease, Down syndrome
- **Systemic anticholinergic risk:** Rationale notes on the predictions mention CNS-penetrant toxicity (e.g., psychosis, ataxia, seizures) and effects such as dry mouth and constipation. These would matter if systemic use were considered.
- **Drug interactions:** No interaction records were found in the data compiled for this report.

Please refer to the package insert for official warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
All three predictions are supported only by the model score and class-level mechanistic reasoning, with no clinical trials or publications. Cyclopentolate is an ophthalmic agent with no established systemic use, and better-characterized antimuscarinic alternatives already exist for neurogenic bladder and IBS. The knowledge graph also flags several relevant contraindications, including benign prostatic hyperplasia and cardiovascular disease.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Detailed mechanism of action data (e.g., from DrugBank)
- Preclinical or pharmacokinetic evidence on systemic exposure and feasibility of a non-ophthalmic route
- Comparative rationale against established antimuscarinics for the predicted indications
- Route compatibility assessment, since no available or required routes have been defined

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Cyclogyl (cyclopentolate hydrochloride) prescribing information, Alcon Laboratories, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1d008c76-7210-4ace-90fa-7cd22762e12e) |
| 2026-12-01 | „All three authorizations are valid single-ingredient products. None are cancelled.“ → „The DINs in the table above are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for CYCLOGYL added as a quotation | Added a sourced section | [CYCLOGYL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00058057.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for CYCLOGYL added as a quotation | Added a sourced section | [CYCLOGYL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00058945.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

