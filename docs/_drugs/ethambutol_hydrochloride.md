---
layout: default
title: Ethambutol Hydrochloride
parent: Model Prediction Only (L5)
nav_order: 423
evidence_level: L5
indication_count: 5
drugbank_id: DB00330
monitor_inn: "Ethambutol"
predicted_indications: ["epiglottitis", "laryngitis", "meningococcal infection", "peritonitis", "infectious otitis media"]
last_modified_at: 2026-12-22
description: "Ethambutol Hydrochloride: predicted new indication Epiglottitis (evidence level L5). In Canada: 2 DINs (2 marketed)"
---

# Ethambutol Hydrochloride
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **5** 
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

## Ethambutol Hydrochloride: Epiglottitis
{: .text-alpha }

## One-Sentence Summary

Ethambutol Hydrochloride is a first-line antimycobacterial agent used in the treatment of active tuberculosis. The current Evidence Pack **contains no TxGNN-predicted new indications** for this drug — the model output is absent and essential data fields (DrugBank ID, MOA, safety warnings) have not been populated. This report reflects the current data state and recommends a **Hold** pending resolution of upstream data gaps.

---

## Quick Overview

| Item | Content |
|------|---------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Epiglottitis |
| TxGNN Prediction Score | 0.9990 |
| Evidence Level | Not determinable |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | **Hold** |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00247960 | ETIBI | ETHAMBUTOL HYDROCHLORIDE | Marketed |
| 00247979 | ETIBI | ETHAMBUTOL HYDROCHLORIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The Evidence Pack for Ethambutol Hydrochloride is currently in an incomplete state — `predicted_indications` is empty and all drug-level data fields (DrugBank ID, MOA, original indications, safety warnings) are unpopulated. Without a TxGNN prediction output and baseline drug data, no repurposing evaluation can be conducted.

**To proceed, the following is needed:**

- **Re-run TxGNN pipeline** for Ethambutol Hydrochloride to generate predicted indication candidates with scores
- **Resolve DrugBank mapping** — the query log shows a successful DrugBank lookup (`result_count: 1`) but `drugbank_id` is null; investigate the mapping failure and re-populate `original_moa`, `original_indications`, and DrugBank categories
- **Obtain package insert safety data** — retrieve Health Canada product monograph to populate `key_warnings` and `contraindications` (currently blocking the S1 safety screening step per DG001)
- **Re-generate Evidence Pack** after above gaps are resolved before proceeding to full repurposing evaluation

---

> ⚠️ **Data Status Notice**
>
> This report could not be fully evaluated due to critical upstream data gaps (DG001: Safety warnings — Blocking; DG002: MOA — High severity). The DrugBank query on 2026-03-25 returned 1 result but was not integrated into the Evidence Pack. Remediation should be prioritised before this candidate re-enters the evaluation pipeline.
## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

