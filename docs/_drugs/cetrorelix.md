---
layout: default
title: Cetrorelix
parent: Model Prediction Only (L5)
nav_order: 178
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Cetrorelix: predicted new indication hypertrichosis (evidence level L5). Approved use: Prevention of premature LH surges in women undergoing controlled ovar…"
monitor_inn: "CETRORELIX"
predicted_indications: ["hypertrichosis (disease)", "Ambras type hypertrichosis universalis congenita", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "isolated genetic hair shaft abnormality", "persistent fetal circulation syndrome", "familial isolated trichomegaly", "familial male-limited precocious puberty", "aromatase excess syndrome", "centra precocious puberty 1"]
---

# Cetrorelix
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **10** 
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

## Cetrorelix: From Ovarian Stimulation Support to Hypertrichosis
{: .text-alpha }

## One-Sentence Summary

Cetrorelix is a GnRH (gonadotropin-releasing hormone) antagonist used in fertility treatment to prevent premature LH surges during controlled ovarian stimulation.
The TxGNN model predicts it may be effective for **hypertrichosis**, but there are currently **0 clinical trials** and **0 publications** supporting this direction.
This prediction is based on model output only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Prevention of premature LH surges in women undergoing controlled ovarian stimulation (the Health Canada licence text is not available; this is based on pharmacology reference data) |
| Predicted New Indication | Hypertrichosis |
| TxGNN Prediction Score | 0.9998 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for cetrorelix: "GnRH induces the production and release of luteinizing hormone (LH) and follicle stimulating hormone (FSH) from the gonadotrophic cells of the anterior pituitary. Due to a positive estradiol (E2) feedback at midcycle, GnRH liberation is enhanced resulting in an LH-surge." ([DailyMed: Cetrotide (cetrorelix acetate) prescribing information, EMD Serono, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=aca7768e-28a7-4027-b1d8-e66247665f79), label version 2025-09-22; accessed 2026-11-19.) Based on known pharmacology, cetrorelix blocks the GnRH1 receptor (encoded by *GNRHR*). This suppresses LH and FSH release and lowers downstream sex-steroid (androgen and estrogen) production.

In theory, lowering androgens could reduce androgen-driven hair growth (hirsutism). However, hypertrichosis is generally not androgen-dependent. It is often genetic or drug-induced, so the mechanistic link is speculative. The very high TxGNN score (0.9998) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

Other top-ranked predictions are also poorly supported mechanistically:
- **Ambras-type hypertrichosis, isolated hair shaft abnormalities, familial trichomegaly:** these are developmental or genetic hair disorders that GnRH antagonism does not address.
- **Dental/periodontal malformation syndromes, Dandy-Walker–related syndromes, persistent fetal circulation:** no plausible mechanism.
- **Familial male-limited precocious puberty, aromatase excess syndrome:** related to the sex-hormone axis but mismatched. The pathology lies downstream of the pituitary or outside the gonads.
- **Central precocious puberty (rank 10):** the most biologically credible prediction. The disease is driven by premature activation of the hypothalamic-pituitary-gonadal axis, and GnRH axis suppression is pharmacologically coherent. The standard of care, however, is GnRH agonists. No trial or literature data were supplied for cetrorelix in children, and its short-acting formulation limits practicality. It is flagged as a research question.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02247766 | CETROTIDE | CETRORELIX (CETRORELIX ACETATE) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-cetrorelix-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for CETROTIDE (DIN 02247766), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> CETROTIDE® (cetrorelix for injection) is indicated for the prevention of premature ovulation in patients undergoing controlled ovarian stimulation.

Source: [CETROTIDE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00051777.PDF), section 1 INDICATIONS; DIN 02247766; product monograph date 2019-06-13; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-cetrorelix-1 -->

<!-- review:begin ca-lsmpcfr-20261225-cetrorelix-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for CETROTIDE (DIN 02247766), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> CETROTIDEMD (cétrorélix pour injection) est indiqué pour la prévention de l’ovulation prématurée chez les patientes qui sont soumises à une stimulation ovarienne contrôlée.

Source: [CETROTIDE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00052227.PDF), section 1 INDICATIONS (French product monograph); DIN 02247766; product monograph date 2019-06-13; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-cetrorelix-1 -->

## Safety Considerations

- **Drug Interactions:** No drug-drug interactions were identified. The only record is pharmacological: cetrorelix acts on the human GnRH1 receptor and is used to inhibit premature LH surges in women undergoing controlled ovarian stimulation.

Please refer to the package insert for other safety information, including warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a computational score, with no clinical trials or literature, and the mechanistic link to hypertrichosis is weak. Package-insert safety data have also not been obtained.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Detailed mechanism-of-action data (for example from DrugBank)
- Literature and trial searches for hypertrichosis, and separately for central precocious puberty, the most plausible candidate
- Assessment of route and formulation suitability, including pediatric suitability if central precocious puberty is pursued

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Cetrotide (cetrorelix acetate) prescribing information, EMD Serono, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=aca7768e-28a7-4027-b1d8-e66247665f79) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for CETROTIDE added as a quotation | Added a sourced section | [CETROTIDE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00051777.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for CETROTIDE added as a quotation | Added a sourced section | [CETROTIDE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00052227.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

