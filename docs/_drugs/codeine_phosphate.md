---
layout: default
title: Codeine Phosphate
parent: Model Prediction Only (L5)
nav_order: 251
evidence_level: L5
indication_count: 3
drugbank_id: DB00318
monitor_inn: "Codeine"
predicted_indications: ["nasal cavity disease", "trigeminal autonomic cephalalgia", "allergic urticaria"]
last_modified_at: 2026-12-22
description: "Codeine Phosphate: predicted new indication Nasal cavity disease (evidence level L5). In Canada: at least 20 DINs"
---

# Codeine Phosphate
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **3** 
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

## Codeine Phosphate: Nasal cavity disease
{: .text-alpha }

## One-Sentence Summary

Codeine phosphate is an opioid medicine with many single-ingredient and combination products on the Canadian market.
The TxGNN model predicts it may be relevant to **nasal cavity disease**, but there are **0 clinical trials** and only **1 publication** (a case report in which codeine-containing material was the cause of a nasal problem, not a treatment), so the prediction has essentially no supporting evidence.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Nasal cavity disease |
| TxGNN Prediction Score | 0.9993 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs on record: at least 18; cancelled: 2) |
| Number of DINs | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for codeine phosphate: "Codeine sulfate is an opioid agonist relatively selective for the mu-opioid receptor, but with a much weaker affinity than morphine. The analgesic properties of codeine have been speculated to come from its conversion to morphine, although the exact mechanism of analgesic action remains unknown." ([DailyMed: codeine sulfate prescribing information, Lannett Company, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5819bdf7-300e-45b8-8f3a-447b53656293), label version 2026-01-16; accessed 2026-12-21.) Codeine is generally known as a mu-opioid receptor agonist with pain-relieving and cough-suppressing effects.

These actions give no plausible therapeutic rationale for a nasal cavity disease. The only retrieved publication (PMID 17315836) describes a rhinolith (a nasal stone) that formed around an impacted foreign body, which turned out to be a hardened mixture of codeine and opium. In that report, the drug-related material caused the nasal problem; it did not treat it.

The very high TxGNN score (0.9993) is therefore not backed by clinical or mechanistic evidence. It should be read as a model output only and treated with caution.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|------|------|---------|--------------|
| [17315836](https://pubmed.ncbi.nlm.nih.gov/17315836/) | 2007 | Case report | Ear, Nose & Throat Journal | A 21-year-old man had a unilateral rhinolith formed around a foreign body, a hardened codeine and opium mixture ("opioma"); the drug was the cause of the condition, not a treatment |

## Canada Market Information

The list below is partial (at least 20 licences exist). Indication text and dosage forms are not recorded in the local data for these products.

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00050024 | CODEINE PHOSPHATE SYRUP | CODEINE PHOSPHATE | Marketed |
| 00380571 | LINCTUS CODEINE BLANC | CODEINE PHOSPHATE | Marketed |
| 00535230 | CALMYLIN | AMMONIUM CHLORIDE; CODEINE PHOSPHATE; DIPHENHYDRAMINE HYDROCHLORIDE | Marketed |
| 00593435 | TEVA-CODEINE | CODEINE PHOSPHATE | Marketed |
| 00593451 | TEVA-CODEINE | CODEINE PHOSPHATE | Marketed |
| 00608882 | TEVA-EMTEC-30 | ACETAMINOPHEN; CODEINE PHOSPHATE | Marketed |
| 00621463 | TEVA-LENOLTEC NO. 4 | ACETAMINOPHEN; CODEINE PHOSPHATE | Marketed |
| 00690074 | COUGH SYRUP | AMMONIUM CHLORIDE; CODEINE PHOSPHATE; DIPHENHYDRAMINE HYDROCHLORIDE | Marketed |
| 00789828 | TRIATEC-30 | ACETAMINOPHEN; CODEINE PHOSPHATE | Marketed |
| 00816027 | PMS-ACETAMINOPHEN WITH CODEINE ELIXIR | ACETAMINOPHEN; CODEINE PHOSPHATE | Marketed |
| 02009757 | CODEINE 30 | CODEINE PHOSPHATE | Marketed |
| 02154234 | ACETAMINOPHEN, CAFFEINE AND CODEINE PHOSPHATE TABLETS | ACETAMINOPHEN; CAFFEINE; CODEINE PHOSPHATE | Marketed |
| 02163748 | CODEINE CONTIN 100MG CONTROLLED RELEASE TAB | CODEINE (CODEINE MONOHYDRATE, CODEINE SULFATE TRIHYDRATE) | Marketed |
| 02163780 | CODEINE CONTIN 150MG CONTROLLED RELEASE TAB | CODEINE (CODEINE MONOHYDRATE, CODEINE SULFATE TRIHYDRATE) | Marketed |
| 02163799 | CODEINE CONTIN 200MG CONTROLLED RELEASE TAB | CODEINE (CODEINE MONOHYDRATE, CODEINE SULFATE TRIHYDRATE) | Marketed |
| 02169126 | TEVA-COTRIDIN | CODEINE PHOSPHATE; PSEUDOEPHEDRINE HYDROCHLORIDE; TRIPROLIDINE HYDROCHLORIDE | Marketed |
| 02198630 | CALMYLIN ACE | CODEINE PHOSPHATE; GUAIFENESIN; PHENIRAMINE MALEATE | Marketed |
| 02230302 | CODEINE CONTIN 50MG CONTROLLED RELEASE TAB | CODEINE (CODEINE MONOHYDRATE, CODEINE SULFATE TRIHYDRATE) | Marketed |
| 02047667 | MERSYNDOL WITH CODEINE | ACETAMINOPHEN; CODEINE PHOSPHATE; DOXYLAMINE SUCCINATE | Cancelled post market |
| 02099748 | COUGH SYRUP WITH CODEINE | CODEINE PHOSPHATE; GUAIFENESIN; PSEUDOEPHEDRINE HYDROCHLORIDE | Cancelled post market |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

The data contain only part of the DINs for this ingredient; the list may be incomplete.

<!-- licenses:end -->

## Safety Considerations

Please refer to the package insert for safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction for nasal cavity disease rests only on a model score. The single publication is a case report in which codeine-containing material caused a nasal problem, there are no clinical trials, and there is no credible mechanistic link. Evidence is at the model-prediction-only level (L5).

**To proceed, the following is needed:**
- A plausible mechanistic rationale for codeine in nasal cavity disease
- Any clinical or preclinical study directly addressing codeine as a treatment for this condition
- Health Canada package insert warnings and contraindications
- Mechanism of action data (for example from DrugBank)

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: codeine sulfate prescribing information, Lannett Company, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5819bdf7-300e-45b8-8f3a-447b53656293) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

