---
layout: default
title: Phentolamine Mesylate
parent: Model Prediction Only (L5)
nav_order: 865
evidence_level: L5
indication_count: 9
drugbank_id: DB00692
monitor_inn: "Phentolamine"
predicted_indications: ["visceral calciphylaxis", "venous thoracic outlet syndrome", "arterial thoracic outlet syndrome", "neurogenic thoracic outlet syndrome", "blue toe syndrome", "angiodysplasia of stomach", "hemangioendothelioma", "atheroembolism of kidney", "idiopathic spontaneous coronary artery dissection"]
last_modified_at: 2026-12-22
description: "Phentolamine Mesylate: predicted new indication Visceral calciphylaxis (evidence level L5). In Canada: 2 DINs (2 marketed)"
---

# Phentolamine Mesylate
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **9** 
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

## Phentolamine Mesylate: Visceral calciphylaxis
{: .text-alpha }

## One-Sentence Summary

Phentolamine mesylate is an alpha-adrenergic blocking agent that causes vasodilation. The TxGNN model predicts it may be relevant to **visceral calciphylaxis**, but this is a model prediction only: the data compiled for this report contain **no clinical trials** and **no publications** that study this disease.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Visceral calciphylaxis |
| TxGNN Prediction Score | 1.0000 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for phentolamine mesylate: "Phentolamine Mesylate for Injection, USP produces an alpha-adrenergic block of relatively short duration. It also has direct, but less marked, positive inotropic and chronotropic effects on cardiac muscle and vasodilator effects on vascular smooth muscle." ([DailyMed: phentolamine mesylate prescribing information, Precision Dose Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e146c7ee-d2fa-433c-8768-0945e4ff0990), label version 2024-08-19; accessed 2026-12-21.) Phentolamine is generally known as a non-selective alpha-adrenergic antagonist that dilates blood vessels.

Calciphylaxis involves calcific occlusion of small vessels with ischemic tissue injury, so vasodilation could plausibly improve microvascular perfusion. However, the main drivers of the disease are mineral metabolism disturbance and vascular calcification, which alpha-blockade does not address. The link is therefore speculative and rests only on the model prediction.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02243737 | PHENTOLAMINE MESYLATE INJECTION SANDOZ STANDARD | PHENTOLAMINE MESYLATE | Marketed |
| 02421666 | ORAVERSE | PHENTOLAMINE MESYLATE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

## Safety Considerations

Please refer to the package insert for safety information. In particular, vasodilation and hypotension are mechanistically expected effects of an alpha-blocker, and their relevance to a patient with calciphylaxis (often with compromised perfusion) would need to be assessed before any use.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by the model score. No trial or publication directly studies phentolamine in visceral calciphylaxis, and the proposed mechanism does not address the core pathology (mineral metabolism and vascular calcification).

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (currently missing)
- Mechanism-of-action data from DrugBank
- Preclinical or clinical evidence that directly studies phentolamine in calciphylaxis
- A safety assessment of hypotension risk in the target population

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism-of-action data are not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: phentolamine mesylate prescribing information, Precision Dose Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e146c7ee-d2fa-433c-8768-0945e4ff0990) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

