---
layout: default
title: Primaquine Phosphate
parent: Model Prediction Only (L5)
nav_order: 916
evidence_level: L5
indication_count: 7
drugbank_id: DB01087
monitor_inn: "Primaquine"
predicted_indications: ["myiasis", "furuncular myiasis", "wound myiasis", "creeping myiasis", "toxoplasmosis", "nocardiosis", "pneumocystosis"]
last_modified_at: 2026-12-22
description: "Primaquine Phosphate: predicted new indication Myiasis (evidence level L5). In Canada: 1 DIN (1 marketed)"
---

# Primaquine Phosphate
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

## Primaquine Phosphate: Myiasis
{: .text-alpha }

## One-Sentence Summary

Primaquine phosphate is an 8-aminoquinoline drug that is currently marketed in Canada.
The TxGNN model predicts it may be effective for **myiasis**, with a score of 0.9976.
However, **no clinical trials and no publications** directly support this prediction, so it remains a computational prediction only.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Myiasis |
| TxGNN Prediction Score | 0.9976 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for primaquine phosphate: "Primaquine phosphate is an 8-aminoquinoline antimalarial drug. The mechanism of action has not been fully established. The major assumptions are an inhibition of the mitochondrial system of dormant parasites, and an oxidative stress generated through reactive metabolites in infected cells." ([DailyMed: primaquine phosphate prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1bfbf4ae-81b8-4160-a00d-6322aadd4b59), label version 2026-02-11; accessed 2026-12-21.) Primaquine belongs to the 8-aminoquinoline class. Published reviews describe its activity against several stages of malaria parasites, and it is also used in combination regimens for a fungal lung infection. No data compiled for this report describe an effect on fly larvae.

Myiasis is an infestation of tissue by fly larvae. It is normally managed by removing the larvae, by wound debridement where relevant, and sometimes with ivermectin. The data show no plausible mechanism by which primaquine would kill or disable larvae, so the mechanistic link is weak.

The model also gives nearly identical scores to several myiasis subtypes (furuncular, wound and creeping myiasis, all 0.9973). This suggests a shared signal inherited across related disease terms rather than independent evidence for each condition. The score should be read as a ranking output from a model, not as proof of efficacy. It should not be called a probability or confidence level.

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
| 02017776 | PRIMAQUINE | PRIMAQUINE PHOSPHATE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The local data list one single-ingredient licence, and it is currently valid. The dosage form and approved indication text are not recorded in the local data.

---

## Safety Considerations

Please refer to the package insert for safety information.

The data compiled for this report include no warnings or contraindications from the Canadian label, and no drug-interaction records were found. This is a gap in the data, not evidence that the drug is safe for this use.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction for myiasis has no supporting trials or publications, so the evidence level is L5. The mechanistic link is also weak, because standard myiasis care relies on larval removal and ivermectin and primaquine has no known larvicidal action. The high score is not enough to justify moving forward.

Of the other predictions in this dataset, only pneumocystosis (score 0.9932) has clinical trial and literature support. That is a separate prediction and does not change the decision for myiasis.

**To proceed, the following is needed:**
- Any direct preclinical or clinical study of primaquine in myiasis; without one, the evidence level stays at L5
- Mechanism of action data, to test whether any antiparasitic activity could apply to dipteran larvae
- The Canadian package insert warnings and contraindications, to complete the safety review
- Drug interaction data, which are currently not available
- A comparison with current standard care (larval removal, ivermectin) to show whether primaquine would add anything

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: primaquine phosphate prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1bfbf4ae-81b8-4160-a00d-6322aadd4b59) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

