---
layout: default
title: Labetalol
parent: Model Prediction Only (L5)
nav_order: 515
drugbank_id: DB00598
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
monitor_inn: "Labetalol"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism"]
description: "Labetalol: predicted new indication Malignant hypertensive renal disease (evidence level L5). In Canada: 11 DINs (10 marketed)"
---

# Labetalol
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

## Labetalol: Malignant hypertensive renal disease
{: .text-alpha }

## One-Sentence Summary

Labetalol is a combined alpha-1 and non-selective beta-adrenergic blocker, originally used to treat hypertension and hypertensive disorders.
The TxGNN model predicts it may be effective for **malignant hypertensive renal disease**,
but there are currently **no clinical trials** and **no publications specific to this condition**, so the prediction rests on the model alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Malignant hypertensive renal disease |
| TxGNN Prediction Score | 0.9908 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 10 of 11; cancelled: 1) |
| Number of DINs | 11 (marketed: 10) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for labetalol: "Labetalol has both competitive alpha1-adrenergic blocking and competitive beta-adrenergic blocking activity. In man, the ratio of alpha- to beta-blockade has been estimated to be approximately 1:7 following intravenous administration." ([DailyMed: Labetalol Hcl In Dextrose (labetalol hydrochloride) prescribing information, Hikma Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=99a715a0-4579-410c-b102-7ef6fab8db55), label version 2025-12-19; accessed 2026-11-19.) Based on known information, labetalol is a combined alpha-1 and non-selective beta-adrenergic blocker. Its efficacy in hypertension is established, and mechanistically it may be applicable to malignant hypertensive renal disease.

Malignant hypertensive renal disease is kidney damage caused by severely elevated blood pressure. Lowering blood pressure is therefore a plausible way to help. Labetalol is already used for severe hypertension and hypertensive emergencies.

This is essentially an extension of the original indication rather than a true repurposing. The high score (0.9908) is a computational prediction only, and no study specific to the renal condition was found.

Other predictions from the model were also reviewed:
- **Pulmonary hypertension (two predictions, score 0.9908)**: these are probably driven by the shared word "hypertension". Labetalol is not a pulmonary vasodilator, and non-selective beta-blockade may cause bronchoconstriction in patients with lung disease. The retrieved literature concerns systemic hypertension (such as preeclampsia) or unrelated topics, and gives no direct support. These predictions are not recommended for advancement.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature is available for the top predicted indication (malignant hypertensive renal disease).

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [7242419](https://pubmed.ncbi.nlm.nih.gov/7242419/) | 1981 | Case report | Med J Aust | A young man with malignant hypertension after hallucinogenic drug use had vasculitis that responded to prednisone. Minoxidil and labetalol were used for initial blood pressure control. This does not demonstrate labetalol efficacy for the condition. |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02106272 | TRANDATE | LABETALOL HYDROCHLORIDE | Marketed |
| 02106280 | TRANDATE | LABETALOL HYDROCHLORIDE | Marketed |
| 02231689 | LABETALOL HYDROCHLORIDE INJECTION USP | LABETALOL HYDROCHLORIDE | Marketed |
| 02243538 | APO-LABETALOL | LABETALOL HYDROCHLORIDE | Marketed |
| 02243539 | APO-LABETALOL | LABETALOL HYDROCHLORIDE | Marketed |
| 02385120 | LABETALOL HYDROCHLORIDE INJECTION USP | LABETALOL HYDROCHLORIDE | Marketed |
| 02457040 | LABETALOL HYDROCHLORIDE INJECTION | LABETALOL HYDROCHLORIDE | Marketed |
| 02489406 | RIVA-LABETALOL | LABETALOL HYDROCHLORIDE | Marketed |
| 02489414 | RIVA-LABETALOL | LABETALOL HYDROCHLORIDE | Marketed |
| 02541505 | LABETALOL HYDROCHLORIDE INJECTION USP | LABETALOL HYDROCHLORIDE | Marketed |
| 02391090 | LABETALOL HYDROCHLORIDE INJECTION USP | LABETALOL HYDROCHLORIDE | Cancelled post market |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The table above lists each DIN with its current status in the DPD.

<!-- review:begin ca-lic-20261105-labetalol-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Eleven valid single-ingredient licences are listed in total. The five above are shown as the main ones." Removed: the number or status of DINs stated here did not match the Health Canada DPD data (the Health Canada Drug Product Database as of 2026-11-05). The Quick Overview and the table under Canada Market Information show the current number and status of DINs. Revised 2026-11-24: the number of DINs and any reference to the earlier licence table, which showed only some of the DINs, were removed from the corrected sentence. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261105-labetalol-1 -->

---

<!-- review:begin ca-lsmpc-20261225-labetalol-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for TRANDATE (DIN 02106272), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> TRANDATE (labetalol hydrochloride tablets) is indicated for:
> • the treatment of hypertension.

Source: [TRANDATE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082955.PDF), section 1 INDICATIONS; DIN 02106272; product monograph date 2025-12-29; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-labetalol-1 -->

<!-- review:begin ca-lsmpcfr-20261225-labetalol-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for TRANDATE (DIN 02106272), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> TRANDATE (comprimés de chlorhydrate de labétalol) est indiqué pour le traitement de:
> • l’hypertension.

Source: [TRANDATE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082956.PDF), section 1 INDICATIONS (French product monograph); DIN 02106272; product monograph date 2025-12-29; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-labetalol-1 -->

## Safety Considerations

- **Contraindications suggested by the knowledge graph** (not taken from the product label): these include liver failure, liver disease, hepatic encephalopathy, kidney disease, anuria, diabetes mellitus, diabetic ketoacidosis, atrioventricular block, pulmonary emphysema, bronchial disease, hypotensive disorder, pancreatitis, gout, systemic lupus erythematosus, and others.
- **Drug Interactions**: 100 interactions were identified. Examples:
  - **Major**: epinephrine, dolasetron
  - **Moderate**: corticosteroids (hydrocortisone, dexamethasone, betamethasone, budesonide, triamcinolone), morphine, anticholinergics (atropine, hyoscyamine, dicyclomine, methscopolamine), SGLT2 inhibitors (canagliflozin, dapagliflozin), chlorpropamide, cimetidine, calcium salts
  - **Minor**: acetylsalicylic acid, magnesium oxide
- **Other safety concern**: non-selective beta-blockade may cause bronchospasm, which matters for the pulmonary hypertension predictions.

Please also refer to the Health Canada package insert for official warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
- The evidence level is L5: there are no trials or specific literature for the predicted indication. The indication also largely overlaps with labetalol's existing hypertension use, so it adds little as a true repurposing opportunity. The pulmonary hypertension predictions carry a safety concern and no supporting evidence.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Mechanism of action data (for example, from DrugBank)
- Clinical or observational evidence of labetalol use in malignant hypertensive nephrosclerosis or renal outcomes
- Approved indication text and dosage forms for the Canadian licences, to confirm how the new indication relates to existing labelling

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "Eleven valid single-ingredient licences are listed in total"; revised 2026-11-24 to remove the DIN count and the reference to the earlier licence table | Corrected (revised 2026-11-24; earlier version kept in the record) | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Labetalol Hcl In Dextrose (labetalol hydrochloride) prescribing information, Hikma Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=99a715a0-4579-410c-b102-7ef6fab8db55) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for TRANDATE added as a quotation | Added a sourced section | [TRANDATE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082955.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for TRANDATE added as a quotation | Added a sourced section | [TRANDATE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082956.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

