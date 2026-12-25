---
layout: default
title: Micafungin Sodium
parent: Model Prediction Only (L5)
nav_order: 729
evidence_level: L5
indication_count: 1
drugbank_id: DB01141
monitor_inn: "Micafungin"
predicted_indications: ["urinary tract infection (disease)"]
last_modified_at: 2026-12-23
description: "Micafungin Sodium: predicted new indication Urinary tract infection (disease) (evidence level L5). In Canada: 8 DINs (6 marketed)"
---

# Micafungin Sodium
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

## Micafungin Sodium: Urinary tract infection (disease)
{: .text-alpha }

## One-Sentence Summary

Micafungin sodium is an echinocandin antifungal that is currently marketed in Canada.
The TxGNN model predicts it may be effective for **urinary tract infection (disease)**, but the data compiled for this report contain **no clinical trials and no publications** that study this disease, so the prediction rests on the model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Urinary tract infection (disease) |
| TxGNN Prediction Score | 0.9903 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 6 of 8; cancelled: 2) |
| Number of DINs | 8 (marketed: 6) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for micafungin sodium: "Micafungin is a member of the echinocandin class of antifungal agents. […] Micafungin inhibits the synthesis of 1,3-beta-D-glucan, an essential component of fungal cell walls, which is not present in mammalian cells. Activity in Animal Models of Candidiasis Activity of micafungin has been demonstrated in both mucosal and disseminated murine and rabbit models of candidiasis." ([DailyMed: Micafungin (micafungin sodium) prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=33e579c1-b315-44cb-a690-e2dd2cdf44ee), label version 2025-11-08; accessed 2026-12-22.) From general pharmacology, micafungin is an echinocandin that inhibits 1,3-beta-D-glucan synthase, an enzyme needed to build the fungal cell wall. It has no antibacterial activity.

The mechanistic link to urinary tract infection is therefore weak and limited to a fungal subset. Most urinary tract infections are bacterial, and micafungin would not be expected to help in those. A link is conceivable only for Candida urinary tract infection. Even there, very little active drug is excreted in urine, so urinary concentrations are expected to be low. Tissue exposure might still matter for upper tract (renal parenchymal) infection, but this is a hypothesis that the supplied data do not test.

The high model score (0.9903) should be read as a computational signal only. No study in the compiled data directly addresses this disease.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02524953 | MICAFUNGIN SODIUM FOR INJECTION | MICAFUNGIN (MICAFUNGIN SODIUM) | Marketed |
| 02524961 | MICAFUNGIN SODIUM FOR INJECTION | MICAFUNGIN (MICAFUNGIN SODIUM) | Marketed |
| 02532344 | MICAFUNGIN SODIUM FOR INJECTION | MICAFUNGIN SODIUM | Marketed |
| 02532360 | MICAFUNGIN SODIUM FOR INJECTION | MICAFUNGIN SODIUM | Marketed |
| 02547228 | MICAFUNGIN SODIUM FOR INJECTION | MICAFUNGIN (MICAFUNGIN SODIUM) | Marketed |
| 02547236 | MICAFUNGIN SODIUM FOR INJECTION | MICAFUNGIN (MICAFUNGIN SODIUM) | Marketed |
| 02294222 | MYCAMINE | MICAFUNGIN SODIUM | Cancelled post market |
| 02311054 | MYCAMINE | MICAFUNGIN SODIUM | Cancelled post market |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The list shows five of the eight licences on record; six are valid and two (both MYCAMINE) are cancelled.

<!-- review:begin ca-lsmpc-20261225-micafungin_sodium-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for MICAFUNGIN SODIUM FOR INJECTION (DIN 02524953), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Micafungin Sodium for Injection (micafungin sodium) is indicated for use in adults and children 4 months and older for:
>  Treatment of patients with Candidemia, Acute Disseminated Candidiasis, Candida

Source: [MICAFUNGIN SODIUM FOR INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00064616.PDF), section 1 INDICATIONS; DIN 02524953; product monograph date 2022-02-04; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-micafungin_sodium-1 -->

<!-- review:begin ca-lsmpcfr-20261225-micafungin_sodium-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for MICAFUNGIN SODIUM FOR INJECTION (DIN 02524953), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Micafungine sodique pour injection (micafungine sodique) est indiqué pour les adultes et les enfants de 4 mois et plus pour:
> • le traitement des patients qui souffrent de candidémie, de candidose disséminée aiguë, de péritonite causée par Candida et d’abcès infectieux. Micafungine sodique pour injection n’a pas été suffisamment évalué auprès de patients atteints d’endocardite, d’ostéomyélite ou de méningite causées par une infection à Candida.
> • le traitement des patients atteints de candidose œsophagienne.
> • la prophylaxie des infections à Candida chez les patients qui subissent une greffe de cellules souches hématopoïétiques.

Source: [MICAFUNGIN SODIUM FOR INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080190.PDF), section 1 INDICATIONS (French product monograph); DIN 02524953; product monograph date 2022-02-04; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-micafungin_sodium-1 -->

## Safety Considerations

Please refer to the package insert for safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no supporting trials or publications, and the mechanism (antifungal, no antibacterial activity, low urinary excretion of active drug) makes a benefit plausible at most for Candida urinary tract infection. Evidence is at L5.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from Health Canada
- Mechanism of action data confirmed from a curated source such as DrugBank
- Pharmacokinetic data on urinary and renal tissue concentrations
- Clinical or observational evidence in Candida urinary tract infection, including upper tract disease, to define a plausible target population

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism of action data were not available for this report" replaced with a sourced mechanism-of-action statement | No longer present after the report was regenerated (2026-12-22: Report regenerated on 2026-12-22; the original sentence is no longer on the page.; was: Statement that mechanism-of-action data were not available replaced with a sourced excerpt) | [DailyMed: Micafungin (micafungin sodium) prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=33e579c1-b315-44cb-a690-e2dd2cdf44ee) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for MICAFUNGIN SODIUM FOR INJECTION added as a quotation | Added a sourced section | [MICAFUNGIN SODIUM FOR INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00064616.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for MICAFUNGIN SODIUM FOR INJECTION added as a quotation | Added a sourced section | [MICAFUNGIN SODIUM FOR INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080190.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

