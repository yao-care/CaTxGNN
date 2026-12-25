---
layout: default
title: Carbetocin
parent: Model Prediction Only (L5)
nav_order: 157
evidence_level: L5
indication_count: 2
monitor_inn: "CARBETOCIN"
predicted_indications: ["isotretinoin-like syndrome", "Goodman syndrome"]
last_modified_at: 2026-11-24
description: "Carbetocin: predicted new indication isotretinoin-like syndrome (evidence level L5). In Canada: 2 DINs (2 marketed)"
---

# Carbetocin
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **2** 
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

## Carbetocin: oxytocin receptor agonist → isotretinoin-like syndrome
{: .text-alpha }

## One-Sentence Summary

Carbetocin is a long-acting oxytocin receptor agonist, used to prevent postpartum haemorrhage due to uterine atony.
The TxGNN model predicts it may be relevant to **isotretinoin-like syndrome**, but there are currently **0 clinical trials** and **0 publications** supporting this direction, so the prediction rests on the model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | isotretinoin-like syndrome |
| TxGNN Prediction Score | 0.9915 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of carbetocin as: Oxytocin receptor agonist ([ChEMBL CHEMBL3301668 (carbetocin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3301668), CC BY-SA 3.0; accessed 2026-11-19.) Carbetocin is known to act as an agonist at the oxytocin receptor (OXTR), and its clinical use is to prevent postpartum haemorrhage due to uterine atony. An intranasal formulation has also been under development for hyperphagia in Prader-Willi syndrome.

Isotretinoin-like syndrome is a congenital malformation condition resembling retinoic-acid embryopathy. No plausible rationale for oxytocin receptor agonism as a treatment for it can be drawn from the available data. The high model score (0.9915) is a computational output only, and it has not been corroborated by any trial or publication. The link should therefore be regarded as speculative.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02489244 | CARBETOCIN INJECTION | CARBETOCIN | Marketed |
| 02496526 | DURATOCIN | CARBETOCIN | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The table above lists each DIN with its current status in the DPD.

<!-- review:begin ca-lic-20261201s-carbetocin-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Both licences are currently valid." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-carbetocin-1 -->

<!-- review:begin ca-lsmpc-20261225-carbetocin-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for CARBETOCIN INJECTION (DIN 02489244), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Carbetocin Injection is indicated for:
> • the prevention of uterine atony and postpartum hemorrhage following cesarean section under epidural or spinal anaesthesia.

Source: [CARBETOCIN INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085265.PDF), section 1 INDICATIONS; DIN 02489244; product monograph date 2026-08-08; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-carbetocin-1 -->

<!-- review:begin ca-lsmpcfr-20261225-carbetocin-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for CARBETOCIN INJECTION (DIN 02489244), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> L’Injection de carbétocine est indiquée dans les cas suivants :
> • pour la prévention de l’atonie utérine et de l’hémorragie postpartum après une césarienne pratiquée sous anesthésie épidurale ou rachidienne.

Source: [CARBETOCIN INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085266.PDF), section 1 INDICATIONS (French product monograph); DIN 02489244; product monograph date 2026-08-08; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-carbetocin-1 -->

## Safety Considerations

- **Drug Interactions**: The only record compiled is pharmacological: carbetocin acts on the oxytocin receptor (OXTR). No drug–drug interaction with a specific co-medication has been recorded.

Please refer to the package insert for further safety information, including warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no supporting clinical trials or publications and no plausible mechanistic link, so the evidence level is L5 (model prediction only). It is not suitable for advancement at this stage.

**To proceed, the following is needed:**
- Mechanistic evidence connecting oxytocin receptor agonism to the pathology of isotretinoin-like syndrome
- Preclinical or clinical studies that directly address this disease
- Package insert warnings and contraindications from Health Canada for a safety review
- Confirmation of the routes of administration and dosage forms for the licensed products

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL3301668 (carbetocin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3301668) |
| 2026-12-01 | „Both licences are currently valid.“ → „The table above lists each DIN with its current status in the DPD.“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for CARBETOCIN INJECTION added as a quotation | Added a sourced section | [CARBETOCIN INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085265.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for CARBETOCIN INJECTION added as a quotation | Added a sourced section | [CARBETOCIN INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085266.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

