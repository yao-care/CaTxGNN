---
layout: default
title: Flupentixol
parent: Model Prediction Only (L5)
nav_order: 400
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Flupentixol: predicted new indication Retinal dystrophy with or without extraocular anomalies (evidence level L5). Approved use: Schizophrenia"
monitor_inn: "FLUPENTIXOL"
predicted_indications: ["retinal dystrophy with or without extraocular anomalies", "Charcot-Marie-Tooth disease, demyelinating, type 1G", "congenital disorder of glycosylation with defective fucosylation", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "hydranencephaly (disease)", "myopia X-linked", "syndromic myopia", "myopia 26, X-linked, female-limited", "atypical glycine encephalopathy"]
---

# Flupentixol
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

## Flupentixol: From Schizophrenia to Retinal Dystrophy with or without Extraocular Anomalies
{: .text-alpha }

## One-Sentence Summary

Flupentixol is a thioxanthene antipsychotic originally used to treat schizophrenia.
The TxGNN model predicts it may be effective for **retinal dystrophy with or without extraocular anomalies**,
but there are currently **no clinical trials and no publications** supporting this direction; the prediction is computational only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Schizophrenia (the Canadian licence records contain no approved indication text) |
| Predicted New Indication | Retinal dystrophy with or without extraocular anomalies |
| TxGNN Prediction Score | 0.9999 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Currently, detailed mechanism of action data is not available in the data compiled for this report. Flupentixol is known as a thioxanthene antipsychotic. Pharmacology records show it binds the dopamine D1, D2, D3 and D5 receptors, which underlies its use in schizophrenia.

No plausible pathway linking dopamine receptor antagonism to inherited retinal dystrophy is documented. The very high TxGNN score (0.9999) reflects a TxGNN model (deep learning) prediction only, and it should not be read as evidence of efficacy. Retinal dystrophies are typically genetic degenerative conditions, and there is no data suggesting an antipsychotic would alter their course.

Eight other predictions were also generated, including Charcot-Marie-Tooth disease type 1G, a congenital disorder of glycosylation, polymicrogyria, hydranencephaly, several forms of myopia, and atypical glycine encephalopathy. All are at the same L5, Hold level. The myopia predictions have only a speculative link through retinal dopamine signalling in eye growth, and a dopamine antagonist might act in the opposite direction to dopamine's proposed protective effect.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02156008 | FLUANXOL 0.5MG - TAB | FLUPENTIXOL (FLUPENTIXOL DIHYDROCHLORIDE) | Marketed |
| 02156016 | FLUANXOL 3MG - TAB | FLUPENTIXOL (FLUPENTIXOL DIHYDROCHLORIDE) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-flupentixol-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for FLUANXOL 0.5MG - TAB (DIN 02156008), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Fluanxol tablets (flupentixol dihydrochloride) and Fluanxol Depot (flupentixol decanoate) are indicated for:
>  maintenance therapy of chronic schizophrenic patients whose main manifestations do not include excitement, agitation or hyperactivity.

Source: [FLUANXOL 0.5MG - TAB — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00042575.PDF), section 1 INDICATIONS; DIN 02156008; product monograph date 2017-12-12; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-flupentixol-1 -->

<!-- review:begin ca-lsmpcfr-20261225-flupentixol-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for FLUANXOL 0.5MG - TAB (DIN 02156008), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Les comprimés Fluanxol (dichlorhydrate de flupentixol) et la solution injectable Fluanxol Dépôt (décanoate de flupentixol) sont indiqués dans :
>  le traitement d'entretien chez les patients qui souffrent de schizophrénie chronique et dont les principaux symptômes ne comprennent pas l'excitation, l'agitation et l'hyperactivité.

Source: [FLUANXOL 0.5MG - TAB — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00043009.PDF), section 1 INDICATIONS (French product monograph); DIN 02156008; product monograph date 2017-12-12; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-flupentixol-1 -->

## Safety Considerations

- **Drug Interactions**: The interaction search completed, but it returned only pharmacological target-binding records, not drug-drug interactions. Flupentixol binds the dopamine D1, D2, D3 and D5 receptors.
- **Other Pharmacology Note**: Drug repurposing screens have identified anti-SARS-CoV-2 activity for flupentixol, likely through phospholipidosis from disruption of lipid homeostasis. This is a property shared with other cationic amphiphilic drugs.

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a TxGNN model (deep learning) score. There are no clinical trials, no publications and no established mechanistic link to retinal dystrophy, so the evidence level is L5.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Detailed mechanism of action data
- Preclinical or mechanistic evidence connecting dopamine receptor pharmacology to retinal dystrophy
- A literature and trial search specific to the predicted indication
- Assessment of route compatibility and the risk-benefit balance for the target population

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for FLUANXOL 0.5MG - TAB added as a quotation | Added a sourced section | [FLUANXOL 0.5MG - TAB — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00042575.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for FLUANXOL 0.5MG - TAB added as a quotation | Added a sourced section | [FLUANXOL 0.5MG - TAB — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00043009.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

