---
layout: default
title: Eribulin Mesylate
parent: Model Prediction Only (L5)
nav_order: 406
evidence_level: L5
indication_count: 9
drugbank_id: DB08871
monitor_inn: "Eribulin"
predicted_indications: ["autosomal recessive familial Mediterranean fever", "dermatofibrosarcoma protuberans", "pleural mesothelioma", "malignant peritoneal mesothelioma", "pleural adenomatoid tumor", "pleural biphasic mesothelioma", "fibroblastic neoplasm", "pleural epithelioid mesothelioma", "heart fibrosarcoma"]
last_modified_at: 2026-12-22
description: "Eribulin Mesylate: predicted new indication Autosomal recessive familial Mediterranean fever (evidence level L5). In Canada: 4 DINs (3 marketed, 1 dormant)"
---

# Eribulin Mesylate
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

## Eribulin Mesylate: Autosomal recessive familial Mediterranean fever
{: .text-alpha }

## One-Sentence Summary

Eribulin mesylate (Halaven) is a synthetic halichondrin B analog used as a late-line chemotherapy agent for metastatic breast cancer and liposarcoma.
The TxGNN prediction pipeline did not produce any repurposing candidates for this drug in the current run, likely due to upstream data gaps (missing DrugBank ID and original indications) that prevented model execution.
No evidence evaluation can be performed until the pipeline is re-run with corrected inputs; this report documents the data gaps and required remediation actions.

---

## Quick Overview

| Item | Content |
|------|---------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Autosomal recessive familial Mediterranean fever |
| TxGNN Prediction Score | 0.9982 |
| Evidence Level | L5 (model prediction only) — pending pipeline completion |
| Canada Market Status | Marketed (marketed DINs: 3 of 4; dormant: 1) |
| Number of DINs | 4 (marketed: 3) |
| Recommended Decision | **Hold** |

---

## Why is This Prediction Reasonable?

No TxGNN repurposing prediction is available for this drug at this time, so a mechanism-to-indication reasoning cannot be completed.

The DrugBank query recorded in the query log returned one result (`result_count: 1`, `result_status: success`), yet the downstream fields `drugbank_id`, `original_indications`, and `original_moa` remain empty or flagged as data gaps. This indicates a pipeline parsing failure rather than a true absence of DrugBank data. Until the DrugBank record is correctly parsed and the prediction model is re-run, mechanistic analysis is premature.

From publicly available sources, eribulin mesylate is a microtubule dynamics inhibitor that suppresses microtubule polymerization at the plus-end, induces G2/M cell cycle arrest, and triggers apoptosis via a mechanism distinct from taxanes and vinca alkaloids. This mechanism is relevant to a broad range of solid tumours, suggesting that repurposing candidates may emerge once the pipeline is unblocked — but this cannot be confirmed without the TxGNN output.

---

## Clinical Trial Evidence

Currently no related clinical trials registered for any predicted new indication — prediction pipeline has not produced a target disease.

---

## Literature Evidence

Currently no related literature available — no target indication to search against.

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02377438 | HALAVEN | ERIBULIN MESYLATE | Marketed |
| 02545950 | ERIBULIN MESYLATE INJECTION | ERIBULIN MESYLATE | Marketed |
| 02564467 | ERIBULIN MESYLATE INJECTION | ERIBULIN MESYLATE | Marketed |
| 02539136 | NAT-ERIBULIN | ERIBULIN MESYLATE | Dormant |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

Eribulin mesylate currently holds no Drug Identification Numbers (DINs) in Canada according to this dataset. No license records are available to display.

> **Note:** Eribulin mesylate (Halaven) is approved by the FDA and EMA for metastatic breast cancer and liposarcoma. If Health Canada approval status is confirmed through a direct Health Canada database query, this section should be updated accordingly.

---

## Cytotoxicity

Eribulin mesylate is an antineoplastic agent (halichondrin B analog, microtubule inhibitor). The following is based on the drug class and publicly known safety profile, pending confirmation from the DrugBank record.

| Item | Content |
|------|---------|
| Cytotoxicity Classification | Conventional cytotoxic — non-taxane microtubule inhibitor (halichondrin class) |
| Myelosuppression Risk | High — neutropenia is the primary dose-limiting toxicity; febrile neutropenia reported |
| Emetogenicity Classification | Low to moderate |
| Monitoring Items | CBC with differential (weekly in Cycle 1 is typical), liver function, renal function, QT interval (peripheral neuropathy assessment at each cycle) |
| Handling Protection | Must follow cytotoxic drug handling regulations — closed-system transfer device recommended |

---

## Safety Considerations

Safety data (warnings and contraindications) could not be extracted from this Evidence Pack due to data gaps flagged as Blocking severity. Please refer to the package insert for safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The TxGNN pipeline did not produce any repurposing candidates because the DrugBank ID and original indications fields are empty, which are required inputs for the prediction model. Without a target indication, no evidence evaluation, safety-benefit analysis, or regulatory pathway assessment can proceed.

**To proceed, the following is needed:**

- **[Blocking — DG001]** Retrieve and parse the TFDA/Health Canada product monograph (package insert) to populate `key_warnings` and `contraindications`
- **[High — DG002]** Re-query DrugBank API and correctly populate `drugbank_id`, `original_indications`, and `original_moa` — the raw query succeeded (result\_count: 1) so this is a parsing issue, not a missing-data issue
- **[Pipeline]** Re-run the TxGNN prediction model once `drugbank_id` and `original_indications` are populated; confirm that `predicted_indications` is non-empty before generating a new report

<!-- review:begin ca-lic-20261105-eribulin_mesylate-1 -->

> **Review correction (2026-11-05)**: Originally stated: "**[Pipeline]** Re-run the TxGNN prediction model once `drugbank_id` and `original_indications` are populated; confirm that `predicted_indications` is non-empty before generating a new report / **[Regulatory]** Cross-check Health Canada's Drug Product Database (DPD) directly for any DINs associated with eribulin mesylate, as the current dataset shows zero DINs despite the drug having regulatory approvals in comparable jurisdictions (FDA, EMA)" Removed: it conflicted with the Health Canada DPD data (the Health Canada Drug Product Database as of 2026-11-05). The Quick Overview and the table under Canada Market Information show the current number and status of DINs. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261105-eribulin_mesylate-1 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "**[Regulatory]** Cross-check Health Canada's Drug Product Database (DPD) directly for any DINs associated with eribulin mesylate, as the cur" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

