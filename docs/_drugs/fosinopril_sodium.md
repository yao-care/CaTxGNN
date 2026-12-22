---
layout: default
title: Fosinopril Sodium
parent: Model Prediction Only (L5)
nav_order: 485
evidence_level: L5
indication_count: 4
drugbank_id: DB00492
monitor_inn: "Fosinopril"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "Braddock syndrome"]
last_modified_at: 2026-12-22
description: "Fosinopril Sodium: predicted new indication Malignant hypertensive renal disease (evidence level L5). In Canada: 6 DINs (6 marketed)"
---

# Fosinopril Sodium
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

## Fosinopril Sodium: Malignant hypertensive renal disease
{: .text-alpha }

## One-Sentence Summary

Fosinopril sodium is an angiotensin-converting enzyme (ACE) inhibitor, a prodrug converted to fosinoprilat, that lowers blood pressure.
The TxGNN model predicts it may be effective for **malignant hypertensive renal disease**, but **no clinical trials and no publications** currently support this prediction, so the case rests on the model score alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Malignant hypertensive renal disease |
| TxGNN Prediction Score | 0.9987 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 6 of 6) |
| Number of DINs | 6 (marketed: 6) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for fosinopril sodium: "In animals and humans, fosinopril sodium is hydrolyzed by esterases to the pharmacologically active form, fosinoprilat, a specific competitive inhibitor of angiotensin-converting enzyme (ACE). ACE is a peptidyl dipeptidase that catalyzes the conversion of angiotensin I to the vasoconstrictor substance, angiotensin II." ([DailyMed: Fosinopril Sodium (fosinopril) prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fc38f1bb-f175-4a81-8ed9-c8701efdea35), label version 2023-11-27; accessed 2026-12-21.) Based on general pharmacology, fosinopril is an ACE inhibitor: its active form, fosinoprilat, reduces angiotensin II formation, which lowers blood pressure and pressure within the kidney's filtering units (glomeruli).

Hypertensive kidney disease is driven in part by high blood pressure and raised glomerular pressure, so blocking the renin-angiotensin system is mechanistically plausible. However, malignant hypertension is a hypertensive emergency, and ACE inhibitors are generally not first-line acute therapy. Use would also require close monitoring of kidney function and potassium.

The prediction currently rests only on the model score. No supporting studies were found for this disease.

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
| 02247802 | TEVA-FOSINOPRIL | FOSINOPRIL SODIUM | Marketed |
| 02247803 | TEVA-FOSINOPRIL | FOSINOPRIL SODIUM | Marketed |
| 02266008 | APO-FOSINOPRIL | FOSINOPRIL SODIUM | Marketed |
| 02266016 | APO-FOSINOPRIL | FOSINOPRIL SODIUM | Marketed |
| 02459388 | FOSINOPRIL | FOSINOPRIL SODIUM | Marketed |
| 02459396 | FOSINOPRIL | FOSINOPRIL SODIUM | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

All six licences in the data are valid single-ingredient products; the table lists the first five.

---

## Safety Considerations

Please refer to the package insert for safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The only support is a TxGNN score of 0.9987, with no clinical trials or publications addressing malignant hypertensive renal disease. The evidence level is L5. Malignant hypertension is an emergency setting where ACE inhibitors are not usually first-line, so the mechanistic plausibility alone is not enough to proceed.

**To proceed, the following is needed:**
- Clinical or observational studies of fosinopril (or ACE inhibitors) in malignant hypertensive renal disease
- Health Canada package insert warnings and contraindications (currently missing, a blocking gap for safety screening)
- Mechanism of action data from DrugBank
- A plan for monitoring renal function and potassium

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Fosinopril Sodium (fosinopril) prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fc38f1bb-f175-4a81-8ed9-c8701efdea35) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

