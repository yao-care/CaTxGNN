---
layout: default
title: Isosorbide-5-Mononitrate
parent: Model Prediction Only (L5)
nav_order: 588
evidence_level: L5
indication_count: 10
drugbank_id: DB01020
monitor_inn: "Isosorbide mononitrate"
predicted_indications: ["hypertrichosis (disease)", "Ambras type hypertrichosis universalis congenita", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "alopecia", "isolated genetic hair shaft abnormality", "hypotrichosis simplex of the scalp", "congenital hypotrichosis milia", "diffuse alopecia areata", "pulmonary arterial hypertension"]
last_modified_at: 2026-12-22
description: "Isosorbide-5-Mononitrate: predicted new indication Hypertrichosis (disease) (evidence level L5). In Canada: 5 DINs (4 marketed, 1 dormant)"
---

# Isosorbide-5-Mononitrate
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

## Isosorbide-5-Mononitrate: Hypertrichosis (disease)
{: .text-alpha }

## One-Sentence Summary

Isosorbide-5-mononitrate is a nitrate vasodilator that releases nitric oxide and acts through cGMP signaling.
The TxGNN model predicts it may be relevant to **hypertrichosis**, but **no clinical trials and no publications** were found to support this prediction.
The prediction rests on model output alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Hypertrichosis (disease) |
| TxGNN Prediction Score | 1.0000 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 4 of 5; dormant: 1) |
| Number of DINs | 5 (marketed: 4) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for isosorbide-5-mononitrate: "Isosorbide mononitrate extended-release tablet are an oral extended-release formulation of ISMN, the major active metabolite of isosorbide dinitrate; most of the clinical activity of the dinitrate is attributable to the mononitrate. The principal pharmacological action of ISMN and all organic nitrates in general is relaxation of vascular smooth muscle, producing dilatation of peripheral arteries and veins, especially the latter." ([DailyMed: isosorbide mononitrate prescribing information, Ingenus Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c950760f-0e32-483f-96f2-eecaf057c0ec), label version 2026-12-08; accessed 2026-12-21.) Based on general pharmacology, isosorbide mononitrate is a nitric oxide donor. It relaxes vascular smooth muscle through cGMP signaling.

The only plausible link to hypertrichosis is indirect. Some vasodilators, minoxidil being the best-known example, are associated with increased hair growth. A vasodilator-related effect on hair follicles is therefore biologically conceivable. However, minoxidil acts mainly by opening potassium channels, and no data show that a nitrate has a similar effect on hair. The link cannot be verified from the supplied data.

The very high score (0.9999) is not backed by any trial or publication. It should be read as a model signal that needs checking, not as evidence of benefit. Hypertrichosis is also usually an adverse effect of some drugs, so a drug that induces hair growth is not the same as a treatment for the condition.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02272830 | APO-ISMN | ISOSORBIDE-5-MONONITRATE | Marketed |
| 02301288 | PMS-ISMN | ISOSORBIDE-5-MONONITRATE | Marketed |
| 02311321 | PRO-ISMN - 60 | ISOSORBIDE-5-MONONITRATE | Marketed |
| 02562561 | PRZ-ISMN | ISOSORBIDE-5-MONONITRATE | Marketed |
| 02126559 | IMDUR | ISOSORBIDE-5-MONONITRATE | Dormant |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

## Safety Considerations

Please refer to the package insert for safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by the model score. No trials or publications address hypertrichosis, and the mechanism of action data is missing. The evidence level is L5.

**To proceed, the following is needed:**
- A systematic literature search on nitric oxide donors and hair growth or hypertrichosis
- Mechanism of action data for isosorbide mononitrate
- Package insert warnings and contraindications from Health Canada, so safety screening can begin
- Clarification of the clinical need, since hypertrichosis is more often a drug side effect than a condition with a treatment goal
- Preclinical or mechanistic evidence for an effect on hair follicles, and a plausible route of administration

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: isosorbide mononitrate prescribing information, Ingenus Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c950760f-0e32-483f-96f2-eecaf057c0ec) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

