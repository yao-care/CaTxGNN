---
layout: default
title: Sodium Sulfate Anhydrous
parent: Model Prediction Only (L5)
nav_order: 1020
evidence_level: L5
indication_count: 1
drugbank_id: DB09472
monitor_inn: "Sodium sulfate"
predicted_indications: ["dyspepsia"]
last_modified_at: 2026-12-22
description: "Sodium Sulfate Anhydrous: predicted new indication Dyspepsia (evidence level L5). In Canada: 7 DINs (7 marketed)"
---

# Sodium Sulfate Anhydrous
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

## Sodium Sulfate Anhydrous: Dyspepsia
{: .text-alpha }

## One-Sentence Summary

Sodium sulfate anhydrous is a salt that is currently marketed in Canada only as a component of combination products.
The TxGNN model predicts it may be relevant to **dyspepsia**, but the data compiled for this report contain **no clinical trials** and **no publications that directly study this drug in dyspepsia**.
The prediction is therefore supported by the model score alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Dyspepsia |
| TxGNN Prediction Score | 0.9909 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 7 of 7) |
| Number of DINs | 7 (marketed: 7) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for polyethylene glycol 3350, sodium sulfate, sodium chloride, potassium chloride, ascorbic acid, sodium ascorbate (a combination product containing sodium sulfate anhydrous): "The primary mode of action is osmotic action of polyethylene glycol 3350, sodium sulfate, sodium chloride, potassium chloride, sodium ascorbate, and ascorbic acid, which induce a laxative effect." ([DailyMed: Moviprep (polyethylene glycol 3350, sodium sulfate, sodium chloride, potassium chloride, ascorbic acid, sodium ascorbate) prescribing information, Salix Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8ff46193-2a3b-4de0-9572-775dda8cd8b2), label version 2025-10-31; accessed 2026-12-21.) Sodium sulfate anhydrous is a saline salt that is used as one ingredient in multi-component products. It has no single-ingredient licence in the local data. The model's score therefore cannot be explained by a documented mechanism.

Dyspepsia is a functional upper gastrointestinal complaint, and a gut-acting saline agent could plausibly touch the same organ system. This is only a loose, hypothesis-level link. The data compiled for this report contain no mechanistic study, no clinical observation and no rationale that connects sodium sulfate to dyspepsia. The prediction should be treated as a hypothesis to test, not as a supported repurposing direction.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Three publications were retrieved. None of them tests sodium sulfate anhydrous as a treatment for dyspepsia. Dyspepsia appears only in their background text, or in the context of other agents.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [36614242](https://pubmed.ncbi.nlm.nih.gov/36614242/) | 2023 | Preclinical study | International Journal of Molecular Sciences | Atractylodin, a herbal compound traditionally used for gastrointestinal complaints including dyspepsia, reduced colitis via PPARα agonism. Sodium sulfate is not the subject of the study. |
| [33918638](https://pubmed.ncbi.nlm.nih.gov/33918638/) | 2021 | Animal study | Molecules | Dextran sodium sulfate (a different compound used to induce intestinal injury) altered donepezil pharmacokinetics and gastric myoelectric activity in pigs. Dyspepsia is mentioned only as a donepezil side effect. |
| [40391232](https://pubmed.ncbi.nlm.nih.gov/40391232/) | 2025 | Preclinical / network pharmacology | Journal of Inflammation Research | Si-Ni Decoction, a traditional Chinese formula, was evaluated in ulcerative colitis through gut microbiota modulation and AKT1 inhibition. Sodium sulfate is not the subject of the study. |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00677442 | COLYTE | POLYETHYLENE GLYCOL 3350; POTASSIUM CHLORIDE; SODIUM BICARBONATE; SODIUM CHLORIDE; SODIUM SULFATE | Marketed |
| 00777838 | PEGLYTE POWDER | MACROGOL; POTASSIUM CHLORIDE; SODIUM BICARBONATE; SODIUM CHLORIDE; SODIUM SULFATE | Marketed |
| 02326302 | BI-PEGLYTE | BISACODYL; POLYETHYLENE GLYCOL 3350; POTASSIUM CHLORIDE; SODIUM BICARBONATE; SODIUM CHLORIDE; SODIUM SULFATE | Marketed |
| 02359499 | MOVIPREP | ASCORBIC ACID; POLYETHYLENE GLYCOL 3350; POTASSIUM CHLORIDE; SODIUM ASCORBATE; SODIUM CHLORIDE; SODIUM SULFAT… | Marketed |
| 02368234 | JAMPLYTE | POLYETHYLENE GLYCOL 3350; POTASSIUM CHLORIDE; SODIUM BICARBONATE; SODIUM CHLORIDE; SODIUM SULFATE | Marketed |
| 02378329 | JAMPLYTE | POLYETHYLENE GLYCOL 3350; POTASSIUM CHLORIDE; SODIUM BICARBONATE; SODIUM CHLORIDE; SODIUM SULFATE | Marketed |
| 02552612 | JAMPLYTE + BISACODYL | BISACODYL; POLYETHYLENE GLYCOL 3350; POTASSIUM CHLORIDE; SODIUM BICARBONATE; SODIUM CHLORIDE; SODIUM SULFATE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

## Safety Considerations

Please refer to the package insert for safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a model score of 0.9909 alone. No clinical trial or publication in the compiled data directly studies sodium sulfate anhydrous in dyspepsia, so the evidence level is L5. All valid Canadian licences are for combination products, and no safety or mechanism data are available. These gaps are too large to advance the candidate.

**To proceed, the following is needed:**
- Direct preclinical or clinical studies of sodium sulfate (or a product containing it) in dyspepsia
- Mechanism of action data, to establish a plausible link to dyspepsia
- Safety information from the Health Canada package inserts (warnings, contraindications, interactions)
- A review of whether a single-ingredient exposure could be separated from the combination products now on the market

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism of action data are not currently available for this drug" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Moviprep (polyethylene glycol 3350, sodium sulfate, sodium chloride, potassium chloride, ascorbic acid, sodium ascorbate) prescribing information, Salix Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8ff46193-2a3b-4de0-9572-775dda8cd8b2) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

