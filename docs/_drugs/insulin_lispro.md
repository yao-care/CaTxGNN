---
layout: default
title: Insulin Lispro
parent: Model Prediction Only (L5)
nav_order: 486
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Insulin Lispro: predicted new indication Autoimmune oophoritis (evidence level L5). Approved use: Type 2 diabetes mellitus, type 1 diabetes mellitus…"
monitor_inn: "INSULIN LISPRO"
predicted_indications: ["autoimmune oophoritis", "thiamine-responsive dysfunction syndrome", "focal stiff limb syndrome", "classic stiff person syndrome", "opsismodysplasia", "drug-induced localized lipodystrophy", "pancreatic agenesis", "centrifugal lipodystrophy", "pressure-induced localized lipoatrophy"]
---

# Insulin Lispro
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

## Insulin Lispro: From Diabetes Mellitus to Autoimmune Oophoritis
{: .text-alpha }

## One-Sentence Summary

Insulin lispro is a rapid-acting insulin analogue, originally used to control blood sugar in type 1 and type 2 diabetes mellitus and to treat diabetic ketoacidosis.
The TxGNN model predicts it may be effective for **autoimmune oophoritis**, but **no clinical trials and no publications** currently support this prediction.
Of the nine predicted indications reviewed, none has direct clinical evidence of benefit beyond managing diabetes or insulin deficiency.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Type 2 diabetes mellitus, type 1 diabetes mellitus, diabetic ketoacidosis |
| Predicted New Indication | Autoimmune oophoritis |
| TxGNN Prediction Score | 0.9978 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 12 of 12) |
| Number of DINs | 12 (marketed: 12) |
| Recommended Decision | Hold |

*Note: The Canadian license records compiled for this report contain no approved-indication text, so the original indications above are not drawn from product labeling.*

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for insulin lispro: "Regulation of glucose metabolism is the primary activity of insulins and insulin analogs, including insulin lispro products. Insulins lower blood glucose by stimulating peripheral glucose uptake by skeletal muscle and fat, and by inhibiting hepatic glucose production." ([DailyMed: Admelog (insulin lispro) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=12ec9e3f-e2ac-43a1-b334-8b6538cf2bb0), label version 2026-09-03; accessed 2026-11-19.) Based on known information, insulin lispro is a rapid-acting insulin analogue whose efficacy in diabetes is well established. It lowers blood glucose by replacing or supplementing insulin.

The top prediction, autoimmune oophoritis, is often associated with polyglandular autoimmune syndromes, which can include autoimmune diabetes. This overlap with the original indication is plausible but unverified. It does not show that insulin lispro treats the ovarian condition itself.

Other predictions follow a similar pattern. Several are linked to the original indication only through coexisting diabetes or insulin signalling:

- **Thiamine-responsive dysfunction syndrome:** insulin may manage the diabetic component, but the underlying disorder is treated with thiamine.
- **Focal stiff limb syndrome and classic stiff person syndrome:** these share autoimmune associations with type 1 diabetes. Insulin would manage only the coexisting diabetes.
- **Opsismodysplasia:** the disease gene (INPPL1/SHIP2) regulates insulin signalling. This is a speculative pathway link with no supporting data.
- **Pancreatic agenesis:** insulin replacement is rational and standard care, but this is the original indication (insulin deficiency) applied to a rare cause, not a novel repurposing.
- **Centrifugal lipodystrophy:** insulin could manage associated hyperglycaemia, but there is no evidence of benefit on the lipodystrophy itself.
- **Drug-induced localized lipodystrophy and pressure-induced localized lipoatrophy:** insulin injections are a known cause of these conditions, so these scores come from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence; they represent a safety concern, not a treatment opportunity.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

No literature is available for the top predicted indication, autoimmune oophoritis. The only publication found across the predictions concerns pancreatic agenesis (rank 7):

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [12150359](https://pubmed.ncbi.nlm.nih.gov/12150359/) | 2002 | Review | Journal of the American Pharmaceutical Association | General review of insulin therapy in type 2 diabetes and how to start it. Not specific to pancreatic agenesis. |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02229704 | HUMALOG | INSULIN LISPRO | Marketed |
| 02229705 | HUMALOG (CARTRIDGE) | INSULIN LISPRO | Marketed |
| 02240294 | HUMALOG MIX 25 (CARTRIDGE) | INSULIN LISPRO; INSULIN LISPRO PROTAMINE SUSPENSION | Marketed |
| 02240297 | HUMALOG MIX 50 (CARTRIDGE) | INSULIN LISPRO; INSULIN LISPRO PROTAMINE SUSPENSION | Marketed |
| 02403412 | HUMALOG (KWIKPEN) | INSULIN LISPRO | Marketed |
| 02403420 | HUMALOG MIX 25 (KWIKPEN) | INSULIN LISPRO; INSULIN LISPRO PROTAMINE SUSPENSION | Marketed |
| 02403439 | HUMALOG MIX 50 (KWIKPEN) | INSULIN LISPRO; INSULIN LISPRO PROTAMINE SUSPENSION | Marketed |
| 02439611 | HUMALOG 200 UNITS/ML KWIKPEN | INSULIN LISPRO | Marketed |
| 02469871 | ADMELOG SOLOSTAR | INSULIN LISPRO | Marketed |
| 02469898 | ADMELOG | INSULIN LISPRO | Marketed |
| 02469901 | ADMELOG | INSULIN LISPRO | Marketed |
| 02470152 | HUMALOG | INSULIN LISPRO | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The table above lists each DIN with its current status in the DPD. Other products include HUMALOG cartridges and HUMALOG MIX 25 and MIX 50 formulations.

<!-- review:begin ca-lic-20261106-insulin_lispro-1 -->

> **Review correction (2026-11-24)**: Originally stated: "All 12 licences are valid single-ingredient products (none cancelled)." Removed: it described the products as single-ingredient or combination products in a way that did not match the Health Canada DPD data (the Health Canada Drug Product Database as of 2026-11-06). Revised 2026-11-24: the number of DINs and any reference to the earlier licence table, which showed only some of the DINs, were removed from the corrected sentence; the Quick Overview and the table under Canada Market Information show the current number and status of DINs. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261106-insulin_lispro-1 -->

---

<!-- review:begin ca-lsmpc-20261225-insulin_lispro-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for HUMALOG (DIN 02229704), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> HUMALOG (insulin lispro injection), HUMALOG MIX25 (25% insulin lispro injection, 75% insulin lispro protamine suspension), and HUMALOG MIX50 (50% insulin lispro injection, 50% insulin lispro protamine suspension) are indicated for the treatment of patients with diabetes mellitus who require insulin for the maintenance of normal glucose homeostasis. HUMALOG insulins are also indicated for the initial stabilization of diabetes mellitus. HUMALOG (insulin lispro injection) is a fast-acting insulin analogue and is for use in conjunction with a longer

Source: [HUMALOG — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00063278.PDF), section 1 INDICATIONS; DIN 02229704; product monograph date 2021-04-12; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-insulin_lispro-1 -->

<!-- review:begin ca-lsmpcfr-20261225-insulin_lispro-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for HUMALOG (DIN 02229704), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> HUMALOG (insuline lispro injectable), HUMALOG MIX25 (25 % insuline lispro injectable, 75 % insuline lispro protamine en suspension) et HUMALOG MIX50 (50 % insuline lispro injectable, 50 % insuline lispro protamine en suspension) sont indiqués dans le traitement des patients atteints de diabète sucré ayant besoin d’insuline pour maintenir l’homéostasie de la glycémie. Les insulines HUMALOG sont aussi indiquées pour la stabilisation initiale du diabète sucré.

Source: [HUMALOG — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00063279.PDF), section 1 INDICATIONS (French product monograph); DIN 02229704; product monograph date 2021-04-12; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-insulin_lispro-1 -->

## Safety Considerations

**Drug Interactions:** 100 interactions were identified. The most notable ones in the data compiled for this report are rated Moderate:

- **Other glucose-lowering drugs:** metformin, alogliptin, albiglutide
- **Sympathomimetics and bronchodilators:** epinephrine, phenylephrine, pseudoephedrine, salbutamol, formoterol
- **Beta-blocker:** acebutolol
- **Corticosteroids:** hydrocortisone
- **Hormonal agents:** estradiol, ethinylestradiol, levonorgestrel
- **Others:** acetazolamide, hydrochlorothiazide, doxycycline, alpelisib, ethanol

Minor interactions include topical hydrocortisone and topical alclometasone.

**Injection-site lipodystrophy:** the predictions for localized lipodystrophy and lipoatrophy reflect a known adverse effect of insulin injections. It should be treated as a safety consideration.

Please refer to the package insert for warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction for autoimmune oophoritis is based only on a computational score, with no clinical trials or publications. The linkage is indirect, through coexisting autoimmune diabetes. The other predictions are either management of coexisting diabetes, a restatement of the original indication, or an adverse effect of the drug.

**To proceed, the following is needed:**
- Mechanism of action data
- Package insert warnings and contraindications from Health Canada, needed before any safety screening
- Evidence from clinical or preclinical studies showing direct benefit in autoimmune oophoritis, beyond managing coexisting diabetes
- Approved-indication text and dosage-form details for the Canadian licences
- Assessment of the route of administration for any new indication

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "single-ingredient"; revised 2026-11-24 to remove the DIN count and the reference to the earlier licence table | Corrected (revised 2026-11-24; earlier version kept in the record) | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Admelog (insulin lispro) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=12ec9e3f-e2ac-43a1-b334-8b6538cf2bb0) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for HUMALOG added as a quotation | Added a sourced section | [HUMALOG — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00063278.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for HUMALOG added as a quotation | Added a sourced section | [HUMALOG — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00063279.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

