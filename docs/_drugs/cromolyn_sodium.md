---
layout: default
title: Cromolyn Sodium
parent: Model Prediction Only (L5)
nav_order: 259
evidence_level: L5
indication_count: 10
drugbank_id: DB01003
monitor_inn: "Cromoglicic acid"
predicted_indications: ["ulcerative proctosigmoiditis", "nocardiosis", "rosacea conjunctivitis", "cap polyposis", "cutaneous photosensitivity-lethal colitis syndrome", "undetermined colitis", "pneumocystosis", "osteoarthritis", "allergic urticaria", "neonatal inflammatory skin and bowel disease"]
last_modified_at: 2026-12-22
description: "Cromolyn Sodium: predicted new indication Ulcerative proctosigmoiditis (evidence level L5). In Canada: 2 DINs (2 marketed)"
---

# Cromolyn Sodium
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

## Cromolyn Sodium: Ulcerative proctosigmoiditis
{: .text-alpha }

## One-Sentence Summary

Cromolyn sodium is a mast cell stabilizer that is currently marketed in Canada as an eye drop and as an oral product.
The TxGNN model predicts it may be useful for **ulcerative proctosigmoiditis**, but **no clinical trials and no relevant publications** were found to support this direction, so it remains a computational prediction only.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Ulcerative proctosigmoiditis |
| TxGNN Prediction Score | 0.9999 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for cromolyn sodium: "In vitro and in vivo animal studies have shown that cromolyn sodium inhibits the release of mediators from sensitized mast cells. Cromolyn sodium acts by inhibiting the release of histamine and leukotrienes (SRS-A) from the mast cell." ([DailyMed: Gastrocrom (cromolyn sodium) prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=00623958-a8fe-47d1-a0d2-0aa4e2f7966e), label version 2024-06-26; accessed 2026-12-22.) Based on general pharmacological knowledge, cromolyn is a mast cell stabilizer: it limits the release of inflammatory mediators from mast cells.

Mast cell activation has been discussed in inflammation of the colon in the ulcerative colitis spectrum. This gives a plausible link between a mast cell stabilizer and ulcerative proctosigmoiditis, which affects the rectum and sigmoid colon. Oral cromolyn is poorly absorbed into the bloodstream, which could in theory suit an effect limited to the gut. However, this link is unverified. No clinical trial or publication compiled for this report studies the drug in this disease, so the high score reflects model similarity only and should not be read as proof of benefit.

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
| 00500895 | NALCROM | CROMOLYN SODIUM | Marketed |
| 02009277 | CROMOLYN EYE DROPS | CROMOLYN SODIUM | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

## Safety Considerations

Please refer to the package insert for safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a very high model score, but there are no clinical trials or publications on this disease. Evidence is at the model-prediction level (L5), and the mechanistic link is plausible but unproven.

**To proceed, the following is needed:**
- A targeted literature search for mast cell stabilizers in ulcerative colitis and proctitis
- Mechanism of action data for cromolyn from a drug database
- The Health Canada package insert, to review warnings, contraindications and approved indications
- Assessment of whether an oral or rectal route and formulation are suitable for colonic disease
- If the above is supportive, design of an early-phase clinical study

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-22 | "Detailed mechanism of action data is not currently available for this drug" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Gastrocrom (cromolyn sodium) prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=00623958-a8fe-47d1-a0d2-0aa4e2f7966e) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

