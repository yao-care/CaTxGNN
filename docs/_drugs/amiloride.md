---
layout: default
title: Amiloride
parent: Model Prediction Only (L5)
nav_order: 50
drugbank_id: DB00594
evidence_level: L5
indication_count: 5
monitor_inn: "Amiloride"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "Braddock syndrome", "chronic pulmonary heart disease"]
last_modified_at: 2026-11-24
description: "Amiloride: predicted new indication malignant hypertensive renal disease (evidence level L5). In Canada: 2 DINs (2 marketed)"
---

# Amiloride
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

## Amiloride: potassium-sparing diuretic (ENaC blocker) → malignant hypertensive renal disease
{: .text-alpha }

## One-Sentence Summary

Amiloride is a potassium-sparing diuretic marketed in Canada. The TxGNN model predicts it may be useful for **malignant hypertensive renal disease**. The data compiled for this report contain **no clinical trials and no publications** on this indication, so the prediction is not yet supported by direct evidence.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | malignant hypertensive renal disease |
| TxGNN Prediction Score | 0.9982 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for amiloride: "Amiloride HCl is a potassium-conserving (antikaliuretic) drug that possesses weak (compared with thiazide diuretics) natriuretic, diuretic, and antihypertensive activity. These effects have been partially additive to the effects of thiazide diuretics in some clinical studies." ([DailyMed: amiloride hydrochloride prescribing information, Kesin Pharma Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5eedadbd-9be9-b920-e063-6394a90afa68), label version 2026-11-11; accessed 2026-11-19.) Amiloride is generally known to block the epithelial sodium channel (ENaC) in the distal nephron. This reduces sodium reabsorption and potassium loss. That kidney-level sodium handling is the most plausible link to a blood-pressure-related kidney condition.

The link is weak for this indication. Malignant hypertension with kidney involvement needs rapid, controlled blood pressure reduction, and amiloride is not a typical choice for that. Impaired kidney function also raises the risk of hyperkalaemia with a potassium-sparing agent, which is a significant safety concern. The high score is best read as a computational association, not as evidence of benefit.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

The table below lists each DIN with its current status in the DPD. Approved indication text, dosage form and manufacturer are not recorded in the local data.

<!-- review:begin ca-lic-20261106-amiloride-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Two valid single-ingredient licences are on record." Removed: it described the products as single-ingredient or combination products in a way that did not match the Health Canada DPD data (the Health Canada Drug Product Database as of 2026-11-06). Revised 2026-11-24: the number of DINs and any reference to the earlier licence table, which showed only some of the DINs, were removed from the corrected sentence; the Quick Overview and the table under Canada Market Information show the current number and status of DINs. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261106-amiloride-1 -->

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00784400 | AA-AMILZIDE | AMILORIDE HYDROCHLORIDE; HYDROCHLOROTHIAZIDE | Marketed |
| 02249510 | MIDAMOR | AMILORIDE HYDROCHLORIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-amiloride-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for MIDAMOR (DIN 02249510), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> MIDAMOR (amiloride hydrochloride tablets) is indicated:
> • For use alone or concomitantly with thiazide diuretics or other kaliuretic-diuretic agents in the treatment of patients with cirrhosis of the liver with ascites and edema.
> • As an adjunct to thiazide diuretics or other kaliuretic-diuretic agents for the treatment of edema of cardiac origin or of hypertension in patients who have hypokalemia, or in whom maintenance of normal serum potassium levels is considered to be clinically important, e.g., digitalized patients, patients in whom adequate dietary intake of potassium is not feasible, or patients with cardiac arrhythmias.

Source: [MIDAMOR — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080786.PDF), section 1 INDICATIONS; DIN 02249510; product monograph date 2025-06-10; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-amiloride-1 -->

<!-- review:begin ca-lsmpcfr-20261225-amiloride-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for MIDAMOR (DIN 02249510), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> MIDAMOR (comprimés de chlorhydrate d’amiloride) est indiqué :
> • seul ou en association avec des diurétiques thiazidiques ou d’autres agents diurétiques kaliurétiques dans le traitement des patients atteints de cirrhose hépatique accompagnée d’ascite et d’œdème.
> • En complément des diurétiques thiazidiques ou d’autres agents diurétiques kaliurétiques pour le traitement de l’œdème d’origine cardiaque ou de l’hypertension chez les patients atteints d’hypokaliémie ou chez qui le maintien de taux sériques normaux de potassium est considéré comme cliniquement important, par exemple les patients digitalisés, les patients chez qui un apport alimentaire adéquat en potassium n’est pas possible ou les patients atteints d’arythmies cardiaques.

Source: [MIDAMOR — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00081068.PDF), section 1 INDICATIONS (French product monograph); DIN 02249510; product monograph date 2025-06-10; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-amiloride-1 -->

## Safety Considerations

- **Drug Interactions**: 100 interactions were found in the interaction database. The examples listed here are rated Moderate:
  - Metformin
  - Corticosteroids (hydrocortisone, betamethasone, dexamethasone, budesonide)
  - SGLT2 inhibitors (canagliflozin, dapagliflozin, empagliflozin, ertugliflozin)
  - Exenatide
  - Bupropion
  - Several laxatives (bisacodyl, castor oil, lactulose, lactitol)

  Minor examples include doxycycline, amoxicillin and cimetidine.
- **Hyperkalaemia in renal impairment**: Potassium retention is a particular concern in patients with reduced kidney function, which is directly relevant to this predicted indication.

Package insert warnings and contraindications are not available in the data compiled for this report. Please refer to the package insert for full safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a high model score but no supporting trials or publications, so the evidence level is L5. The mechanism is only loosely plausible, and the hyperkalaemia risk in kidney disease is a major safety barrier.

**To proceed, the following is needed:**
- Mechanistic and preclinical data directly addressing malignant hypertensive renal disease
- Retrieval and review of the Health Canada package insert (warnings and contraindications)
- Detailed mechanism of action data
- A potassium and renal-function safety assessment for patients with kidney impairment

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "single-ingredient"; revised 2026-11-24 to remove the DIN count and the reference to the earlier licence table | Corrected (revised 2026-11-24; earlier version kept in the record) | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-11-19 | "Detailed mechanism-of-action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: amiloride hydrochloride prescribing information, Kesin Pharma Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5eedadbd-9be9-b920-e063-6394a90afa68) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for MIDAMOR added as a quotation | Added a sourced section | [MIDAMOR — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080786.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for MIDAMOR added as a quotation | Added a sourced section | [MIDAMOR — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00081068.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

