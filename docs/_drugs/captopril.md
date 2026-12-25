---
layout: default
title: Captopril
parent: Model Prediction Only (L5)
nav_order: 155
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-15
description: "Captopril: predicted new indication Malignant hypertensive renal disease (evidence level L5). Approved use: Hypertension, hypertensive disorder, diabetic nephropathy"
monitor_inn: "CAPTOPRIL"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia"]
---

# Captopril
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

## Captopril: From Hypertension to Malignant Hypertensive Renal Disease
{: .text-alpha }

## One-Sentence Summary

Captopril is an ACE inhibitor originally used for hypertension and diabetic nephropathy.
The TxGNN model predicts it may be effective for **malignant hypertensive renal disease**,
but there are **no registered clinical trials** and only **1 publication** (a diagnostic case report), so the evidence is essentially limited to model prediction and mechanistic plausibility.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Hypertension, hypertensive disorder, diabetic nephropathy (the licence records compiled for this report contain no indication text) |
| Predicted New Indication | Malignant hypertensive renal disease |
| TxGNN Prediction Score | 0.9928 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 8 of 9; dormant: 1) |
| Number of DINs | 9 (marketed: 8) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for captopril: "The mechanism of action of captopril tablets have not yet been fully elucidated. Its beneficial effects in hypertension and heart failure appear to result primarily from suppression of the renin-angiotensin-aldosterone system." ([DailyMed: captopril prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ccbffd30-4b21-4522-bdb8-abba8d592017), label version 2026-11-11; accessed 2026-11-19.) Based on known information, captopril belongs to the ACE inhibitor class. It reduces angiotensin II-mediated vasoconstriction and aldosterone release, and its efficacy in hypertension and diabetic nephropathy is established.

Malignant hypertension with renal involvement is a condition in which activation of the renin-angiotensin-aldosterone system (RAAS) is a key driver. This makes ACE inhibition mechanistically plausible. However, this predicted indication largely overlaps with captopril's existing hypertension and kidney-related use. It is better viewed as an extension of an existing indication than as a distinct repurposing opportunity.

Other high-scoring predictions follow similar logic:
- **Malignant renovascular hypertension** (score 0.9928): strongly angiotensin II-dependent, so ACE inhibition is coherent. The supporting literature is mostly old case reports, reviews and diagnostic papers.
- **Pulmonary hypertension (two subtypes)** (score 0.9915): supported only by the model score and tangential mechanistic data. ACE inhibitors have not shown reliable benefit in pulmonary arterial hypertension.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [28902735](https://pubmed.ncbi.nlm.nih.gov/28902735/) | 2017 | Case report | Clinical Nuclear Medicine | A positive captopril renography was found in a patient without renal artery stenosis but with a large chromophobe renal cell carcinoma. Renin-dependent hypertension resolved after nephrectomy. This is a diagnostic use, not evidence of therapeutic benefit. |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00893595 | APO-CAPTO TAB 12.5MG | CAPTOPRIL | Marketed |
| 00893625 | APO-CAPTO TAB 100MG | CAPTOPRIL | Marketed |
| 01942964 | TEVA-CAPTOPRIL | CAPTOPRIL | Marketed |
| 01942972 | TEVA-CAPTOPRIL | CAPTOPRIL | Marketed |
| 01942980 | TEVA-CAPTOPRIL | CAPTOPRIL | Marketed |
| 01942999 | TEVA-CAPTOPRIL | CAPTOPRIL | Marketed |
| 02543907 | NOYADA | CAPTOPRIL | Marketed |
| 02543915 | NOYADA | CAPTOPRIL | Marketed |
| 00893617 | APO-CAPTO TAB 50MG | CAPTOPRIL | Dormant |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The DINs in the table above are single-ingredient products; the table shows the current status of each in the DPD. The licences also include NOYADA and other TEVA-CAPTOPRIL strengths.

<!-- review:begin ca-lic-20261124b-captopril-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The others include NOYADA (two licences) and further TEVA-CAPTOPRIL strengths." Reworded without the reference to the earlier licence table, which showed only some of the DINs (and without its counts); the products named are unchanged. The table under Canada Market Information is now generated from the Health Canada DPD data and lists every DIN in the data with its current status. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261124b-captopril-1 -->

<!-- review:begin ca-lic-20261201s-captopril-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Nine single-ingredient licences are valid in total." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-captopril-1 -->

---

<!-- review:begin ca-lsmpc-20261225-captopril-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for APO-CAPTO TAB 12.5MG (DIN 00893595), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Hypertension
> APO-CAPTO (captopril) is indicated for the treatment of essential or renovascular hypertension.

Source: [APO-CAPTO TAB 12.5MG — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00022606.PDF), section 1 INDICATIONS; DIN 00893595; product monograph date 2013-11-01; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-captopril-1 -->

<!-- review:begin ca-lsmpcfr-20261225-captopril-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for APO-CAPTO TAB 12.5MG (DIN 00893595), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Hypertension
> APO-CAPTO (captopril) est indiqué dans le traitement de l'hypertension essentielle ou rénovasculaire. On l'administre habituellement en association avec d'autres médicaments, surtout des diurétiques thiazidiques. Les effets antihypertenseurs du captopril et des diurétiques thiazidiques sont à peu près additifs.

Source: [APO-CAPTO TAB 12.5MG — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00024614.PDF), section 1 INDICATIONS (French product monograph); DIN 00893595; product monograph date 2013-11-01; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-captopril-1 -->

## Safety Considerations

- **Contraindication-related conditions (from the knowledge graph, not label text)**: kidney disease, liver disease, pancreatitis, gallbladder disease, angioedema (including hereditary and ACE inhibitor-induced forms), systemic lupus erythematosus, diabetes mellitus and diabetic ketoacidosis, neutropenia and agranulocytosis, aortic stenosis and aortic valve disease, hypotensive disorder, hyperparathyroidism, hepatic coma/encephalopathy, connective tissue disease, bone disease, potassium deficiency and hyperuricemia.
- **Drug Interactions**: The interaction query returned 100 records. Those listed first are mostly Moderate, including:
  - Corticosteroids (hydrocortisone, dexamethasone, betamethasone, triamcinolone, budesonide)
  - Antidiabetic agents (metformin, alogliptin, canagliflozin, dapagliflozin, empagliflozin, ertugliflozin, exenatide, chlorpropamide, acetohexamide)
  - Others (bupropion, morphine, acetylsalicylic acid, dronabinol)
  - Minor interactions: aluminum hydroxide and calcium carbonate
- **Disease-specific caution**: ACE inhibitors can precipitate acute renal failure in bilateral renal artery stenosis or stenosis of a solitary kidney. This is relevant to the renovascular predictions.

Please refer to the package insert for the official warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is high (0.9928) and the mechanism is plausible, but there are no clinical trials and the only publication is a diagnostic case report. The indication also largely overlaps with captopril's existing hypertension and nephropathy use, so it offers little distinct repurposing value.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from Health Canada, which is a blocking gap for safety screening
- Detailed mechanism of action data
- Therapeutic clinical evidence (trials or cohort studies) in malignant hypertension with renal involvement
- A clear determination of whether this indication is already covered by existing labeling
- A renal safety plan, including renal artery stenosis screening, renal function and potassium monitoring

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: captopril prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ccbffd30-4b21-4522-bdb8-abba8d592017) |
| 2026-11-24 | Reworded: "The others include NOYADA (two licences) and further TEVA-CAPTOPRIL strengths." | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-01 | „Nine single-ingredient licences are valid in total.“ → „The DINs in the table above are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for APO-CAPTO TAB 12.5MG added as a quotation | Added a sourced section | [APO-CAPTO TAB 12.5MG — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00022606.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for APO-CAPTO TAB 12.5MG added as a quotation | Added a sourced section | [APO-CAPTO TAB 12.5MG — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00024614.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

