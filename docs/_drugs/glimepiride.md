---
layout: default
title: Glimepiride
parent: Model Prediction Only (L5)
nav_order: 434
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "GLIMEPIRIDE"
predicted_indications: ["classic stiff person syndrome", "focal stiff limb syndrome", "opsismodysplasia", "thiamine-responsive dysfunction syndrome", "drug-induced localized lipodystrophy", "centrifugal lipodystrophy", "pressure-induced localized lipoatrophy", "idiopathic localized lipodystrophy", "pancreatic agenesis"]
description: "Glimepiride: predicted new indication Classic stiff person syndrome (evidence level L5). In Canada: 3 DINs (3 marketed)"
---

# Glimepiride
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

## Glimepiride: Classic stiff person syndrome
{: .text-alpha }

## One-Sentence Summary

Glimepiride is a sulfonylurea originally used to treat type 2 diabetes mellitus.
The TxGNN model predicts it may be effective for **classic stiff person syndrome**,
but there are currently **0 clinical trials** and **0 publications** supporting this direction, so the prediction rests on the model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Classic stiff person syndrome |
| TxGNN Prediction Score | 0.9975 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 3 of 3) |
| Number of DINs | 3 (marketed: 3) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for glimepiride: "Glimepiride primarily lowers blood glucose by stimulating the release of insulin from pancreatic beta cells. Sulfonylureas bind to the sulfonylurea receptor in the pancreatic beta-cell plasma membrane, leading to closure of the ATP-sensitive potassium channel, thereby stimulating the release of insulin." ([DailyMed: Glimepiride 3 Mg (glimepiride) prescribing information, Lifsa Drugs LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=51157849-7990-4a8b-ae50-eda1baf93cfa), label version 2024-08-20; accessed 2026-11-19.) Based on general pharmacology, glimepiride is a sulfonylurea that closes ATP-sensitive potassium channels in pancreatic beta cells and stimulates insulin release. Its efficacy in type 2 diabetes is established.

Stiff person syndrome is an autoimmune neurological disorder linked to GABAergic signaling and anti-GAD65 antibodies. It often occurs together with type 1 diabetes. The high prediction score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. No direct mechanistic rationale for benefit has been established.

The same score was given to a closely related condition, focal stiff limb syndrome. This suggests the score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

Other predicted indications show the same pattern: opsismodysplasia, thiamine-responsive dysfunction syndrome, several localized lipodystrophies and pancreatic agenesis. All are L5 and Hold. For pancreatic agenesis, glimepiride would be expected to be ineffective because sulfonylureas need functional beta cells.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for classic stiff person syndrome.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02269589 | SANDOZ GLIMEPIRIDE | GLIMEPIRIDE | Marketed |
| 02269597 | SANDOZ GLIMEPIRIDE | GLIMEPIRIDE | Marketed |
| 02269619 | SANDOZ GLIMEPIRIDE | GLIMEPIRIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-glimepiride-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for SANDOZ GLIMEPIRIDE (DIN 02269589), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

>  Sandoz Glimepiride (Glimepiride) is indicated as an adjunct to proper dietary management, exercise and weight reduction to lower the blood glucose in patients with type 2 diabetes whose hyperglycemia cannot be controlled by diet and exercise alone.
>  Sandoz Glimepiride may be used in combination with metformin when diet and exercise, and Sandoz Glimepiride or metformin alone do not result in adequate glycemic control.

Source: [SANDOZ GLIMEPIRIDE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00059900.PDF), section 1 INDICATIONS; DIN 02269589; product monograph date 2021-02-04; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-glimepiride-1 -->

<!-- review:begin ca-lsmpcfr-20261225-glimepiride-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for SANDOZ GLIMEPIRIDE (DIN 02269589), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

>  Sandoz Glimepiride (Glimépiride) est indiqué comme traitement d’appoint au régime alimentaire, à l’exercice physique et à la perte pondérale dans le but d’abaisser la glycémie chez les patients atteints de diabète de type 2 lorsque le régime alimentaire et l’exercice physique ne permettent pas à eux seuls de rétablir l’équilibre glycémique.
>  Sandoz Glimepiride peut être utilisé en association avec la metformine lorsque l’administration de l’un ou l’autre de ces médicaments en monothérapie à des patients soumis à un régime alimentaire et à un programme d’exercice physique ne permet pas de rétablir l’équilibre glycémique.

Source: [SANDOZ GLIMEPIRIDE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00061134.PDF), section 1 INDICATIONS (French product monograph); DIN 02269589; product monograph date 2021-02-04; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-glimepiride-1 -->

## Safety Considerations

**Diseases flagged as contraindications in the knowledge graph** (these come from graph relationships, not from label text):
- Kidney disease, liver disease, gallbladder disease, congestive heart failure
- Pituitary and growth hormone deficiency conditions, and hypogonadotropic hypogonadism conditions (including Kallmann syndrome and Sheehan syndrome)
- Thymus gland disease, osteoporosis, postmenopausal osteoporosis, infectious disease

**Drug Interactions** (100 interactions recorded; examples from the first 20 listed):
- Moderate: phenylephrine, acebutolol, acetazolamide, famotidine, ranitidine, acitretin, formoterol, pseudoephedrine, ketorolac, epinephrine, ibuprofen, ethinylestradiol, hydrocortisone, albiglutide, salbutamol, ethanol, nitazoxanide, hydrochlorothiazide
- Minor: topical hydrocortisone, topical alclometasone

For warnings and contraindications from the label, please refer to the package insert.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by a score from the TxGNN model (deep learning). There are no clinical trials or literature for stiff person syndrome, and no plausible therapeutic mechanism has been shown. The score may reflect similarities the model learned between related diseases, not biological evidence.

**To proceed, the following is needed:**
- Obtain the Health Canada package insert, so warnings, contraindications, dosage forms and approved indications can be confirmed
- Obtain mechanism of action data, and assess whether any plausible link to GABAergic or autoimmune pathways exists
- Run a systematic literature search for glimepiride or sulfonylureas in stiff person syndrome
- Consider whether drugs with established evidence in stiff person syndrome are better candidates

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Glimepiride 3 Mg (glimepiride) prescribing information, Lifsa Drugs LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=51157849-7990-4a8b-ae50-eda1baf93cfa) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for SANDOZ GLIMEPIRIDE added as a quotation | Added a sourced section | [SANDOZ GLIMEPIRIDE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00059900.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for SANDOZ GLIMEPIRIDE added as a quotation | Added a sourced section | [SANDOZ GLIMEPIRIDE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00061134.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

