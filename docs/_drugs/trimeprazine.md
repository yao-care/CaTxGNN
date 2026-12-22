---
layout: default
title: Trimeprazine
parent: Model Prediction Only (L5)
nav_order: 1127
evidence_level: L5
indication_count: 3
drugbank_id: DB01246
monitor_inn: "Alimemazine"
predicted_indications: ["IgE responsiveness, atopic", "nasal cavity disease", "recalcitrant atopic dermatitis"]
last_modified_at: 2026-12-22
description: "Trimeprazine: predicted new indication IgE responsiveness, atopic (evidence level L5). In Canada: 2 DINs (0 marketed)"
---

# Trimeprazine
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

## Trimeprazine: IgE responsiveness, atopic
{: .text-alpha }

## One-Sentence Summary

Trimeprazine (alimemazine) is a first-generation phenothiazine-class H1 antihistamine with sedative and anticholinergic properties. The TxGNN model predicts it may be relevant to **IgE responsiveness, atopic**, but the data compiled for this report contain **no clinical trials and no publications** for this drug–disease pair. The prediction is therefore a computational signal only.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | IgE responsiveness, atopic |
| TxGNN Prediction Score | 0.9960 |
| Evidence Level | L5 |
| Canada Market Status | Not marketed (licenses canceled: 2 of 2) |
| Number of DINs | 2 (marketed: 0) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

Currently, detailed mechanism of action data for trimeprazine is not available in the compiled data. The reasoning below rests on general knowledge of the drug class, not on supplied mechanism data. Trimeprazine is a phenothiazine-class H1 receptor antagonist. Blocking H1 receptors is biologically plausible for reducing histamine-driven symptoms in IgE-mediated allergic responses, such as itching, vasodilation and mucosal swelling.

There is an important limit to this link. Antihistamines act downstream of mast-cell degranulation. They do not change IgE production or the underlying atopic IgE responsiveness. Any benefit would therefore most likely be symptomatic rather than disease-modifying. The high TxGNN score (0.9960) should be read as a model output, not as evidence of clinical effect.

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
| 01926292 | PANECTYL | TRIMEPRAZINE (TRIMEPRAZINE TARTRATE) | Cancelled post market |
| 01926306 | PANECTYL | TRIMEPRAZINE (TRIMEPRAZINE TARTRATE) | Cancelled post market |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

Health Canada records for this drug show a market status of **cancelled only**: no valid licences are currently on record, and all recorded authorisations are cancelled. Under current Canadian market conditions, a repurposing programme would therefore have no actively marketed product to build on.

---

## Safety Considerations

Please refer to the package insert for safety information.

As a first-generation sedating antihistamine, the drug class is generally associated with sedation and anticholinergic burden. This is class-level background, not product-specific data from the compiled sources.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a plausible class-level rationale (H1 antagonism for allergic symptoms). However, no trials or publications directly study this disease, so the evidence level is L5. The expected effect is symptomatic and would not modify IgE responsiveness itself.

**To proceed, the following is needed:**
- Mechanism of action data (for example from DrugBank) to support a mechanistic-link analysis
- Package insert warnings and contraindications from Health Canada, which are required before any safety screening
- Published or registered studies that directly address atopic IgE responsiveness with this drug
- A clear definition of the clinical endpoint, since "IgE responsiveness" is a laboratory or phenotypic concept rather than a treatable symptom
- Clarification of whether a marketable product or formulation is feasible, given that all Canadian licences are cancelled
## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

