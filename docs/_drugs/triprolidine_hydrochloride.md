---
layout: default
title: Triprolidine Hydrochloride
parent: Model Prediction Only (L5)
nav_order: 1129
evidence_level: L5
indication_count: 5
drugbank_id: DB00427
monitor_inn: "Triprolidine"
predicted_indications: ["nasal cavity disease", "pharyngitis", "acute laryngopharyngitis", "recalcitrant atopic dermatitis", "IgE responsiveness, atopic"]
last_modified_at: 2026-12-23
description: "Triprolidine Hydrochloride: predicted new indication Nasal cavity disease (evidence level L5). In Canada: 2 DINs (2 marketed)"
---

# Triprolidine Hydrochloride
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **5** 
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

## Triprolidine Hydrochloride: Nasal cavity disease
{: .text-alpha }

## One-Sentence Summary

Triprolidine hydrochloride is a first-generation H1-receptor antagonist (antihistamine).
The TxGNN model predicts it may be effective for **nasal cavity disease**, with a prediction score of **0.9983**.
No clinical trials or publications directly support this prediction, so it rests on model output and general pharmacology only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Nasal cavity disease |
| TxGNN Prediction Score | 0.9983 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of triprolidine hydrochloride as: Histamine H1 receptor antagonist ([ChEMBL CHEMBL3188034 (triprolidine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3188034), CC BY-SA 3.0; accessed 2026-12-22.) Based on general pharmacology, triprolidine is a first-generation H1-receptor antagonist. Blocking H1 receptors is plausibly relevant to histamine-mediated nasal symptoms such as runny nose, sneezing and congestion.

This link rests on general knowledge of the drug class and not on the supplied data. The very high TxGNN score is a model prediction only. "Nasal cavity disease" is also a broad term rather than a defined clinical endpoint, so any follow-up would first need a specific condition (for example allergic rhinitis or the common cold) to be chosen.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for nasal cavity disease.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02053403 | TEVA-COTRIDIN EXPECTORANT | CODEINE PHOSPHATE; GUAIFENESIN; PSEUDOEPHEDRINE HYDROCHLORIDE; TRIPROLIDINE HYDROCHLORIDE | Marketed |
| 02169126 | TEVA-COTRIDIN | CODEINE PHOSPHATE; PSEUDOEPHEDRINE HYDROCHLORIDE; TRIPROLIDINE HYDROCHLORIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

Both listed licences are valid, but they are combination products, so they do not describe how triprolidine alone is approved or marketed.

## Safety Considerations

Please refer to the package insert for safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a high model score but no supporting clinical trials or publications for this disease, which places it at evidence level L5. The target term is also too broad to act on.

**To proceed, the following is needed:**
- Mechanism of action data for triprolidine
- Package insert warnings and contraindications from Health Canada
- A specific, clinically defined nasal condition to test
- A search for trials or studies that directly address that condition

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-22 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL3188034 (triprolidine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3188034) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

