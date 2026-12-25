---
layout: default
title: Fludrocortisone
parent: Model Prediction Only (L5)
nav_order: 391
evidence_level: L5
indication_count: 8
last_modified_at: 2026-11-24
description: "Fludrocortisone: predicted new indication Primary cutaneous T-cell lymphoma (evidence level L5). Approved use: Not available in the data compiled for this report"
monitor_inn: "fludrocortisone"
predicted_indications: ["primary cutaneous T-cell lymphoma", "cystic teratoma", "spinal cord dermoid cyst", "dermoid cyst of ovary", "disease of orbital part of eye adnexa", "eye disease", "disease of orbital region", "exostosis"]
---

# Fludrocortisone
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **8** 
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

## Fludrocortisone: From Mineralocorticoid Replacement to Primary Cutaneous T-Cell Lymphoma
{: .text-alpha }

## One-Sentence Summary

Fludrocortisone is a synthetic corticosteroid with mainly mineralocorticoid activity. It is marketed in Canada, but the data compiled for this report do not list an approved indication.
The TxGNN model predicts it may be effective for **primary cutaneous T-cell lymphoma**, but **no clinical trials and no publications** currently support this prediction, so it should be treated as a computational hypothesis only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not available in the data compiled for this report |
| Predicted New Indication | Primary cutaneous T-cell lymphoma |
| TxGNN Prediction Score | 0.9958 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for fludrocortisone: "Corticosteroids are thought to act at least in part, by controlling the rate of synthesis of proteins. Although there are a number of instances in which the synthesis of specific proteins is known to be induced by corticosteroids, the links between the initial actions of the hormones and the final metabolic effects have not been completely elucidated. […] The physiologic action of fludrocortisone acetate is similar to that of hydrocortisone." ([DailyMed: fludrocortisone acetate prescribing information, Major Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=933e28ef-05e8-419e-a786-21eab67f33a2), label version 2026-06-24; accessed 2026-11-19.) Based on general pharmacology, fludrocortisone is a mineralocorticoid with some glucocorticoid activity.

Systemic and topical corticosteroids have a role in managing cutaneous T-cell lymphoma, which is the only plausible link to this prediction. However, fludrocortisone is not an established agent for this disease. The very high TxGNN score is a computational output only. No trials or literature support it, and no specific mechanistic link could be identified from the available data.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for primary cutaneous T-cell lymphoma.

For context, the other predicted indications also lack clinical trials. The only one with notable literature is "eye disease" (rank 6, evidence level L4, recommendation: Research Question). The most relevant items are:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [36161841](https://pubmed.ncbi.nlm.nih.gov/36161841/) | 2022 | Phase 1B study | BMJ Open Ophthalmology | Safety and tolerability of single-dose intravitreal fludrocortisone acetate in geographic atrophy |
| [34509498](https://pubmed.ncbi.nlm.nih.gov/34509498/) | 2021 | Preclinical | Experimental Eye Research | Anti-inflammatory and neuroprotective properties of fludrocortisone in retinal degeneration |
| [11008895](https://pubmed.ncbi.nlm.nih.gov/11008895/) | 1999 | Clinical study | International Ophthalmology | Fludrocortisone for systemic hypotension in primary open-angle glaucoma patients |

The remaining retrieved papers are mostly reviews and case reports on dysautonomia, Parkinson's non-motor symptoms, autoimmune polyglandular syndromes and Sjögren's-related renal tubular acidosis. They provide no direct support for an ocular indication.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02086026 | FLORINEF | FLUDROCORTISONE 21-ACETATE | Marketed |
| 02552248 | JAMP FLUDROCORTISONE | FLUDROCORTISONE 21-ACETATE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-fludrocortisone-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for FLORINEF (DIN 02086026), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> FLORINEF (fludrocortisone acetate tablets) is indicated:
> • as a partial replacement therapy for primary and secondary adrenocortical insufficiency in Addison’s disease.
> • for the treatment of salt-losing adrenogenital syndrome.

Source: [FLORINEF — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00083992.PDF), section 1 INDICATIONS; DIN 02086026; product monograph date 2026-03-24; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-fludrocortisone-1 -->

<!-- review:begin ca-lsmpcfr-20261225-fludrocortisone-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for FLORINEF (DIN 02086026), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> FLORINEF (comprimés d’acétate de fludrocortisone) est indiqué:
> • dans la maladie d’Addison comme traitement de remplacement partiel pour l’insuffisance corticosurrénale primaire et secondaire.
> • pour le traitement du syndrome adrénogénital avec hyponatrémie.

Source: [FLORINEF — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00083993.PDF), section 1 INDICATIONS (French product monograph); DIN 02086026; product monograph date 2026-03-24; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-fludrocortisone-1 -->

## Safety Considerations

**Drug Interactions:** 446 interactions were identified. Examples of those listed:
- **Major:** Bupropion
- **Moderate:** antidiabetic agents (acarbose, pioglitazone, alogliptin, canagliflozin, dapagliflozin, empagliflozin, linagliptin, chlorpropamide, albiglutide, dulaglutide), amphotericin B, aprepitant, acetylsalicylic acid, clarithromycin, bisacodyl, picosulfuric acid, oxandrolone, oxymetholone

For warnings and contraindications, please refer to the package insert.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction for primary cutaneous T-cell lymphoma rests only on a model score, with no clinical trials, no literature and no supported mechanistic link. The other top predictions (cystic teratoma, dermoid cysts, exostosis and broad orbital categories) are similarly unsupported. The only signal worth following is a preclinical and early clinical one for retinal degeneration (geographic atrophy), which is a separate research question.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications, which are currently missing and block safety screening
- Mechanism of action data (for example from DrugBank)
- Approved indication text for the two Canadian licences
- For primary cutaneous T-cell lymphoma, preclinical or mechanistic evidence showing a rationale for fludrocortisone over established corticosteroids
- If the ocular direction is pursued, a specific condition (for example geographic atrophy) instead of the broad "eye disease" category, and a route-of-administration assessment, since the early clinical study used intravitreal injection

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: fludrocortisone acetate prescribing information, Major Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=933e28ef-05e8-419e-a786-21eab67f33a2) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for FLORINEF added as a quotation | Added a sourced section | [FLORINEF — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00083992.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for FLORINEF added as a quotation | Added a sourced section | [FLORINEF — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00083993.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

