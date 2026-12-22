---
layout: default
title: Memantine Hydrochloride
parent: Model Prediction Only (L5)
nav_order: 692
evidence_level: L5
indication_count: 4
drugbank_id: DB01043
monitor_inn: "Memantine"
predicted_indications: ["pulmonary hypertension", "migraine disorder", "kyphoscoliotic heart disease", "migraine with brainstem aura"]
last_modified_at: 2026-12-22
description: "Memantine Hydrochloride: predicted new indication Pulmonary hypertension (evidence level L5). In Canada: 12 DINs (10 marketed)"
---

# Memantine Hydrochloride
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

## Memantine Hydrochloride: Pulmonary hypertension
{: .text-alpha }

## One-Sentence Summary

Memantine hydrochloride is an NMDA receptor antagonist widely approved internationally for moderate-to-severe Alzheimer's disease.
The current Evidence Pack contains **no TxGNN-predicted new indications**, and all critical data fields — regulatory licence records, mechanism of action, and safety warnings — are absent or flagged as data gaps.
This report documents the identified gaps and outlines the remediation steps required before a repurposing assessment can proceed.

---

## Quick Overview

| Item | Content |
|------|---------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Pulmonary hypertension |
| TxGNN Prediction Score | 0.9954 |
| Evidence Level | N/A — insufficient data to classify |
| Canada Market Status | Marketed (marketed DINs: 10 of 12; cancelled: 2) |
| Number of DINs | 12 (marketed: 10) |
| Recommended Decision | **Hold** |

---

## Data Gaps Identified

Two blocking/high-severity gaps were flagged during Evidence Pack assembly and prevent standard evaluation from proceeding:

| Gap ID | Category | Missing Item | Severity | Impact | Remediation Source |
|--------|----------|--------------|----------|--------|--------------------|
| DG001 | Drug Level | Package insert warnings & contraindications | **Blocking** | Cannot complete S1 safety pre-screening | Health Canada DPD / product monograph PDF |
| DG002 | Drug Level | Mechanism of action (MOA) | **High** | Cannot perform mechanistic relevance analysis | DrugBank API (query INN: memantine) |

---

## Background on Memantine Hydrochloride

> *The following is based on published pharmaceutical references, as the Evidence Pack contains no MOA or indication data.*

Memantine hydrochloride is a low-to-moderate-affinity, uncompetitive NMDA (N-methyl-D-aspartate) receptor antagonist. By selectively blocking pathological tonic NMDA receptor activation — driven by excess glutamate in neurodegeneration — while preserving physiological synaptic transmission, it reduces excitotoxic neuronal damage. It is approved in the United States (Namenda®), Europe (Ebixa® / Axura®), and many other markets for **moderate-to-severe Alzheimer's disease**.

This likely reflects a drug-name matching or data-loading error in the ingestion pipeline rather than a genuine absence from the Canadian market, and should be verified against the Health Canada Drug Product Database (DPD) before drawing any regulatory conclusions.

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02321130 | PMS-MEMANTINE | MEMANTINE HYDROCHLORIDE | Marketed |
| 02324067 | ACT MEMANTINE | MEMANTINE HYDROCHLORIDE | Marketed |
| 02348950 | RIVA-MEMANTINE | MEMANTINE HYDROCHLORIDE | Marketed |
| 02366487 | APO-MEMANTINE | MEMANTINE HYDROCHLORIDE | Marketed |
| 02375532 | SANDOZ MEMANTINE FCT | MEMANTINE HYDROCHLORIDE | Marketed |
| 02382830 | PMS-MEMANTINE | MEMANTINE HYDROCHLORIDE | Marketed |
| 02409887 | JAMP-MEMANTINE | MEMANTINE HYDROCHLORIDE | Marketed |
| 02409895 | JAMP-MEMANTINE | MEMANTINE HYDROCHLORIDE | Marketed |
| 02443082 | MEMANTINE | MEMANTINE HYDROCHLORIDE | Marketed |
| 02446049 | MEMANTINE | MEMANTINE HYDROCHLORIDE | Marketed |
| 02260638 | EBIXA | MEMANTINE HYDROCHLORIDE | Cancelled post market |
| 02531887 | MINT-MEMANTINE | MEMANTINE HYDROCHLORIDE | Cancelled post market |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

## Safety Considerations

All safety fields in the Evidence Pack are marked as data gaps. Until DG001 is resolved, please refer to the product monograph and Health Canada–approved labelling for the following, which are known from published sources to be relevant to this drug class:

- **Contraindications:** Severe renal impairment; known hypersensitivity
- **Key Warnings:** Seizure history; hepatic impairment; conditions that raise urinary pH (e.g., carbonic anhydrase inhibitors, sodium bicarbonate)
- **Drug Interactions:** Co-administration with other NMDA antagonists (amantadine, dextromethorphan, ketamine) should be avoided; caution with L-DOPA, dopaminergic agonists, anticholinergic agents

> These items are cited for awareness only and must be confirmed against the actual Health Canada–approved labelling before any safety assessment is documented.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The Evidence Pack for Memantine Hydrochloride is missing all TxGNN prediction outputs, regulatory licence records, and safety data. No repurposing evaluation — mechanistic, clinical, or safety — can be completed in its current state.

**To proceed, the following is needed:**

1. **Resolve DG001 (Blocking):** Download and parse the Health Canada product monograph (DPD) or manufacturer package insert to extract warnings, contraindications, and adverse reactions; this gate must be cleared before S1 safety pre-screening.
2. **Resolve DG002 (High):** Query the DrugBank API using the INN "memantine" to obtain the DrugBank ID, MOA, pharmacodynamics, and drug category; the current `drugbank_id` field is null despite the query log reporting a successful DrugBank lookup — this discrepancy should be investigated.
3. **Verify Canadian DIN records:** Cross-check Health Canada DPD directly for all memantine HCl product entries; the 0-DIN result is inconsistent with known international market availability and suggests a pipeline matching issue.
4. **Re-run TxGNN pipeline:** Determine whether the empty `predicted_indications` array results from a model execution failure or a missing DrugBank ID prerequisite; re-run after populating the required drug identifiers.
5. **Re-generate Evidence Pack:** Once gaps are resolved and TxGNN predictions are available, re-run the full evidence collection pipeline (ClinicalTrials.gov, PubMed, ICTRP) against the top-ranked predicted indication(s) to produce a complete, assessable Evidence Pack.
## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

