---
layout: default
title: Phenobarbital Sodium
parent: Model Prediction Only (L5)
nav_order: 862
evidence_level: L5
indication_count: 3
drugbank_id: DB01174
monitor_inn: "Phenobarbital"
predicted_indications: ["trigeminal nerve neoplasm", "trigeminal neuralgia", "beta-ketothiolase deficiency"]
last_modified_at: 2026-12-22
description: "Phenobarbital Sodium: predicted new indication Trigeminal nerve neoplasm (evidence level L5). In Canada: 11 DINs (11 marketed)"
---

# Phenobarbital Sodium
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **3** 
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

## Phenobarbital Sodium: Trigeminal nerve neoplasm
{: .text-alpha }

## One-Sentence Summary

Phenobarbital sodium is a barbiturate anticonvulsant and sedative that enhances GABA-A receptor activity.
The TxGNN model predicts it may be effective for **trigeminal nerve neoplasm**,
but the data compiled for this report contain **no clinical trials** and **only 1 publication**, which concerns Sturge-Weber syndrome rather than this disease, so the prediction rests on the model score alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Trigeminal nerve neoplasm |
| TxGNN Prediction Score | 0.9996 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 11 of 11) |
| Number of DINs | 11 (marketed: 11) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for phenobarbital sodium: "The precise mechanism of action for phenobarbital for the treatment of neonatal seizures is not fully understood, but it is thought to involve potentiation of synaptic inhibition through an action on the GABA A receptor." ([DailyMed: Sezaby (phenobarbital sodium) prescribing information, Sun Pharmaceutical Industries, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8c7d0402-4977-4c25-bc4b-11db91339e9a), label version 2026-10-23; accessed 2026-12-21.) Phenobarbital is generally known as a GABA-A positive allosteric modulator with anticonvulsant and sedative effects. It has no known antineoplastic activity.

No credible mechanistic link to trigeminal nerve neoplasm was identified. The high score of 0.9996 most likely reflects proximity to seizure and neurological disease nodes in the model's data, not a therapeutic relationship.

The only associated publication describes Sturge-Weber syndrome, a neurocutaneous disorder in which phenobarbital is used for symptomatic seizure control. That is not tumour treatment, so this prediction should be regarded as unsupported at present.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [9157801](https://pubmed.ncbi.nlm.nih.gov/9157801/) | 1997 | Case series | Anales espanoles de pediatria | Review of 14 Sturge-Weber syndrome cases (clinical features, course, treatment response). It does not study trigeminal nerve neoplasm or show phenobarbital antitumour effects. |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00178799 | PHENOBARB | PHENOBARBITAL | Marketed |
| 00178802 | PHENOBARB | PHENOBARBITAL | Marketed |
| 00178810 | PHENOBARB | PHENOBARBITAL | Marketed |
| 00178829 | PHENOBARB | PHENOBARBITAL | Marketed |
| 00645575 | PHENOBARB ELIXIR | PHENOBARBITAL | Marketed |
| 02304082 | PHENOBARBITAL SODIUM INJECTION, USP | PHENOBARBITAL SODIUM | Marketed |
| 02304090 | PHENOBARBITAL SODIUM INJECTION, USP | PHENOBARBITAL SODIUM | Marketed |
| 02557789 | JAMP PHENOBARBITAL | PHENOBARBITAL | Marketed |
| 02557797 | JAMP PHENOBARBITAL | PHENOBARBITAL | Marketed |
| 02557800 | JAMP PHENOBARBITAL | PHENOBARBITAL | Marketed |
| 02557819 | JAMP PHENOBARBITAL | PHENOBARBITAL | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The list shows 5 of the 11 valid single-ingredient authorizations.

---

## Safety Considerations

Please refer to the package insert for safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by a model score. No trial or publication directly studies phenobarbital in trigeminal nerve neoplasm, no mechanistic link is evident, and the evidence level is L5.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from Health Canada, for safety screening
- Mechanism-of-action data (e.g. from DrugBank)
- Any preclinical or clinical evidence that directly addresses phenobarbital in trigeminal nerve tumours, to justify further evaluation

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism-of-action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Sezaby (phenobarbital sodium) prescribing information, Sun Pharmaceutical Industries, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8c7d0402-4977-4c25-bc4b-11db91339e9a) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

