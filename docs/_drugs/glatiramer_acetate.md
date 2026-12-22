---
layout: default
title: Glatiramer Acetate
parent: Model Prediction Only (L5)
nav_order: 507
evidence_level: L5
indication_count: 1
drugbank_id: DB05259
monitor_inn: "Glatiramer"
predicted_indications: ["hemoglobinopathy"]
last_modified_at: 2026-12-22
description: "Glatiramer Acetate: predicted new indication Hemoglobinopathy (evidence level L5). In Canada: 4 DINs (4 marketed)"
---

# Glatiramer Acetate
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

## Glatiramer Acetate: Hemoglobinopathy
{: .text-alpha }

## One-Sentence Summary

Glatiramer acetate is an immunomodulator marketed in Canada as several injectable products.
The TxGNN model predicts it may be effective for **hemoglobinopathy**, but the data compiled for this report contain **no clinical trials** and **1 publication**, and that publication does not study hemoglobinopathy treatment, so this prediction rests on the model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Hemoglobinopathy |
| TxGNN Prediction Score | 0.9903 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 4 of 4) |
| Number of DINs | 4 (marketed: 4) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for glatiramer acetate: "The mechanism(s) by which glatiramer acetate exerts its effects in patients with MS are not fully understood. However, glatiramer acetate is thought to act by modifying immune processes that are believed to be responsible for the pathogenesis of MS." ([DailyMed: Glatopa (glatiramer acetate) prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=028fdf0e-2340-407b-bcd8-5a99accdddbf), label version 2026-10-26; accessed 2026-12-21.) Glatiramer acetate is generally described as a random polymer of four amino acids that is thought to shift T-cell responses toward a Th2/regulatory phenotype and to compete with myelin antigens for MHC presentation.

Hemoglobinopathies such as sickle cell disease and thalassemia are primarily genetic disorders of hemoglobin structure or synthesis. Inflammation and immune activation may contribute to complications, but a plausible therapeutic link to glatiramer acetate is speculative. No mechanistic pathway connecting the drug to this disease is documented in the data compiled for this report.

The only associated publication is a multiple sclerosis case report in which the patient also had a history of beta thalassemia. It does not evaluate glatiramer acetate as a treatment for hemoglobinopathy. The high model score therefore cannot be cross-checked against curated drug-target information or direct studies.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [28372806](https://pubmed.ncbi.nlm.nih.gov/28372806/) | 2017 | Review/Case report (inferred from title) | Revue neurologique | Case of multiple immune disorders after natalizumab discontinuation in a woman with multiple sclerosis who also had beta thalassemia; does not address hemoglobinopathy treatment |

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02245619 | COPAXONE | GLATIRAMER ACETATE | Marketed |
| 02456915 | COPAXONE | GLATIRAMER ACETATE | Marketed |
| 02460661 | GLATECT | GLATIRAMER ACETATE | Marketed |
| 02541440 | GLATIRAMER ACETATE INJECTION | GLATIRAMER ACETATE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

## Safety Considerations

Please refer to the package insert for safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a high model score. No clinical trials exist, and the single publication does not study this disease, so the evidence level is L5. No mechanistic link is documented.

**To proceed, the following is needed:**
- Mechanism of action data for glatiramer acetate
- Package insert warnings and contraindications from Health Canada
- Preclinical or mechanistic evidence linking glatiramer acetate to hemoglobinopathy pathophysiology
- A rationale for any specific hemoglobinopathy subtype (e.g., sickle cell disease, thalassemia) before considering clinical studies

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Glatopa (glatiramer acetate) prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=028fdf0e-2340-407b-bcd8-5a99accdddbf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

