---
layout: default
title: Trihexyphenidyl Hydrochloride
parent: Model Prediction Only (L5)
nav_order: 1124
evidence_level: L5
indication_count: 10
drugbank_id: DB00376
monitor_inn: "Trihexyphenidyl"
predicted_indications: ["attention deficit-hyperactivity disorder", "faciodigitogenital syndrome", "attention deficit hyperactivity disorder, inattentive type", "Rasmussen subacute encephalitis", "PLA2G6-associated neurodegeneration", "congenital disorder of glycosylation with defective fucosylation", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "retinal dystrophy with or without extraocular anomalies", "myelitis", "Charcot-Marie-Tooth disease, demyelinating, type 1G"]
last_modified_at: 2026-12-22
description: "Trihexyphenidyl Hydrochloride: predicted new indication Attention deficit-hyperactivity disorder (evidence level L5). In Canada: 2 DINs (2 marketed)"
---

# Trihexyphenidyl Hydrochloride
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **10** 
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

## Trihexyphenidyl Hydrochloride: Attention deficit-hyperactivity disorder
{: .text-alpha }

## One-Sentence Summary

Trihexyphenidyl hydrochloride is a central anticholinergic drug that blocks muscarinic receptors in the brain.
The TxGNN model predicts it may be effective for **attention deficit-hyperactivity disorder**, but there are **0 clinical trials** and only **1 loosely related publication** (a case series on tic disorder with dystonia, not ADHD treatment) behind this prediction.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Attention deficit-hyperactivity disorder |
| TxGNN Prediction Score | 0.9992 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Trihexyphenidyl is described as a central muscarinic (M1-preferring) antagonist that modulates the balance between cholinergic and dopaminergic signalling in the striatum. According to the Clinical Pharmacology section of the US FDA-approved prescribing information for trihexyphenidyl hydrochloride: "Trihexyphenidyl HCl is the substituted piperidine salt, 3-(1-piperidyl)-1-phenylcyclohexyl-1-propanol hydrochloride, which exerts a direct inhibitory effect upon the parasympathetic nervous system. It also has a relaxing effect on smooth musculature; exerted both directly upon the muscle tissue itself and indirectly through an inhibitory effect upon the parasympathetic nervous system." ([DailyMed: trihexyphenidyl hydrochloride prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3e71b957-9495-4583-8f00-99eac715ff85), label version 2026-11-18; accessed 2026-12-21.)

ADHD involves dysregulation of dopamine and noradrenaline signalling, so a link through cholinergic-dopaminergic balance is plausible but indirect. The only linked paper (PMID 21506147) is a clinical series on primary tic disorder associated with dystonia. This is a related neurodevelopmental movement phenotype, not a study of ADHD treatment.

The very high TxGNN score is a model output only and has no supporting clinical data. Anticholinergics can also worsen attention and cognition, which is a safety concern in people with ADHD. Because no cited study directly addresses ADHD, the evidence level is L5.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [21506147](https://pubmed.ncbi.nlm.nih.gov/21506147/) | 2011 | Case series | Movement Disorders | Clinical series describing the co-occurrence of tics and persistent dystonia and its prevalence and characteristics; it does not study ADHD or trihexyphenidyl treatment |

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00545058 | TRIHEXYPHENIDYL | TRIHEXYPHENIDYL HYDROCHLORIDE | Marketed |
| 00545074 | TRIHEXYPHENIDYL | TRIHEXYPHENIDYL HYDROCHLORIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

## Safety Considerations

Please refer to the package insert for safety information.

The mechanism data also flags that anticholinergic drugs can impair attention and cognition, which is relevant to a population with ADHD.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a very high model score but has no clinical trials and no publication that directly studies ADHD. The mechanistic link is indirect, and the expected cognitive adverse effects of anticholinergics argue against use in this condition.

**To proceed, the following is needed:**
- Any clinical or observational study directly evaluating trihexyphenidyl in ADHD
- Package insert warnings and contraindications from Health Canada
- Detailed mechanism of action data
- A review of anticholinergic effects on attention and cognition in this population

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism of action data is not otherwise available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: trihexyphenidyl hydrochloride prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3e71b957-9495-4583-8f00-99eac715ff85) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

