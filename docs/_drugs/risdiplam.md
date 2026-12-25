---
layout: default
title: Risdiplam
parent: Model Prediction Only (L5)
nav_order: 814
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Risdiplam: predicted new indication Acne (disease) (evidence level L5). Approved use: Spinal muscular atrophy"
monitor_inn: "Risdiplam"
predicted_indications: ["acne (disease)"]
---

# Risdiplam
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

## Risdiplam: From Spinal Muscular Atrophy to Acne
{: .text-alpha }

## One-Sentence Summary

Risdiplam is an SMN2 splicing modifier that is marketed in Canada under the brand name EVRYSDI. The TxGNN model predicts it may be effective for **acne**, but **no clinical trials and no publications** currently support this prediction. It is a computational signal only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Spinal muscular atrophy (based on drug class knowledge; the Canadian licence records compiled for this report contain no indication text) |
| Predicted New Indication | Acne (disease) |
| TxGNN Prediction Score | 0.9945 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for risdiplam: "Risdiplam is a survival of motor neuron 2 (SMN2) splicing modifier designed to treat patients with spinal muscular atrophy (SMA) caused by mutations in chromosome 5q that lead to SMN protein deficiency. Using in vitro assays and studies in transgenic animal models of SMA, risdiplam was shown to increase exon 7 inclusion in SMN2 messenger ribonucleic acid (mRNA) transcripts and production of full-length SMN protein in the brain." ([DailyMed: Evrysdi (risdiplam) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=eceb9a99-7191-4be5-87c3-0102707cf98e), label version 2026-11-02; accessed 2026-11-19.) Based on known information, risdiplam is an SMN2 splicing modifier used in spinal muscular atrophy, where it increases production of functional SMN protein.

No mechanistic pathway linking SMN2 splicing modulation to acne is supported by the available data. The score of 0.9945 is a computational prediction only and has no clinical or literature backing. The score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. Any hypothesis would need independent preclinical validation first.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02514931 | EVRYSDI | RISDIPLAM | Marketed |
| 02560747 | EVRYSDI | RISDIPLAM | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

## Other Predicted Indications (for Reference)

All of the following predictions are at evidence level L5, with no trials or publications, and a recommendation of Hold.

| Rank | Predicted Indication | TxGNN Score |
|------|------|------|

The melanoma predictions (ranks 5, 7, 9 and 10) are likely correlated rather than independent signals.

<!-- review:begin ca-lsmpc-20261225-risdiplam-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for EVRYSDI (DIN 02514931), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> EVRYSDI (risdiplam) is indicated for the treatment of patients with spinal muscular atrophy (SMA).
> Adult: There are limited data on EVRYSDI for patients over 25 years of age.

Source: [EVRYSDI — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084425.PDF), section 1 INDICATIONS; DIN 02514931; product monograph date 2026-04-22; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-risdiplam-1 -->

<!-- review:begin ca-lsmpcfr-20261225-risdiplam-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for EVRYSDI (DIN 02514931), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> EVRYSDI (risdiplam) est indiqué pour le traitement des patients atteints d’amyotrophie spinale.
> Adultes : il existe peu de données sur l’emploi de EVRYSDI chez les patients de plus de 25 ans.

Source: [EVRYSDI — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084753.PDF), section 1 INDICATIONS (French product monograph); DIN 02514931; product monograph date 2026-04-22; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-risdiplam-1 -->

## Safety Considerations

**Drug Interactions** (2 moderate-level interactions found):
- Metformin (Moderate)
- Methylnaltrexone (Moderate)

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests entirely on a model score. There are no clinical trials, no publications, and no supported mechanistic link between risdiplam and acne. The package insert warnings and contraindications are also unavailable, so safety screening cannot proceed.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Detailed mechanism of action data for risdiplam
- Approved indication text and dosage form for the two Canadian licences
- Preclinical evidence of a biological link between SMN2 splicing modulation and acne
- Route compatibility assessment, since acne would likely require a different route of administration than the current product

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Evrysdi (risdiplam) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=eceb9a99-7191-4be5-87c3-0102707cf98e) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for EVRYSDI added as a quotation | Added a sourced section | [EVRYSDI — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084425.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for EVRYSDI added as a quotation | Added a sourced section | [EVRYSDI — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084753.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

