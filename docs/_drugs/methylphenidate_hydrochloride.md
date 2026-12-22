---
layout: default
title: Methylphenidate Hydrochloride
parent: Model Prediction Only (L5)
nav_order: 717
evidence_level: L5
indication_count: 4
drugbank_id: DB00422
monitor_inn: "Methylphenidate"
predicted_indications: ["faciodigitogenital syndrome", "chondromyxoid fibroma", "specific developmental disorder", "dysthymic disorder"]
last_modified_at: 2026-12-22
description: "Methylphenidate Hydrochloride: predicted new indication Faciodigitogenital syndrome (evidence level L5). In Canada: at least 20 DINs"
---

# Methylphenidate Hydrochloride
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **4** 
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

## Methylphenidate Hydrochloride: Faciodigitogenital syndrome
{: .text-alpha }

## One-Sentence Summary

Methylphenidate hydrochloride is a central nervous system stimulant that is currently marketed in Canada in several single-ingredient products. The TxGNN model predicts it may be useful for **faciodigitogenital syndrome**, a rare inherited disorder also known as Aarskog-Scott syndrome. The data compiled for this report contain **0 clinical trials** and **0 publications** that study this disease directly, so the prediction rests on the model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Faciodigitogenital syndrome |
| TxGNN Prediction Score | 1.0000 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs on record: at least 20) |
| Number of DINs | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for methylphenidate hydrochloride: "Methylphenidate hydrochloride is a central nervous system (CNS) stimulant. The mode of therapeutic action of Methylphenidate HCl Extended-Release Capsules CD in the treatment of ADHD in pediatric patients 6 years of age and older is not known." ([DailyMed: Methylphenidate Hydrochloride Cd (methylphenidate hydrochloride) prescribing information, Lannett Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e45c75dc-d381-475b-b649-a871c8a36e60), label version 2026-11-09; accessed 2026-12-21.) Methylphenidate is generally understood to block dopamine and norepinephrine transporters, which strengthens catecholamine signalling in brain circuits involved in attention and executive function. This is background pharmacology and was not confirmed from the compiled data.

Faciodigitogenital syndrome (Aarskog-Scott syndrome) is a rare X-linked disorder caused by variants in the *FGD1* gene. It is often accompanied by attention and behavioural problems. Any link to methylphenidate would therefore be indirect. The drug might ease co-occurring ADHD-like features, but it would not act on the underlying biology of the disease.

The score is very high, but it is a purely computational output. No trials or publications support it, and no mechanistic link is established in the data. The prediction should be treated as a hypothesis to test, not as evidence of benefit.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02234749 | PMS-METHYLPHENIDATE | METHYLPHENIDATE HYDROCHLORIDE | Marketed |
| 02247733 | CONCERTA | METHYLPHENIDATE HYDROCHLORIDE | Marketed |
| 02247734 | CONCERTA | METHYLPHENIDATE HYDROCHLORIDE | Marketed |
| 02249332 | APO-METHYLPHENIDATE | METHYLPHENIDATE HYDROCHLORIDE | Marketed |
| 02273950 | APO-METHYLPHENIDATE | METHYLPHENIDATE HYDROCHLORIDE | Marketed |
| 02277131 | BIPHENTIN | METHYLPHENIDATE HYDROCHLORIDE | Marketed |
| 02277182 | BIPHENTIN | METHYLPHENIDATE HYDROCHLORIDE | Marketed |
| 02441942 | ACT METHYLPHENIDATE ER | METHYLPHENIDATE HYDROCHLORIDE | Marketed |
| 02441950 | ACT METHYLPHENIDATE ER | METHYLPHENIDATE HYDROCHLORIDE | Marketed |
| 02452731 | APO-METHYLPHENIDATE ER | METHYLPHENIDATE HYDROCHLORIDE | Marketed |
| 02470314 | FOQUEST | METHYLPHENIDATE HYDROCHLORIDE | Marketed |
| 02470322 | FOQUEST | METHYLPHENIDATE HYDROCHLORIDE | Marketed |
| 02470330 | FOQUEST | METHYLPHENIDATE HYDROCHLORIDE | Marketed |
| 02536943 | PMS-METHYLPHENIDATE CR | METHYLPHENIDATE HYDROCHLORIDE | Marketed |
| 02536951 | PMS-METHYLPHENIDATE CR | METHYLPHENIDATE HYDROCHLORIDE | Marketed |
| 02536978 | PMS-METHYLPHENIDATE CR | METHYLPHENIDATE HYDROCHLORIDE | Marketed |
| 02537001 | PMS-METHYLPHENIDATE CR | METHYLPHENIDATE HYDROCHLORIDE | Marketed |
| 02537028 | PMS-METHYLPHENIDATE CR | METHYLPHENIDATE HYDROCHLORIDE | Marketed |
| 02553023 | JORNAY PM | METHYLPHENIDATE HYDROCHLORIDE | Marketed |
| 02553066 | JORNAY PM | METHYLPHENIDATE HYDROCHLORIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

The data contain only part of the DINs for this ingredient; the list may be incomplete.

<!-- licenses:end -->

Health Canada records show this drug as marketed. At least 20 valid single-ingredient licences were found, and the list may be partial. Products include brands such as Concerta, Biphentin, Foquest and Jornay PM, as well as generic versions. The local records contain no approved-indication text, dosage-form details or manufacturer details.

## Safety Considerations

Please refer to the package insert for safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a very high model score but no supporting trials or publications on this disease. The only plausible link is indirect, through treating co-occurring attention and behavioural symptoms. This leaves the evidence at L5.

**To proceed, the following is needed:**
- A targeted literature search on stimulant treatment of attention and behavioural problems in Aarskog-Scott syndrome (*FGD1*-related disorders), including case series
- Mechanism-of-action data for methylphenidate, for example from DrugBank, to assess any biological link
- The Health Canada package insert warnings and contraindications, which are currently missing and block safety screening
- Expert clinical input on whether any plausible benefit would be more than treatment of ADHD-like symptoms

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism-of-action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Methylphenidate Hydrochloride Cd (methylphenidate hydrochloride) prescribing information, Lannett Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e45c75dc-d381-475b-b649-a871c8a36e60) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

