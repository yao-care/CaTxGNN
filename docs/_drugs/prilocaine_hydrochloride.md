---
layout: default
title: Prilocaine Hydrochloride
parent: Model Prediction Only (L5)
nav_order: 914
evidence_level: L5
indication_count: 10
drugbank_id: DB00750
monitor_inn: "Prilocaine"
predicted_indications: ["papillary conjunctivitis", "manic bipolar affective disorder", "bronchitis", "migraine disorder", "neuralgia", "migraine with brainstem aura", "atopic eczema", "allergic asthma", "rhinitis", "rosacea conjunctivitis"]
last_modified_at: 2026-12-22
description: "Prilocaine Hydrochloride: predicted new indication Papillary conjunctivitis (evidence level L5). In Canada: 6 DINs (6 marketed)"
---

# Prilocaine Hydrochloride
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

## Prilocaine Hydrochloride: Papillary conjunctivitis
{: .text-alpha }

## One-Sentence Summary

Prilocaine hydrochloride is an amide-type local anesthetic that blocks sodium channels and is marketed in Canada in dental injections and topical products.
The TxGNN model predicts it may be useful for **papillary conjunctivitis**, with a score of 0.9978.
**No clinical trials and no publications** are currently available for this prediction, so it rests on the model output alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Papillary conjunctivitis |
| TxGNN Prediction Score | 0.9978 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 6 of 6) |
| Number of DINs | 6 (marketed: 6) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for prilocaine hydrochloride: "Prilocaine stabilizes the neuronal membrane by inhibiting the ionic fluxes required for the initiation and conduction of impulses, thereby effecting local anesthetic action." ([DailyMed: Citanest Plain (prilocaine hydrochloride) prescribing information, Dentsply Pharmaceutical Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=db23a56f-1e41-4843-9220-1b2e3059db41), label version 2021-11-10; accessed 2026-12-21.) Based on general pharmacology, prilocaine is an amide local anesthetic that blocks voltage-gated sodium channels in sensory nerves. A plausible link to papillary conjunctivitis is symptomatic relief of ocular surface irritation.

This link is a hypothesis only. No clinical or literature evidence supports it, and the ocular safety of prilocaine has not been established. The high TxGNN score reflects a network-based prediction and should not be read as proof of benefit. A related concern for any non-standard route of use is methemoglobinemia, a known risk with prilocaine.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00393746 | PRILOCAINE HCL 4% EPINEPH 1:200000INJ | EPINEPHRINE; PRILOCAINE HYDROCHLORIDE | Marketed |
| 00886858 | EMLA CREAM | LIDOCAINE; PRILOCAINE | Marketed |
| 02057794 | EMLA PATCH | LIDOCAINE; PRILOCAINE | Marketed |
| 02325993 | ORAQIX | LIDOCAINE; PRILOCAINE | Marketed |
| 02347695 | 4% CITANEST FORTE DENTAL WITH EPINEPHRINE 1:200,000 | EPINEPHRINE; PRILOCAINE HYDROCHLORIDE | Marketed |
| 02435276 | 4% CITANEST PLAIN DENTAL | PRILOCAINE HYDROCHLORIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

Six licences are on record: one single-ingredient product and five combination products. All six are valid. The single-ingredient product is 4% CITANEST PLAIN DENTAL; the other five (including ORAQIX, EMLA CREAM and EMLA PATCH) are combinations, and their licences do not describe how prilocaine alone is approved. The table above lists five of the six; the sixth is EMLA PATCH (DIN 02057794).

## Safety Considerations

Please refer to the package insert for safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction for papillary conjunctivitis has no supporting trials or publications, so it stays at evidence level L5. Ocular safety of prilocaine is not established, and the safety data needed for screening are missing.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (currently missing and blocking safety screening)
- Mechanism of action data for prilocaine
- Preclinical or clinical studies that directly examine prilocaine in papillary conjunctivitis
- Ocular tolerability and safety assessment, including methemoglobinemia risk
- Confirmation that a suitable ophthalmic route and formulation exist

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Citanest Plain (prilocaine hydrochloride) prescribing information, Dentsply Pharmaceutical Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=db23a56f-1e41-4843-9220-1b2e3059db41) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

