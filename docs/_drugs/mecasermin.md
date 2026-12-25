---
layout: default
title: Mecasermin
parent: Model Prediction Only (L5)
nav_order: 575
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
description: "Mecasermin: predicted new indication Monosomy X (evidence level L5). Approved use: Growth hormone insensitivity syndrome"
monitor_inn: "MECASERMIN"
predicted_indications: ["monosomy X", "Wolman disease with hypolipoproteinemia and acanthocytosis", "esophageal varices with bleeding", "esophageal varices without bleeding"]
---

# Mecasermin
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **4** 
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

## Mecasermin: From Growth Hormone Insensitivity Syndrome to Monosomy X
{: .text-alpha }

## One-Sentence Summary

Mecasermin (recombinant IGF-1) was originally used for growth hormone insensitivity syndrome and Laron syndrome.
The TxGNN model predicts it may be effective for **monosomy X (Turner syndrome)**,
but there are currently **0 clinical trials** and **0 publications** supporting this direction, so the prediction rests on the model score alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Growth hormone insensitivity syndrome; Laron syndrome (the Canadian licence record contains no indication text) |
| Predicted New Indication | Monosomy X |
| TxGNN Prediction Score | 0.9959 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for mecasermin: "Insulin-like growth factor-1 (IGF-1) is a key hormonal mediator on statural growth. Under normal circumstances, growth hormone (GH) binds to its receptor in the liver, and other tissues, and stimulates the synthesis/secretion of IGF-1." ([DailyMed: Increlex (mecasermin) prescribing information, Eton Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d5b2b0e1-c523-468d-9a0b-4ae4e4a8dbce), label version 2026-05-18; accessed 2026-11-19.) Based on known information, mecasermin is a recombinant form of insulin-like growth factor 1 (IGF-1). Its efficacy in growth hormone insensitivity and Laron syndrome, which are conditions of primary IGF-1 deficiency, is established, and it may mechanistically be applicable to other conditions involving growth failure.

Monosomy X (Turner syndrome) is characterized by short stature and growth failure, which gives a plausible biological connection to IGF-1 replacement. However, the link is weak. Patients with Turner syndrome usually have adequate GH/IGF-1 signaling and are treated with recombinant growth hormone, whereas the original indications involve a primary IGF-1 deficiency. The score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence, and no trials or publications were found to verify it.

**Other predicted indications (all L5, prediction only):**

| Predicted Indication | TxGNN Score | Assessment |
|------|------|------|
| Wolman disease with hypolipoproteinemia and acanthocytosis | 0.9909 | No clear mechanistic link; the score likely reflects network proximity. Hold |
| Esophageal varices with bleeding | 0.9903 | No established rationale; IGF-1 safety considerations (e.g. hypoglycaemia, mitogenic effects) weigh against use in acute bleeding. Hold |
| Esophageal varices without bleeding | 0.9903 | Identical score to the bleeding form, which suggests the same TxGNN model (deep learning) signal rather than independent support. The score may reflect similarities the model learned between related diseases, not biological evidence. Hold |

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02509733 | INCRELEX | MECASERMIN | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-mecasermin-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for INCRELEX (DIN 02509733), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Increlex® (mecasermin) is indicated for the treatment of growth failure in children and adolescents from 2 to 18 years with confirmed severe primary insulin-like growth factor-1 deficiency (SPIGFD). SPIGFD is defined by:
> • height standard deviation score ≤ –3.0 and;
> • basal IGF-1 levels below the 2.5th percentile for age and gender and;
> • GH sufficiency.
> • Exclusion of secondary forms of IGF-1 deficiency, such as malnutrition, hypopituitarism, hypothyroidism, or chronic treatment with pharmacologic doses of anti-inflammatory steroids.

Source: [INCRELEX — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084619.PDF), section 1 INDICATIONS; DIN 02509733; product monograph date 2026-05-08; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-mecasermin-1 -->

<!-- review:begin ca-lsmpcfr-20261225-mecasermin-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for INCRELEX (DIN 02509733), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> IncrelexMD (mécasermine) est indiqué pour le traitement du retard de croissance chez les enfants et les adolescents âgés de 2 à 18 ans présentant un déficit primaire sévère confirmé en facteur de croissance insulinomimétique de type 1 (IGF-1). Un déficit primaire sévère en IGF-1 est défini par les caractéristiques suivantes :
> • score z pour la taille inférieur ou égal à -3,0;
> • taux d’IGF-1 initial inférieur au 2,5e percentile pour l’âge et le sexe;
> • taux d’hormone de croissance (GH) adéquat; et
> • exclusion des formes secondaires de déficit en IGF-1 (malnutrition, hypopituitarisme, hypothyroïdie ou traitement prolongé par des stéroïdes anti-inflammatoires à dose pharmacologique).

Source: [INCRELEX — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084838.PDF), section 1 INDICATIONS (French product monograph); DIN 02509733; product monograph date 2026-05-08; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-mecasermin-1 -->

## Safety Considerations

- **Drug Interactions**: 24 interactions were identified in the interaction screening, and the 20 detailed records available are all rated Moderate. They fall into two groups, both related to blood glucose:
  - **Sulfonylureas and related agents**: chlorpropamide, acetohexamide, glimepiride, glipizide, glyburide, nateglinide
  - **Insulins**: human insulin (regular, isophane, zinc, zinc extended, inhaled rapid-acting), insulin aspart (including aspart protamine), degludec, detemir, glargine, glulisine, lispro (including protamine)
- **Additional considerations**: IGF-1 is mitogenic and carries a hypoglycaemia risk, which is relevant to any new indication, particularly in an acute bleeding setting.

Please refer to the package insert for the full warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
All five predicted indications are supported only by the model score, with no clinical trials or publications. The top-ranked prediction (monosomy X) has a weak mechanistic rationale because Turner syndrome patients generally do not have IGF-1 signalling deficiency. The closest candidate, GH insensitivity with immune dysregulation (autosomal dominant), is better treated as a research question and an extension of the existing label.

**To proceed, the following is needed:**
- Mechanism of action data for mecasermin
- Package insert warnings and contraindications from Health Canada
- A targeted literature and trial search for IGF-1 in Turner syndrome and in STAT5B-related GH insensitivity
- Safety assessment of hypoglycaemia and mitogenic risk in the proposed populations, including glucose monitoring when combined with insulin or sulfonylureas
- Dosage form and approved indication details for the Canadian licence (DIN 02509733)

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Increlex (mecasermin) prescribing information, Eton Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d5b2b0e1-c523-468d-9a0b-4ae4e4a8dbce) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for INCRELEX added as a quotation | Added a sourced section | [INCRELEX — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084619.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for INCRELEX added as a quotation | Added a sourced section | [INCRELEX — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084838.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

