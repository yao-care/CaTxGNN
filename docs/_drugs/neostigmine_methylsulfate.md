---
layout: default
title: Neostigmine Methylsulfate
parent: Model Prediction Only (L5)
nav_order: 770
evidence_level: L5
indication_count: 7
drugbank_id: DB01400
monitor_inn: "Neostigmine"
predicted_indications: ["autoimmune disease of peripheral nervous system", "disease of receptor activity", "hypersplenism (disease)", "atypical hemolytic-uremic syndrome with B factor anomaly", "bronchitis", "fetal akinesia deformation sequence", "myasthenia, congenital, refractory to acetylcholinesterase inhibitors"]
last_modified_at: 2026-12-22
description: "Neostigmine Methylsulfate: predicted new indication Autoimmune disease of peripheral nervous system (evidence level L5). In Canada: 6 DINs (6 marketed)"
---

# Neostigmine Methylsulfate
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **7** 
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

## Neostigmine Methylsulfate: Autoimmune disease of peripheral nervous system
{: .text-alpha }

## One-Sentence Summary

Neostigmine methylsulfate is a reversible acetylcholinesterase inhibitor that raises acetylcholine levels at the neuromuscular junction.
The TxGNN model predicts it may be relevant to **autoimmune disease of peripheral nervous system**, but the data compiled for this report contain **no clinical trials** and **19 publications**, mostly older, mechanistic or animal studies.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Autoimmune disease of peripheral nervous system |
| TxGNN Prediction Score | 0.9997 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 6 of 6) |
| Number of DINs | 6 (marketed: 6) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for neostigmine methylsulfate: "Neostigmine methylsulfate is a competitive cholinesterase inhibitor. By reducing the breakdown of acetylcholine, neostigmine methylsulfate induces an increase in acetylcholine in the synaptic cleft which competes for the same binding site as nondepolarizing neuromuscular blocking agents, and reverses the neuromuscular blockade." ([DailyMed: neostigmine prescribing information, Medical Purchasing Solutions, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=95fb1b3d-be9a-fdb4-e053-2a95a90a5e90), label version 2023-05-15; accessed 2026-12-21.) Based on general pharmacology, neostigmine inhibits acetylcholinesterase, so acetylcholine is broken down more slowly and stays active longer at the neuromuscular junction.

Most of the retrieved literature concerns myasthenia gravis, an autoimmune disorder in which antibodies reduce functional acetylcholine receptors. In that setting, more available acetylcholine can improve neuromuscular transmission, which is why cholinesterase inhibitors are a classic symptomatic approach. The predicted disease label is broad, so any supporting evidence applies mainly to the myasthenia gravis subset and not to autoimmune peripheral nerve disease as a whole.

The high score fits the known pharmacology, but it is a model output and not independent clinical confirmation. None of the cited studies directly evaluates the predicted disease category as a whole, so the evidence level is capped at L5.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [22768972](https://pubmed.ncbi.nlm.nih.gov/22768972/) | 2012 | Review | Expert Opin Ther Pat | Patent review of acetylcholinesterase inhibitors, including drugs used in myasthenia gravis |
| [22676958](https://pubmed.ncbi.nlm.nih.gov/22676958/) | 2013 | Prospective cohort | Clin Neurol Neurosurg | Abnormal sympathetic hyper-reactivity in myasthenia gravis patients |
| [6093617](https://pubmed.ncbi.nlm.nih.gov/6093617/) | 1984 | Clinical study | Anaesthesia | Atracurium in five myasthenic patients; residual block reversed satisfactorily at the end of surgery |
| [183586](https://pubmed.ncbi.nlm.nih.gov/183586/) | 1976 | Mechanistic | Ann N Y Acad Sci | Characteristics of neuromuscular block in myasthenia gravis; reversal by anticholinesterase compounds |
| [7113748](https://pubmed.ncbi.nlm.nih.gov/7113748/) | 1982 | In vitro | Acta Med Okayama | Inhibition of human motor endplate cholinesterase by anticholinesterase compounds |
| [2829056](https://pubmed.ncbi.nlm.nih.gov/2829056/) | 1988 | Clinical physiology | Neurology | Loss of neostigmine-induced responsiveness at motor nerve endings in mild myasthenia |
| [8155454](https://pubmed.ncbi.nlm.nih.gov/8155454/) | 1994 | Case report | Br J Anaesth | Mivacurium in a myasthenic patient; residual block antagonized with neostigmine |
| [35501818](https://pubmed.ncbi.nlm.nih.gov/35501818/) | 2022 | Case report | BMC Neurol | Myasthenia gravis coexisting with HINT1-related motor axonal neuropathy |
| [23460475](https://pubmed.ncbi.nlm.nih.gov/23460475/) | 2013 | Animal | Muscle Nerve | Crotamine compared with neostigmine in myasthenic rats |
| [1179220](https://pubmed.ncbi.nlm.nih.gov/1179220/) | 1975 | Animal | Science | Passive transfer of myasthenia from patients to mice; decremental responses reversed by neostigmine |

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02230592 | NEOSTIGMINE OMEGA | NEOSTIGMINE METHYLSULFATE | Marketed |
| 02230593 | NEOSTIGMINE OMEGA | NEOSTIGMINE METHYLSULFATE | Marketed |
| 02387166 | NEOSTIGMINE OMEGA | NEOSTIGMINE METHYLSULFATE | Marketed |
| 02475480 | NEOSTIGMINE METHYLSULFATE INJECTION USP | NEOSTIGMINE METHYLSULFATE | Marketed |
| 02475499 | NEOSTIGMINE METHYLSULFATE INJECTION USP | NEOSTIGMINE METHYLSULFATE | Marketed |
| 02537516 | NEOSTIGMINE METHYLSULFATE INJECTION, USP | NEOSTIGMINE METHYLSULFATE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

## Safety Considerations

Please refer to the package insert for safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a high model score and on known pharmacology in myasthenia gravis. No clinical trials exist, and the literature is mostly old, mechanistic or animal work that does not directly study the broad predicted disease category.

**To proceed, the following is needed:**
- Narrow the prediction to a specific disease (for example, autoimmune myasthenia gravis) and review controlled clinical evidence for it
- Mechanism of action data and Health Canada package insert warnings and contraindications
- A safety review before any new-use assessment

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism-of-action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: neostigmine prescribing information, Medical Purchasing Solutions, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=95fb1b3d-be9a-fdb4-e053-2a95a90a5e90) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

