---
layout: default
title: Desonide
parent: Model Prediction Only (L5)
nav_order: 265
evidence_level: L5
indication_count: 10
monitor_inn: "DESONIDE"
predicted_indications: ["polyp of vocal cord", "polyp of middle ear", "polyp of external auditory canal", "polyp of frontal sinus", "polyp of ureter", "polyp of vulva", "fibroepithelial polyp", "neoplastic polyp", "epulis", "uterine polyp"]
last_modified_at: 2026-11-24
description: "Desonide: predicted new indication polyp of vocal cord (evidence level L5). In Canada: 2 DINs (2 marketed)"
---

# Desonide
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

## Desonide: Low-potency topical corticosteroid → polyp of vocal cord
{: .text-alpha }

## One-Sentence Summary

Desonide is a low-potency topical corticosteroid marketed in Canada as single-ingredient products.
The TxGNN model predicts it may be relevant to **polyp of vocal cord**, with a score of 0.9991.
There are currently **0 clinical trials** and **0 publications** supporting this prediction, so it rests on the model output alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | polyp of vocal cord |
| TxGNN Prediction Score | 0.9991 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of desonide as: Glucocorticoid receptor agonist ([ChEMBL CHEMBL1201109 (desonide): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201109), CC BY-SA 3.0; accessed 2026-12-01.) Desonide is a low-potency topical corticosteroid with anti-inflammatory activity. Vocal cord polyps are often associated with chronic inflammation and edema, so a glucocorticoid effect is plausible in principle.

However, the available desonide formulations are topical dermatologic products (cream, ointment, lotion) and are not suited to delivery to the larynx. The link rests on the TxGNN prediction alone, with no clinical or literature support, and should be regarded as a hypothesis only.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02229315 | PDP-DESONIDE | DESONIDE | Marketed |
| 02229323 | PDP-DESONIDE | DESONIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-desonide-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for PDP-DESONIDE (DIN 02229315), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> pdp-DESONIDE (desonide) 0.05% topical preparations are intended for use in the management of acute or chronic dermatoses. They have been demonstrated to have anti-inflammatory activity when used topically in:
>  Atopic Dermatitis

Source: [PDP-DESONIDE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00060564.PDF), section 1 INDICATIONS; DIN 02229315; product monograph date 2021-03-26; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-desonide-1 -->

<!-- review:begin ca-lsmpcfr-20261225-desonide-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for PDP-DESONIDE (DIN 02229315), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Les préparations topiques pdp-DESONIDE (désonide) 0,05% sont destinées à être utilisées dans le traitement des dermatoses aiguës ou chroniques. Il a été démontré qu'ils ont une activité anti- inflammatoire lorsqu'ils sont utilisés par voie topique dans:
> • La dermatite atopique
> • Dermatite de contact (y compris Poison Ivy et Venenata)
> • Psoriasis
> • Eczéma (y compris l'eczéma nummulaire)
> • Neurodermatite
> • Dermatite séborrhéique
> • Lichen Simplex Chronicus (Lichen Planus)

Source: [PDP-DESONIDE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00061581.PDF), section 1 INDICATIONS (French product monograph); DIN 02229315; product monograph date 2021-03-26; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-desonide-1 -->

## Safety Considerations

Please refer to the package insert for safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
No clinical trials or publications support this prediction, the mechanism of action data are missing, and the available topical formulations are not suited to laryngeal delivery. The evidence is limited to the model prediction (L5).

**To proceed, the following is needed:**
- Package insert warnings and contraindications from Health Canada
- Mechanism of action data
- Any preclinical or clinical studies of corticosteroids in vocal cord polyps
- An assessment of a suitable delivery route and formulation for the larynx

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | "Detailed mechanism of action data is not currently available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt (revised 2026-12-01; earlier version kept in the record) | [ChEMBL CHEMBL1201109 (desonide): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201109) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for PDP-DESONIDE added as a quotation | Added a sourced section | [PDP-DESONIDE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00060564.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for PDP-DESONIDE added as a quotation | Added a sourced section | [PDP-DESONIDE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00061581.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

