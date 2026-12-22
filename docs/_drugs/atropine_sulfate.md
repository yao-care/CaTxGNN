---
layout: default
title: Atropine Sulfate
parent: Model Prediction Only (L5)
nav_order: 89
evidence_level: L5
indication_count: 0
last_modified_at: 2026-12-22
description: "Atropine Sulfate: predicted new indication migraine disorder (evidence level L5). In Canada: 11 DINs (10 marketed)"
---

# Atropine Sulfate
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **0** 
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

## Atropine Sulfate: Muscarinic receptor antagonist → migraine disorder
{: .text-alpha }

## One-Sentence Summary

Atropine sulfate is a drug with 11 Canadian licences on record. The TxGNN model predicts it may be effective for **migraine disorder**, but this is a model prediction only: **no clinical trials and no publications** directly studying migraine disorder were found.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | migraine disorder |
| TxGNN Prediction Score | 0.9956 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 10 of 11; cancelled: 1) |
| Number of DINs | 11 (marketed: 10) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for atropine sulfate: "Atropine competitively blocks the effects of acetylcholine, including excess acetylcholine due to organophosphorus poisoning, at muscarinic cholinergic receptors on smooth muscle, cardiac muscle, secretory gland cells, and in peripheral autonomic ganglia and the central nervous system." ([DailyMed: Atropen Auto-Injector (atropine) prescribing information, Meridian Medical Technologies LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e2d4307d-da8f-49f5-aac0-02355dd9ffb7), label version 2022-09-15; accessed 2026-12-21.) Atropine is generally known as a non-selective muscarinic antagonist. Cholinergic signalling has been proposed to play a role in cortical excitability, trigeminovascular activation and autonomic symptoms in migraine, which offers a plausible but unvalidated link.

No direct study supports this mechanism in migraine. The one related preclinical paper retrieved was filed under a different prediction (migraine with brainstem aura). It suggests that cholinergic activation may *inhibit* cortical spreading depression in mouse neocortex. If so, blocking muscarinic receptors, as atropine does, could be neutral or even counterproductive. The prediction therefore rests on the model score alone.

Systemic anticholinergic effects (fast heart rate, blurred vision, dry mouth, urinary retention, cognitive effects) would also need to be weighed against any possible benefit.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for migraine disorder.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00035017 | ALCON ATROPINE | ATROPINE SULFATE | Marketed |
| 00036323 | LOMOTIL | ATROPINE SULFATE; DIPHENOXYLATE HYDROCHLORIDE | Marketed |
| 00392693 | ATROPINE SULFATE INJECTION USP | ATROPINE SULFATE | Marketed |
| 00392782 | ATROPINE SULFATE INJECTION USP | ATROPINE SULFATE | Marketed |
| 02023695 | ATROPINE | ATROPINE SULFATE | Marketed |
| 02148358 | MINIMS ATROPINE SULPHATE | ATROPINE SULFATE | Marketed |
| 02426269 | ATROPINE SULFATE INJECTION | ATROPINE SULFATE | Marketed |
| 02426277 | ATROPINE SULFATE INJECTION | ATROPINE SULFATE | Marketed |
| 02432188 | ATROPINE INJECTION BP | ATROPINE SULFATE | Marketed |
| 02432196 | ATROPINE INJECTION BP | ATROPINE SULFATE | Marketed |
| 00328154 | ATROPINE SULFATE INJECTION USP | ATROPINE SULFATE | Cancelled post market |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

Of 11 licences on record, 9 single-ingredient and 1 combination product are valid, and 1 is cancelled. Only the first five valid single-ingredient licences are listed above.

## Safety Considerations

Please refer to the package insert for safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The high TxGNN score (0.9956) is not backed by any clinical trial or publication on migraine disorder, so the evidence level is L5. The only related mechanistic signal in mice points in a direction that may not favour muscarinic blockade.

**To proceed, the following is needed:**
- Mechanism-of-action data for atropine, and confirmation of the receptor subtype and any atropine data in the cholinergic/cortical spreading depression literature
- Preclinical or clinical studies directly testing atropine in migraine
- Health Canada package insert warnings and contraindications, which are currently missing and block safety screening
- A risk–benefit assessment of systemic anticholinergic effects in a migraine population, and route-of-administration compatibility

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism-of-action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Atropen Auto-Injector (atropine) prescribing information, Meridian Medical Technologies LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e2d4307d-da8f-49f5-aac0-02355dd9ffb7) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

