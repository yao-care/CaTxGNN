---
layout: default
title: Leuprolide Acetate
parent: Model Prediction Only (L5)
nav_order: 642
evidence_level: L5
indication_count: 2
drugbank_id: DB00007
monitor_inn: "Leuprolide"
predicted_indications: ["osteoarthritis", "pseudoachondroplasia"]
last_modified_at: 2026-12-22
description: "Leuprolide Acetate: predicted new indication Osteoarthritis (evidence level L5). In Canada: 12 DINs (12 marketed)"
---

# Leuprolide Acetate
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

## Leuprolide Acetate: Osteoarthritis
{: .text-alpha }

## One-Sentence Summary

Leuprolide acetate is a gonadotropin-releasing hormone (GnRH) agonist that is currently marketed in Canada.
The TxGNN model predicts it may be relevant to **osteoarthritis**, but there are **no registered clinical trials** and **no publication that directly studies this disease**, so the prediction rests on the model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Osteoarthritis |
| TxGNN Prediction Score | 0.9970 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 12 of 12) |
| Number of DINs | 12 (marketed: 12) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for leuprolide acetate: "Leuprolide acetate, a gonadotropin releasing hormone (GnRH) agonist, acts as an inhibitor of gonadotropin secretion when given continuously in therapeutic doses. Animal and human studies indicate that after an initial stimulation, chronic administration of leuprolide acetate results in suppression of testicular and ovarian steroidogenesis." ([DailyMed: Vabrinty (leuprolide acetate) prescribing information, URONOVA PHARMACEUTICALS, INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=008776cc-83f1-4f8c-819b-6471425da15f), label version 2026-04-30; accessed 2026-12-21.) Leuprolide is known as a GnRH agonist: with continuous exposure it desensitises the pituitary and suppresses gonadal sex steroids.

No credible mechanistic link to osteoarthritis has been established. Sex-steroid suppression and estrogen deficiency are generally associated with bone loss and possibly worse joint outcomes, so the direction of any effect on osteoarthritis is unclear and could even be harmful. The high score of 0.9970 is a network-based computational output only. It is not supported by clinical or mechanistic data and should not be read as evidence of benefit.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

The only publication retrieved does not study osteoarthritis. It is a case report on metastatic prostate cancer mimicking inflammatory breast carcinoma, so it offers no support for this prediction.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [20133250](https://pubmed.ncbi.nlm.nih.gov/20133250/) | 2010 | Case report | Clinical breast cancer | A 78-year-old man with metastatic prostatic adenocarcinoma presented with breast skin changes mimicking inflammatory breast carcinoma; not related to osteoarthritis |

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00836273 | LUPRON DEPOT | LEUPROLIDE ACETATE | Marketed |
| 00884502 | LUPRON DEPOT | LEUPROLIDE ACETATE | Marketed |
| 02230248 | LUPRON DEPOT | LEUPROLIDE ACETATE | Marketed |
| 02239833 | LUPRON DEPOT | LEUPROLIDE ACETATE | Marketed |
| 02239834 | LUPRON DEPOT | LEUPROLIDE ACETATE | Marketed |
| 02248239 | ELIGARD | LEUPROLIDE ACETATE | Marketed |
| 02248240 | ELIGARD | LEUPROLIDE ACETATE | Marketed |
| 02248999 | ELIGARD | LEUPROLIDE ACETATE | Marketed |
| 02268892 | ELIGARD | LEUPROLIDE ACETATE | Marketed |
| 02429977 | ZEULIDE DEPOT | LEUPROLIDE ACETATE | Marketed |
| 02462699 | ZEULIDE DEPOT | LEUPROLIDE ACETATE | Marketed |
| 02562855 | LUPRON DEPOT | LEUPROLIDE ACETATE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

All 12 licences in the local data are valid single-ingredient products; the five above are shown as examples.

## Safety Considerations

Please refer to the package insert for safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by the model score. No clinical trial or publication addresses osteoarthritis, and the known pharmacology (sex-steroid suppression) may point in an unfavourable direction for joint and bone health.

**To proceed, the following is needed:**
- Mechanism-of-action data and a plausible biological rationale linking GnRH agonism to osteoarthritis
- Package insert warnings and contraindications, to allow safety screening
- Any direct preclinical or clinical studies in osteoarthritis
- Assessment of whether the effects of long-term sex-steroid suppression on bone and joints outweigh any potential benefit

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism-of-action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Vabrinty (leuprolide acetate) prescribing information, URONOVA PHARMACEUTICALS, INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=008776cc-83f1-4f8c-819b-6471425da15f) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

