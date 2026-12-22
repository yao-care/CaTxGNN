---
layout: default
title: Rocuronium Bromide
parent: Model Prediction Only (L5)
nav_order: 977
evidence_level: L5
indication_count: 9
drugbank_id: DB00728
monitor_inn: "Rocuronium"
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "cauda equina syndrome", "atrophoderma vermiculata", "ulerythema ophryogenesis", "obsolete neurogenic bladder (disease)", "irritable bowel syndrome", "sciatic neuropathy", "headache disorder"]
last_modified_at: 2026-12-22
description: "Rocuronium Bromide: predicted new indication Migraine disorder (evidence level L5). In Canada: 6 DINs (6 marketed)"
---

# Rocuronium Bromide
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

## Rocuronium Bromide: Migraine disorder
{: .text-alpha }

## One-Sentence Summary

Rocuronium bromide is a non-depolarizing neuromuscular blocking agent that acts as a competitive antagonist at nicotinic acetylcholine receptors.
The TxGNN model predicts it may be relevant for **偏頭痛 (migraine disorder)**, but this is a model prediction only: the data compiled for this report contain **1 clinical trial** (an observational pediatric pharmacokinetic study with no migraine endpoint) and **no publications** studying migraine directly.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Migraine disorder |
| TxGNN Prediction Score | 0.9990 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 6 of 6) |
| Number of DINs | 6 (marketed: 6) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for rocuronium bromide: "Rocuronium bromide is a nondepolarizing neuromuscular blocking agent with a rapid to intermediate onset depending on dose and intermediate duration. It acts by competing for cholinergic receptors at the motor end-plate. This action is antagonized by acetylcholinesterase inhibitors, such as neostigmine and edrophonium." ([DailyMed: rocuronium bromide prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=309aeb1b-8022-4df7-8194-ae6529e3395c), label version 2026-12-04; accessed 2026-12-21.) Rocuronium is generally known as a neuromuscular blocker that competitively antagonizes nicotinic acetylcholine receptors at the neuromuscular junction, producing skeletal muscle relaxation, mainly in anesthesia and intubation settings.

For migraine, no established mechanistic link was identified. Migraine pathophysiology involves CGRP signalling, trigeminovascular activation and cortical spreading depression, none of which is a recognized target of peripheral muscle relaxation. The high TxGNN score (0.9990) is a network-based prediction without supporting clinical data, and it should be read as a hypothesis-generating signal rather than evidence of efficacy.

Related predictions at lower ranks (such as migraine with brainstem aura) appear to reflect propagation from the migraine node rather than independent biological rationale.

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT01431326](https://clinicaltrials.gov/study/NCT01431326) | N/A | Completed | 3520 | Observational pediatric pharmacokinetic study of understudied drugs given per standard of care; no migraine endpoint, so it provides no indication-specific evidence |

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02318415 | ROCURONIUM BROMIDE INJECTION | ROCURONIUM BROMIDE | Marketed |
| 02469774 | ROCURONIUM BROMIDE INJECTION | ROCURONIUM BROMIDE | Marketed |
| 02498820 | ROCURONIUM BROMIDE INJECTION | ROCURONIUM BROMIDE | Marketed |
| 02517744 | ROCURONIUM BROMIDE INJECTION | ROCURONIUM BROMIDE | Marketed |
| 02528657 | ROCURONIUM BROMIDE INJECTION | ROCURONIUM BROMIDE | Marketed |
| 02529831 | ROCURONIUM BROMIDE INJECTION | ROCURONIUM BROMIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

## Safety Considerations

Please refer to the package insert for safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a model score alone. The only trial found is a generic pediatric pharmacokinetic study with no migraine outcome, no publication studies rocuronium in migraine, and no plausible mechanism links peripheral neuromuscular blockade to migraine. The evidence level is therefore L5.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from Health Canada, which are currently missing and block safety screening
- Mechanism-of-action data (for example from DrugBank) to allow a formal mechanistic-link analysis
- Any preclinical or clinical study that directly examines rocuronium in migraine, together with a rationale for why a systemic paralytic agent would be acceptable for a chronic, non-anesthesia condition

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism-of-action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: rocuronium bromide prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=309aeb1b-8022-4df7-8194-ae6529e3395c) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

