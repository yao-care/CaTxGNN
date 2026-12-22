---
layout: default
title: Dicyclomine Hydrochloride
parent: Model Prediction Only (L5)
nav_order: 327
evidence_level: L5
indication_count: 2
drugbank_id: DB00804
monitor_inn: "Dicyclomine"
predicted_indications: ["cauda equina syndrome", "obsolete neurogenic bladder (disease)"]
last_modified_at: 2026-12-22
description: "Dicyclomine Hydrochloride: predicted new indication Cauda equina syndrome (evidence level L5). In Canada: 3 DINs (3 marketed)"
---

# Dicyclomine Hydrochloride
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **2** 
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

## Dicyclomine Hydrochloride: Cauda equina syndrome
{: .text-alpha }

## One-Sentence Summary

Dicyclomine hydrochloride is an antimuscarinic, smooth-muscle-relaxing (antispasmodic) agent marketed in Canada.
The TxGNN model predicts it may be relevant to **cauda equina syndrome**, with a score of 0.9966.
Currently there are **no clinical trials** and **no publications** supporting this direction, so it rests on model prediction alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Cauda equina syndrome |
| TxGNN Prediction Score | 0.9966 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 3 of 3) |
| Number of DINs | 3 (marketed: 3) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for dicyclomine hydrochloride: "Dicyclomine relieves smooth muscle spasm of the gastrointestinal tract. Animal studies indicate that this action is achieved via a dual mechanism: • a specific anticholinergic effect (antimuscarinic) at the acetylcholine-receptor sites with approximately 1/8 the milligram potency of atropine ( in vitro, guinea pig ileum); and • a direct effect upon smooth muscle (musculotropic) as evidenced by dicyclomine’s antagonism of bradykinin- and histamine-induced spasms of the isolated guinea pig ileum." ([DailyMed: dicyclomine hydrochloride prescribing information, Annora Pharma Private Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=94f36e5d-5fc4-480f-8284-72a2ce676f60), label version 2026-12-11; accessed 2026-12-21.) Based on its drug class, dicyclomine acts as an antimuscarinic and antispasmodic: it blocks muscarinic receptors and also relaxes smooth muscle directly.

A plausible but indirect link is symptomatic relief of bladder or bowel dysfunction, such as detrusor overactivity, that can follow cauda equina syndrome. The drug would not address the underlying cause, which is nerve root compression requiring urgent surgical decompression.

There is also a safety concern with this rationale. Anticholinergic agents can worsen urinary retention, a common feature of cauda equina syndrome. The high score (0.9966) is a computational prediction only and cannot be cross-checked against curated mechanism data.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00557102 | RIVA-DICYCLOMINE | DICYCLOMINE HYDROCHLORIDE | Marketed |
| 02366088 | JAMP-DICYCLOMINE HCL | DICYCLOMINE HYDROCHLORIDE | Marketed |
| 02391619 | JAMP-DICYCLOMINE HCL | DICYCLOMINE HYDROCHLORIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

## Safety Considerations

Please refer to the package insert for safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no supporting clinical trials or publications (evidence level L5). The proposed mechanism is indirect and symptomatic, and the anticholinergic effect may worsen urinary retention in this condition.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications, which are required before any safety screening
- Curated mechanism of action data for dicyclomine
- Studies that directly examine dicyclomine in cauda equina syndrome or its bladder and bowel dysfunction
- A safety assessment of anticholinergic use in patients with urinary retention

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: dicyclomine hydrochloride prescribing information, Annora Pharma Private Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=94f36e5d-5fc4-480f-8284-72a2ce676f60) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

