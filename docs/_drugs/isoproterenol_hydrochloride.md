---
layout: default
title: Isoproterenol Hydrochloride
parent: Model Prediction Only (L5)
nav_order: 587
evidence_level: L5
indication_count: 10
drugbank_id: DB01064
monitor_inn: "Isoprenaline"
predicted_indications: ["nasal cavity disease", "headache disorder", "pharyngitis", "acute laryngopharyngitis", "trigeminal autonomic cephalalgia", "bronchial disease", "endobronchial leiomyoma", "allergic urticaria", "endobronchial lipoma", "bronchus adenoma"]
last_modified_at: 2026-12-22
description: "Isoproterenol Hydrochloride: predicted new indication Nasal cavity disease (evidence level L5). In Canada: 3 DINs (3 marketed)"
---

# Isoproterenol Hydrochloride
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

## Isoproterenol Hydrochloride: Nasal cavity disease
{: .text-alpha }

## One-Sentence Summary

Isoproterenol hydrochloride is a non-selective beta-adrenergic agonist, available in Canada as an injection.
The TxGNN model predicts it may be useful for **nasal cavity disease**, but **no clinical trials** and only **1 publication** (a case report unrelated to nasal disease) are available.
The prediction therefore rests almost entirely on the model score.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Nasal cavity disease |
| TxGNN Prediction Score | 0.9995 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 3 of 3) |
| Number of DINs | 3 (marketed: 3) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for isoproterenol hydrochloride: "Isoproterenol is a potent nonselective beta-adrenergic agonist with very low affinity for alpha‑adrenergic receptors." ([DailyMed: isoproterenol hydrochloride prescribing information, KVK-Tech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=051acbc2-7bf8-4059-e063-6394a90a115b), label version 2026-11-12; accessed 2026-12-22.) Isoproterenol is generally known as a non-selective beta-1/beta-2 adrenergic agonist. Beta-receptor-mediated vasoconstriction or decongestion in nasal mucosa is conceivable, but no data compiled here support it.

The only publication retrieved is a case report of coronary artery spasm and ventricular tachycardia during surgery, in a patient whose nasal cavity had been soaked with epinephrine before intubation. It does not study isoproterenol in nasal disease. The high score of 0.9995 is therefore not backed by clinical evidence, and the prediction should be treated as a hypothesis only.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [14711196](https://pubmed.ncbi.nlm.nih.gov/14711196/) | 2003 | Case report | Japanese Heart Journal | Perioperative ventricular tachycardia in a 26-year-old man after nasal epinephrine soaking and nasal intubation; coronary artery spasm identified. Not about treating nasal disease. |

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00897639 | ISOPROTERENOL HYDROCHLORIDE INJECTION USP | ISOPROTERENOL HYDROCHLORIDE | Marketed |
| 02502615 | ISOPROTERENOL HYDROCHLORIDE INJECTION USP | ISOPROTERENOL HYDROCHLORIDE | Marketed |
| 02502623 | ISOPROTERENOL HYDROCHLORIDE INJECTION USP | ISOPROTERENOL HYDROCHLORIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

## Safety Considerations

Please refer to the package insert for safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a very high model score but no clinical trials and no publication that studies the drug in nasal cavity disease. The one retrieved paper is unrelated to this use, so the evidence level is L5.

**To proceed, the following is needed:**
- Mechanism of action data and a plausible pathway linking beta-adrenergic agonism to nasal pathology
- Package insert warnings and contraindications from Health Canada
- Preclinical or clinical studies that directly address nasal cavity disease
- A cardiovascular safety assessment, given the drug's known cardiac effects

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-22 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: isoproterenol hydrochloride prescribing information, KVK-Tech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=051acbc2-7bf8-4059-e063-6394a90a115b) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

