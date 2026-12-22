---
layout: default
title: Ipratropium Bromide
parent: Model Prediction Only (L5)
nav_order: 578
evidence_level: L5
indication_count: 9
drugbank_id: DB00332
monitor_inn: "Ipratropium"
predicted_indications: ["nasal cavity disease", "pharyngitis", "acute laryngopharyngitis", "respiratory malformation", "papillary conjunctivitis", "Rienhoff syndrome", "tracheal disease", "anaphylaxis", "food-dependent exercise-induced anaphylaxis"]
last_modified_at: 2026-12-22
description: "Ipratropium Bromide: predicted new indication Nasal cavity disease (evidence level L5). In Canada: 12 DINs (12 marketed)"
---

# Ipratropium Bromide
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

## Ipratropium Bromide: Nasal cavity disease
{: .text-alpha }

## One-Sentence Summary

Ipratropium bromide is an inhaled and intranasal anticholinergic (muscarinic antagonist) that is marketed in Canada in several single-ingredient and combination products.
The TxGNN model predicts it may be useful for **nasal cavity disease (nasal cavity disease)**.
The data compiled for this report contain **no clinical trials** and **2 publications** on this prediction, and neither studies the predicted disease directly in a clinical setting.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Nasal cavity disease |
| TxGNN Prediction Score | 0.9986 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 12 of 12) |
| Number of DINs | 12 (marketed: 12) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for ipratropium bromide: "Ipratropium bromide is an anticholinergic (parasympatholytic) agent which, based on animal studies, appears to inhibit vagally-mediated reflexes by antagonizing the action of acetylcholine, the transmitter agent released at the neuromuscular junctions in the lung. Anticholinergics prevent the increases in intracellular concentration of Ca++ which is caused by interaction of acetylcholine with the muscarinic receptors on bronchial smooth muscle." ([DailyMed: Atrovent Hfa (ipratropium bromide) prescribing information, Boehringer Ingelheim Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=170e98ef-5560-4068-be7d-e649068eb884), label version 2025-11-05; accessed 2026-12-21.) Ipratropium is known as a muscarinic antagonist. By blocking cholinergic parasympathetic stimulation, it can reduce glandular secretion, which is the basis for a plausible effect on watery nasal discharge (rhinorrhea).

The nasal cavity disease category is broad and includes allergic and chronic rhinitis. Nasal glands are under cholinergic control, so an anticholinergic could mechanistically reduce rhinorrhea in these conditions. The prediction is therefore mechanistically plausible. It also appears to lie close to the drug's existing use pattern rather than representing a truly novel repurposing direction, although this report cannot confirm this from the local licence texts, which carry no indication wording.

The supporting literature is limited. One 2024 paper describes a preclinical hydrogel delivery system for ipratropium in allergic rhinitis, and a 2026 review of intranasal therapies in Parkinson's disease is only tangentially related. Neither gives direct clinical evidence for this prediction.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [39047643](https://pubmed.ncbi.nlm.nih.gov/39047643/) | 2024 | Preclinical | Colloids and Surfaces B: Biointerfaces | A reactive-oxygen-species-responsive hydrogel was developed as a new delivery approach for ipratropium in allergic rhinitis, aiming to inhibit MUC5AC and reduce the nasal irritation and frequent dosing of nasal sprays. |
| [42524014](https://pubmed.ncbi.nlm.nih.gov/42524014/) | 2026 | Review | Advanced Pharmaceutical Bulletin | Review of intranasal drug delivery for Parkinson's disease. Only tangentially related to this prediction. |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02126222 | AA-IPRAVENT | IPRATROPIUM BROMIDE | Marketed |
| 02216221 | TEVA-IPRATROPIUM STERINEBS | IPRATROPIUM BROMIDE | Marketed |
| 02231135 | PMS-IPRATROPIUM | IPRATROPIUM BROMIDE | Marketed |
| 02231244 | PMS-IPRATROPIUM | IPRATROPIUM BROMIDE | Marketed |
| 02231245 | PMS-IPRATROPIUM | IPRATROPIUM BROMIDE | Marketed |
| 02239627 | PMS-IPRATROPIUM | IPRATROPIUM BROMIDE | Marketed |
| 02246084 | IPRAVENT | IPRATROPIUM BROMIDE | Marketed |
| 02247686 | ATROVENT HFA | IPRATROPIUM BROMIDE | Marketed |
| 02272695 | TEVA-COMBO STERINEBS | IPRATROPIUM BROMIDE (IPRATROPIUM BROMIDE MONOHYDRATE); SALBUTAMOL (SALBUTAMOL SULFATE) | Marketed |
| 02419106 | COMBIVENT RESPIMAT | IPRATROPIUM BROMIDE (IPRATROPIUM BROMIDE MONOHYDRATE); SALBUTAMOL (SALBUTAMOL SULFATE) | Marketed |
| 02483394 | IPRATROPIUM BROMIDE AND SALBUTAMOL SULPHATE INHALATION SOLUTION | IPRATROPIUM BROMIDE (IPRATROPIUM BROMIDE MONOHYDRATE); SALBUTAMOL (SALBUTAMOL SULFATE) | Marketed |
| 02542587 | JAMP IPRATROPIUM HFA | IPRATROPIUM BROMIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

Only the first five single-ingredient licences are listed here.

---

## Safety Considerations

Please refer to the package insert for safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
No clinical trial or publication in the compiled data directly studies ipratropium for nasal cavity disease in patients. The only supporting papers are a preclinical delivery study and a tangential review, so the evidence level is L5. The mechanism is plausible, but the prediction score alone is not sufficient to advance.

**To proceed, the following is needed:**
- Local package insert warnings and contraindications, and the approved indication wording for each Canadian licence
- Detailed mechanism of action data
- Clinical studies of ipratropium in the specific nasal conditions of interest (for example, chronic or allergic rhinitis), with a check on whether this use is already covered by existing labelling

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Atrovent Hfa (ipratropium bromide) prescribing information, Boehringer Ingelheim Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=170e98ef-5560-4068-be7d-e649068eb884) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

