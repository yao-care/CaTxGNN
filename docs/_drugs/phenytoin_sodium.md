---
layout: default
title: Phenytoin Sodium
parent: Model Prediction Only (L5)
nav_order: 870
evidence_level: L5
indication_count: 3
drugbank_id: DB00252
monitor_inn: "Phenytoin"
predicted_indications: ["trigeminal nerve neoplasm", "trigeminal neuralgia", "beta-ketothiolase deficiency"]
last_modified_at: 2026-12-22
description: "Phenytoin Sodium: predicted new indication Trigeminal nerve neoplasm (evidence level L5). In Canada: 8 DINs (7 marketed, 1 dormant)"
---

# Phenytoin Sodium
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

## Phenytoin Sodium: Trigeminal nerve neoplasm
{: .text-alpha }

## One-Sentence Summary

Phenytoin sodium is an anticonvulsant that blocks voltage-gated sodium channels. The TxGNN model predicts it may be effective for **trigeminal nerve neoplasm**, but the data compiled for this report contain **no clinical trials** and **no publications** that directly study phenytoin in this disease. The evidence is model prediction only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Trigeminal nerve neoplasm |
| TxGNN Prediction Score | 0.9999 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 7 of 8; dormant: 1) |
| Number of DINs | 8 (marketed: 7) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for phenytoin sodium: "The precise mechanism by which phenytoin exerts its therapeutic effect has not been established but is thought to involve the voltage-dependent blockade of membrane sodium channels resulting in a reduction in sustained high-frequency neuronal discharges." ([DailyMed: Extended Phenytoin Sodium (phenytoin sodium) prescribing information, Coupler LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=618272bb-eda8-8f65-e063-6394a90a9beb), label version 2026-11-30; accessed 2026-12-21.) In general, phenytoin is known to block voltage-gated sodium channels in a use-dependent manner, which suppresses repetitive, high-frequency neuronal firing.

This mechanism could relieve seizures or neuropathic pain that accompany a lesion along the trigeminal nerve. It would not be expected to treat the tumour itself, and no direct link to tumour biology was identified. The high score most likely reflects the model's association with nearby nerve-related conditions, particularly trigeminal neuralgia, rather than independent evidence. This prediction should therefore be read as a weak signal, not as evidence of anti-tumour activity.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

The two publications retrieved for this prediction do not test phenytoin in trigeminal nerve neoplasm. They are listed for context only.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [17997704](https://pubmed.ncbi.nlm.nih.gov/17997704/) | 2007 | Review | Expert Rev Neurother | Overview of medical and surgical treatments for trigeminal neuralgia; does not address phenytoin in a trigeminal neoplasm |
| [9157801](https://pubmed.ncbi.nlm.nih.gov/9157801/) | 1997 | Case series | An Esp Pediatr | Clinical characteristics, course and treatment response in 14 cases of Sturge-Weber syndrome; not a trigeminal neoplasm study |

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00022772 | DILANTIN | PHENYTOIN SODIUM | Marketed |
| 00022780 | DILANTIN | PHENYTOIN SODIUM | Marketed |
| 00023698 | DILANTIN INFATABS | PHENYTOIN | Marketed |
| 00780626 | PHENYTOIN SODIUM INJECTION USP | PHENYTOIN SODIUM | Marketed |
| 02250896 | TARO-PHENYTOIN | PHENYTOIN | Marketed |
| 02431378 | PHENYTOIN SODIUM INJECTION USP | PHENYTOIN SODIUM | Marketed |
| 02460912 | PHENYTOIN SODIUM | PHENYTOIN SODIUM | Marketed |
| 00498335 | PHENYTOIN SODIUM INJECTION USP | PHENYTOIN SODIUM | Dormant |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

## Safety Considerations

Please refer to the package insert for safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on the model score alone. No trials or studies directly address phenytoin in trigeminal nerve neoplasm, and no mechanism linking sodium channel blockade to tumour control was identified.

**To proceed, the following is needed:**
- Any study that directly tests phenytoin in trigeminal nerve neoplasm, or a biological rationale showing an effect on the tumour itself rather than on associated symptoms
- Mechanism of action data from a drug reference source
- Package insert warnings, contraindications and drug interaction data from Health Canada. Phenytoin has a narrow therapeutic index and is a strong enzyme inducer, so interaction data in particular must be verified before any further assessment

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Extended Phenytoin Sodium (phenytoin sodium) prescribing information, Coupler LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=618272bb-eda8-8f65-e063-6394a90a9beb) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

