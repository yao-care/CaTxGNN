---
layout: default
title: Bromazepam
parent: Model Prediction Only (L5)
nav_order: 128
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Bromazepam: predicted new indication Migraine disorder (evidence level L5). Approved use: Not available in the compiled license data"
monitor_inn: "BROMAZEPAM"
predicted_indications: ["migraine disorder"]
---

# Bromazepam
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

## Bromazepam: From Its Marketed Benzodiazepine Use to Migraine Disorder
{: .text-alpha }

## One-Sentence Summary

Bromazepam is a benzodiazepine marketed in Canada as several generic products. The Canadian license data compiled for this report does not list an approved indication text.
The TxGNN model predicts it may be effective for **migraine disorder**, but **no clinical trials and no publications** currently support this direction, so the prediction rests on the computational model alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not available in the compiled license data |
| Predicted New Indication | Migraine disorder |
| TxGNN Prediction Score | 0.9906 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 4 of 4) |
| Number of DINs | 4 (marketed: 4) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of bromazepam as: GABA receptor alpha-2 subunit positive allosteric modulator ([ChEMBL CHEMBL277062 (bromazepam): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL277062), CC BY-SA 3.0; accessed 2026-11-19.) Based on its drug class, bromazepam is a benzodiazepine that acts as a positive allosteric modulator of GABA-A receptors, enhancing inhibitory neurotransmission.

A possible link to migraine is that GABAergic inhibition may dampen cortical spreading depression and trigeminovascular hyperexcitability. Its anxiolytic and muscle-relaxant effects could also reduce stress-related triggers and the tension component of headache.

This link is inferred from drug-class properties, not from bromazepam-specific data. The high TxGNN score is a computational prediction only. Benzodiazepines are not established migraine therapies. Dependence, tolerance, sedation and concerns about medication-overuse headache argue against use in a chronic, recurrent condition like migraine.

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
| 02177161 | APO-BROMAZEPAM | BROMAZEPAM | Marketed |
| 02177188 | APO-BROMAZEPAM | BROMAZEPAM | Marketed |
| 02230584 | TEVA-BROMAZEPAM | BROMAZEPAM | Marketed |
| 02230585 | TEVA-BROMAZEPAM | BROMAZEPAM | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-bromazepam-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for APO-BROMAZEPAM (DIN 02177161), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> APO-BROMAZEPAM (bromazepam) is useful for the short-term, symptomatic relief of manifestations of excessive anxiety in patients with anxiety neurosis.
> Geriatrics:
> Long-term use of APO-BROMAZEPAM should be avoided in elderly patients. Enhanced monitoring is recommended (see WARNINGS AND PRECAUTIONS, Falls and fractures;

Source: [APO-BROMAZEPAM — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00067862.PDF), section 1 INDICATIONS; DIN 02177161; product monograph date 2022-10-18; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-bromazepam-1 -->

<!-- review:begin ca-lsmpcfr-20261225-bromazepam-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for APO-BROMAZEPAM (DIN 02177161), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> APO-BROMAZEPAM (bromazépam) est utile en traitement de courte durée pour le soulagement symptomatique des manifestations d’anxiété excessive chez les patients atteints de névrose d’angoisse.
> Personnes âgées :
> On doit éviter une utilisation prolongée d’APO-BROMAZEPAM chez les personnes âgées. Une surveillance attentive est recommandée (voir MISES EN GARDE ET PRÉCAUTIONS, Chutes et fractures; POSOLOGIE ET ADMINISTRATION, Considérations posologiques).

Source: [APO-BROMAZEPAM — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00067863.PDF), section 1 INDICATIONS (French product monograph); DIN 02177161; product monograph date 2022-10-18; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-bromazepam-1 -->

## Safety Considerations

Please refer to the package insert for safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by the TxGNN score, with no registered trials or publications (Evidence Level L5). The mechanistic rationale is generic to the drug class, and the known risks of benzodiazepines (dependence, tolerance, sedation, medication-overuse headache concerns) are a poor fit for a chronic, recurrent condition like migraine.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications, which are required before any safety screening
- Bromazepam-specific mechanism of action data
- Approved indication text and dosage forms for the Canadian licenses
- Preclinical or clinical evidence linking bromazepam or related benzodiazepines to migraine
- A risk-benefit assessment of dependence and medication-overuse headache for a chronic migraine population

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL277062 (bromazepam): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL277062) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for APO-BROMAZEPAM added as a quotation | Added a sourced section | [APO-BROMAZEPAM — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00067862.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for APO-BROMAZEPAM added as a quotation | Added a sourced section | [APO-BROMAZEPAM — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00067863.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

