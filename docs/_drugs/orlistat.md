---
layout: default
title: Orlistat
parent: Model Prediction Only (L5)
nav_order: 687
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Orlistat: predicted new indication Hypervitaminosis (evidence level L5). Approved use: Obesity disorder"
monitor_inn: "ORLISTAT"
predicted_indications: ["hypervitaminosis"]
---

# Orlistat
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

## Orlistat: From Obesity to Hypervitaminosis
{: .text-alpha }

## One-Sentence Summary

Orlistat was originally used to treat obesity, including monogenic obesity.
The TxGNN model predicts it may be useful for **Hypervitaminosis**,
but there are currently **0 clinical trials** and **0 publications** supporting this direction, so the prediction rests on the computational model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Obesity disorder; monogenic obesity (the Canadian licence record contains no approved indication text) |
| Predicted New Indication | Hypervitaminosis |
| TxGNN Prediction Score | 0.9942 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for orlistat: "Orlistat is a reversible inhibitor of gastrointestinal lipases. It exerts its therapeutic activity in the lumen of the stomach and small intestine by forming a covalent bond with the active serine residue site of gastric and pancreatic lipases." ([DailyMed: Xenical (orlistat) prescribing information, H2-Pharma LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6240792b-9224-2d10-e053-2a91aa0a2c3e), label version 2026-09-30; accessed 2026-11-19.) Based on general pharmacological knowledge, orlistat is a gastric and pancreatic lipase inhibitor that reduces dietary fat absorption by roughly 30%.

Fat-soluble vitamins (A, D, E, K) are absorbed together with dietary fat. In theory, lowering fat absorption could reduce their uptake and so reduce body load in fat-soluble hypervitaminosis, such as vitamin A or D excess.

This link is plausible but weak. It rests on a known adverse effect of orlistat (fat-soluble vitamin malabsorption), not on any demonstrated therapeutic benefit. Hypervitaminosis from excess supplementation is usually managed simply by stopping the supplement, and water-soluble hypervitaminosis would not be affected by this mechanism. The high TxGNN score (0.9942) is a computational prediction only.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02240325 | XENICAL | ORLISTAT | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-orlistat-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for XENICAL (DIN 02240325), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> XENICAL (orlistat), when used in conjunction with a mildly hypocaloric diet, is indicated for:
> • obesity management including weight loss and weight maintenance;
> • reducing the risk of weight regain in obese patients after prior weight loss.

Source: [XENICAL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00071526.PDF), section 1 INDICATIONS; DIN 02240325; product monograph date 2023-07-05; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-orlistat-1 -->

<!-- review:begin ca-lsmpcfr-20261225-orlistat-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for XENICAL (DIN 02240325), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> XENICAL (orlistat), en association avec un régime alimentaire légèrement hypocalorique, est indiqué pour :
> • le traitement de l’obésité, y compris la perte pondérale et le maintien pondéral;
> • diminuer le risque de reprise pondérale chez les patients obèses ayant perdu du poids.

Source: [XENICAL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00071838.PDF), section 1 INDICATIONS (French product monograph); DIN 02240325; product monograph date 2023-07-05; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-orlistat-1 -->

## Safety Considerations

- **Contraindication-related diseases (from the knowledge graph, not label text)**: liver failure, primary hyperoxaluria, anorexia nervosa, bulimia nervosa, vitamin deficiency disorder, cholestasis, benign recurrent intrahepatic cholestasis, familial intrahepatic cholestasis, drug-induced liver injury. Of note, vitamin deficiency disorder appearing here is consistent with orlistat's effect on fat-soluble vitamin absorption.
- **Drug Interactions**: 100 interactions were recorded. The first 20 listed are mostly Moderate, with a few Minor. Examples:
  - Moderate: abacavir, lamivudine, emtricitabine, atazanavir, acarbose, albiglutide, alogliptin, canagliflozin, metformin, chlorpropamide, amiodarone, cannabidiol, asparaginase (*E. coli* and *Erwinia chrysanthemi*), calaspargase pegol, brentuximab vedotin, clofarabine
  - Minor: cholecalciferol, calcifediol, calcitriol

Please refer to the package insert for label warnings and contraindications, which are not available in the compiled data.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by a model score (L5), with no clinical trials or publications. The proposed mechanism relies on what is normally an adverse effect of orlistat. Standard management of hypervitaminosis (stopping the supplement) is already simple, and orlistat has many drug interactions and liver- and nutrition-related cautions.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Detailed mechanism of action data from DrugBank
- A literature and clinical-trial search on orlistat and fat-soluble vitamin excess (for example, vitamin A or D toxicity)
- Evaluation of whether reduced absorption offers a clinically meaningful benefit over simply stopping the supplement
- Route and formulation compatibility assessment, and the approved indication text and dosage form for the Canadian licence

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Xenical (orlistat) prescribing information, H2-Pharma LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6240792b-9224-2d10-e053-2a91aa0a2c3e) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for XENICAL added as a quotation | Added a sourced section | [XENICAL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00071526.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for XENICAL added as a quotation | Added a sourced section | [XENICAL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00071838.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

