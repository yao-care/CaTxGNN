---
layout: default
title: Quinapril
parent: Model Prediction Only (L5)
nav_order: 787
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
monitor_inn: "QUINAPRIL"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "Braddock syndrome"]
description: "Quinapril: predicted new indication Malignant hypertensive renal disease (evidence level L5). In Canada: 14 DINs (14 marketed)"
---

# Quinapril
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **4** 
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

## Quinapril: Malignant hypertensive renal disease
{: .text-alpha }

## One-Sentence Summary

Quinapril is an ACE inhibitor originally used to treat hypertension.
The TxGNN model predicts it may be effective for **malignant hypertensive renal disease**,
but currently there are **0 clinical trials** and **0 publications** supporting this specific prediction, so it rests on model prediction alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Malignant hypertensive renal disease |
| TxGNN Prediction Score | 0.9986 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 14 of 14) |
| Number of DINs | 14 (marketed: 14) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for quinapril: "Quinapril is deesterified to the principal metabolite, quinaprilat, which is an inhibitor of ACE activity in human subjects and animals. ACE is apeptidyl dipeptidase that catalyzes the conversion of angiotensin I to the vasoconstrictor, angiotensin II." ([DailyMed: quinapril prescribing information, Proficient Rx LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f33dbbb1-1a4a-42b0-a5c5-3ac905823206), label version 2021-01-01; accessed 2026-11-19.) Based on known information, quinapril belongs to the ACE inhibitor class. Its efficacy in hypertension is established, and mechanistically it may be applicable to malignant hypertensive renal disease.

Malignant hypertensive renal disease (hypertensive nephrosclerosis with severe hypertension) involves activation of the renin-angiotensin-aldosterone system (RAAS), so blocking ACE is mechanistically plausible. However, this prediction is largely an extension of the already approved hypertension indication rather than a distinct repurposing opportunity.

The other predicted indications are weaker or less specific:
- **Malignant renovascular hypertension**: RAAS activation from renal hypoperfusion makes ACE inhibition coherent, but caution is needed in bilateral renal artery stenosis, where ACE inhibitors can precipitate acute renal failure. No trials or literature are available.
- **Pulmonary hypertension, unclear multifactorial mechanism** (0.9985): Angiotensin II contributes to pulmonary vascular remodeling, but the heterogeneous causes weaken any specific link. Systemic vasodilators can also cause hypotension or worsen ventilation-perfusion matching.
- **Pulmonary hypertension owing to lung disease and/or hypoxia** (0.9985): This is the only prediction with literature, which consists of preclinical animal studies (L4).
- **Braddock syndrome** (0.9979): No clear mechanistic rationale; the high score from the TxGNN model (deep learning) may reflect similarities the model learned between related diseases, not biological evidence.

---

## Clinical Trial Evidence

Currently no related clinical trials registered for the top-ranked prediction (or for any of the other four predicted indications).

---

## Literature Evidence

Currently no related literature available for the top-ranked prediction.

For reference, the only literature found among the predictions relates to rank 4, pulmonary hypertension owing to lung disease and/or hypoxia:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [8873672](https://pubmed.ncbi.nlm.nih.gov/8873672/) | 1996 | Preclinical (animal study) | Circulation | Inhibiting tissue ACE with quinapril reduced hypoxic pulmonary hypertension and pulmonary vascular remodeling |
| [8720418](https://pubmed.ncbi.nlm.nih.gov/8720418/) | 1996 | Preclinical (animal study, cardiac) | J Cardiovasc Pharmacol | Quinapril preserved left ventricular function and energy metabolism in rats after myocardial infarction; only tangentially relevant to pulmonary disease |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02340569 | PMS-QUINAPRIL | QUINAPRIL (QUINAPRIL HYDROCHLORIDE) | Marketed |
| 02340577 | PMS-QUINAPRIL | QUINAPRIL (QUINAPRIL HYDROCHLORIDE) | Marketed |
| 02340585 | PMS-QUINAPRIL | QUINAPRIL (QUINAPRIL HYDROCHLORIDE) | Marketed |
| 02408767 | APO-QUINAPRIL/HCTZ | HYDROCHLOROTHIAZIDE; QUINAPRIL (QUINAPRIL HYDROCHLORIDE) | Marketed |
| 02408775 | APO-QUINAPRIL/HCTZ | HYDROCHLOROTHIAZIDE; QUINAPRIL (QUINAPRIL HYDROCHLORIDE) | Marketed |
| 02408783 | APO-QUINAPRIL/HCTZ | HYDROCHLOROTHIAZIDE; QUINAPRIL (QUINAPRIL HYDROCHLORIDE) | Marketed |
| 02473291 | AURO-QUINAPRIL HCTZ | HYDROCHLOROTHIAZIDE; QUINAPRIL (QUINAPRIL HYDROCHLORIDE) | Marketed |
| 02473305 | AURO-QUINAPRIL HCTZ | HYDROCHLOROTHIAZIDE; QUINAPRIL (QUINAPRIL HYDROCHLORIDE) | Marketed |
| 02473321 | AURO-QUINAPRIL HCTZ | HYDROCHLOROTHIAZIDE; QUINAPRIL (QUINAPRIL HYDROCHLORIDE) | Marketed |
| 02517450 | JAMP QUINAPRIL | QUINAPRIL (QUINAPRIL HYDROCHLORIDE) | Marketed |
| 02517469 | JAMP QUINAPRIL | QUINAPRIL (QUINAPRIL HYDROCHLORIDE) | Marketed |
| 02517477 | JAMP QUINAPRIL | QUINAPRIL (QUINAPRIL HYDROCHLORIDE) | Marketed |
| 02547430 | JAMP QUINAPRIL / HCTZ | HYDROCHLOROTHIAZIDE; QUINAPRIL (QUINAPRIL HYDROCHLORIDE) | Marketed |
| 02547449 | JAMP QUINAPRIL / HCTZ | HYDROCHLOROTHIAZIDE; QUINAPRIL (QUINAPRIL HYDROCHLORIDE) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The table above lists each DIN with its current status in the DPD. The licences also include quinapril/hydrochlorothiazide products (APO-QUINAPRIL/HCTZ, AURO-QUINAPRIL HCTZ, JAMP QUINAPRIL / HCTZ).

<!-- review:begin ca-lic-20261106-quinapril-1 -->

> **Review correction (2026-11-24)**: Originally stated: "These are 5 of 14 valid single-ingredient authorizations." Removed: it described the products as single-ingredient or combination products in a way that did not match the Health Canada DPD data (the Health Canada Drug Product Database as of 2026-11-06). Revised 2026-11-24: the number of DINs and any reference to the earlier licence table, which showed only some of the DINs, were removed from the corrected sentence; the Quick Overview and the table under Canada Market Information show the current number and status of DINs. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261106-quinapril-1 -->

<!-- review:begin ca-lic-20261124b-quinapril-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The remainder include quinapril/hydrochlorothiazide products" Reworded without the reference to the earlier licence table, which showed only some of the DINs (and without its counts); the products named are unchanged. The table under Canada Market Information is now generated from the Health Canada DPD data and lists every DIN in the data with its current status. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261124b-quinapril-1 -->

---

<!-- review:begin ca-lsmpc-20261225-quinapril-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for PMS-QUINAPRIL (DIN 02340569), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> pms-QUINAPRIL (quinapril tablets) is indicated for:
> • Hypertension: treatment of essential hypertension. It is usually administered in association with other drugs, particularly thiazide diuretics.
> • Congestive Heart Failure: treatment of congestive heart failure as adjunctive therapy when added to diuretics and/or digitalis glycosides.

Source: [PMS-QUINAPRIL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00071767.PDF), section 1 INDICATIONS; DIN 02340569; product monograph date 2023-07-19; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-quinapril-1 -->

<!-- review:begin ca-lsmpcfr-20261225-quinapril-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for PMS-QUINAPRIL (DIN 02340569), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> pms-QUINAPRIL (comprimés de quinapril) est indiqué dans les cas suivants :
> • Hypertension : pour le traitement de l’hypertension artérielle essentielle. Il est habituellement administré en association avec d’autres médicaments, en particulier des diurétiques thiazidiques.
> • Insuffisance cardiaque congestive : pour le traitement de l’insuffisance cardiaque congestive à titre de traitement adjuvant aux diurétiques et/ou aux glucosides digitaliques.

Source: [PMS-QUINAPRIL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00071855.PDF), section 1 INDICATIONS (French product monograph); DIN 02340569; product monograph date 2023-07-19; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-quinapril-1 -->

## Safety Considerations

- **Contraindications suggested by the knowledge graph** (not taken from label text): kidney disease, angioedema (including hereditary, acquired and RAAS-blocker-induced forms), pancreatitis, liver disease, hepatic coma/encephalopathy, gallbladder disease, systemic lupus erythematosus, diabetes mellitus and diabetic ketoacidosis, potassium deficiency, hypotensive disorder, anuria, neutropenia/agranulocytosis, gout, hyperparathyroidism, and connective tissue, bone and cartilage diseases.
- **Drug Interactions**: 100 interactions were identified in total. The one rated **Major** among those listed is **potassium citrate**, which raises hyperkalaemia concern with ACE inhibitors. Others listed are Moderate, for example metformin, acetylsalicylic acid, corticosteroids (hydrocortisone, dexamethasone, betamethasone, budesonide, triamcinolone), SGLT2 inhibitors (canagliflozin, dapagliflozin), doxycycline, tetracycline, bupropion, morphine and chlorpropamide.
- For renovascular indications, caution is needed in bilateral renal artery stenosis because of the risk of acute renal failure.

Official package insert warnings were not available, so please refer to the package insert for full safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by the model score (0.9986), with no clinical trials or literature. The mechanism is plausible, but it mostly overlaps with quinapril's existing hypertension indication, so it offers limited new repurposing value.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from Health Canada (currently a blocking gap for safety screening)
- Mechanism of action data from DrugBank
- A literature and trial search for ACE inhibitors in malignant hypertensive nephrosclerosis and renovascular hypertension
- Review of the renal safety profile (renal artery stenosis, hyperkalaemia, acute kidney injury) in the target population
- Authorization details for the DINs (dosage form and approved indication text)

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "single-ingredient"; revised 2026-11-24 to remove the DIN count and the reference to the earlier licence table | Corrected (revised 2026-11-24; earlier version kept in the record) | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: quinapril prescribing information, Proficient Rx LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f33dbbb1-1a4a-42b0-a5c5-3ac905823206) |
| 2026-11-24 | Reworded: "The remainder include quinapril/hydrochlorothiazide products" | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for PMS-QUINAPRIL added as a quotation | Added a sourced section | [PMS-QUINAPRIL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00071767.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for PMS-QUINAPRIL added as a quotation | Added a sourced section | [PMS-QUINAPRIL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00071855.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

