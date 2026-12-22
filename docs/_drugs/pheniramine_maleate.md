---
layout: default
title: Pheniramine Maleate
parent: Model Prediction Only (L5)
nav_order: 859
evidence_level: L5
indication_count: 1
drugbank_id: DB01620
monitor_inn: "Pheniramine"
predicted_indications: ["nasal cavity disease"]
last_modified_at: 2026-12-23
description: "Pheniramine Maleate: predicted new indication Nasal cavity disease (evidence level L5). In Canada: 9 DINs (7 marketed)"
---

# Pheniramine Maleate
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **1** 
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

## Pheniramine Maleate: Nasal cavity disease
{: .text-alpha }

## One-Sentence Summary

Pheniramine maleate is a first-generation antihistamine that, in the data compiled for this report, appears in Canada only as an ingredient of combination products.
The TxGNN model predicts it may be relevant to **nasal cavity disease** (score 0.9928), but there are currently **0 clinical trials** and **0 publications** directly supporting this prediction.
The prediction rests on the model alone and needs far more evidence before any decision to proceed.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Nasal cavity disease |
| TxGNN Prediction Score | 0.9928 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 7 of 9; cancelled: 2) |
| Number of DINs | 9 (marketed: 7) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of pheniramine maleate as: Histamine H1 receptor antagonist ([ChEMBL CHEMBL1653 (pheniramine maleate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1653), CC BY-SA 3.0; accessed 2026-12-22.) From general pharmacological knowledge, pheniramine is an alkylamine H1-receptor antagonist with anticholinergic activity.

Blocking H1 receptors could plausibly reduce histamine-driven sneezing, itching and runny nose. Anticholinergic activity could also reduce nasal secretions. This reasoning fits allergic or rhinitis-type conditions best.

"Nasal cavity disease" is a much broader category. It can also include structural, infectious and neoplastic disorders, to which this mechanistic reasoning does not clearly apply. The high model score should therefore be read as a signal worth investigating, not as proof of benefit across the whole category. The prediction would need to be narrowed to a specific condition, such as allergic rhinitis, before it can be tested meaningfully.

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
| 00481408 | NAPHCON A | NAPHAZOLINE HYDROCHLORIDE; PHENIRAMINE MALEATE | Marketed |
| 00750794 | SOOTHE ALLERGY | NAPHAZOLINE HYDROCHLORIDE; PHENIRAMINE MALEATE | Marketed |
| 02047349 | HOT LEMON RELIEF FOR SYMPTOMS OF COLD AND FLU REGULAR STRENGTH | ACETAMINOPHEN; ASCORBIC ACID; PHENIRAMINE MALEATE; PHENYLEPHRINE HYDROCHLORIDE | Marketed |
| 02198630 | CALMYLIN ACE | CODEINE PHOSPHATE; GUAIFENESIN; PHENIRAMINE MALEATE | Marketed |
| 02215403 | NEOCITRAN EXTRA STRENGTH COLD & SINUS NIGHT | ACETAMINOPHEN; PHENIRAMINE MALEATE; PHENYLEPHRINE HYDROCHLORIDE | Marketed |
| 02238890 | HOT LEMON RELIEF FOR SYMPTOMS OF COLD AND FLU EXTRA STRENGTH | ACETAMINOPHEN; ASCORBIC ACID; PHENIRAMINE MALEATE; PHENYLEPHRINE HYDROCHLORIDE | Marketed |
| 02242764 | VISINE FOR ALLERGY WITH ANTIHISTAMINE | NAPHAZOLINE HYDROCHLORIDE; PHENIRAMINE MALEATE | Marketed |
| 02246602 | NEOCITRAN COLD & SORE THROAT NIGHT | ACETAMINOPHEN; PHENIRAMINE MALEATE; PHENYLEPHRINE HYDROCHLORIDE | Cancelled post market |
| 02456982 | NEOCITRAN EXTRA STRENGTH COLD & SINUS NIGHT - APPLE CINNAMON | ACETAMINOPHEN; PHENIRAMINE MALEATE; PHENYLEPHRINE HYDROCHLORIDE | Cancelled post market |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

Health Canada records show 9 licences containing pheniramine maleate. All are combination products (for example, allergy eye drops and cold and flu preparations). No single-ingredient licence is recorded. Seven licences are valid and two are cancelled. Because these licences cover combination products, they do not show how pheniramine maleate alone is approved or marketed in Canada.

---

## Safety Considerations

Please refer to the package insert for safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a high model score but no clinical trials or publications directly studying nasal cavity disease, so the evidence level is L5. The target category is also too broad for the plausible mechanism to apply across it.

**To proceed, the following is needed:**
- Narrow the target to a specific nasal condition (for example, allergic rhinitis) and search for direct clinical or preclinical studies in that condition.
- Obtain mechanism of action data from a drug reference source to support a mechanistic link analysis.
- Download and review the Health Canada package insert warnings and contraindications, since safety screening cannot proceed without them.
- Check whether a single-ingredient product exists or is feasible. All current Canadian licences are for combination products.
- Assess route and formulation compatibility with the target condition.

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-22 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1653 (pheniramine maleate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1653) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

