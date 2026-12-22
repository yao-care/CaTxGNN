---
layout: default
title: Enoxaparin Sodium
parent: Model Prediction Only (L5)
nav_order: 388
evidence_level: L5
indication_count: 1
drugbank_id: DB01225
monitor_inn: "Enoxaparin"
predicted_indications: ["thrombophilia due to protein C deficiency, autosomal recessive"]
last_modified_at: 2026-12-22
description: "Enoxaparin Sodium: predicted new indication Thrombophilia due to protein C deficiency, autosomal recessive (evidence level L5). In Canada: at least 20 DINs"
---

# Enoxaparin Sodium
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

## Enoxaparin Sodium: Thrombophilia due to protein C deficiency, autosomal recessive
{: .text-alpha }

## One-Sentence Summary

Enoxaparin sodium is a low-molecular-weight heparin anticoagulant. The TxGNN model predicts it may be useful for **thrombophilia due to protein C deficiency, autosomal recessive**, with a score of **0.9958**. The data compiled for this report contain **no clinical trials and no publications** for this indication, so the prediction is supported by the model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Thrombophilia due to protein C deficiency, autosomal recessive |
| TxGNN Prediction Score | 0.9958 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs on record: at least 20) |
| Number of DINs | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for enoxaparin sodium: "Enoxaparin is a low molecular weight heparin which has antithrombotic properties." ([DailyMed: Lovenox (enoxaparin sodium) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5017a927-2a24-4f27-89f9-27c805bf7d59), label version 2026-05-28; accessed 2026-12-21.) Based on general pharmacology, enoxaparin potentiates antithrombin III and mainly inhibits factor Xa, with weaker inhibition of thrombin. This reduces thrombin generation.

Protein C deficiency impairs a natural anticoagulant pathway, which leaves the body prone to excess thrombin generation and clotting. A drug that dampens coagulation through an independent, antithrombin-dependent route could therefore plausibly compensate for this defect. This is why the model's prediction is biologically coherent.

This is a mechanistic argument only. The TxGNN score is a computational output, not clinical evidence. The compiled data contain no study of enoxaparin in this disease, and the missing mechanism data further limit how far the link can be assessed.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02242692 | LOVENOX HP | ENOXAPARIN SODIUM | Marketed |
| 02378469 | LOVENOX HP | ENOXAPARIN SODIUM | Marketed |
| 02506459 | NOROMBY | ENOXAPARIN SODIUM | Marketed |
| 02506467 | NOROMBY | ENOXAPARIN SODIUM | Marketed |
| 02506483 | NOROMBY | ENOXAPARIN SODIUM | Marketed |
| 02506505 | NOROMBY HP | ENOXAPARIN SODIUM | Marketed |
| 02507501 | INCLUNOX | ENOXAPARIN SODIUM | Marketed |
| 02507536 | INCLUNOX | ENOXAPARIN SODIUM | Marketed |
| 02507579 | INCLUNOX HP | ENOXAPARIN SODIUM | Marketed |
| 02509083 | REDESCA | ENOXAPARIN SODIUM | Marketed |
| 02509091 | REDESCA | ENOXAPARIN SODIUM | Marketed |
| 02509105 | REDESCA | ENOXAPARIN SODIUM | Marketed |
| 02509148 | REDESCA HP | ENOXAPARIN SODIUM | Marketed |
| 02509156 | REDESCA HP | ENOXAPARIN SODIUM | Marketed |
| 02532263 | ELONOX | ENOXAPARIN SODIUM | Marketed |
| 02532298 | ELONOX | ENOXAPARIN SODIUM | Marketed |
| 02539985 | AXBERI | ENOXAPARIN SODIUM | Marketed |
| 02540029 | AXBERI HP | ENOXAPARIN SODIUM | Marketed |
| 02540037 | AXBERI HP | ENOXAPARIN SODIUM | Marketed |
| 02540045 | AXBERI | ENOXAPARIN SODIUM | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

The data contain only part of the DINs for this ingredient; the list may be incomplete.

<!-- licenses:end -->

## Safety Considerations

Please refer to the package insert for safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is mechanistically plausible and has a high model score of 0.9958. However, no clinical trial or publication directly studies enoxaparin in this disease, so the evidence level is L5 (model prediction only). Safety information is also missing.

**To proceed, the following is needed:**
- A literature search for clinical use of low-molecular-weight heparins in protein C deficiency (case series, registries, guidelines)
- A search of clinical trial registries for this indication
- The Health Canada package insert, to extract warnings, contraindications and interaction data
- Detailed mechanism of action data (for example from DrugBank)
- An assessment of route and dosing compatibility for this population

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism of action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Lovenox (enoxaparin sodium) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5017a927-2a24-4f27-89f9-27c805bf7d59) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

