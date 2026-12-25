---
layout: default
title: Carfilzomib
parent: Model Prediction Only (L5)
nav_order: 160
evidence_level: L5
indication_count: 5
monitor_inn: "CARFILZOMIB"
predicted_indications: ["CMM7", "pediatric leptomeningeal melanoma", "epithelioid cell uveal melanoma", "vulvar melanoma (disease)", "melanoma"]
last_modified_at: 2026-11-24
description: "Carfilzomib: predicted new indication CMM7 (evidence level L5). In Canada: 3 DINs (3 marketed)"
---

# Carfilzomib
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **5** 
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

## Carfilzomib: Proteasome inhibitor → CMM7 (CMM7)
{: .text-alpha }

## One-Sentence Summary

Carfilzomib is a proteasome inhibitor marketed in Canada under the brand name KYPROLIS.
The TxGNN model predicts it may be relevant for **CMM7 (CMM7)**.
This prediction has **no clinical trials and no publications** directly studying this disease, so it rests on model output alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | CMM7 (CMM7) |
| TxGNN Prediction Score | 0.9937 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 3 of 3) |
| Number of DINs | 3 (marketed: 3) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for carfilzomib: "Carfilzomib is a tetrapeptide epoxyketone proteasome inhibitor that irreversibly binds to the N-terminal threonine-containing active sites of the 20S proteasome, the proteolytic core particle within the 26S proteasome. Carfilzomib had antiproliferative and proapoptotic activities in vitro in solid and hematologic tumor cells." ([DailyMed: Kyprolis (carfilzomib) prescribing information, Onyx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ea66eb30-e665-4693-99a1-a9d3b4bbe2d6), label version 2025-06-18; accessed 2026-11-19.) Carfilzomib is generally understood to belong to the proteasome inhibitor class. Blocking the proteasome can cause proteotoxic stress and trigger cell death in cancer cells, which is the plausible basis for the model's suggestion.

For CMM7, the link is a hypothesis only. It presumes that proteasome inhibition could affect melanoma-related cell survival pathways. No trial or publication addresses this specific entity, and the similarity between the original and predicted conditions has not been assessed. The prediction should be treated as a research question rather than a treatment signal.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for CMM7.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02451034 | KYPROLIS | CARFILZOMIB | Marketed |
| 02459930 | KYPROLIS | CARFILZOMIB | Marketed |
| 02459949 | KYPROLIS | CARFILZOMIB | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-carfilzomib-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for KYPROLIS (DIN 02451034), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> KYPROLIS (carfilzomib) is indicated for the treatment of patients with relapsed multiple myeloma who have received 1 to 3 prior lines of therapy in combination with:
> • Dexamethasone; or
> • Lenalidomide and dexamethasone; or
> • Daratumumab and dexamethasone; or
> • Isatuximab and dexamethasone

Source: [KYPROLIS — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00071782.PDF), section 1 INDICATIONS; DIN 02451034; product monograph date 2023-07-25; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-carfilzomib-1 -->

<!-- review:begin ca-lsmpcfr-20261225-carfilzomib-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for KYPROLIS (DIN 02451034), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> KYPROLIS (carfilzomib) est indiqué pour le traitement des patients atteints d’un myélome multiple récidivant qui ont reçu de 1 à 3 traitements antérieurs. KYPROLIS est administré dans le cadre d’un traitement d’association avec :
>  la dexaméthasone seule;

Source: [KYPROLIS — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00072065.PDF), section 1 INDICATIONS (French product monograph); DIN 02451034; product monograph date 2023-07-25; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-carfilzomib-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (proteasome inhibitor) |
| Myelosuppression Risk | Please refer to the package insert warnings and precautions |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Please refer to the package insert; haematological parameters (CBC) and liver and renal function are commonly monitored for anticancer agents |
| Handling Protection | Please refer to the package insert and local cytotoxic drug handling regulations |

## Safety Considerations

- **Drug Interactions**: 100 interactions were found in the interaction screening. Examples rated **Major** include oxandrolone, oxymetholone, stanozolol, deferiprone, samarium (153Sm) lexidronam, aminocaproic acid, avatrombopag, and several coagulation factor products (e.g., recombinant antihemophilic factor, von Willebrand factor, coagulation factor VIIa, coagulation factor X, human C1-esterase inhibitor, conestat alfa). Examples rated **Moderate** include metronidazole, naltrexone, rosuvastatin, simvastatin, tinidazole, palifermin, and strontium chloride Sr-89.

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction for CMM7 has no supporting trials or publications and no mechanistic data, so it remains a model-only hypothesis (L5).

**To proceed, the following is needed:**
- Confirmation of what CMM7 represents and its relationship to carfilzomib's known activity
- Mechanism of action data for carfilzomib
- Package insert warnings and contraindications from Health Canada
- Preclinical studies directly in this disease before any clinical consideration

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data for carfilzomib are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Kyprolis (carfilzomib) prescribing information, Onyx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ea66eb30-e665-4693-99a1-a9d3b4bbe2d6) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for KYPROLIS added as a quotation | Added a sourced section | [KYPROLIS — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00071782.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for KYPROLIS added as a quotation | Added a sourced section | [KYPROLIS — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00072065.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

