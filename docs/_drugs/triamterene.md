---
layout: default
title: Triamterene
parent: Model Prediction Only (L5)
nav_order: 942
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
monitor_inn: "TRIAMTERENE"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "Braddock syndrome", "chronic pulmonary heart disease"]
description: "Triamterene: predicted new indication Malignant hypertensive renal disease (evidence level L5). In Canada: 2 DINs (2 marketed)"
---

# Triamterene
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

## Triamterene: Malignant hypertensive renal disease
{: .text-alpha }

## One-Sentence Summary

Triamterene is a potassium-sparing diuretic originally used for hypertension and congestive heart failure.
The TxGNN model predicts it may be effective for **malignant hypertensive renal disease**,
but there are currently **0 clinical trials** and **0 publications** supporting this specific prediction, so it rests on model prediction alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Malignant hypertensive renal disease |
| TxGNN Prediction Score | 0.9989 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of triamterene as: Amiloride-sensitive sodium channel, ENaC blocker ([ChEMBL CHEMBL585 (triamterene): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL585), CC BY-SA 3.0; accessed 2026-11-19.) Based on general pharmacology, triamterene is a potassium-sparing diuretic that blocks the epithelial sodium channel (ENaC) in the distal nephron. It promotes sodium and water excretion while retaining potassium. Its efficacy in hypertension and heart failure is established.

The prediction for malignant hypertensive renal disease is plausible only by extension: it is a severe form of hypertension with kidney involvement, and diuresis and volume reduction can lower blood pressure. However, the picture is less favourable than the score suggests:

- Malignant hypertension needs rapid, controlled blood pressure reduction, and triamterene is not a suitable agent for that.
- Hyperkalemia risk is higher in renal impairment, and the knowledge graph lists kidney disease and anuria among contraindications.
- No trials or literature support this use.

Other predictions in the list follow the same pattern:

- **Malignant renovascular hypertension** (0.9989): driven mainly by the renin-angiotensin-aldosterone system, and combining a potassium-sparing diuretic with RAAS-acting agents increases hyperkalemia risk.
- **Pulmonary hypertension** (0.9988): the high scores likely reflect a shared hypertension node in the ontology, not a pulmonary vascular mechanism.
- **Braddock syndrome** (0.9984): no mechanistic rationale is identifiable. The score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.
- **Chronic pulmonary heart disease** (0.9975): the most credible secondary candidate, because it involves right-sided heart failure with fluid retention and triamterene is already used as a diuretic in heart failure. It has indirect literature support only (see below).

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

No literature was retrieved for the top predicted indication. Publications retrieved for lower-ranked predictions are shown below for reference, and all of them are indirect evidence.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [2924690](https://pubmed.ncbi.nlm.nih.gov/2924690/) | 1989 | Review (as classified; the abstract describes a randomized crossover study) | Dtsch Med Wochenschr | In 16 heart failure patients, a hydrochlorothiazide + triamterene combination was compared with a digitalis glycoside. Relevant to chronic pulmonary heart disease only indirectly. |
| [1916562](https://pubmed.ncbi.nlm.nih.gov/1916562/) | 1991 | Clinical hemodynamic study | Fortschr Med | In 12 patients with chronic heart failure (NYHA II-III), a verapamil/triamterene/hydrochlorothiazide combination over 4 weeks lowered blood pressure and heart rate. It is a combination study and not specific to triamterene. |
| [2766837](https://pubmed.ncbi.nlm.nih.gov/2766837/) | 1989 | Case report | Chest | Low-pressure pulmonary edema after a triamterene-hydrochlorothiazide tablet, attributed to the hydrochlorothiazide component. This is an adverse event report and not evidence of efficacy. |
| [5639361](https://pubmed.ncbi.nlm.nih.gov/5639361/) | 1968 | Preclinical (animal physiology) | J Physiol | Rat colon electrophysiology study with no clinical relevance to this indication. |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00441775 | APO-TRIAZIDE | HYDROCHLOROTHIAZIDE; TRIAMTERENE | Marketed |
| 00532657 | TEVA-TRIAMTERENE/HCTZ | HYDROCHLOROTHIAZIDE; TRIAMTERENE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The table above lists each DIN with its current status in the DPD. Their names indicate triamterene/hydrochlorothiazide combination products.

<!-- review:begin ca-lic-20261201s-triamterene-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Both products are listed as valid." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-triamterene-1 -->

---

## Safety Considerations

- **Contraindications (TxGNN model associations, not label text)**: The TxGNN model (deep learning) links triamterene to many contraindicated conditions. These scores come from the model and may reflect similarities the model learned between related diseases, not biological evidence. Key groups are:
  - Kidney and urinary: kidney disease, anuria, nephrolithiasis, nephrocalcinosis, acute urate nephropathy
  - Liver: liver failure, liver disease, hepatic coma, hepatic encephalopathy
  - Metabolic: diabetes mellitus (type 1 and type 2), diabetic ketoacidosis, gout, hypercalcemia, acidosis, lactic acidosis, hyperparathyroidism
  - Other: pancreatitis, gallbladder disease, systemic lupus erythematosus, folic acid deficiency anemia, neonatal jaundice
- **Drug Interactions**: 100 interactions were found. The main ones among the 20 detailed entries are:
  - **Major**: potassium citrate (additive hyperkalemia risk)
  - **Moderate**: metformin, bupropion, morphine, dronabinol, canagliflozin, dapagliflozin, corticosteroids (hydrocortisone, dexamethasone, betamethasone, triamcinolone, budesonide), and laxatives or bowel preparations (bisacodyl, picosulfuric acid, polyethylene glycol with electrolytes)
  - **Minor**: famotidine, ranitidine, cimetidine, doxycycline, minocycline

Warnings and contraindications from the Health Canada package insert were not available, so please refer to the package insert for authoritative safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction for malignant hypertensive renal disease is supported only by the model score, with no trials or literature, and it conflicts with clinical reality. Triamterene is not suited to the rapid blood pressure control this condition needs, and its hyperkalemia risk is higher with renal impairment. Among the other predictions, chronic pulmonary heart disease (L4, "Research Question") is the more credible lead, but its evidence is indirect.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Mechanism of action data from DrugBank
- Direct clinical or mechanistic evidence for the predicted indication, or a refocus on chronic pulmonary heart disease with targeted literature review
- Indication text and dosage form details for the two Canadian licences
- A hyperkalemia and renal function risk assessment for the target population

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available from the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL585 (triamterene): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL585) |
| 2026-12-01 | „Both products are listed as valid.“ → „The table above lists each DIN with its current status in the DPD.“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

