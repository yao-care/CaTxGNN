---
layout: default
title: Sotalol Hydrochloride
parent: Model Prediction Only (L5)
nav_order: 1029
evidence_level: L5
indication_count: 6
drugbank_id: DB00489
monitor_inn: "Sotalol"
predicted_indications: ["sick sinus syndrome 2, autosomal dominant", "Wildervanck syndrome", "sarcoglycanopathy", "stroke disorder", "manic bipolar affective disorder", "macrocephaly, dysmorphic facies, and psychomotor retardation"]
last_modified_at: 2026-12-22
description: "Sotalol Hydrochloride: predicted new indication Sick sinus syndrome 2, autosomal dominant (evidence level L5). In Canada: 6 DINs (5 marketed, 1 dormant)"
---

# Sotalol Hydrochloride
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

## Sotalol Hydrochloride: Sick sinus syndrome 2, autosomal dominant
{: .text-alpha }

## One-Sentence Summary

Sotalol hydrochloride is an antiarrhythmic drug that combines potassium-channel (class III) and beta-adrenergic blocking activity.
The TxGNN model predicts it may be relevant to **sick sinus syndrome 2, autosomal dominant**, but **no clinical trials and no publications** were found for this disease, so the prediction rests on the model alone.
The mechanism also points to potential harm rather than benefit.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Sick sinus syndrome 2, autosomal dominant |
| TxGNN Prediction Score | 0.9976 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 5 of 6; dormant: 1) |
| Number of DINs | 6 (marketed: 5) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for sotalol hydrochloride: "Sotalol has both beta-adrenoreceptor blocking (Vaughan Williams Class II) and cardiac action potential duration prolongation (Vaughan Williams Class III) antiarrhythmic properties. The two isomers of sotalol have similar Class III antiarrhythmic effects, while the l-isomer is responsible for virtually all of the beta-blocking activity." ([DailyMed: Betapace (sotalol hydrochloride) prescribing information, Legacy Pharma USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a6a7702f-36c9-45db-b640-453dc324baee), label version 2024-12-16; accessed 2026-12-21.) Sotalol is generally known as a class III antiarrhythmic with beta-blocking activity that prolongs the QT interval.

The prediction most likely reflects shared ion-channel and cardiac-conduction nodes (for example HCN4) in the model, not a true therapeutic link. Beta-blockade and QT prolongation can worsen sinus node dysfunction and bradycardia, and sotalol is generally avoided in sick sinus syndrome unless a pacemaker is in place. The mechanism therefore suggests possible harm, not benefit.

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
| 02167794 | APO-SOTALOL | SOTALOL HYDROCHLORIDE | Marketed |
| 02210428 | APO-SOTALOL | SOTALOL HYDROCHLORIDE | Marketed |
| 02238326 | PMS-SOTALOL - 80 MG | SOTALOL HYDROCHLORIDE | Marketed |
| 02565404 | AMB-SOTALOL | SOTALOL HYDROCHLORIDE | Marketed |
| 02565412 | AMB-SOTALOL | SOTALOL HYDROCHLORIDE | Marketed |
| 02238327 | PMS-SOTALOL - 160 MG | SOTALOL HYDROCHLORIDE | Dormant |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The sixth licence, AMB-SOTALOL (02565412), is not shown here because the table lists at most five.

---

## Safety Considerations

Please refer to the package insert for safety information.

Note from the mechanistic review: sotalol can worsen sinus node dysfunction and bradycardia, so use in sick sinus syndrome without a pacemaker is a particular concern.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no supporting trials or literature, and the pharmacology suggests sotalol could aggravate sick sinus syndrome rather than treat it. The high score is most likely a model artifact.

**To proceed, the following is needed:**
- Any direct clinical or mechanistic study of sotalol in this condition (none currently exists)
- Mechanism of action data and package insert warnings and contraindications from Health Canada
- A safety review of sinus node dysfunction and bradycardia risk before any further consideration

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Betapace (sotalol hydrochloride) prescribing information, Legacy Pharma USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a6a7702f-36c9-45db-b640-453dc324baee) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

