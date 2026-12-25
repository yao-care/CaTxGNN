---
layout: default
title: Amantadine
parent: Model Prediction Only (L5)
nav_order: 44
drugbank_id: DB00915
evidence_level: L5
indication_count: 4
monitor_inn: "Amantadine"
predicted_indications: ["Rasmussen subacute encephalitis", "transaldolase deficiency", "myelitis", "PLA2G6-associated neurodegeneration"]
last_modified_at: 2026-11-24
description: "Amantadine: predicted new indication Rasmussen subacute encephalitis (evidence level L5). In Canada: 3 DINs (3 marketed)"
---

# Amantadine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **4** 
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

## Amantadine: NMDA receptor antagonist and dopaminergic agent → Rasmussen subacute encephalitis
{: .text-alpha }

## One-Sentence Summary

Amantadine is a drug marketed in Canada as single-ingredient syrup and capsule products.
The TxGNN model predicts it may be effective for **Rasmussen subacute encephalitis**, with a score of **0.9948**.
There are currently **no clinical trials** and **no publications** supporting this specific prediction, so it rests on model output alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Rasmussen subacute encephalitis |
| TxGNN Prediction Score | 0.9948 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 3 of 3) |
| Number of DINs | 3 (marketed: 3) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for amantadine: "The mechanism by which amantadine exerts efficacy in the treatment of dyskinesia in patients with Parkinson's disease or as adjunctive treatment to levodopa/carbidopa in patients with Parkinson's disease experiencing 'off' episodes is unknown. Amantadine is a weak uncompetitive antagonist of the NMDA receptor." ([DailyMed: Gocovri (amantadine) prescribing information, Adamas Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=82ff865f-78f3-4c94-b6a9-727a54944b28), label version 2026-10-05; accessed 2026-11-19.) Amantadine is generally known to act as an NMDA receptor antagonist with dopaminergic effects, but this was not confirmed in the data provided here.

One possible link is that blocking NMDA receptors could counter glutamate-mediated excitotoxicity, which is thought to contribute to seizures and neuronal injury in Rasmussen encephalitis, an immune-mediated epilepsy. This is a hypothesis only. No trials or publications in the data compiled for this report study amantadine in this disease, so the prediction cannot be verified from the available evidence.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 01990403 | PDP-AMANTADINE HYDROCHLORIDE CAPSULES | AMANTADINE HYDROCHLORIDE | Marketed |
| 02022826 | PDP-AMANTADINE HYDROCHLORIDE SYRUP | AMANTADINE HYDROCHLORIDE | Marketed |
| 02538601 | ODAN-AMANTADINE SYRUP | AMANTADINE HYDROCHLORIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-amantadine-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for PDP-AMANTADINE HYDROCHLORIDE CAPSULES (DIN 01990403), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Antiparkinsonian Treatment pdp-AMANTADINE HYDROCHLORIDE is useful in the treatment of Parkinson's Syndrome and in the short-term management of drug-induced extrapyramidal symptoms.

Source: [PDP-AMANTADINE HYDROCHLORIDE CAPSULES — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00066300.PDF), section 1 INDICATIONS; DIN 01990403; product monograph date 2022-06-13; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-amantadine-1 -->

<!-- review:begin ca-lsmpcfr-20261225-amantadine-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for PDP-AMANTADINE HYDROCHLORIDE CAPSULES (DIN 01990403), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Traitement antiparkinsonien pdp-AMANTADINE HYDROCHLORIDE est utilisé dans le traitement du syndrome de Parkinson et dans la prise en charge à court terme des symptômes extrapyramidaux induits par le médicament.

Source: [PDP-AMANTADINE HYDROCHLORIDE CAPSULES — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00066839.PDF), section 1 INDICATIONS (French product monograph); DIN 01990403; product monograph date 2022-06-13; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-amantadine-1 -->

## Safety Considerations

- **Drug Interactions**: 93 interactions were recorded. The main ones listed include:
  - **Major**: Bupropion
  - **Moderate**: anticholinergic agents (atropine, clidinium, dicyclomine, glycopyrronium, hyoscyamine, mepenzolate, methscopolamine, propantheline, scopolamine, trospium), metoclopramide, polyethylene glycol (3350 with electrolytes), picosulfuric acid, and sodium sulfate
- **Conditions flagged as contraindication-related in the compiled data** (not taken from label text): multiple system atrophy, postural orthostatic tachycardia syndrome, orthostatic hypotension, epilepsy, kidney disease, congestive heart failure, psychotic and other mental disorders, angle-closure glaucoma, substance-related disorders, melanoma, and atopic eczema/dermatitis.

Please refer to the package insert for full warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is very high (0.9948), but no clinical trials or publications study amantadine in Rasmussen encephalitis, so the evidence level is L5 (model prediction only).

**To proceed, the following is needed:**
- Mechanism of action data to support a link to Rasmussen encephalitis
- Preclinical or clinical studies of amantadine in this disease
- Package insert warnings and contraindications from Health Canada
- Safety assessment for patients with epilepsy, given the flagged epilepsy-related contraindication relation

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Gocovri (amantadine) prescribing information, Adamas Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=82ff865f-78f3-4c94-b6a9-727a54944b28) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for PDP-AMANTADINE HYDROCHLORIDE CAPSULES added as a quotation | Added a sourced section | [PDP-AMANTADINE HYDROCHLORIDE CAPSULES — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00066300.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for PDP-AMANTADINE HYDROCHLORIDE CAPSULES added as a quotation | Added a sourced section | [PDP-AMANTADINE HYDROCHLORIDE CAPSULES — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00066839.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

