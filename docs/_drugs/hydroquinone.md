---
layout: default
title: Hydroquinone
parent: Model Prediction Only (L5)
nav_order: 458
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
description: "Hydroquinone: predicted new indication Seborrheic keratosis (evidence level L5). Approved use: Not stated in the Canadian license data"
monitor_inn: "HYDROQUINONE"
predicted_indications: ["seborrheic keratosis", "vulvar inverted follicular keratosis", "exanthem (disease)", "lichen disease"]
---

# Hydroquinone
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

## Hydroquinone: From Pigmentation Disorders (Topical Depigmenting Agent) to Seborrheic Keratosis
{: .text-alpha }

## One-Sentence Summary

Hydroquinone is a tyrosinase inhibitor best known as a topical skin-lightening agent. The Canadian license data compiled for this report does not state an approved indication.
The TxGNN model predicts it may be effective for **seborrheic keratosis**, but the support is thin: **0 clinical trials** and **1 publication** (a prospective observational study) for this indication.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the Canadian license data |
| Predicted New Indication | Seborrheic keratosis |
| TxGNN Prediction Score | 0.9973 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for hydroquinone: "Topical application of hydroquinone produces a reversible depigmentation of the skin by inhibition of the enzymatic oxidation of tyrosine to 3,4-dihydroxyphenylalanine (dopa) (Denton, C. et al., 1952)1 and suppression of other melanocyte metabolic processes (Jimbow, K. et al., 1974)2. Exposure to sunlight or ultraviolet light will cause repigmentation of bleached areas (Parrish, L.A. et al., 1978)3." ([DailyMed: Hydroquinone 4% (hydroquinone) prescribing information, Acella Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=595dfc50-ee6f-41b5-ab5b-4c293aee342b), label version 2026-07-10; accessed 2026-11-19.) Based on general pharmacology, hydroquinone inhibits tyrosinase and reduces melanin synthesis, so it may lighten pigmented skin lesions.

Seborrheic keratosis is a benign proliferation of epidermal cells that is often pigmented. Depigmentation might reduce the pigment component of the lesions, but it would not address the underlying growth. The link is therefore indirect and mostly cosmetic.

The only supporting publication is a prospective observational study of combination treatment for facial pigmentary disorders. It does not test hydroquinone for seborrheic keratosis directly.

Other predictions in the list are weaker still:
- **Vulvar inverted follicular keratosis** (score 0.9964): no trials or literature; the score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.
- **Exanthem** (score 0.9942): one Phase 4 trial of an herbal depigmenting system (hydroquinone used as a comparator) and a pregnancy skin-conditions review, both only tangential.
- **Lichen disease** (score 0.9907): a pigmentary disorders review and a case report that responded to topical tacrolimus, not hydroquinone.

---

## Clinical Trial Evidence

Currently no related clinical trials registered for seborrheic keratosis.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [33046430](https://pubmed.ncbi.nlm.nih.gov/33046430/) | 2021 | Prospective observational study | J Plast Reconstr Aesthet Surg | Combination treatment algorithm for multiple facial pigmentary disorders in Asian patients; no definitive algorithm existed before this work. Indirect relevance to seborrheic keratosis. |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02491702 | ERFA HYDROQUINONE | HYDROQUINONE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-hydroquinone-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for ERFA HYDROQUINONE (DIN 02491702), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> ERFA HYDROQUINONE is indicated for: the short-term treatment of hyperpigmented skin conditions such as chloasma, melasma, ‘liver spots’, ‘age spots’, freckles, senile/solar lentigines, and post- inflammatory hyperpigmentation.
> • UV protection (sunscreen, and/ or protective clothing) should be used. See Warnings and Precautions.

Source: [ERFA HYDROQUINONE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00067589.PDF), section 1 INDICATIONS; DIN 02491702; product monograph date 2022-09-29; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-hydroquinone-1 -->

<!-- review:begin ca-lsmpcfr-20261225-hydroquinone-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for ERFA HYDROQUINONE (DIN 02491702), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> ERFA HYDROQUINONE est indiqué pour : le traitement à court terme de troubles d’hyperpigmentation cutanée tels que le masque de grossesse, le mélasme, les taches brunes, les taches de vieillissement, les taches de rousseur, les lentigines séniles/solaires et l’hyperpigmentation post- inflammatoire.
> • Utiliser une protection UV (écran solaire et/ou vêtements protecteurs). Voir Mises en garde et précautions.

Source: [ERFA HYDROQUINONE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00067590.PDF), section 1 INDICATIONS (French product monograph); DIN 02491702; product monograph date 2022-09-29; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-hydroquinone-1 -->

## Safety Considerations

- **Disease associations flagged in the knowledge graph** (these come from a computational drug-disease contraindication network, not from label text): sunburn, adrenocortical insufficiency, Addison disease, skin atrophy, telangiectasis, capillary disease, hereditary hemorrhagic telangiectasia, peripheral vascular disease, intermittent vascular claudication, peripheral arterial disease, atopic eczema, and dermatitis.

Please refer to the package insert for warnings, contraindications and drug interaction information. No drug interactions were found in the data compiled for this report.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The high TxGNN score is a model prediction only. No clinical trials exist for seborrheic keratosis, and the single publication is an indirect observational study on facial pigmentation. Hydroquinone's depigmenting action would not treat the underlying benign growth.

**To proceed, the following is needed:**
- Health Canada package insert (warnings, contraindications, approved indication, dosage form), which is currently missing and blocks safety screening
- Mechanism of action data from DrugBank
- Direct clinical or preclinical evidence of hydroquinone in seborrheic keratosis
- Assessment of whether a cosmetic pigment-lightening benefit is clinically meaningful for this indication
- Review of the conditions flagged by the TxGNN model (deep learning) (e.g., skin atrophy, dermatitis) against the topical use case

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Hydroquinone 4% (hydroquinone) prescribing information, Acella Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=595dfc50-ee6f-41b5-ab5b-4c293aee342b) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for ERFA HYDROQUINONE added as a quotation | Added a sourced section | [ERFA HYDROQUINONE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00067589.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for ERFA HYDROQUINONE added as a quotation | Added a sourced section | [ERFA HYDROQUINONE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00067590.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

