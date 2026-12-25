---
layout: default
title: Safinamide
parent: Model Prediction Only (L5)
nav_order: 832
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
description: "Safinamide: predicted new indication Rasmussen subacute encephalitis (evidence level L5). Approved use: Parkinson disease (and related parkinsonian syndromes)"
monitor_inn: "SAFINAMIDE"
predicted_indications: ["Rasmussen subacute encephalitis", "myelitis", "PLA2G6-associated neurodegeneration"]
---

# Safinamide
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

## Safinamide: From Parkinson Disease to Rasmussen Subacute Encephalitis
{: .text-alpha }

## One-Sentence Summary

Safinamide was originally used to treat Parkinson disease and related parkinsonian syndromes.
The TxGNN model predicts it may be effective for **Rasmussen subacute encephalitis**,
but **no clinical trials and no publications** currently support this direction, so it rests on the model prediction alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Parkinson disease (and related parkinsonian syndromes) |
| Predicted New Indication | Rasmussen subacute encephalitis |
| TxGNN Prediction Score | 0.9963 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Safinamide is a reversible MAO-B inhibitor. It also blocks voltage-gated sodium channels and inhibits glutamate release. Together, these actions could plausibly relate to the excitotoxicity and seizure activity seen in Rasmussen encephalitis.

However, the original indication (Parkinson disease) is a neurodegenerative movement disorder, whereas Rasmussen encephalitis is driven mainly by T-cell-mediated autoimmune inflammation of one cerebral hemisphere. Safinamide does not address this immune mechanism. The link therefore rests on the high TxGNN score (0.9963) alone, with no supporting clinical or literature evidence.

Other predictions for this drug are weaker or similarly unsupported:
- **Myelitis** (score 0.9946): No established mechanistic rationale for treating spinal cord inflammation.
- **PLA2G6-associated neurodegeneration** (score 0.9922): The parkinsonian phenotype overlaps with the approved indication, so symptomatic dopaminergic support is conceivable. This is the most plausible symptomatic rationale of the three, but it remains a hypothesis and would not alter the underlying disease.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02484641 | ONSTRYV | SAFINAMIDE (SAFINAMIDE MESYLATE) | Marketed |
| 02484668 | ONSTRYV | SAFINAMIDE (SAFINAMIDE MESYLATE) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-safinamide-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for ONSTRYV (DIN 02484641), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> ONSTRYV (Safinamide tablets) is indicated as an add-on therapy to a regimen that includes levodopa for the treatment of the signs and symptoms of idiopathic Parkinson’s disease (PD) in patients experiencing “off” episodes while on a stable dose of levodopa (see Clinical Trials).
> ONSTRYV has not been shown to be effective as monotherapy for the treatment of PD.

Source: [ONSTRYV — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086534.PDF), section 1 INDICATIONS; DIN 02484641; product monograph date 2026-10-29; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-safinamide-1 -->

<!-- review:begin ca-lsmpcfr-20261225-safinamide-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for ONSTRYV (DIN 02484641), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> ONSTRYV (comprimés de safinamide) est indiqué comme traitement d’appoint à un schéma thérapeutique comprenant de la lévodopa pour le traitement des signes et des symptômes de la maladie de Parkinson idiopathique chez les patients qui présentent des périodes « OFF » pendant un traitement par une dose stable de lévodopa (voir ESSAIS CLINIQUES).
> L’efficacité d’ONSTRYV en monothérapie pour le traitement de la maladie de Parkinson n’a pas été établie.

Source: [ONSTRYV — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086535.PDF), section 1 INDICATIONS (French product monograph); DIN 02484641; product monograph date 2026-10-29; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-safinamide-1 -->

## Safety Considerations

- **Drug Interactions**: 100 interactions were identified in the DDI screening. The first 20 reviewed include one **Major** interaction and the rest **Moderate**.
  - **Major**: Bupropion
  - **Moderate (sympathomimetics and appetite suppressants)**: Isometheptene, Diethylpropion, Phentermine
  - **Moderate (antidiabetic agents)**: Chlorpropamide, Acetohexamide, Glimepiride, Nateglinide, Repaglinide, Empagliflozin, and multiple insulin products (aspart, degludec, detemir, glargine, glulisine, human isophane, human regular, inhaled human)
  - **Moderate (other)**: Metoclopramide, Rosuvastatin

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a very high model score but no clinical trials or publications behind it (Evidence Level L5). The mechanism of safinamide does not address the autoimmune inflammation that drives Rasmussen encephalitis, so the rationale is weak.

**To proceed, the following is needed:**
- Preclinical or mechanistic studies linking MAO-B inhibition or sodium channel/glutamate modulation to Rasmussen encephalitis
- A literature and trial registry search to confirm whether any supporting evidence exists
- Package insert warnings and contraindications from Health Canada, to complete the safety review
- Detailed mechanism of action data
- Approved indication text and dosage form details for the Canadian products
- Review of the major bupropion interaction and the antidiabetic drug interactions, if any further evaluation is pursued
- If a more plausible symptomatic use is of interest, consider evaluating PLA2G6-associated neurodegeneration first

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for ONSTRYV added as a quotation | Added a sourced section | [ONSTRYV — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086534.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for ONSTRYV added as a quotation | Added a sourced section | [ONSTRYV — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086535.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

