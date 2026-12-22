---
layout: default
title: Danaparoid Sodium
parent: Model Prediction Only (L5)
nav_order: 282
evidence_level: L5
indication_count: 6
drugbank_id: DB06754
monitor_inn: "Danaparoid"
predicted_indications: ["Glanzmann thrombasthenia", "primary release disorder of platelets", "pseudo-von Willebrand disease", "bleeding diathesis due to a collagen receptor defect", "hemorrhagic disorder due to a constitutional thrombocytopenia", "Scott syndrome"]
last_modified_at: 2026-12-22
description: "Danaparoid Sodium: predicted new indication Glanzmann thrombasthenia (evidence level L5). In Canada: 1 DIN (1 marketed)"
---

# Danaparoid Sodium
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **6** 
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

## Danaparoid Sodium: Glanzmann thrombasthenia
{: .text-alpha }

## One-Sentence Summary

Danaparoid sodium is a heparinoid anticoagulant. The TxGNN model predicts it may be relevant to **Glanzmann thrombasthenia**, but **no clinical trials and no publications** were found to support this direction, and the mechanistic rationale points the opposite way: an anticoagulant would be expected to worsen a bleeding disorder.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Glanzmann thrombasthenia |
| TxGNN Prediction Score | 0.9988 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Detailed mechanism-of-action data for this drug are not available in the compiled data. From general pharmacology, danaparoid is a mixture of glycosaminoglycans (low-molecular-weight heparan sulfate, dermatan sulfate and chondroitin sulfate). It acts as an anticoagulant mainly by enhancing antithrombin-mediated inhibition of factor Xa and, to a lesser degree, thrombin inhibition via heparin cofactor II.

Glanzmann thrombasthenia is an inherited platelet disorder caused by absent or defective integrin αIIbβ3, which leads to bleeding. No plausible mechanistic link connects an anticoagulant to treating this condition. Further reduction of clotting would be expected to increase bleeding risk. The high score (0.9988) most likely reflects the model's proximity between drugs and diseases within the haemostasis and coagulation domain rather than a true therapeutic relationship. This prediction should be regarded as a model artefact until shown otherwise.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02129043 | ORGARAN | DANAPAROID SODIUM | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

## Safety Considerations

Please refer to the package insert for safety information. No interaction records were found in the compiled data. Because of danaparoid's anticoagulant action, bleeding risk is the central concern for any use in a patient with a platelet or bleeding disorder.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a model score alone, with no trials or publications, and the pharmacology (anticoagulation) argues against benefit in a bleeding disorder such as Glanzmann thrombasthenia. The evidence level is L5.

**To proceed, the following is needed:**
- Any preclinical or clinical study that directly examines danaparoid in Glanzmann thrombasthenia, together with a credible mechanistic rationale that addresses the bleeding-risk concern
- Package insert warnings and contraindications from Health Canada
- Mechanism-of-action data from a curated source such as DrugBank
## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

