---
layout: default
title: Tildrakizumab
parent: Model Prediction Only (L5)
nav_order: 914
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
monitor_inn: "TILDRAKIZUMAB"
predicted_indications: ["severe nonproliferative diabetic retinopathy", "diabetic retinopathy", "diabetic cataract", "drug-induced osteoporosis"]
description: "Tildrakizumab: predicted new indication Severe nonproliferative diabetic retinopathy (evidence level L5). In Canada: 2 DINs (2 marketed)"
---

# Tildrakizumab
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

## Tildrakizumab: Severe nonproliferative diabetic retinopathy
{: .text-alpha }

## One-Sentence Summary

Tildrakizumab is a monoclonal antibody that targets the p19 subunit of IL-23, and it is marketed in Canada under the brand name ILUMYA. The data compiled for this report do not list its approved indication.
The TxGNN model predicts it may be effective for **severe nonproliferative diabetic retinopathy**, but there are currently **no clinical trials and no publications** supporting this direction, so the prediction rests on a computational model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Severe nonproliferative diabetic retinopathy |
| TxGNN Prediction Score | 0.9963 |
| Evidence Level | L5 (model prediction only) |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for tildrakizumab: "Tildrakizumab is a humanized IgG1/k monoclonal antibody that selectively binds to the p19 subunit of IL-23 and inhibits its interaction with the IL-23 receptor. IL-23 is a naturally occurring cytokine that is involved in inflammatory and immune responses." ([DailyMed: Ilumya (tildrakizumab-asmn) prescribing information, Sun Pharmaceutical Industries, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c6a322bb-51b9-4f0e-8642-62a9682ffcde), label version 2026-11-02; accessed 2026-11-19.) Based on known information, tildrakizumab is an antibody that blocks the p19 subunit of IL-23, a cytokine that drives the IL-23/IL-17 inflammatory axis.

Chronic inflammation and cytokine signalling have been proposed to contribute to retinal microvascular damage in diabetic retinopathy. This offers a possible link to IL-23 blockade. The link is speculative, because nothing in the data connects IL-23 inhibition to retinopathy outcomes. The high TxGNN score is a computational prediction without clinical corroboration.

A large antibody also raises a delivery question: whether systemic dosing would reach the eye, or whether intravitreal administration would be needed. This would need to be assessed before any translational work.

Other predictions from the model include diabetic retinopathy (0.9953), diabetic cataract (0.9921) and drug-induced osteoporosis (0.9920). The rationale for diabetic cataract is weak, since that condition is driven mainly by polyol pathway activation and oxidative stress. The osteoporosis link is plausible but indirect, through IL-23/IL-17 effects on bone loss, and established therapies already exist.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02516098 | ILUMYA | TILDRAKIZUMAB | Marketed |
| 02558904 | ILUMYA | TILDRAKIZUMAB | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-tildrakizumab-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for ILUMYA (DIN 02516098), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Ilumya® (tildrakizumab injection) is indicated for the treatment of adult patients with moderate- to-severe plaque psoriasis who are candidates for systemic therapy or phototherapy.

Source: [ILUMYA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080963.PDF), section 1 INDICATIONS; DIN 02516098; product monograph date 2025-07-10; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-tildrakizumab-1 -->

<!-- review:begin ca-lsmpcfr-20261225-tildrakizumab-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for ILUMYA (DIN 02516098), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Ilumya® (tildrakizumab pour injection) est indiqué pour le traitement du psoriasis en plaques modéré à sévère chez les adultes qui sont candidats au traitement systémique ou à la photothérapie.

Source: [ILUMYA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00081297.PDF), section 1 INDICATIONS (French product monograph); DIN 02516098; product monograph date 2025-07-10; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-tildrakizumab-1 -->

## Safety Considerations

**Drug Interactions**: The interaction screening found 78 interacting drugs. The compiled data list the following, including several rated Major:

- **Major**: adalimumab, baricitinib, certolizumab pegol, cladribine
- **Moderate**: roflumilast, tacrolimus, alefacept, alemtuzumab, anakinra, azathioprine, canakinumab, cyclosporine, denosumab, and certain vaccines (tetanus toxoid, anthrax, live cholera)
- **Minor**: zinc salts (sulfate, acetate, gluconate, chloride)

Most of the Major and Moderate items are other immunosuppressive or immunomodulatory agents, so combined immunosuppression is the main concern. Live vaccines also warrant caution. Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by a model score, with no clinical trials, no literature and no validated mechanism. Warnings, contraindications and the approved indication are also missing from the compiled data, so safety screening cannot yet proceed.

**To proceed, the following is needed:**
- Health Canada package insert (warnings, contraindications and approved indication), which is a blocking gap
- Mechanism of action data from DrugBank
- Preclinical or literature evidence linking IL-23/IL-17 signalling to diabetic retinopathy
- An assessment of route of delivery and ocular penetration (systemic versus intravitreal)
- A comparison against current standard treatments for diabetic retinopathy

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data are not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Ilumya (tildrakizumab-asmn) prescribing information, Sun Pharmaceutical Industries, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c6a322bb-51b9-4f0e-8642-62a9682ffcde) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for ILUMYA added as a quotation | Added a sourced section | [ILUMYA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080963.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for ILUMYA added as a quotation | Added a sourced section | [ILUMYA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00081297.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

