---
layout: default
title: Losartan Potassium
parent: Moderate Evidence (L3-L4)
nav_order: 667
evidence_level: L4
indication_count: 7
drugbank_id: DB00678
monitor_inn: "Losartan"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "Braddock syndrome", "Prinzmetal angina", "autosomal dominant familial hematuria-retinal arteriolar tortuosity-contractures syndrome", "brain small vessel disease 1 with or without ocular anomalies"]
last_modified_at: 2026-12-22
description: "Losartan Potassium: predicted new indication Malignant hypertensive renal disease (evidence level L4). In Canada: at least 20 DINs"
---

# Losartan Potassium
{: .fs-9 }

Evidence Level: **L4** | Predicted Indications: **7** 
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

## Losartan Potassium: Malignant hypertensive renal disease
{: .text-alpha }

## One-Sentence Summary

Losartan potassium is an angiotensin II type 1 (AT1) receptor blocker that is widely marketed in Canada.
The TxGNN model predicts it may be useful for **malignant hypertensive renal disease**, but the data compiled for this report contain **no clinical trials** and **1 publication** (a preclinical animal model) on this disease, so the evidence is limited to a computational prediction with indirect mechanistic support.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Malignant hypertensive renal disease |
| TxGNN Prediction Score | 0.9973 |
| Evidence Level | L4 |
| Canada Market Status | Marketed (marketed DINs on record: at least 20) |
| Number of DINs | at least 20 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for losartan potassium: "Angiotensin II [formed from angiotensin I in a reaction catalyzed by angiotensin converting enzyme (ACE, kininase II)] is a potent vasoconstrictor, the primary vasoactive hormone of the renin-angiotensin system, and an important component in the pathophysiology of hypertension. It also stimulates aldosterone secretion by the adrenal cortex. […] Losartan and its principal active metabolite block the vasoconstrictor and aldosterone-secreting effects of angiotensin II by selectively blocking the binding of angiotensin II to the AT 1 receptor found in many tissues, (e.g., vascular smooth muscle, adrenal gland)." ([DailyMed: Losartan Potassium 25 Mg (losartan potassium) prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=372ba4ad-26ca-4675-8475-4b664fbecba9), label version 2026-11-24; accessed 2026-12-21.) Based on known pharmacology, losartan blocks the AT1 receptor and so reduces the effects of angiotensin II on blood vessels and kidney tissue.

The one publication identified for this disease (PMID 30809002) is a rat model of malignant hypertensive nephrosclerosis. It describes angiotensin II and the NF-κB inflammatory pathway as contributors to kidney injury. This fits the pharmacology of an AT1 blocker, so the prediction is biologically plausible.

The evidence has clear limits, however. It is a single animal study, and no human trial is available. It also does not test losartan itself. Losartan is already used for kidney protection in hypertension, so the added value for the malignant form is unproven.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [30809002](https://pubmed.ncbi.nlm.nih.gov/30809002/) | 2019 | Preclinical model | Hypertension Research | In rats, uninephrectomy plus salt overload was used to study malignant hypertensive nephrosclerosis; angiotensin II and the NF-κB system were implicated in its pathogenesis |

---

## Canada Market Information

At least 20 single-ingredient licences are listed and all of them are valid; the list may be partial. The main products are:

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02182815 | COZAAR | LOSARTAN POTASSIUM | Marketed |
| 02182882 | COZAAR | LOSARTAN POTASSIUM | Marketed |
| 02309750 | PMS-LOSARTAN | LOSARTAN POTASSIUM | Marketed |
| 02309769 | PMS-LOSARTAN | LOSARTAN POTASSIUM | Marketed |
| 02309777 | PMS-LOSARTAN | LOSARTAN POTASSIUM | Marketed |
| 02313332 | SANDOZ LOSARTAN | LOSARTAN POTASSIUM | Marketed |
| 02313340 | SANDOZ LOSARTAN | LOSARTAN POTASSIUM | Marketed |
| 02313359 | SANDOZ LOSARTAN | LOSARTAN POTASSIUM | Marketed |
| 02357968 | TEVA-LOSARTAN | LOSARTAN POTASSIUM | Marketed |
| 02388790 | LOSARTAN | LOSARTAN POTASSIUM | Marketed |
| 02388804 | LOSARTAN | LOSARTAN POTASSIUM | Marketed |
| 02388863 | LOSARTAN | LOSARTAN POTASSIUM | Marketed |
| 02388898 | LOSARTAN | LOSARTAN POTASSIUM | Marketed |
| 02398834 | JAMP-LOSARTAN | LOSARTAN POTASSIUM | Marketed |
| 02403323 | AURO-LOSARTAN | LOSARTAN POTASSIUM | Marketed |
| 02403331 | AURO-LOSARTAN | LOSARTAN POTASSIUM | Marketed |
| 02403358 | AURO-LOSARTAN | LOSARTAN POTASSIUM | Marketed |
| 02405733 | MINT-LOSARTAN | LOSARTAN POTASSIUM | Marketed |
| 02405741 | MINT-LOSARTAN | LOSARTAN POTASSIUM | Marketed |
| 02405768 | MINT-LOSARTAN | LOSARTAN POTASSIUM | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

The data contain only part of the DINs for this ingredient; the list may be incomplete.

<!-- licenses:end -->

---

## Safety Considerations

Please refer to the package insert for safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The only supporting study for this disease is a single preclinical animal model, and no human trials exist. The mechanism is plausible, but a high TxGNN score alone is not enough to move forward.

**To proceed, the following is needed:**
- Clinical or observational human data on losartan in malignant hypertensive nephrosclerosis
- Safety information from the Health Canada package insert (warnings and contraindications)
- Detailed mechanism-of-action data
- Evidence of benefit beyond existing hypertensive renal protection

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism-of-action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Losartan Potassium 25 Mg (losartan potassium) prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=372ba4ad-26ca-4675-8475-4b664fbecba9) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

