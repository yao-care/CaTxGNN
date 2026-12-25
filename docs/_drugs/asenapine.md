---
layout: default
title: Asenapine
parent: Model Prediction Only (L5)
nav_order: 74
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "ASENAPINE"
predicted_indications: ["retinal dystrophy with or without extraocular anomalies", "congenital disorder of glycosylation with defective fucosylation", "hydranencephaly (disease)", "syndromic myopia", "myopia X-linked", "Charcot-Marie-Tooth disease, demyelinating, type 1G", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "myopia 26, X-linked, female-limited", "atypical glycine encephalopathy"]
description: "Asenapine: predicted new indication Retinal dystrophy with or without extraocular anomalies (evidence level L5). In Canada: 2 DINs (2 marketed)"
---

# Asenapine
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

## Asenapine: Retinal dystrophy with or without extraocular anomalies
{: .text-alpha }

## One-Sentence Summary

Asenapine is an antipsychotic that blocks serotonin, dopamine, adrenergic and histamine receptors, and it is marketed in Canada under the brand name SAPHRIS.
The TxGNN model predicts it may be effective for **retinal dystrophy with or without extraocular anomalies**, with a score of 0.9977.
Currently there are **no clinical trials and no publications** supporting this direction, so it is a computational prediction only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Retinal dystrophy with or without extraocular anomalies |
| TxGNN Prediction Score | 0.9977 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for asenapine: "The mechanism of action of asenapine, in schizophrenia and bipolar I disorder, is unknown. It has been suggested that the efficacy of asenapine in schizophrenia could be mediated through a combination of antagonist activity at D 2 and 5-HT 2A receptors." ([DailyMed: Saphris (asenapine maleate) prescribing information, Allergan, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5429f134-839f-4ffc-9944-55f51238def8), label version 2025-01-31; accessed 2026-11-19.) Based on known pharmacology, asenapine is a receptor antagonist acting on serotonin, dopamine, adrenergic and histamine receptors.

No plausible mechanistic link to inherited retinal degeneration was identified. The high TxGNN score is a computational result only. Nothing in the data compiled for this report shows that blocking these receptors would affect the causes of inherited retinal dystrophy. The prediction should be treated as a hypothesis, not a supported use.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02374803 | SAPHRIS | ASENAPINE (ASENAPINE MALEATE) | Marketed |
| 02374811 | SAPHRIS | ASENAPINE (ASENAPINE MALEATE) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-asenapine-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for SAPHRIS (DIN 02374803), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Adults:
> Schizophrenia
> SAPHRIS® (asenapine) sublingual tablet is indicated for the treatment of schizophrenia.

Source: [SAPHRIS — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00060860.PDF), section 1 INDICATIONS; DIN 02374803; product monograph date 2021-04-27; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-asenapine-1 -->

<!-- review:begin ca-lsmpcfr-20261225-asenapine-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for SAPHRIS (DIN 02374803), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Adultes :
> Schizophrénie
> SAPHRIS® (asénapine) en comprimé sublingual est indiqué dans le traitement de la schizophrénie.

Source: [SAPHRIS — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00060861.PDF), section 1 INDICATIONS (French product monograph); DIN 02374803; product monograph date 2021-04-27; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-asenapine-1 -->

## Safety Considerations

- **Drug Interactions**: Interaction screening returned 100 records. Major-level interactions among those listed include **bupropion**, **morphine** and **cisapride**. Moderate-level interactions include acarbose, famotidine, epinephrine, albiglutide, alogliptin, metformin, pioglitazone, hyoscyamine, loperamide, atropine, cimetidine and clarithromycin, among others. Antidiabetic agents appear repeatedly, which suggests blood glucose monitoring when co-prescribed.

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
There are no clinical trials or publications for this disease, and no mechanistic link was identified between asenapine's receptor pharmacology and inherited retinal dystrophy. The evidence level is L5 (model prediction only).

**To proceed, the following is needed:**
- Preclinical or mechanistic evidence linking asenapine's targets to retinal degeneration
- Detailed mechanism of action data
- Package insert warnings and contraindications from Health Canada
- A safety assessment for the target population, particularly given the QT, metabolic and cardiovascular cautions typical of this drug class

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Saphris (asenapine maleate) prescribing information, Allergan, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5429f134-839f-4ffc-9944-55f51238def8) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for SAPHRIS added as a quotation | Added a sourced section | [SAPHRIS — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00060860.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for SAPHRIS added as a quotation | Added a sourced section | [SAPHRIS — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00060861.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

