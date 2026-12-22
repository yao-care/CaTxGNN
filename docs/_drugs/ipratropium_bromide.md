---
layout: default
title: Ipratropium Bromide
parent: Model Prediction Only (L5)
nav_order: 577
evidence_level: L5
indication_count: 9
drugbank_id: DB00332
monitor_inn: "Ipratropium"
predicted_indications: ["nasal cavity disease", "pharyngitis", "acute laryngopharyngitis", "respiratory malformation", "papillary conjunctivitis", "Rienhoff syndrome", "tracheal disease", "anaphylaxis", "food-dependent exercise-induced anaphylaxis"]
last_modified_at: 2026-12-23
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

Ipratropium bromide is an inhaled anticholinergic (muscarinic antagonist) that is marketed in Canada.
The TxGNN model predicts it may be useful for **nasal cavity disease**.
The data compiled for this report contain **no clinical trials** and **2 publications**, both only indirectly related to this prediction.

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

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for ipratropium bromide: "Ipratropium bromide is an anticholinergic (parasympatholytic) agent which, based on animal studies, appears to inhibit vagally-mediated reflexes by antagonizing the action of acetylcholine, the transmitter agent released at the neuromuscular junctions in the lung. Anticholinergics prevent the increases in intracellular concentration of Ca++ which is caused by interaction of acetylcholine with the muscarinic receptors on bronchial smooth muscle." ([DailyMed: Atrovent Hfa (ipratropium bromide) prescribing information, Boehringer Ingelheim Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=170e98ef-5560-4068-be7d-e649068eb884), label version 2025-11-05; accessed 2026-12-22.) Ipratropium is a muscarinic antagonist. By blocking cholinergic signalling, it reduces glandular secretion, which makes an effect on nasal discharge plausible.

One paper describes ipratropium bromide as commonly used in clinical practice for allergic rhinitis. That points to a plausible fit with nasal conditions, and the prediction may largely reflect an existing use rather than a new one.

Two cautions apply. "Nasal cavity disease" is a broad, non-specific category. The retrieved literature also does not test ipratropium in a defined nasal disease in patients. The prediction is therefore mechanistically reasonable but not directly supported by clinical evidence.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [39047643](https://pubmed.ncbi.nlm.nih.gov/39047643/) | 2024 | Preclinical | Colloids and Surfaces B: Biointerfaces | A ROS-responsive hydrogel was developed as a new delivery strategy for ipratropium bromide in allergic rhinitis, aiming to inhibit MUC5AC and avoid the frequent dosing and nasal irritation of nasal sprays. It is a formulation study, not a clinical efficacy study. |
| [42524014](https://pubmed.ncbi.nlm.nih.gov/42524014/) | 2026 | Review | Advances in Pharmaceutical Bulletin | A review of intranasal therapies for Parkinson's disease. It concerns nasal drug delivery in general and does not address nasal cavity disease. |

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

Ipratropium bromide is currently marketed in Canada, and valid single-ingredient licences are on record. The licence records in the local data contain no approved-indication text.

## Safety Considerations

Please refer to the package insert for safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is high and an anticholinergic effect on nasal secretion is plausible. However, no clinical trials exist, and neither publication directly studies ipratropium in a defined nasal cavity disease. This puts the evidence at L5.

**To proceed, the following is needed:**
- Clinical studies of ipratropium in a specific, well-defined nasal condition (for example, rhinitis with rhinorrhea) rather than the broad "nasal cavity disease" category
- Package insert warnings and contraindications for a safety review
- Mechanism of action data to support mechanistic analysis
- Confirmation of the approved indications and available dosage forms from the Canadian licence records, including whether an intranasal product is licensed

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | No longer present after the report was regenerated (2026-12-22: Report regenerated on 2026-12-22; the original sentence is no longer on the page.; was: Statement that mechanism-of-action data were not available replaced with a sourced excerpt) | [DailyMed: Atrovent Hfa (ipratropium bromide) prescribing information, Boehringer Ingelheim Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=170e98ef-5560-4068-be7d-e649068eb884) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

