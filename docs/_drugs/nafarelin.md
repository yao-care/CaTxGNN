---
layout: default
title: Nafarelin
parent: Model Prediction Only (L5)
nav_order: 640
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "NAFARELIN"
predicted_indications: ["Ambras type hypertrichosis universalis congenita", "malformation syndrome with odontal and/or periodontal component", "hypertrichosis (disease)", "pelvic organ prolapse", "syndrome with a Dandy-Walker malformation as major feature", "female genital tuberculosis", "physiological sexual disorder", "isolated genetic hair shaft abnormality", "dysplasia of cervix"]
description: "Nafarelin: predicted new indication Ambras type hypertrichosis universalis congenita (evidence level L5). In Canada: 1 DIN (1 marketed)"
---

# Nafarelin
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

## Nafarelin: Ambras type hypertrichosis universalis congenita
{: .text-alpha }

## One-Sentence Summary

Nafarelin is a GnRH (gonadotropin-releasing hormone) agonist originally used for endometriosis and central precocious puberty.
The TxGNN model predicts it may be effective for **Ambras type hypertrichosis universalis congenita**,
but **no clinical trials and no publications** currently support this prediction, so it rests on the model score alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Ambras type hypertrichosis universalis congenita |
| TxGNN Prediction Score | 0.9987 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for nafarelin: "Nafarelin acetate is a potent agonistic analog of gonadotropin-releasing hormone (GnRH). At the onset of administration, nafarelin stimulates the release of the pituitary gonadotropins, LH and FSH, resulting in a temporary increase of gonadal steroidogenesis." ([DailyMed: Synarel (nafarelin acetate) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d0aa57cb-d2f4-46d7-af43-7c8b06aa81a6), label version 2026-03-05; accessed 2026-11-19.) Based on known pharmacology, nafarelin is a GnRH receptor agonist. After an initial stimulation, it desensitizes the pituitary receptor and suppresses gonadal sex steroids. This explains its use in endometriosis and central precocious puberty.

Ambras syndrome is a congenital genetic disorder of hair growth with no established hormonal driver. The plausibility of a GnRH-mediated effect is therefore low. The prediction rests on a high model score (0.9987) only.

Other top predictions show a similar pattern. Hypertrichosis (generic) has a speculative link through androgen-dependent hair growth, but this fits hirsutism better than congenital hypertrichosis. "Central precocious puberty 1" is probably a genetic subtype of an existing indication, so it is an on-label extension rather than true repurposing. The one publication retrieved, for "physiological sexual disorder", concerns nafarelin versus danazol for endometriosis pain. It is indirect evidence at best.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

No literature is available for the lead prediction. One publication was retrieved for the rank 7 prediction (physiological sexual disorder):

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [7951404](https://pubmed.ncbi.nlm.nih.gov/7951404/) | 1994 | Clinical study (design not confirmed) | Int J Fertil Menopausal Stud | Compared nafarelin and danazol for dysmenorrhea, dyspareunia and pelvic pain in endometriosis; this is an already approved use and does not directly address a sexual disorder |

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02188783 | SYNAREL | NAFARELIN (NAFARELIN ACETATE) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-nafarelin-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for SYNAREL (DIN 02188783), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Synarel (nafarelin acetate) is indicated for hormonal management of endometriosis, including pain relief and reduction of endometriotic lesions. Experience with Synarel for the management of endometriosis has been limited to women 18 years of age and older and treated for 6 months.

Source: [SYNAREL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00033391.PDF), section 1 INDICATIONS; DIN 02188783; product monograph date 2016-01-19; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-nafarelin-1 -->

<!-- review:begin ca-lsmpcfr-20261225-nafarelin-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for SYNAREL (DIN 02188783), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Synarel (acétate de nafaréline) est indiqué pour l'hormonothérapie de l'endométriose, y compris le soulagement de la douleur et la réduction de la dimension et du nombre des plaques d'endométriose. L'expérience du traitement de l'endométriose avec Synarel s'est limitée à des femmes âgées de 18 ans et plus traitées pendant 6 mois. Il n'existe aucune indication selon laquelle les taux de grossesse sont accrus ou affectés par son usage.

Source: [SYNAREL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00033557.PDF), section 1 INDICATIONS (French product monograph); DIN 02188783; product monograph date 2016-01-19; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-nafarelin-1 -->

## Safety Considerations

- **Knowledge-graph contraindication signals** (not label text): hypertensive disorder, hypertension, hyperglycemia, osteoporosis, postmenopausal osteoporosis, diabetes mellitus, diabetic ketoacidosis, substance abuse/dependence, obesity disorder, monogenic obesity.
- **Drug interactions**: No drug-drug interactions were identified. The only pharmacology record is the expected target, the GnRH1 receptor (GNRHR).

Please refer to the package insert for the official warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is very high (0.9987), but there are no clinical trials or publications, and the mechanism is implausible for a congenital hair-growth disorder. The evidence level is L5.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Detailed mechanism-of-action data
- A literature and trial search specific to Ambras syndrome and hypertrichosis
- Review of whether "central precocious puberty 1" should be mapped to the existing approved indication, as it may be a more practical direction than the lead prediction

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Synarel (nafarelin acetate) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d0aa57cb-d2f4-46d7-af43-7c8b06aa81a6) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for SYNAREL added as a quotation | Added a sourced section | [SYNAREL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00033391.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for SYNAREL added as a quotation | Added a sourced section | [SYNAREL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00033557.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

