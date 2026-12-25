---
layout: default
title: Fenofibrate
parent: Model Prediction Only (L5)
nav_order: 380
evidence_level: L5
indication_count: 1
monitor_inn: "FENOFIBRATE"
predicted_indications: ["cholesterol-ester transfer protein deficiency"]
last_modified_at: 2026-12-01
description: "Fenofibrate: predicted new indication Cholesterol-ester transfer protein deficiency (evidence level L5). Approved use: Hypertriglyceridaemia and hyperlipidaemia"
---

# Fenofibrate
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

## Fenofibrate: From Hyperlipidaemia to Cholesterol-Ester Transfer Protein Deficiency
{: .text-alpha }

## One-Sentence Summary

Fenofibrate is a lipid-lowering drug whose relations recorded in the knowledge graph centre on hypertriglyceridaemia and hyperlipidaemia.
The TxGNN model predicts it may be effective for **cholesterol-ester transfer protein (CETP) deficiency**, but **no clinical trials** and only **3 preclinical or mechanistic publications** support this direction, and none studies the disease itself.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Hypertriglyceridaemia and hyperlipidaemia (relations recorded in the knowledge graph; the licence records compiled for this report contain no indication text) |
| Predicted New Indication | Cholesterol-ester transfer protein deficiency |
| TxGNN Prediction Score | 0.9961 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 10 of 10) |
| Number of DINs | 10 (marketed: 10) |
| Number of approvals | 10 (marketed: 10) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for fenofibrate: "The active moiety of Antara is fenofibric acid. The pharmacological effects of fenofibric acid in both animals and humans have been studied through oral administration of fenofibrate. The lipid-modifying effects of fenofibric acid seen in clinical practice have been explained in vivo in transgenic mice and in vitro in human hepatocyte cultures by the activation of PPAR alpha receptor." ([DailyMed: Antara (fenofibrate) prescribing information, Lupin Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=24790a18-0291-4b88-a724-acac43b616ce), label version 2025-10-01; accessed 2026-11-19.) Based on general knowledge and the submitted literature, fenofibrate is a PPARα agonist that lowers triglycerides and raises HDL cholesterol. The papers provided suggest PPARα agonism upregulates the phospholipid transfer protein (PLTP) gene, which contributes to HDL enlargement in mice.

The link to CETP deficiency is weak. CETP deficiency is a condition in which HDL cholesterol is already markedly elevated and HDL remodelling is impaired. Raising HDL further offers no clear therapeutic rationale and could even be undesirable. The very high TxGNN score most likely reflects network proximity within lipid-metabolism pathways rather than a validated treatment benefit. No fenofibrate-specific clinical evidence in CETP-deficient patients was identified.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [20332533](https://pubmed.ncbi.nlm.nih.gov/20332533/) | 2010 | Preclinical (mouse) | Journal of Cardiovascular Pharmacology and Therapeutics | In human ApoB100/CETP transgenic mice, CETP inhibition (torcetrapib) combined with PPARα agonism (fenofibrate) changed HDL and LDL cholesterol. This is not a CETP-deficiency model. |
| [11342537](https://pubmed.ncbi.nlm.nih.gov/11342537/) | 2001 | Preclinical (mouse) | Journal of Biological Chemistry | Fenofibrate induced the PLTP gene, which accounts for HDL enlargement in treated mice. |
| [30271349](https://pubmed.ncbi.nlm.nih.gov/30271349/) | 2018 | Mechanistic/translational | Frontiers in Physiology | Plasma HDL did not correlate with faecal cholesterol or cholesterol efflux capacity, suggesting HDL function matters more than HDL level. |

None of these studies directly examines CETP deficiency as a disease in patients treated with fenofibrate.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02239864 | AA-FENO-MICRO | FENOFIBRATE | Marketed |
| 02241602 | LIPIDIL SUPRA | FENOFIBRATE | Marketed |
| 02243180 | AA-FENO-MICRO | FENOFIBRATE | Marketed |
| 02246859 | AA-FENO-SUPER | FENOFIBRATE | Marketed |
| 02246860 | AA-FENO-SUPER | FENOFIBRATE | Marketed |
| 02269074 | LIPIDIL EZ | FENOFIBRATE | Marketed |
| 02269082 | LIPIDIL EZ | FENOFIBRATE | Marketed |
| 02390698 | SANDOZ FENOFIBRATE E | FENOFIBRATE | Marketed |
| 02390701 | SANDOZ FENOFIBRATE E | FENOFIBRATE | Marketed |
| 02454696 | SPC-FENOFIBRATE E | FENOFIBRATE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The remainder include AA-FENO-MICRO (2), SPC-FENOFIBRATE E, LIPIDIL SUPRA and a second LIPIDIL EZ.

<!-- review:begin ca-lsmpc-20261225-fenofibrate-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for AA-FENO-MICRO (DIN 02239864), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> FENOFIBRATE (fenofibrate, non-micronized formulation) and AA-FENO-MICRO (fenofibrate, micronized formulation) are indicated as an adjunct to diet and other therapeutic measures for:

Source: [AA-FENO-MICRO — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00053567.PDF), section 1 INDICATIONS; DIN 02239864; product monograph date 2019-10-08; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-fenofibrate-1 -->

<!-- review:begin ca-lsmpcfr-20261225-fenofibrate-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for AA-FENO-MICRO (DIN 02239864), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> FENOFIBRATE (fénofibrate, formule non micronisée) et AA-FENO-MICRO (fénofibrate, formule micronisée) sont indiqués comme traitement d’appoint à un régime alimentaire ou à d’autres mesures thérapeutiques dans les cas suivants :
> 1) Traitement des patients présentant une hypercholestérolémie, de type IIa ou une hyperlipidémie mixte de type IIb, selon la classification de Frederickson, pour réguler les taux de lipides (réduire les taux de triglycérides sériques et des LDL, et augmenter les taux de HDL).
> 2) Traitement des adultes atteints d’une hypertriglycéridémie très élevée, une hyperlipidémie de type IV et V selon la classification de Fredrickson, qui présentent un risque important de séquelles et de complications (p. ex., une pancréatite) en raison de cette hyperlipidémie.

Source: [AA-FENO-MICRO — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00053788.PDF), section 1 INDICATIONS (French product monograph); DIN 02239864; product monograph date 2019-10-08; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-fenofibrate-1 -->

## Safety Considerations

**Contraindication-type relations recorded in the knowledge graph** (not label text): liver failure and liver disease, pancreatitis, gallbladder disease (including cholelithiasis), muscle disorders (myopathy, rhabdomyolysis), thrombocytopenia, anaemia, impaired renal function, and leukopenia/neutropenia-related conditions.

**Drug Interactions**: 100 interactions were found. The ones listed are all rated Moderate, and include:
- Sulfonylureas: acetohexamide, chlorpropamide, glimepiride, glipizide, glyburide
- Many insulin products (human, aspart, degludec, detemir, glargine, glulisine, lispro and others)
- Chenodeoxycholic acid
- Esomeprazole

Please refer to the package insert for authoritative warnings and contraindications, as label text was not available.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on model score alone. No clinical trials exist, and no cited study addresses CETP deficiency directly. In addition, CETP deficiency already involves high HDL-C, so the expected pharmacological effect is not clearly beneficial.

**To proceed, the following is needed:**
- Evidence that studies fenofibrate in CETP-deficient patients or a validated disease model
- A clear clinical rationale for any benefit when HDL-C is already elevated
- Detailed mechanism of action data
- Health Canada product monograph warnings, contraindications and indication text, which are missing from the compiled data

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Antara (fenofibrate) prescribing information, Lupin Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=24790a18-0291-4b88-a724-acac43b616ce) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for AA-FENO-MICRO added as a quotation | Added a sourced section | [AA-FENO-MICRO — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00053567.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for AA-FENO-MICRO added as a quotation | Added a sourced section | [AA-FENO-MICRO — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00053788.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

