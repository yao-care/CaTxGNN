---
layout: default
title: Icatibant
parent: Model Prediction Only (L5)
nav_order: 465
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
monitor_inn: "ICATIBANT"
predicted_indications: ["serpinopathy with toxic serpin polymerization", "pseudo-von Willebrand disease", "primary release disorder of platelets", "immune-mediated necrotizing myopathy", "antisynthetase syndrome", "Glanzmann thrombasthenia"]
description: "Icatibant: predicted new indication Serpinopathy with toxic serpin polymerization (evidence level L5). In Canada: 2 DINs (2 marketed)"
---

# Icatibant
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

## Icatibant: Serpinopathy with toxic serpin polymerization
{: .text-alpha }

## One-Sentence Summary

Icatibant is a bradykinin receptor antagonist that is marketed in Canada.
The TxGNN model predicts it may be relevant for **serpinopathy with toxic serpin polymerization**, with a score of 0.9999.
There are currently **no clinical trials and no publications** supporting this prediction, so it rests on model output alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Serpinopathy with toxic serpin polymerization |
| TxGNN Prediction Score | 0.9999 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for icatibant: "Icatibant is a competitive antagonist selective for the bradykinin B2 receptor, with an affinity similar to bradykinin. Hereditary angioedema is caused by an absence or dysfunction of C1-esterase-inhibitor, a key regulator of the Factor XII/kallikrein proteolytic cascade that leads to bradykinin production." ([DailyMed: Firazyr (icatibant acetate) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ed6657ca-ab68-477a-9968-e12dc928b540), label version 2025-07-07; accessed 2026-11-19.) From pharmacology data, icatibant is a peptide that acts on the bradykinin B2 receptor (and is also listed against the B1 receptor), blocking bradykinin signalling.

The model's high score most likely reflects shared biology around SERPING1 (C1 inhibitor) and serpin disorders. However, toxic serpin polymerization is a protein-misfolding problem, not a bradykinin-driven process. A B2 receptor antagonist has no clear mechanism to address it. The prediction should be treated as a hypothesis from network-level similarity only, and no mechanistic rationale has been established.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02425696 | FIRAZYR | ICATIBANT (ICATIBANT ACETATE) | Marketed |
| 02547562 | ICATIBANT INJECTION | ICATIBANT (ICATIBANT ACETATE) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The DINs in the table above are single-ingredient products; the table shows the current status of each in the DPD.

<!-- review:begin ca-lic-20261201s-icatibant-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Both licences are single-ingredient products and both are currently valid." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-icatibant-1 -->

<!-- review:begin ca-lsmpc-20261225-icatibant-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for FIRAZYR (DIN 02425696), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> FIRAZYR (icatibant injection) is indicated for:
> • the treatment of acute attacks of hereditary angioedema (HAE) in adults, adolescents and children aged 2 years and older with C1-esterase inhibitor deficiency.

Source: [FIRAZYR — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00077521.PDF), section 1 INDICATIONS; DIN 02425696; product monograph date 2024-10-24; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-icatibant-1 -->

<!-- review:begin ca-lsmpcfr-20261225-icatibant-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for FIRAZYR (DIN 02425696), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> FIRAZYR (icatibant injectable) est indiqué pour :
> • le traitement des crises aiguës d’angio-œdème héréditaire (AOH) chez l’adulte, l’adolescent et l’enfant de 2 ans et plus ayant un déficit en inhibiteur de la C1 estérase.

Source: [FIRAZYR — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00077775.PDF), section 1 INDICATIONS (French product monograph); DIN 02425696; product monograph date 2024-10-24; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-icatibant-1 -->

## Safety Considerations

- **Drug Interactions**: 10 moderate-level interactions were identified, all with ACE inhibitors: benazepril, captopril, enalapril, perindopril, trandolapril, moexipril, lisinopril, quinapril, ramipril and fosinopril.

Please refer to the package insert for further safety information, including warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The score is very high, but there are no trials or publications, and no plausible mechanism links bradykinin B2 blockade to serpin polymerization. The prediction is not supported beyond the model output.

**To proceed, the following is needed:**
- A mechanistic hypothesis explaining how B2 receptor antagonism could affect toxic serpin polymerization
- Preclinical data in relevant disease models
- Package insert warnings and contraindications from Health Canada
- Confirmed mechanism-of-action data

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Firazyr (icatibant acetate) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ed6657ca-ab68-477a-9968-e12dc928b540) |
| 2026-12-01 | „Both licences are single-ingredient products and both are currently valid.“ → „The DINs in the table above are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for FIRAZYR added as a quotation | Added a sourced section | [FIRAZYR — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00077521.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for FIRAZYR added as a quotation | Added a sourced section | [FIRAZYR — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00077775.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

