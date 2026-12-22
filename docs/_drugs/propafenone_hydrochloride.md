---
layout: default
title: Propafenone Hydrochloride
parent: Model Prediction Only (L5)
nav_order: 924
evidence_level: L5
indication_count: 6
drugbank_id: DB01182
monitor_inn: "Propafenone"
predicted_indications: ["manic bipolar affective disorder", "periodic paralysis with transient compartment-like syndrome", "Prinzmetal angina", "arrhythmogenic right ventricular cardiomyopathy", "nephrogenic syndrome of inappropriate antidiuresis", "trichotillomania"]
last_modified_at: 2026-12-22
description: "Propafenone Hydrochloride: predicted new indication Manic bipolar affective disorder (evidence level L5). In Canada: 6 DINs (6 marketed)"
---

# Propafenone Hydrochloride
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

## Propafenone Hydrochloride: Manic bipolar affective disorder
{: .text-alpha }

## One-Sentence Summary

Propafenone hydrochloride is a class 1C antiarrhythmic with sodium channel blocking and beta-adrenergic blocking activity.
The TxGNN model predicts it for **manic bipolar affective disorder**, but **no clinical trials** exist for this disease, and the 3 publications retrieved are an adverse-interaction review and two case reports that point toward a safety concern (propafenone-associated mania or psychosis) rather than a therapeutic effect.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Manic bipolar affective disorder |
| TxGNN Prediction Score | 0.9980 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 6 of 6) |
| Number of DINs | 6 (marketed: 6) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for propafenone hydrochloride: "Propafenone is a Class 1C antiarrhythmic drug with local anesthetic effects, and a direct stabilizing action on myocardial membranes. The electrophysiological effect of propafenone manifests itself in a reduction of upstroke velocity (Phase 0) of the monophasic action potential." ([DailyMed: propafenone hydrochloride prescribing information, Northstar Rx LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2ecd6452-ccc3-493f-9a4a-69f0fbf67a42), label version 2026-06-04; accessed 2026-12-21.) From general pharmacology, propafenone is a class 1C sodium channel blocker with beta-adrenergic blocking activity. No antimanic mechanism is established for either property.

The retrieved literature does not support the prediction. A 1985 case report describes mania that arose secondary to propafenone, and its author speculated that the drug's chemical similarity to bupropion might give it antidepressant-like activity and so produce affective side effects. A 2001 case report describes an organic psychosis from a venlafaxine-propafenone interaction in a patient with bipolar disorder. A 2020 review covers harmful interactions between antipsychotics and cardiovascular drugs. None of these shows a benefit in mania.

The high score (0.9980) is a computational ranking only. The existing signal suggests possible neuropsychiatric toxicity, which may be interaction-mediated, rather than a repurposing opportunity. No study that directly tests propafenone as a treatment for this disease was found, so the evidence level is L5.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [32124390](https://pubmed.ncbi.nlm.nih.gov/32124390/) | 2020 | Review | Pharmacological Reports | Evaluates harmful drug interactions between antipsychotics and cardiovascular medications in patients with bipolar disorder or schizophrenia and comorbid cardiovascular disease |
| [11949740](https://pubmed.ncbi.nlm.nih.gov/11949740/) | 2001 | Case report | International Journal of Psychiatry in Medicine | Organic psychosis caused by a venlafaxine-propafenone interaction in a patient with bipolar affective disorder |
| [2579063](https://pubmed.ncbi.nlm.nih.gov/2579063/) | 1985 | Case report | Journal of Clinical Psychiatry | Mania secondary to propafenone, described as a previously unrecognized complication |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00603708 | RYTHMOL | PROPAFENONE HYDROCHLORIDE | Marketed |
| 00603716 | RYTHMOL | PROPAFENONE HYDROCHLORIDE | Marketed |
| 02243324 | APO-PROPAFENONE | PROPAFENONE HYDROCHLORIDE | Marketed |
| 02243325 | APO-PROPAFENONE | PROPAFENONE HYDROCHLORIDE | Marketed |
| 02457164 | MYLAN-PROPAFENONE | PROPAFENONE HYDROCHLORIDE | Marketed |
| 02457172 | MYLAN-PROPAFENONE | PROPAFENONE HYDROCHLORIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

All 6 single-ingredient licences are valid. The table lists the first 5.

---

## Safety Considerations

- **Neuropsychiatric effects**: The retrieved case reports describe mania associated with propafenone and psychosis from a venlafaxine-propafenone interaction. These are isolated reports, but they argue for caution in patients with bipolar disorder.
- **Proarrhythmic risk**: Other literature compiled for this report describes QRS widening and incessant ventricular tachycardia with propafenone in structural heart disease, consistent with the known class 1C safety signal.

Please refer to the package insert for full warnings, contraindications and drug interaction information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The only evidence for manic bipolar affective disorder is a high model score. The cited publications describe propafenone causing mania or psychosis, not treating it, and no clinical trials exist.

**To proceed, the following is needed:**
- Mechanism of action data to assess any plausible antimanic pathway
- Package insert warnings and contraindications from Health Canada
- Evidence from studies that directly test propafenone in mania, which does not currently exist
- A review of the neuropsychiatric safety signal, including CYP2D6/CYP3A4 interaction-mediated effects

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism of action data is not available for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: propafenone hydrochloride prescribing information, Northstar Rx LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2ecd6452-ccc3-493f-9a4a-69f0fbf67a42) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

