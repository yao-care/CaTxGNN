---
layout: default
title: Fosphenytoin Sodium
parent: Model Prediction Only (L5)
nav_order: 487
evidence_level: L5
indication_count: 7
drugbank_id: DB01320
monitor_inn: "Fosphenytoin"
predicted_indications: ["conjunctivitis", "nephrogenic syndrome of inappropriate antidiuresis", "Tourette syndrome", "manic bipolar affective disorder", "myositis fibrosa", "idiopathic granulomatous myositis", "fibromyalgia"]
last_modified_at: 2026-12-22
description: "Fosphenytoin Sodium: predicted new indication Conjunctivitis (evidence level L5). In Canada: 1 DIN (1 marketed)"
---

# Fosphenytoin Sodium
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **7** 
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

## Fosphenytoin Sodium: Conjunctivitis
{: .text-alpha }

## One-Sentence Summary

Fosphenytoin sodium is a prodrug of phenytoin, a sodium channel-blocking anticonvulsant. The TxGNN model predicts it may be effective for **conjunctivitis**, with a score of **0.9936**. However, **no clinical trials and no publications** directly study this disease, so the prediction is a computational signal only.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Conjunctivitis |
| TxGNN Prediction Score | 0.9936 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for fosphenytoin sodium: "Fosphenytoin is a prodrug of phenytoin and accordingly, its anticonvulsant effects are attributable to phenytoin. The precise mechanism by which phenytoin exerts its therapeutic effect has not been established but is thought to involve the voltage-dependent blockade of membrane sodium channels resulting in a reduction in sustained high-frequency neuronal discharges." ([DailyMed: Cerebyx (fosphenytoin sodium) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d4c36fad-0ba2-4cd4-9c5e-dcf843f38a5a), label version 2025-08-28; accessed 2026-12-21.) Fosphenytoin is known to be a prodrug of phenytoin, which blocks voltage-gated sodium channels and reduces neuronal excitability.

For conjunctivitis, which is infectious or allergic inflammation of the conjunctiva, no plausible link to sodium channel blockade is evident. The high score most likely reflects patterns in the model's network of relationships rather than a real biological connection. The prediction should be treated as a hypothesis with no supporting evidence at this time.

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
| 02230988 | CEREBYX | FOSPHENYTOIN SODIUM | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

## Safety Considerations

Please refer to the package insert for safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
No trial or publication studies fosphenytoin in conjunctivitis, and no mechanistic connection is evident. The score alone is not enough to justify further development.

**To proceed, the following is needed:**
- Mechanism of action data (MOA) and a documented biological rationale linking the drug to conjunctival disease
- Any preclinical or clinical evidence directly addressing conjunctivitis
- Health Canada package insert warnings and contraindications, which are required for safety screening
- Review of route compatibility, since the available product and the route needed for an eye condition have not been assessed

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Cerebyx (fosphenytoin sodium) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d4c36fad-0ba2-4cd4-9c5e-dcf843f38a5a) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

