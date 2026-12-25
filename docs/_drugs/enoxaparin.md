---
layout: default
title: Enoxaparin
parent: Model Prediction Only (L5)
nav_order: 330
drugbank_id: DB01225
evidence_level: L5
indication_count: 1
monitor_inn: "Enoxaparin"
predicted_indications: ["thrombophilia due to protein C deficiency, autosomal recessive"]
last_modified_at: 2026-11-24
description: "Enoxaparin: predicted new indication thrombophilia due to protein C deficiency, autosomal recessive (evidence level L5). In Canada: at least 20 DINs"
---

# Enoxaparin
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

## Enoxaparin: low-molecular-weight heparin (antithrombin-dependent factor Xa inhibitor) → thrombophilia due to protein C deficiency, autosomal recessive
{: .text-alpha }

## One-Sentence Summary

Enoxaparin is a low-molecular-weight heparin anticoagulant marketed in Canada under several brand names.
The TxGNN model predicts it may be effective for **thrombophilia due to protein C deficiency, autosomal recessive**,
but the data compiled for this report contain **no clinical trials and no publications** for this specific condition, so the prediction rests on model output and mechanistic reasoning only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | thrombophilia due to protein C deficiency, autosomal recessive |
| TxGNN Prediction Score | 0.9958 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs on record: at least 20) |
| Number of DINs | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for enoxaparin: "Enoxaparin is a low molecular weight heparin which has antithrombotic properties." ([DailyMed: Lovenox (enoxaparin sodium) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5017a927-2a24-4f27-89f9-27c805bf7d59), label version 2026-05-28; accessed 2026-11-19.) Based on general pharmacology, enoxaparin potentiates antithrombin III and inhibits factor Xa, and to a lesser degree thrombin.

In autosomal recessive (severe or homozygous) protein C deficiency, the protein C anticoagulant pathway, which normally inactivates factors Va and VIIIa, is impaired. This leads to unchecked thrombin generation and thrombosis, including neonatal purpura fulminans. Because enoxaparin acts through an independent, antithrombin-dependent pathway, it could in principle compensate for the missing anticoagulant activity.

This link is biologically plausible, and the high TxGNN score (0.9958) likely reflects the closeness of related thrombotic conditions to this disease. However, it is a computational prediction supported by mechanistic reasoning, not direct clinical evidence.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

The DINs in the table below are single-ingredient products, and the records may be partial; the table shows the current status of each in the DPD. Indication text, dosage form and manufacturer are not recorded for these licences.

<!-- review:begin ca-lic-20261201s-enoxaparin-1 -->

> **Review correction (2026-12-01)**: Originally stated: "The local records list 20 valid single-ingredient licences (the list may be partial)." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-enoxaparin-1 -->

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02242692 | LOVENOX HP | ENOXAPARIN SODIUM | Marketed |
| 02378469 | LOVENOX HP | ENOXAPARIN SODIUM | Marketed |
| 02506459 | NOROMBY | ENOXAPARIN SODIUM | Marketed |
| 02506467 | NOROMBY | ENOXAPARIN SODIUM | Marketed |
| 02506483 | NOROMBY | ENOXAPARIN SODIUM | Marketed |
| 02506505 | NOROMBY HP | ENOXAPARIN SODIUM | Marketed |
| 02507501 | INCLUNOX | ENOXAPARIN SODIUM | Marketed |
| 02507536 | INCLUNOX | ENOXAPARIN SODIUM | Marketed |
| 02507579 | INCLUNOX HP | ENOXAPARIN SODIUM | Marketed |
| 02509083 | REDESCA | ENOXAPARIN SODIUM | Marketed |
| 02509091 | REDESCA | ENOXAPARIN SODIUM | Marketed |
| 02509105 | REDESCA | ENOXAPARIN SODIUM | Marketed |
| 02509148 | REDESCA HP | ENOXAPARIN SODIUM | Marketed |
| 02509156 | REDESCA HP | ENOXAPARIN SODIUM | Marketed |
| 02532263 | ELONOX | ENOXAPARIN SODIUM | Marketed |
| 02532298 | ELONOX | ENOXAPARIN SODIUM | Marketed |
| 02539985 | AXBERI | ENOXAPARIN SODIUM | Marketed |
| 02540029 | AXBERI HP | ENOXAPARIN SODIUM | Marketed |
| 02540037 | AXBERI HP | ENOXAPARIN SODIUM | Marketed |
| 02540045 | AXBERI | ENOXAPARIN SODIUM | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

The data contain only part of the DINs for this ingredient; the list may be incomplete.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-enoxaparin-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for LOVENOX HP (DIN 02242692), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> LOVENOX (enoxaparin) is indicated for:
>  The prophylaxis of thromboembolic disorders (deep vein thrombosis) in patients undergoing:
>  orthopedic surgery of the hip or knee. In addition, LOVENOX is indicated in hospital or after hospital discharge for long-term prevention of venous thromboembolic diseases following hip replacement surgery.

Source: [LOVENOX HP — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00062844.PDF), section 1 INDICATIONS; DIN 02242692; product monograph date 2021-09-07; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-enoxaparin-1 -->

<!-- review:begin ca-lsmpcfr-20261225-enoxaparin-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for LOVENOX HP (DIN 02242692), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> L’emploi de LOVENOX (énoxaparine) est indiqué en :
> • prophylaxie des troubles thromboemboliques (thrombose veineuse profonde − TVP) consécutifs aux interventions chirurgicales suivantes :
> − chirurgie orthopédique de la hanche ou du genou. L’emploi de LOVENOX est indiqué pendant l’hospitalisation ou après le congé de l’hôpital pour la prévention à long terme de la maladie thromboembolique veineuse à la suite d’une chirurgie de remplacement de la hanche;
> − chirurgie abdominale, gynécologique ou urologique comportant un risque élevé;
> − chirurgie colorectale;

Source: [LOVENOX HP — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00063147.PDF), section 1 INDICATIONS (French product monograph); DIN 02242692; product monograph date 2021-09-07; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-enoxaparin-1 -->

## Safety Considerations

- **Drug Interactions**: 100 interactions were found in the interaction database; examples of major-level interactions include acetylsalicylic acid, ibuprofen, ketorolac, alteplase, abciximab, acalabrutinib, deferasirox and trastuzumab emtansine (mostly additive bleeding risk with antiplatelet, NSAID, thrombolytic or other agents affecting haemostasis). Moderate-level examples include sibutramine, fenfluramine, sugammadex and aliskiren.

Please refer to the package insert for warnings and contraindications, which are not available in the compiled data.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The mechanistic link to severe protein C deficiency is plausible, but no trial or publication directly studies this disease, so the evidence level is L5 and the prediction remains a research question.

**To proceed, the following is needed:**
- A systematic literature search for enoxaparin or low-molecular-weight heparin use in severe congenital protein C deficiency (case reports, registries)
- Health Canada product monograph warnings and contraindications, and approved indication text
- Confirmed mechanism-of-action data from a primary source
- Specialist haematology input on dosing, monitoring and bleeding risk in neonates and affected patients, including comparison with protein C concentrate and other standard therapies

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data are not available in the compiled record" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Lovenox (enoxaparin sodium) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5017a927-2a24-4f27-89f9-27c805bf7d59) |
| 2026-12-01 | „The local records list 20 valid single-ingredient licences (the list may be partial).“ → „The DINs in the table below are single-ingredient products, and the records may be partia…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for LOVENOX HP added as a quotation | Added a sourced section | [LOVENOX HP — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00062844.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for LOVENOX HP added as a quotation | Added a sourced section | [LOVENOX HP — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00063147.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

