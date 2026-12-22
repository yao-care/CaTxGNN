---
layout: default
title: Dantrolene Sodium
parent: Model Prediction Only (L5)
nav_order: 285
evidence_level: L5
indication_count: 7
drugbank_id: DB01219
monitor_inn: "Dantrolene"
predicted_indications: ["moderate multiminicore disease with hand involvement", "King-Denborough syndrome", "congenital multicore myopathy with external ophthalmoplegia", "central core myopathy", "hypokalemic periodic paralysis", "thyrotoxic periodic paralysis", "myopathy, centronuclear"]
last_modified_at: 2026-12-22
description: "Dantrolene Sodium: predicted new indication Moderate multiminicore disease with hand involvement (evidence level L5). In Canada: 3 DINs (3 marketed)"
---

# Dantrolene Sodium
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **7** 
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

## Dantrolene Sodium: Moderate multiminicore disease with hand involvement
{: .text-alpha }

## One-Sentence Summary

Dantrolene sodium is a skeletal muscle relaxant that inhibits RyR1-mediated calcium release from the sarcoplasmic reticulum, and it is currently marketed in Canada.
The TxGNN model predicts it may be relevant to **moderate multiminicore disease with hand involvement**.
However, **0 clinical trials** and **0 publications** were found for this disease, so the prediction currently rests on the model score alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Moderate multiminicore disease with hand involvement |
| TxGNN Prediction Score | 0.9990 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 3 of 3) |
| Number of DINs | 3 (marketed: 3) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for dantrolene sodium: "In skeletal muscle, dantrolene sodium dissociates the excitation-contraction coupling, probably by interfering with the release of Ca ++ from the sarcoplasmic reticulum. The administration of intravenous dantrolene sodium to human volunteers is associated with loss of grip strength and weakness in the legs, as well as subjective CNS complaints (see also PRECAUTIONS, Information for Patients )." ([DailyMed: Revonto (dantrolene sodium) prescribing information, ProPharma Distribution](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3edcfad5-00ad-7587-e063-6394a90addf3), label version 2025-12-18; accessed 2026-12-21.) Dantrolene is nonetheless known to inhibit RyR1-mediated calcium release from the sarcoplasmic reticulum in skeletal muscle.

Multiminicore disease is frequently caused by variants in RYR1 (or SEPN1). Where RYR1 is the cause, a mechanistic link to dantrolene is plausible, because both involve the same calcium-release channel.

This link is theoretical. The subtype "with hand involvement" is highly specific, and no study was retrieved that tests dantrolene in any form of multiminicore disease. Weakness is the main feature of this disease. Reducing calcium release from the sarcoplasmic reticulum could therefore worsen muscle weakness rather than help it. Whether benefit would outweigh harm is unknown.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available.

---

## Canada Market Information

Three valid single-ingredient authorizations are recorded in Canada.

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 01997572 | DANTRIUM INTRAVENOUS | DANTROLENE SODIUM | Marketed |
| 01997602 | DANTRIUM CAPSULES | DANTROLENE SODIUM | Marketed |
| 02529998 | DANTROLENE SODIUM FOR INJECTION, USP | DANTROLENE SODIUM | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

## Safety Considerations

Please refer to the package insert for safety information.

One theoretical concern comes from the mechanism. Because dantrolene lowers calcium release in skeletal muscle, it could aggravate weakness in a disease where weakness is the dominant feature. No clinical data are available to assess this risk.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is high, but no clinical trial or publication directly studies this disease, so the evidence level is L5. The mechanistic link applies only to RYR1-related cases, and the possible worsening of weakness is an unresolved safety question.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications, which are currently missing and block safety screening
- Detailed mechanism-of-action data
- Preclinical or genotype-stratified evidence (e.g., RYR1-confirmed cases) showing benefit and not harm in multiminicore disease
- A literature review specific to this disease and its hand-involvement subtype

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism-of-action data are not currently available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Revonto (dantrolene sodium) prescribing information, ProPharma Distribution](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3edcfad5-00ad-7587-e063-6394a90addf3) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

