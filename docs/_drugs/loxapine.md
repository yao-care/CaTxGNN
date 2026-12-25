---
layout: default
title: Loxapine
parent: Model Prediction Only (L5)
nav_order: 564
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "LOXAPINE"
predicted_indications: ["retinal dystrophy with or without extraocular anomalies", "hydranencephaly (disease)", "myopia X-linked", "congenital disorder of glycosylation with defective fucosylation", "Charcot-Marie-Tooth disease, demyelinating, type 1G", "myopia 26, X-linked, female-limited", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "syndromic myopia", "atypical glycine encephalopathy"]
description: "Loxapine: predicted new indication Retinal dystrophy with or without extraocular anomalies (evidence level L5). In Canada: 4 DINs (4 marketed)"
---

# Loxapine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **9** 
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

## Loxapine: Retinal dystrophy with or without extraocular anomalies
{: .text-alpha }

## One-Sentence Summary

Loxapine is a first-generation antipsychotic originally used for schizophrenia, bipolar disorder and major affective disorder.
The TxGNN model predicts it may be effective for **retinal dystrophy with or without extraocular anomalies**, with **no registered clinical trials** but **20 publications** (mostly reviews) currently supporting this direction, largely around inhaled loxapine for agitation.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Retinal dystrophy with or without extraocular anomalies |
| TxGNN Prediction Score | 0.9995 |
| Evidence Level | L5 (strictly by the rules: no clinical trials and no completed RCTs in the data compiled; the supplied literature consists of reviews, which would suggest L3 at most) |
| Canada Market Status | Marketed (marketed DINs: 4 of 4) |
| Number of DINs | 4 (marketed: 4) |
| Recommended Decision | Proceed with Guardrails |

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for loxapine: "Pharmacologically, loxapine is an antipsychotic for which the exact mode of action has not been established. However, changes in the level of excitability of subcortical inhibitory areas have been observed in several animal species in association with such manifestations of tranquilization as calming effects and suppression of aggressive behavior." ([DailyMed: loxapine prescribing information, Chartwell RX, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3e412c36-66b0-444b-833b-cea79976844e), label version 2026-11-03; accessed 2026-11-19.) Based on general knowledge of the drug class, loxapine is a dibenzoxazepine antipsychotic that blocks dopamine D2 and serotonin 5-HT2A receptors. This mechanism is consistent with controlling mania and agitation. This mechanistic reasoning is inferred from class knowledge, not from the supplied data.

Bipolar disorder is already among loxapine's original indications, so the predicted indication (the manic phase of bipolar disorder) is closely related to what the drug is already used for. The literature also describes inhaled loxapine (Adasuve) as approved in the USA and EU for acute agitation associated with bipolar I disorder or schizophrenia. Two Phase III randomised controlled trials of this formulation are discussed in the literature, but they are not registered in the data compiled here.

The other nine predictions for this drug (for example retinal dystrophy, hydranencephaly, X-linked myopia, and several congenital or metabolic disorders) have high model scores but no trials, no literature and no plausible mechanistic link. They are rated L5 / Hold and are not pursued in this report.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [27151529](https://pubmed.ncbi.nlm.nih.gov/27151529/) | 2016 | Systematic review / meta-analysis | Human Psychopharmacology | Evaluates short-term drug treatments for agitation in schizophrenia or bipolar disorder |
| [22226343](https://pubmed.ncbi.nlm.nih.gov/22226343/) | 2012 | Review of 2 Phase III RCTs | Int J Clin Pract | Effect sizes of inhaled loxapine for agitation in schizophrenia or bipolar disorder |
| [23740380](https://pubmed.ncbi.nlm.nih.gov/23740380/) | 2013 | Review | CNS Drugs | Inhaled loxapine approved in the USA and EU for acute agitation in bipolar disorder or schizophrenia; two randomised, double-blind, placebo-controlled trials |
| [33460070](https://pubmed.ncbi.nlm.nih.gov/33460070/) | 2020 | Review | Acta Psychiatrica Scandinavica | Evidence-based options for managing a manic episode, including choice of mood stabiliser and antipsychotic |
| [31496709](https://pubmed.ncbi.nlm.nih.gov/31496709/) | 2019 | Review | Neuropsychiatr Dis Treat | Safety, efficacy and patient acceptability of inhaled loxapine for acute agitation |
| [30721526](https://pubmed.ncbi.nlm.nih.gov/30721526/) | 2019 | Review | Drugs in R&D | Expert review of inhaled loxapine for acute agitation in bipolar disorder and schizophrenia |
| [37581475](https://pubmed.ncbi.nlm.nih.gov/37581475/) | 2023 | Review | Expert Opin Pharmacother | Improving drug treatment of agitation in bipolar disorder; few approved agents exist |
| [38301034](https://pubmed.ncbi.nlm.nih.gov/38301034/) | 2024 | Review | Prim Care Companion CNS Disord | Alternative approaches to acute agitation in schizophrenia and bipolar disorder |
| [35913401](https://pubmed.ncbi.nlm.nih.gov/35913401/) | 2022 | Review | Expert Rev Neurother | Fifty years of experience with loxapine for rapid non-coercive tranquilisation in acute behavioural disturbances |
| [15568205](https://pubmed.ncbi.nlm.nih.gov/15568205/) | 2005 | Review | Human Psychopharmacology | Treatment of acute mania from clinical trials to practice recommendations |

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02169991 | LOXAPAC IM | LOXAPINE (LOXAPINE HYDROCHLORIDE) | Marketed |
| 02230838 | XYLAC | LOXAPINE (LOXAPINE SUCCINATE) | Marketed |
| 02230839 | XYLAC | LOXAPINE (LOXAPINE SUCCINATE) | Marketed |
| 02242868 | XYLAC | LOXAPINE (LOXAPINE SUCCINATE) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-loxapine-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for LOXAPAC IM (DIN 02169991), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> LOXAPAC IM (loxapine hydrochloride injection) is indicated in the management of the manifestations of schizophrenia.
> Geriatrics (> 65years of age): LOXAPAC IM is not indicated in elderly patients with dementia. The safety and efficacy of LOXAPAC IM in patients 65 years of age or older have not been studied (see WARNINGS AND PRECAUTIONS, Serious Warnings and Precautions Box and Special Populations).

Source: [LOXAPAC IM — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00026022.PDF), section 1 INDICATIONS; DIN 02169991; product monograph date 2014-07-07; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-loxapine-1 -->

<!-- review:begin ca-lsmpcfr-20261225-loxapine-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for LOXAPAC IM (DIN 02169991), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> LOXAPAC IM (injection de chlorhydrate de loxapine) est indiqué dans le traitement des manifestations de la schizophrénie.
> Gériatrie (> 65 ans) : LOXAPAC IM n’est pas indiqué chez les patients âgés atteints de démence. L’innocuité et l’efficacité de LOXAPAC IM chez les patients âgés de 65 ans ou plus n’ont pas été étudiées (voir MISES EN GARDE ET PRÉCAUTIONS, l’encadré Mises en garde et précautions importantes et Populations particulières).

Source: [LOXAPAC IM — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00026818.PDF), section 1 INDICATIONS (French product monograph); DIN 02169991; product monograph date 2014-07-07; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-loxapine-1 -->

## Cytotoxicity

Not applicable. Loxapine is an antipsychotic, not an antineoplastic drug.

## Safety Considerations

- **Contraindications flagged in the knowledge graph (not label text):** epilepsy, benign prostatic hyperplasia, substance abuse/dependence, female breast carcinoma, cardiovascular disease, heart disease, glaucoma, neuroleptic malignant syndrome, Alzheimer disease, tardive dyskinesia, lingual-facial-buccal dyskinesia, and hyperprolactinemia (including familial and acquired forms and prolactin-producing pituitary tumour).
- **Drug interactions:** 100 interactions were recorded; 20 are listed in the data compiled for this report. Major-level interactions include **bupropion, morphine and potassium citrate**. Moderate-level interactions include epinephrine, several anticholinergics (hyoscyamine, atropine, glycopyrronium, clidinium, dicyclomine, trospium, mepenzolate), loperamide, lorcaserin, dronabinol, nabilone, eluxadoline, and some bowel-preparation agents (picosulfuric acid, sodium sulfate, polyethylene glycol with electrolytes).

Label warnings and contraindications from the Health Canada product monograph were not available. Please refer to the package insert for safety information.

## Conclusion and Next Steps

**Decision: Proceed with Guardrails**

**Rationale:**
Loxapine is already used in bipolar disorder and is mechanistically consistent with treating mania and agitation. Literature on inhaled loxapine supports the direction, and the drug is marketed in Canada. However, there are no registered trials in the data compiled, the supplied literature is mostly review articles, and the label safety data are missing.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Mechanism of action data from DrugBank
- Dosage form, route and approved indication details for the Canadian DINs, and confirmation of whether an inhaled formulation is authorised in Canada
- Primary RCT data for mania specifically, as distinct from agitation
- A safety monitoring plan covering the knowledge-graph contraindications and the major drug interactions

<!-- review:begin ca-lic-20261201s-loxapine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "approved indication details for the four Canadian DINs," Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-loxapine-1 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: loxapine prescribing information, Chartwell RX, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3e412c36-66b0-444b-833b-cea79976844e) |
| 2026-12-01 | „approved indication details for the four Canadian DINs,“ → „approved indication details for the Canadian DINs,“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for LOXAPAC IM added as a quotation | Added a sourced section | [LOXAPAC IM — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00026022.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for LOXAPAC IM added as a quotation | Added a sourced section | [LOXAPAC IM — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00026818.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

