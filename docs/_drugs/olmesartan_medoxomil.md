---
layout: default
title: Olmesartan Medoxomil
parent: Model Prediction Only (L5)
nav_order: 805
evidence_level: L5
indication_count: 10
drugbank_id: DB00275
monitor_inn: "Olmesartan"
predicted_indications: ["Prinzmetal angina", "hypotrichosis simplex of the scalp", "migraine disorder", "alopecia", "pulmonary hypertension", "congenital hypotrichosis milia", "diffuse alopecia areata", "migraine with brainstem aura", "kyphoscoliotic heart disease", "open-angle glaucoma"]
last_modified_at: 2026-12-22
description: "Olmesartan Medoxomil: predicted new indication Prinzmetal angina (evidence level L5). In Canada: at least 20 DINs"
---

# Olmesartan Medoxomil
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

## Olmesartan Medoxomil: Prinzmetal angina
{: .text-alpha }

## One-Sentence Summary

Olmesartan medoxomil is an angiotensin II receptor blocker (ARB) that is marketed in Canada.
The TxGNN model predicts it may be effective for **Prinzmetal angina**, but **no clinical trials and no publications** in the data compiled for this report address this disease, so the prediction rests on the model score alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Prinzmetal angina |
| TxGNN Prediction Score | 0.9984 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs on record: at least 20) |
| Number of DINs | at least 20 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for olmesartan medoxomil: "Angiotensin II is formed from angiotensin I in a reaction catalyzed by angiotensin converting enzyme (ACE, kininase II). Angiotensin II is the principal pressor agent of the renin-angiotensin system, with effects that include vasoconstriction, stimulation of synthesis and release of aldosterone, cardiac stimulation and renal reabsorption of sodium. […] Olmesartan blocks the vasoconstrictor effects of angiotensin II by selectively blocking the binding of angiotensin II to the AT 1 receptor in vascular smooth muscle." ([DailyMed: Benicar (olmesartan medoxomil) prescribing information, Cosette Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5b6f8a18-8f8a-4521-81c3-3a39c73c6646), label version 2023-07-12; accessed 2026-12-21.) Based on its drug class, olmesartan blocks the angiotensin II type 1 (AT1) receptor, which can reduce vasoconstriction and vascular tone.

Prinzmetal (vasospastic) angina is driven mainly by hyperreactivity of coronary smooth muscle. Calcium channel blockers and nitrates are the standard treatments. A link through AT1 blockade is therefore plausible but unverified. No trials or publications were found to support it.

The TxGNN score is high, but a score by itself is not evidence of clinical benefit.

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
| 02318660 | OLMETEC | OLMESARTAN MEDOXOMIL | Marketed |
| 02318679 | OLMETEC | OLMESARTAN MEDOXOMIL | Marketed |
| 02442205 | TEVA-OLMESARTAN | OLMESARTAN MEDOXOMIL | Marketed |
| 02443414 | SANDOZ OLMESARTAN | OLMESARTAN MEDOXOMIL | Marketed |
| 02443864 | AURO-OLMESARTAN | OLMESARTAN MEDOXOMIL | Marketed |
| 02443872 | AURO-OLMESARTAN | OLMESARTAN MEDOXOMIL | Marketed |
| 02456311 | ACH-OLMESARTAN | OLMESARTAN MEDOXOMIL | Marketed |
| 02456338 | ACH-OLMESARTAN | OLMESARTAN MEDOXOMIL | Marketed |
| 02461307 | PMS-OLMESARTAN | OLMESARTAN MEDOXOMIL | Marketed |
| 02461315 | PMS-OLMESARTAN | OLMESARTAN MEDOXOMIL | Marketed |
| 02461641 | JAMP OLMESARTAN | OLMESARTAN MEDOXOMIL | Marketed |
| 02461668 | JAMP OLMESARTAN | OLMESARTAN MEDOXOMIL | Marketed |
| 02469812 | GLN-OLMESARTAN | OLMESARTAN MEDOXOMIL | Marketed |
| 02469820 | GLN-OLMESARTAN | OLMESARTAN MEDOXOMIL | Marketed |
| 02481057 | OLMESARTAN | OLMESARTAN MEDOXOMIL | Marketed |
| 02481065 | OLMESARTAN | OLMESARTAN MEDOXOMIL | Marketed |
| 02488744 | OLMESARTAN | OLMESARTAN MEDOXOMIL | Marketed |
| 02488752 | OLMESARTAN | OLMESARTAN MEDOXOMIL | Marketed |
| 02499258 | NRA-OLMESARTAN | OLMESARTAN MEDOXOMIL | Marketed |
| 02499266 | NRA-OLMESARTAN | OLMESARTAN MEDOXOMIL | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

The data contain only part of the DINs for this ingredient; the list may be incomplete.

<!-- licenses:end -->

Olmesartan medoxomil has valid single-ingredient licences in Canada, including brand and generic products such as OLMETEC, PMS-OLMESARTAN, TEVA-OLMESARTAN, SANDOZ OLMESARTAN, ACH-OLMESARTAN, JAMP OLMESARTAN and AURO-OLMESARTAN. The data compiled for this report list 20 licences, all valid, and the list may be partial. The licence table is generated by the site program.

---

## Safety Considerations

Please refer to the package insert for safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a high model score but no supporting trials or literature, and the proposed mechanism is unverified. Vasospastic angina already has established first-line therapies, so there is no evidence-based reason to advance olmesartan for this use now.

**To proceed, the following is needed:**
- Mechanistic or preclinical studies testing AT1 blockade in coronary vasospasm
- Any clinical data on olmesartan or other ARBs in vasospastic angina
- Full mechanism-of-action data
- Package insert warnings and contraindications, to be reviewed before any safety screening

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism-of-action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Benicar (olmesartan medoxomil) prescribing information, Cosette Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5b6f8a18-8f8a-4521-81c3-3a39c73c6646) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

