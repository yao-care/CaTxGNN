---
layout: default
title: Trimeprazine
parent: Model Prediction Only (L5)
nav_order: 1126
evidence_level: L5
indication_count: 3
drugbank_id: DB01246
monitor_inn: "Alimemazine"
predicted_indications: ["IgE responsiveness, atopic", "nasal cavity disease", "recalcitrant atopic dermatitis"]
last_modified_at: 2026-12-23
description: "Trimeprazine: predicted new indication IgE responsiveness, atopic (evidence level L5). In Canada: 2 DINs (0 marketed)"
---

# Trimeprazine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **3** 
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

## Trimeprazine: IgE responsiveness, atopic
{: .text-alpha }

## One-Sentence Summary

Trimeprazine (alimemazine) is a phenothiazine-class, first-generation H1 antihistamine with sedative and antipruritic properties.
The TxGNN model predicts it may be relevant to **IgE responsiveness, atopic**, with a prediction score of **0.9960**.
The data compiled for this report contain **no clinical trials and no publications** on this drug and indication, so the evidence rests on the model prediction alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | IgE responsiveness, atopic |
| TxGNN Prediction Score | 0.9960 |
| Evidence Level | L5 |
| Canada Market Status | Not marketed (licenses canceled: 2 of 2) |
| Number of DINs | 2 (marketed: 0) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Detailed mechanism-of-action data for trimeprazine are not available in the data compiled for this report. The rationale below is therefore inferred from its drug class only. Trimeprazine is a phenothiazine-class H1 antihistamine. Blocking H1 receptors could plausibly dampen the histamine-mediated effects of IgE-driven atopic responses, which fits the high prediction score.

There is an important limitation. Blocking histamine action downstream is not the same as modulating IgE responsiveness itself, and no data support the latter. The prediction is a class-level hypothesis, not a demonstrated mechanism.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 01926292 | PANECTYL | TRIMEPRAZINE (TRIMEPRAZINE TARTRATE) | Cancelled post market |
| 01926306 | PANECTYL | TRIMEPRAZINE (TRIMEPRAZINE TARTRATE) | Cancelled post market |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

Both licences are single-ingredient products and both are cancelled.

<!-- review:begin ca-lsmpc-20261225-trimeprazine-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for PANECTYL (DIN 01926292), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Pruritus regardless of site or etiology such as may occur in : neurodermatitis, eczema, urticaria, pruritus ani, pruritus vulvae, drug eruption, dermatitis herpetiformis, insect bites, contact dermatitis; pruritus due to non-dermatological conditions : chicken pox, measles, Hodgkin’s disease, obstructive jaundice, diabetes, zona.
> Cough of various etiologies such as may occur in : acute or chronic conditions of the upper respiratory tract, persistent cough, bronchial irritation, whooping cough, asthma-like dyspnea, asthma, hay fever.

Source: [PANECTYL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00067895.PDF), section 1 INDICATIONS; DIN 01926292; product monograph date 2022-10-17; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-trimeprazine-1 -->

<!-- review:begin ca-lsmpcfr-20261225-trimeprazine-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for PANECTYL (DIN 01926292), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Prurit quel qu'en soit le siège ou l'étiologie comme : névrodermite, eczéma, urticaire, prurit anal, prurit vulvaire, éruption médicamenteuse, dermatite herpétiforme, piqûres d’insectes, dermatite de contact, prurit non causé par un problème dermatologique : varicelle, rougeole, maladie de Hodgkin, ictère obstructif, diabète, zona.
> Toux d'origines diverses comme : affection aiguë ou chronique des voies respiratoires supérieures, toux persistante, irritation des bronches, coqueluche, dyspnée de type asthmatique, asthme, rhume des foins.

Source: [PANECTYL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00067896.PDF), section 1 INDICATIONS (French product monograph); DIN 01926292; product monograph date 2022-10-17; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-trimeprazine-1 -->

## Safety Considerations

Please refer to the package insert for safety information.

No drug-interaction records were found in the data compiled for this report.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a high model score but no supporting clinical trials or publications, so it stays at evidence level L5. Both Canadian licences are cancelled, and safety and mechanism data are missing.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from Health Canada, so that safety screening can begin
- Mechanism-of-action data, to test whether H1 blockade can plausibly affect IgE responsiveness
- Any preclinical, observational or clinical studies that directly address atopic IgE responsiveness
- A safety review of phenothiazine-related concerns (such as QT effects, sedation and anticholinergic burden) for the intended population
- Clarification of whether a marketed Canadian product or an alternative route to supply exists, since all licences are cancelled

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for PANECTYL added as a quotation | Added a sourced section | [PANECTYL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00067895.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for PANECTYL added as a quotation | Added a sourced section | [PANECTYL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00067896.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

