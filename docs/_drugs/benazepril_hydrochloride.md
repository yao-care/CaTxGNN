---
layout: default
title: Benazepril Hydrochloride
parent: Model Prediction Only (L5)
nav_order: 107
evidence_level: L5
indication_count: 4
drugbank_id: DB00542
monitor_inn: "Benazepril"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "Braddock syndrome"]
last_modified_at: 2026-12-22
description: "Benazepril Hydrochloride: predicted new indication Malignant hypertensive renal disease (evidence level L5). In Canada: 3 DINs (3 marketed)"
---

# Benazepril Hydrochloride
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

## Benazepril Hydrochloride: Malignant hypertensive renal disease
{: .text-alpha }

## One-Sentence Summary

Benazepril hydrochloride is an angiotensin-converting enzyme (ACE) inhibitor that is currently marketed in Canada.
The TxGNN model predicts it may be effective for **malignant hypertensive renal disease**,
but there are currently **0 clinical trials** and **0 publications** directly supporting this prediction, so it rests on model prediction alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Malignant hypertensive renal disease |
| TxGNN Prediction Score | 0.9965 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 3 of 3) |
| Number of DINs | 3 (marketed: 3) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for benazepril hydrochloride: "Benazepril and benazeprilat inhibit angiotensin-converting enzyme (ACE) in human subjects and animals. Benazeprilat has much greater ACE inhibitory activity than does benazepril. ACE is a peptidyl dipeptidase that catalyzes the conversion of angiotensin I to the vasoconstrictor substance, angiotensin II." ([DailyMed: Lotensin (benazepril hydrochloride) prescribing information, Validus Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2abb091b-a53e-46b0-9b84-e5ee8f2bdd8e), label version 2025-09-30; accessed 2026-12-21.) Based on general pharmacology, benazepril is an ACE inhibitor. It reduces the formation of angiotensin II, which lowers vasoconstriction and the pressure inside the kidney's filtering units (glomeruli). ACE inhibitors are generally used in hypertensive kidney damage, which gives a plausible mechanistic basis for this prediction.

There are important caveats. Malignant hypertension with kidney involvement is an acute emergency. In this setting ACE inhibitors carry risks, including abrupt drops in blood pressure and acute kidney injury when kidney perfusion depends on the renin-angiotensin system, so any use would need careful specialist judgment. In addition, because benazepril is already marketed for blood pressure control, this prediction may partly reflect an existing use rather than a truly novel repurposing signal. The high score is a computational output only and is not clinical proof.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02273918 | BENAZEPRIL | BENAZEPRIL HYDROCHLORIDE | Marketed |
| 02290332 | BENAZEPRIL | BENAZEPRIL HYDROCHLORIDE | Marketed |
| 02290340 | BENAZEPRIL | BENAZEPRIL HYDROCHLORIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

## Safety Considerations

Please refer to the package insert for safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a very high model score but no clinical trials or publications addressing this disease, so the evidence level is L5. The acute nature of malignant hypertension and the risks of ACE inhibitors in that setting call for caution.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from Health Canada, since safety screening cannot proceed without them
- Mechanism of action data (for example from DrugBank) to support mechanistic analysis
- Clinical or observational studies that directly examine benazepril in malignant hypertensive renal disease
- Clarification of whether this prediction overlaps with benazepril's existing blood pressure indication

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Lotensin (benazepril hydrochloride) prescribing information, Validus Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2abb091b-a53e-46b0-9b84-e5ee8f2bdd8e) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

