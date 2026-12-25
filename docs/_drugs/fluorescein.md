---
layout: default
title: Fluorescein
parent: Model Prediction Only (L5)
nav_order: 396
drugbank_id: DB00693
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Fluorescein: predicted new indication Prinzmetal angina (evidence level L5). Approved use: Not stated in the available licence data"
monitor_inn: "Fluorescein"
predicted_indications: ["Prinzmetal angina", "antithrombin deficiency type 2", "rheumatoid arthritis", "factor 5 excess with spontaneous thrombosis", "hemoglobinopathy", "heparin cofactor 2 deficiency", "thrombophilia", "hyperthyroidism", "partial deletion of the short arm of chromosome 16", "beta-thalassemia with other manifestations"]
---

# Fluorescein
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

## Fluorescein: From a Diagnostic Dye to Prinzmetal Angina
{: .text-alpha }

## One-Sentence Summary

Fluorescein is a diagnostic fluorescent dye used for angiography and ocular surface staining, and it is listed in the Health Canada Drug Product Database (DPD).
The TxGNN model (deep learning) predicts it may be effective for **Prinzmetal angina** with a very high score, which may reflect similarities the model learned between related diseases, not biological evidence, and **no clinical trials and no supporting publications** currently back this prediction.
The literature retrieved for other top predictions describes fluorescein only as a diagnostic tool, not as a treatment.

<!-- review:begin ca-lic-20261201s-fluorescein-1 -->

> **Review correction (2026-12-01)**: Originally stated: "and it is marketed in Canada under 3 licences." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-fluorescein-1 -->

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the available licence data (known use: diagnostic angiography and ocular surface staining) |
| Predicted New Indication | Prinzmetal angina |
| TxGNN Prediction Score | 0.9981 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 3 of 3) |
| Number of DINs | 3 (marketed: 3) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for fluorescein: "Fluorescein sodium responds to electromagnetic radiation and light between the wavelengths of 465 to 490 nm and fluoresces, i.e., emits light at wavelengths of 520 to 530 nm. Thus, the hydrocarbon is excited by blue light and emits light that appears yellowish green." ([DailyMed: Ak-Fluor (fluorescein) prescribing information, Long Grove Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=73511e79-c050-4dc0-aa2f-a79ed320b5b0), label version 2026-02-26; accessed 2026-11-19.) Fluorescein is a diagnostic fluorescent dye used in retinal angiography and for staining the ocular surface. It has no known vasodilatory or anti-vasospastic activity.

No plausible mechanistic link to Prinzmetal angina has been identified. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence; it is not backed by clinical or literature evidence. Other top-ranked predictions (antithrombin deficiency type 2, factor 5 excess, heparin cofactor 2 deficiency, partial deletion of chromosome 16p, beta-thalassemia) likewise have no identified mechanism.

For the predictions where literature was retrieved (rheumatoid arthritis, hemoglobinopathy, thrombophilia, hyperthyroidism), the papers describe fluorescein angiography or staining as a way to **detect or monitor** eye complications. These are diagnostic uses, not disease-modifying treatment, so they do not support a repurposing claim.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available for Prinzmetal angina.

For context, the literature retrieved for lower-ranked predictions is diagnostic or descriptive only (for example, sickle cell retinopathy imaging reviews and ocular findings in rheumatoid arthritis and thyroid eye disease). It does not show a therapeutic effect of fluorescein.

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00505005 | FLUORESCITE | FLUORESCEIN (FLUORESCEIN SODIUM) | Marketed |
| 02148390 | MINIMS FLUORESCEIN SODIUM | FLUORESCEIN SODIUM | Marketed |
| 02160773 | DIOFLUOR STRIPS | FLUORESCEIN SODIUM | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-fluorescein-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for FLUORESCITE (DIN 00505005), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> FLUORESCITE is indicated in:
> • Diagnostic fluorescein angiography
> • Angioscopy of the fundus and of the iris vasculature

Source: [FLUORESCITE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082487.PDF), section 1 INDICATIONS; DIN 00505005; product monograph date 2025-11-07; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-fluorescein-1 -->

<!-- review:begin ca-lsmpcfr-20261225-fluorescein-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for FLUORESCITE (DIN 00505005), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> FLUORESCITE est indiqué pour :
> • l’angiographie diagnostique à la fluorescéine
> • l’angioscopie du fond de l’œil et du système vasculaire de l’iris

Source: [FLUORESCITE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082775.PDF), section 1 INDICATIONS (French product monograph); DIN 00505005; product monograph date 2025-11-07; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-fluorescein-1 -->

## Safety Considerations

Please refer to the package insert for safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The Prinzmetal angina prediction rests on a model score alone (L5), with no trials, no literature and no plausible mechanism. Fluorescein's established role is diagnostic, so none of the top 10 predictions currently justifies a therapeutic repurposing effort.

**To proceed, the following is needed:**
- A plausible pharmacological mechanism linking fluorescein to coronary vasospasm (and mechanism of action data in general)
- Package insert warnings and contraindications from Health Canada, plus approved indication text and dosage forms for each DIN
- Any preclinical or clinical evidence of therapeutic (not diagnostic) activity
- Confirmation that a diagnostic dye can be developed for systemic therapeutic use, including route and dose compatibility

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Ak-Fluor (fluorescein) prescribing information, Long Grove Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=73511e79-c050-4dc0-aa2f-a79ed320b5b0) |
| 2026-12-01 | „and it is marketed in Canada under 3 licences.“ → „and it is listed in the Health Canada Drug Product Database (DPD).“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for FLUORESCITE added as a quotation | Added a sourced section | [FLUORESCITE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082487.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for FLUORESCITE added as a quotation | Added a sourced section | [FLUORESCITE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082775.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

