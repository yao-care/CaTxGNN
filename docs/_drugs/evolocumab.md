---
layout: default
title: Evolocumab
parent: Model Prediction Only (L5)
nav_order: 371
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
description: "Evolocumab: predicted new indication Symptomatic form of hemophilia in female carriers (evidence level L5). Approved use: Homozygous familial hypercholesterolemia"
monitor_inn: "Evolocumab"
predicted_indications: ["symptomatic form of hemophilia in female carriers", "familial apolipoprotein C-II deficiency", "thrombocytopenic purpura", "factor XI deficiency", "hemophilia A with vascular abnormality", "disease of catalytic activity"]
---

# Evolocumab
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **6** 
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

## Evolocumab: From Homozygous Familial Hypercholesterolemia to Symptomatic Form of Hemophilia in Female Carriers
{: .text-alpha }

## One-Sentence Summary

Evolocumab is a PCSK9-inhibiting antibody originally used to lower cholesterol in homozygous familial hypercholesterolemia and related dyslipidemia.
The TxGNN model predicts it may be effective for **symptomatic form of hemophilia in female carriers**,
but **no clinical trials and no publications** currently support this direction, and no plausible mechanistic link has been identified.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Homozygous familial hypercholesterolemia; syndromic dyslipidemia (the Canadian licence text is not available) |
| Predicted New Indication | Symptomatic form of hemophilia in female carriers |
| TxGNN Prediction Score | 0.9982 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for evolocumab: "Evolocumab is a human monoclonal IgG2 directed against human proprotein convertase subtilisin kexin type 9 (PCSK9). PCSK9 binds to the low-density lipoprotein receptor (LDLR) on the surface of hepatocytes to promote LDLR degradation within the liver." ([DailyMed: Repatha (evolocumab) prescribing information, Amgen USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cd61e902-166d-4aa6-9f3c-a18c1008d07e), label version 2026-10-12; accessed 2026-11-19.) Based on known information, evolocumab is a monoclonal antibody that targets PCSK9. By blocking PCSK9, it increases the availability of LDL receptors and lowers LDL cholesterol. Its efficacy in hypercholesterolemia is established.

The predicted new indication does not fit this mechanism. Hemophilia carrier symptoms arise from reduced factor VIII or IX activity caused by X-linked variants. This pathway is unrelated to PCSK9 or LDL metabolism. The high score (0.9982) reflects a TxGNN model (deep learning) prediction only and should not be read as biological or clinical support.

Other top-ranked predictions show the same pattern. They are mostly coagulation or haematological disorders, or broad ontology categories, with no plausible link to PCSK9 inhibition. The one exception is familial apolipoprotein C-II deficiency (rank 2, score 0.9950). It involves lipid metabolism, but evolocumab mainly lowers LDL-C and has only modest triglyceride effects, so it is unlikely to correct the core defect. No trials or literature support it either.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available.

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02446057 | REPATHA | EVOLOCUMAB | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-evolocumab-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for REPATHA (DIN 02446057), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Prevention of Cardiovascular Events
> Repatha® (evolocumab injection) is indicated as an adjunct to diet and standard of care therapy (including moderate- to high-intensity statin therapy alone or in combination with other lipid - lowering therapy), to reduce the risk of myocardial infarction, stroke, and coronary revascularization in adult patients with atherosclerotic cardiovascular disease (ASCVD) by further lowering low-density lipoprotein cholesterol (LDL-C) levels (see 14 CLINICAL TRIALS).

Source: [REPATHA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080599.PDF), section 1 INDICATIONS; DIN 02446057; product monograph date 2025-05-16; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-evolocumab-1 -->

<!-- review:begin ca-lsmpcfr-20261225-evolocumab-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for REPATHA (DIN 02446057), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Prévention des événements cardiovasculaires
> RepathaMD (évolocumab injection) est indiqué comme traitement d’appoint au régime alimentaire et au traitement de référence (y compris au traitement d’intensité modérée ou élevée par une statine, seule ou en association avec un autre traitement hypolipidémiant) pour réduire le risque d’infarctus du myocarde, d’accident vasculaire cérébral ou de revascularisation coronarienne chez les patients adultes atteints d’une maladie cardiovasculaire athéroscléreuse (MCVA) grâce à une réduction supplémentaire du taux de cholestérol des lipoprotéines de basse densité (C-LDL) (voir la section 14, ESSAIS CLINIQUES).

Source: [REPATHA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080770.PDF), section 1 INDICATIONS (French product monograph); DIN 02446057; product monograph date 2025-05-16; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-evolocumab-1 -->

## Safety Considerations

- **Drug Interactions**: The data compiled for this report list one pharmacology entry. It is the drug's own target, PCSK9 (gene PCSK9), the protein that evolocumab (also known as AMG-145 or Repatha) binds. It is not a conventional drug-drug interaction, and no interaction severity level was provided.

Please refer to the package insert for warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a TxGNN model (deep learning) score. There is no clinical trial or publication evidence (L5), and the mechanism of PCSK9 inhibition has no plausible connection to hemophilia carrier symptoms. Health Canada safety label information is also missing.

**To proceed, the following is needed:**
- Any preclinical or clinical evidence linking PCSK9 inhibition to clotting factor VIII or IX function
- Detailed mechanism of action data
- Health Canada package insert warnings and contraindications, and the approved indication text for DIN 02446057
- Consideration of a more biologically plausible candidate from the list, such as familial apolipoprotein C-II deficiency, supported by literature review

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Repatha (evolocumab) prescribing information, Amgen USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cd61e902-166d-4aa6-9f3c-a18c1008d07e) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for REPATHA added as a quotation | Added a sourced section | [REPATHA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080599.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for REPATHA added as a quotation | Added a sourced section | [REPATHA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080770.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

