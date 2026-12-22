---
layout: default
title: Etafedrine Hydrochloride
parent: Model Prediction Only (L5)
nav_order: 420
evidence_level: L5
indication_count: 1
drugbank_id: DB11587
monitor_inn: "Etafedrine"
predicted_indications: ["bronchitis"]
last_modified_at: 2026-12-22
description: "Etafedrine Hydrochloride: predicted new indication Bronchitis (evidence level L5). In Canada: 1 DIN (0 marketed, 1 dormant)"
---

# Etafedrine Hydrochloride
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **1** 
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

## Etafedrine Hydrochloride: Bronchitis
{: .text-alpha }

## One-Sentence Summary

Etafedrine Hydrochloride is a sympathomimetic amine in the ephedrine family, likely used historically as a bronchodilator, though no approved indications are confirmed in the current evidence pack.
Without predicted indications and with critical gaps in mechanism of action and safety data, this candidate cannot be meaningfully evaluated at this time.

---

## Quick Overview

| Item | Content |
|------|---------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Bronchitis |
| TxGNN Prediction Score | 0.9950 |
| Evidence Level | L5 — no predictions or supporting studies generated |
| Canada Market Status | Approved but not marketed (approvals on record: 1) |
| Number of DINs | 1 (marketed: 0) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

Currently, detailed mechanism of action data is not available for Etafedrine Hydrochloride. Based on its structural class — a sympathomimetic amine closely related to ephedrine — its mechanism likely involves adrenergic receptor stimulation, which underlies the bronchodilator activity seen in similar compounds. However, this has not been confirmed in the evidence pack, as no DrugBank ID was resolved and no MOA record was retrieved.

Without a verified mechanism, it is not possible to establish a pharmacological bridge between Etafedrine Hydrochloride and any candidate new indication.

This section will require revision once DrugBank ID and MOA data are obtained.

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02230769 | DALMACOL | ALCOHOL ANHYDROUS; DOXYLAMINE SUCCINATE; ETAFEDRINE HYDROCHLORIDE; HYDROCODONE BITARTRATE; SODIUM CITRATE | Dormant |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

## Safety Considerations

Please refer to the package insert for safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The TxGNN model produced no predicted indications for this compound, and two blocking data gaps — missing safety/contraindication data and missing mechanism of action — prevent any repurposing evaluation from proceeding.

**To proceed, the following is needed:**
- Resolve the DrugBank ID for Etafedrine Hydrochloride and retrieve MOA data via DrugBank API (addresses DG002)
- Download and parse the TFDA package insert PDF to extract warnings and contraindications (addresses DG001)
- Verify original approved indications from Health Canada or TFDA regulatory databases before re-evaluation
## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

