---
layout: default
title: Metoprolol Tartrate
parent: Model Prediction Only (L5)
nav_order: 724
evidence_level: L5
indication_count: 6
drugbank_id: DB00264
monitor_inn: "Metoprolol"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "Braddock syndrome", "chronic pulmonary heart disease", "trichotillomania"]
last_modified_at: 2026-12-22
description: "Metoprolol Tartrate: predicted new indication Malignant hypertensive renal disease (evidence level L5). In Canada: at least 20 DINs"
---

# Metoprolol Tartrate
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **6** 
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

## Metoprolol Tartrate: Malignant hypertensive renal disease
{: .text-alpha }

## One-Sentence Summary

Metoprolol tartrate is a beta-1 selective adrenergic blocker marketed in Canada under many single-ingredient licences. The TxGNN model predicts it may be useful for **malignant hypertensive renal disease**, but **no clinical trials and no publications** were found for this disease, so the prediction rests on the model alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Malignant hypertensive renal disease |
| TxGNN Prediction Score | 0.9991 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs on record: at least 20) |
| Number of DINs | at least 20 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for metoprolol tartrate: "Metoprolol is a beta 1 -selective (cardioselective) adrenergic receptor blocking agent. This preferential effect is not absolute, however, and at higher plasma concentrations, metoprolol also inhibits beta 2 -adrenoreceptors, chiefly located in the bronchial and vascular musculature." ([DailyMed: Lopressor (metoprolol tartrate) prescribing information, Validus Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0283bc9d-6998-493a-824a-d4c85f704111), label version 2023-09-14; accessed 2026-12-21.) Based on general pharmacology, metoprolol blocks beta-1 adrenergic receptors. This lowers heart rate, cardiac output and renin release, which could in principle reduce blood pressure in hypertensive kidney disease.

This link is plausible but weak. Metoprolol is not a first-line agent for malignant hypertension, which is normally managed with other, faster-acting treatments. No trials or publications specific to this disease were retrieved, so the high score is not backed by clinical data.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available.

---

## Canada Market Information

At least 20 single-ingredient metoprolol licences are currently valid, and the list may be partial. None of the records carries indication text, dosage form or manufacturer data. Examples of the licensed products:

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00618632 | APO-METOPROLOL | METOPROLOL TARTRATE | Marketed |
| 00618640 | APO-METOPROLOL | METOPROLOL TARTRATE | Marketed |
| 00648019 | PRO-METOPROLOL-L | METOPROLOL TARTRATE | Marketed |
| 00648027 | PRO-METOPROLOL-L | METOPROLOL TARTRATE | Marketed |
| 00648035 | TEVA-METOPROLOL | METOPROLOL TARTRATE | Marketed |
| 00648043 | TEVA-METOPROLOL | METOPROLOL TARTRATE | Marketed |
| 00751170 | APO-METOPROLOL (TYPE L) | METOPROLOL TARTRATE | Marketed |
| 00842656 | TEVA-METOPROLOL | METOPROLOL TARTRATE | Marketed |
| 02230803 | PMS-METOPROLOL-L | METOPROLOL TARTRATE | Marketed |
| 02230804 | PMS-METOPROLOL-L | METOPROLOL TARTRATE | Marketed |
| 02246010 | APO-METOPROLOL | METOPROLOL TARTRATE | Marketed |
| 02261898 | TEVA-METOPROLOL | METOPROLOL TARTRATE | Marketed |
| 02296713 | PRO-METOPROLOL | METOPROLOL TARTRATE | Marketed |
| 02315319 | RIVA-METOPROLOL-L | METOPROLOL TARTRATE | Marketed |
| 02315327 | RIVA-METOPROLOL-L | METOPROLOL TARTRATE | Marketed |
| 02350408 | METOPROLOL | METOPROLOL TARTRATE | Marketed |
| 02356813 | JAMP-METOPROLOL-L | METOPROLOL TARTRATE | Marketed |
| 02356821 | JAMP-METOPROLOL-L | METOPROLOL TARTRATE | Marketed |
| 02442116 | METOPROLOL-L | METOPROLOL TARTRATE | Marketed |
| 02442124 | METOPROLOL-L | METOPROLOL TARTRATE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

The data contain only part of the DINs for this ingredient; the list may be incomplete.

<!-- licenses:end -->

---

## Safety Considerations

Please refer to the package insert for safety information. No warning, contraindication or drug-interaction data were available in the data compiled for this report.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is very high (0.9991), but there is no trial or publication directly studying metoprolol in malignant hypertensive renal disease, so the evidence level is L5. Beta-blockers are also not a standard choice for this condition.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Mechanism of action data for metoprolol
- A targeted literature and trial search for beta-blockade in malignant hypertension with renal involvement
- Comparison against current standard therapy to judge whether metoprolol adds any value

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Lopressor (metoprolol tartrate) prescribing information, Validus Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0283bc9d-6998-493a-824a-d4c85f704111) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

