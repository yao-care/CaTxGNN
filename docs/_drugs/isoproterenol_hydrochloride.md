---
layout: default
title: Isoproterenol Hydrochloride
parent: Model Prediction Only (L5)
nav_order: 586
evidence_level: L5
indication_count: 10
drugbank_id: DB01064
monitor_inn: "Isoprenaline"
predicted_indications: ["nasal cavity disease", "headache disorder", "pharyngitis", "acute laryngopharyngitis", "trigeminal autonomic cephalalgia", "bronchial disease", "endobronchial leiomyoma", "allergic urticaria", "endobronchial lipoma", "bronchus adenoma"]
last_modified_at: 2026-12-23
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

Isoproterenol hydrochloride is a non-selective beta-adrenergic agonist that is currently marketed in Canada as an injection.
The TxGNN model predicts it may be relevant to **nasal cavity disease**, with a score of 0.9995.
The prediction has **no registered clinical trials** and **1 publication** behind it. That publication is a case report that does not study treatment of nasal disease, so this is a model-only prediction.

---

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

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for isoproterenol hydrochloride: "Isoproterenol is a potent nonselective beta-adrenergic agonist with very low affinity for alpha‑adrenergic receptors." ([DailyMed: isoproterenol hydrochloride prescribing information, KVK-Tech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=051acbc2-7bf8-4059-e063-6394a90a115b), label version 2026-11-12; accessed 2026-12-22.) Isoproterenol is known as a non-selective beta-adrenergic agonist. In theory, beta-adrenergic stimulation could influence nasal vascular tone and mucosal secretion, which is the only mechanistic link that can be drawn to nasal conditions.

There is no direct evidence behind this link. The only linked publication is a case report of perioperative ventricular tachycardia in a patient whose nasal cavity had been soaked with epinephrine before intubation. It concerns a cardiac event, not treatment of a nasal disease. The high TxGNN score is therefore best read as a model output without clinical support.

Systemic beta-agonist exposure also carries cardiovascular effects. Any nasal application would need a route and formulation rationale, and none has been established.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [14711196](https://pubmed.ncbi.nlm.nih.gov/14711196/) | 2003 | Case report | Japanese Heart Journal | A 26-year-old man developed ventricular tachycardia after nasal intubation with the nasal cavity soaked in 1:100,000 epinephrine. Work-up pointed to coronary artery spasm. It does not test isoproterenol as a treatment for nasal disease. |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00897639 | ISOPROTERENOL HYDROCHLORIDE INJECTION USP | ISOPROTERENOL HYDROCHLORIDE | Marketed |
| 02502615 | ISOPROTERENOL HYDROCHLORIDE INJECTION USP | ISOPROTERENOL HYDROCHLORIDE | Marketed |
| 02502623 | ISOPROTERENOL HYDROCHLORIDE INJECTION USP | ISOPROTERENOL HYDROCHLORIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-isoproterenol_hydrochloride-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for ISOPROTERENOL HYDROCHLORIDE INJECTION USP (DIN 02502615), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Symptomatic relief of bronchial asthma and in cases of emphysema, bronchitis and other chronic bronchopulmonary disorders in which bronchospasm is a complicating factor.
> Injectable form is particularly suitable for the treatment and prevention of (1) Adams-Stokes syndrome and other episodes of heart-block, except when caused by ventricular tachycardia of fibrillation (2) cardiac arrest (3) carotid sinus hypersensitivity (4) ventricular tachycardia and fibrillation (5) laryngobronchospasm during anesthesia (6) as adjunctive therapy in shock.

Source: [ISOPROTERENOL HYDROCHLORIDE INJECTION USP — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00064254.PDF), section 1 INDICATIONS; DIN 02502615; product monograph date 2022-01-04; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-isoproterenol_hydrochloride-1 -->

## Safety Considerations

Please refer to the package insert for safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is high, but no trial or publication studies isoproterenol in nasal cavity disease. The single linked report is an unrelated cardiac case, so the evidence level is L5.

**To proceed, the following is needed:**
- Mechanism of action data to support a pharmacological rationale for nasal tissue
- Package insert warnings and contraindications, which are not yet available in the compiled data
- Preclinical or early clinical studies directly addressing nasal cavity disease
- An assessment of route and formulation compatibility, since the marketed product is an injection
- A cardiovascular safety review for any new use

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-22 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: isoproterenol hydrochloride prescribing information, KVK-Tech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=051acbc2-7bf8-4059-e063-6394a90a115b) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for ISOPROTERENOL HYDROCHLORIDE INJECTION USP added as a quotation | Added a sourced section | [ISOPROTERENOL HYDROCHLORIDE INJECTION USP — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00064254.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

