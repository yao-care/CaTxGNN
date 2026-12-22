---
layout: default
title: Mepivacaine Hydrochloride
parent: Model Prediction Only (L5)
nav_order: 698
evidence_level: L5
indication_count: 2
drugbank_id: DB00961
monitor_inn: "Mepivacaine"
predicted_indications: ["gastroduodenitis", "peptic ulcer disease"]
last_modified_at: 2026-12-22
description: "Mepivacaine Hydrochloride: predicted new indication Gastroduodenitis (evidence level L5). In Canada: 7 DINs (7 marketed)"
---

# Mepivacaine Hydrochloride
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

## Mepivacaine Hydrochloride: Gastroduodenitis
{: .text-alpha }

## One-Sentence Summary

Mepivacaine hydrochloride is an amide-type local anesthetic that is currently marketed in Canada.
The TxGNN model predicts it may be relevant to **gastroduodenitis**.
**No clinical trials** and **no publications** directly studying this disease were found, so the prediction rests on the model alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Gastroduodenitis |
| TxGNN Prediction Score | 0.9949 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 7 of 7) |
| Number of DINs | 7 (marketed: 7) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for mepivacaine hydrochloride: "Mepivacaine blocks the generation and the conduction of nerve impulses, presumably by increasing the threshold for electrical excitation in the nerve, by slowing the propagation of the nerve impulse and by reducing the rate of rise of the action potential. In general, the progression of anesthesia is related to the diameter, myelination, and conduction velocity of affected nerve fibers." ([DailyMed: Polocaine-Mpf (mepivacaine hydrochloride) prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a27d0815-ae6b-4a21-a8f5-564c01e83814), label version 2026-12-04; accessed 2026-12-21.) Mepivacaine belongs to the amide-type local anesthetics, which block voltage-gated sodium channels and so reduce nerve signal conduction.

One theoretical link to gastroduodenitis is a local or visceral pain-relieving effect on the upper gastrointestinal tract. Another is a possible effect on mucosal secretion. Both ideas are speculative. No study in the compiled data tests either of them, and no established mechanism connects this drug to gastroduodenitis.

The high score (0.9949) is a computational output of the TxGNN model. It is not clinical evidence. It should be treated only as a signal that the question may be worth investigating.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available.

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00364304 | ISOCAINE HCL INJ 3% | MEPIVACAINE HYDROCHLORIDE | Marketed |
| 00479934 | SCANDONEST 3% PLAIN INJ | MEPIVACAINE HYDROCHLORIDE | Marketed |
| 02241999 | CARBOCAINE 1% | MEPIVACAINE HYDROCHLORIDE | Marketed |
| 02242000 | CARBOCAINE 1% | MEPIVACAINE HYDROCHLORIDE | Marketed |
| 02242001 | CARBOCAINE 2% | MEPIVACAINE HYDROCHLORIDE | Marketed |
| 02330733 | 3% POLOCAINE DENTAL | MEPIVACAINE HYDROCHLORIDE | Marketed |
| 02474174 | CARBOCAINE 3% | MEPIVACAINE HYDROCHLORIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

## Safety Considerations

Please refer to the package insert for safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no supporting clinical trials or publications for gastroduodenitis (Evidence Level L5). The mechanism of action is not documented in the compiled data, and the proposed mechanistic link is speculative. The prediction does not justify further investment at this stage.

**To proceed, the following is needed:**
- The Health Canada package insert, to obtain warnings and contraindications (a blocking gap for safety screening)
- Mechanism of action data, for example from DrugBank
- Preclinical or clinical studies that directly address gastroduodenitis
- An assessment of whether an available dosage form and route of administration are compatible with treating gastroduodenal disease

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism of action data is not available for this drug in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Polocaine-Mpf (mepivacaine hydrochloride) prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a27d0815-ae6b-4a21-a8f5-564c01e83814) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

