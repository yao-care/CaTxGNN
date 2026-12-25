---
layout: default
title: Pioglitazone
parent: Model Prediction Only (L5)
nav_order: 739
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Pioglitazone: predicted new indication Opsismodysplasia (evidence level L5). Approved use: Type 2 diabetes mellitus"
monitor_inn: "PIOGLITAZONE"
predicted_indications: ["opsismodysplasia", "classic stiff person syndrome", "focal stiff limb syndrome", "thiamine-responsive dysfunction syndrome", "drug-induced localized lipodystrophy", "centrifugal lipodystrophy", "pressure-induced localized lipoatrophy", "idiopathic localized lipodystrophy", "pancreatic agenesis"]
---

# Pioglitazone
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

## Pioglitazone: From Type 2 Diabetes Mellitus to Opsismodysplasia
{: .text-alpha }

## One-Sentence Summary

Pioglitazone is an insulin-sensitizing drug (a PPAR-gamma agonist) originally used to treat type 2 diabetes mellitus.
The TxGNN model predicts it may be effective for **opsismodysplasia**, a rare skeletal dysplasia,
but **no clinical trials and no publications** currently support this prediction. It rests on the model score alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Type 2 diabetes mellitus |
| Predicted New Indication | Opsismodysplasia |
| TxGNN Prediction Score | 0.9959 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 9 of 13; dormant: 4) |
| Number of DINs | 13 (marketed: 9) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for pioglitazone: "ACTOS is a thiazolidinedione that depends on the presence of insulin for its mechanism of action. ACTOS decreases insulin resistance in the periphery and in the liver resulting in increased insulin-dependent glucose disposal and decreased hepatic glucose output. […] Pioglitazone is not an insulin secretagogue." ([DailyMed: Actos (pioglitazone) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d2ddc491-88a9-4063-9150-443b4fa4330c), label version 2025-03-28; accessed 2026-11-19.) Based on general knowledge, pioglitazone is a thiazolidinedione that activates PPAR-gamma, improving insulin sensitivity and supporting pancreatic beta-cell function. Its efficacy in type 2 diabetes is well established.

Opsismodysplasia is a rare skeletal dysplasia caused by INPPL1 mutations. INPPL1 encodes SHIP2, a phosphoinositide phosphatase that affects insulin/PI3K signaling. Any link to PPAR-gamma agonism is speculative. No clear mechanistic connection was identified, and the high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

**Other predictions reviewed** (all L5, all Hold, with no clinical trials or literature, except as noted):

| Rank | Predicted Indication | Score | Comment |
|------|------|------|------|
| 2 | Classic stiff person syndrome | 0.9950 | Possible immunomodulatory rationale; unproven |
| 3 | Focal stiff limb syndrome | 0.9950 | Same score and rationale as rank 2; likely a shared prediction from the TxGNN model (deep learning) that may reflect similarities the model learned between related diseases, not biological evidence |
| 4 | Thiamine-responsive dysfunction syndrome | 0.9948 | Glycemic overlap only; standard care is thiamine and insulin |
| 5 | Drug-induced localized lipodystrophy | 0.9930 | Adipose biology is relevant, but stopping the offending drug is the usual management |
| 6 | Centrifugal lipodystrophy | 0.9926 | Theoretical rationale only |
| 7 | Pressure-induced localized lipoatrophy | 0.9924 | Mechanical cause; usually resolves when the cause is removed |
| 8 | Idiopathic localized lipodystrophy | 0.9919 | Disease-class similarity only |
| 9 | Pancreatic agenesis | 0.9918 | Unlikely to work alone because pioglitazone needs endogenous insulin; 7 papers retrieved, all about type 2 diabetes |

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for opsismodysplasia.

(For the rank 9 prediction, pancreatic agenesis, 7 papers were retrieved, but they concern type 2 diabetes and thiazolidinediones in general rather than the predicted disease. They are indirect at best and do not count as supporting evidence.)

## Canada Market Information

The DINs in the table below are single-ingredient products; the table shows the current status of each in the DPD. Dosage form and approved indication text are not available in the compiled data.

<!-- review:begin ca-lic-20261201s-pioglitazone-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Pioglitazone is marketed in Canada with 13 valid single-ingredient licences (no combination products and no cancelled licences)." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-pioglitazone-1 -->

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02302861 | TEVA-PIOGLITAZONE | PIOGLITAZONE (PIOGLITAZONE HYDROCHLORIDE) | Marketed |
| 02302888 | TEVA-PIOGLITAZONE | PIOGLITAZONE (PIOGLITAZONE HYDROCHLORIDE) | Marketed |
| 02302896 | TEVA-PIOGLITAZONE | PIOGLITAZONE (PIOGLITAZONE HYDROCHLORIDE) | Marketed |
| 02326477 | MINT-PIOGLITAZONE | PIOGLITAZONE (PIOGLITAZONE HYDROCHLORIDE) | Marketed |
| 02326485 | MINT-PIOGLITAZONE | PIOGLITAZONE (PIOGLITAZONE HYDROCHLORIDE) | Marketed |
| 02326493 | MINT-PIOGLITAZONE | PIOGLITAZONE (PIOGLITAZONE HYDROCHLORIDE) | Marketed |
| 02365529 | JAMP PIOGLITAZONE | PIOGLITAZONE (PIOGLITAZONE HYDROCHLORIDE) | Marketed |
| 02365537 | JAMP PIOGLITAZONE | PIOGLITAZONE (PIOGLITAZONE HYDROCHLORIDE) | Marketed |
| 02397307 | JAMP PIOGLITAZONE | PIOGLITAZONE (PIOGLITAZONE HYDROCHLORIDE) | Marketed |
| 02302977 | APO-PIOGLITAZONE | PIOGLITAZONE (PIOGLITAZONE HYDROCHLORIDE) | Dormant |
| 02339587 | ACH-PIOGLITAZONE | PIOGLITAZONE (PIOGLITAZONE HYDROCHLORIDE) | Dormant |
| 02339595 | ACH-PIOGLITAZONE | PIOGLITAZONE (PIOGLITAZONE HYDROCHLORIDE) | Dormant |
| 02391600 | ACH-PIOGLITAZONE | PIOGLITAZONE (PIOGLITAZONE HYDROCHLORIDE) | Dormant |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-pioglitazone-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for TEVA-PIOGLITAZONE (DIN 02302861), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Indications
> Teva-Pioglitazone (pioglitazone hydrochloride) is indicated as monotherapy in patients not controlled by diet and exercise alone, to decrease blood glucose levels in patients with type 2 diabetes mellitus (non-insulin dependent diabetes mellitus, NIDDM).

Source: [TEVA-PIOGLITAZONE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082763.PDF), section 1 INDICATIONS; DIN 02302861; product monograph date 2025-12-12; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-pioglitazone-1 -->

<!-- review:begin ca-lsmpcfr-20261225-pioglitazone-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for TEVA-PIOGLITAZONE (DIN 02302861), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Indications
> Teva-Pioglitazone (chlorhydrate de pioglitazone) est indiqué en monothérapie dans les cas de diabète de type 2 (diabète sucré non insulinodépendant, DNID) lorsque le régime alimentaire et l’exercice seuls ne parviennent pas à réduire la glycémie.

Source: [TEVA-PIOGLITAZONE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00083038.PDF), section 1 INDICATIONS (French product monograph); DIN 02302861; product monograph date 2025-12-12; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-pioglitazone-1 -->

## Safety Considerations

**Drug Interactions**: 100 interactions were found in the DDInter database. Most of those listed are Moderate, and some are Minor. Examples include:
- Moderate: abiraterone, acetazolamide, alpelisib, epinephrine, formoterol, hydrochlorothiazide, hydrocortisone, phenylephrine, pseudoephedrine, salbutamol, ethanol
- Minor: nifedipine, ethinylestradiol, lipoic acid, topical corticosteroids

**Conditions flagged in the knowledge graph as contraindications** (derived from graph relationships, not label text):
- Congestive heart failure
- Kidney disease
- Liver disease
- Gallbladder disease
- Adrenocortical insufficiency / Addison disease
- Pituitary hormone deficiencies and hypogonadotropic hypogonadism (including Kallmann syndrome)
- Thymus gland disease
- Infectious disease

Health Canada package insert warnings and contraindications were not available in the compiled data. Please refer to the package insert for authoritative safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a high model score (L5). There are no clinical trials or relevant publications, and no credible mechanistic link between PPAR-gamma agonism and opsismodysplasia. The other top predictions are similarly unsupported. The known safety profile of pioglitazone also raises concerns, notably congestive heart failure.

**To proceed, the following is needed:**
- Mechanistic evidence connecting pioglitazone or PPAR-gamma signaling to INPPL1/SHIP2 biology (preclinical or in vitro studies)
- Detailed mechanism of action data
- Health Canada package insert warnings and contraindications for formal safety screening
- Assessment of route compatibility and similarity to the original indication
- Any case reports or clinical data in the predicted disease, if they exist

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Actos (pioglitazone) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d2ddc491-88a9-4063-9150-443b4fa4330c) |
| 2026-12-01 | „Pioglitazone is marketed in Canada with 13 valid single-ingredient licences (no combinati…“ → „The DINs in the table below are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for TEVA-PIOGLITAZONE added as a quotation | Added a sourced section | [TEVA-PIOGLITAZONE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082763.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for TEVA-PIOGLITAZONE added as a quotation | Added a sourced section | [TEVA-PIOGLITAZONE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00083038.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

