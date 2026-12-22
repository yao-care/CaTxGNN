---
layout: default
title: Cyproheptadine
parent: Model Prediction Only (L5)
nav_order: 234
drugbank_id: DB00434
evidence_level: L5
indication_count: 1
monitor_inn: "Cyproheptadine"
predicted_indications: ["nasal cavity disease"]
last_modified_at: 2026-11-24
description: "Cyproheptadine: predicted new indication nasal cavity disease (evidence level L5). In Canada: 3 DINs (3 marketed)"
---

# Cyproheptadine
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

## Cyproheptadine: H1 antihistamine (serotonin antagonist) → nasal cavity disease
{: .text-alpha }

## One-Sentence Summary

Cyproheptadine is an antihistamine that is marketed in Canada as single-ingredient products.
The TxGNN model predicts it may be useful for **nasal cavity disease**,
but the data compiled for this report contain **no clinical trials** and **no publications** on this condition, so the prediction rests on the model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | nasal cavity disease |
| TxGNN Prediction Score | 0.9921 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 3 of 3) |
| Number of DINs | 3 (marketed: 3) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for cyproheptadine: "Cyproheptadine is a serotonin and histamine antagonist with anticholinergic and sedative effects. Antiserotonin and antihistamine drugs appear to compete with serotonin and histamine, respectively, for receptor sites." ([DailyMed: Cyproheptadine Hydrochloride Solution (cyproheptadine hydrochloride) prescribing information, Method Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1acfd050-6c07-a269-e063-6394a90a77e8), label version 2025-10-21; accessed 2026-11-19.) Based on general class knowledge, cyproheptadine is a first-generation H1 antihistamine, and blocking histamine receptors is relevant to conditions that involve nasal inflammation and congestion.

"Nasal cavity disease" is a broad, non-specific term. It covers many conditions, including allergic and vasomotor problems of the nose, which are close to the conditions this drug is already used for. The prediction therefore adds no new, specific disease entity. With no trials or publications in the data, the link rests on the model score and class pharmacology only, and should be treated as a hypothesis.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02332248 | JAMP-CYPROHEPTADINE | CYPROHEPTADINE HYDROCHLORIDE | Marketed |
| 02466732 | EURO-CYPROHEPTADINE 2MG/5ML | CYPROHEPTADINE HYDROCHLORIDE | Marketed |
| 02533065 | MAR-CYPROHEPTADINE | CYPROHEPTADINE HYDROCHLORIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The DINs in the table above are single-ingredient products; the table shows the current status of each in the DPD.

<!-- review:begin ca-lic-20261201s-cyproheptadine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All three licences are for single-ingredient products and are currently valid." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-cyproheptadine-1 -->

## Safety Considerations

- **Drug Interactions**: 100 interacting drugs were identified. Two are rated Major: **potassium citrate** and **potassium chloride**. Most others are rated Moderate, including anticholinergics (atropine, hyoscyamine, scopolamine, glycopyrronium, dicyclomine, trospium), opioids and related agents (morphine, loperamide, opium, eluxadoline), cannabinoids (dronabinol, nabilone), metoclopramide and fenfluramine.

Please refer to the package insert for warnings and contraindications, which were not available in the data compiled for this report.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The only support is a high model score. No trial or publication directly studies this condition, so the evidence level is L5. The predicted term is also too broad to guide a development plan.

**To proceed, the following is needed:**
- A more specific target condition (for example, a defined type of rhinitis or sinonasal disease) in place of the broad term
- Clinical or preclinical studies directly addressing that condition
- Mechanism of action data
- Health Canada package insert warnings and contraindications for the safety review
- Confirmation of dosage forms and routes for the marketed products

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Cyproheptadine Hydrochloride Solution (cyproheptadine hydrochloride) prescribing information, Method Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1acfd050-6c07-a269-e063-6394a90a77e8) |
| 2026-12-01 | „All three licences are for single-ingredient products and are currently valid.“ → „The DINs in the table above are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

