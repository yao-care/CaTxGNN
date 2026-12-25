---
layout: default
title: Bisoprolol
parent: Model Prediction Only (L5)
nav_order: 119
drugbank_id: DB00612
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
description: "Bisoprolol: predicted new indication Malignant hypertensive renal disease (evidence level L5). Approved use: Hypertension (hypertensive disorder)"
monitor_inn: "Bisoprolol"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "Braddock syndrome"]
---

# Bisoprolol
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

## Bisoprolol: From Hypertension to Malignant Hypertensive Renal Disease
{: .text-alpha }

## One-Sentence Summary

Bisoprolol is a beta-1 selective blocker originally used to treat hypertension.
The TxGNN model predicts it may be effective for **malignant hypertensive renal disease**,
but **no clinical trials and no publications** currently support this direction, so the prediction rests on the model alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Hypertension (hypertensive disorder) |
| Predicted New Indication | Malignant hypertensive renal disease |
| TxGNN Prediction Score | 0.9994 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs on record: at least 20) |
| Number of DINs | at least 20 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for bisoprolol: "BISOPROLOL FUMARATE is a beta 1 -selective (cardioselective) adrenoceptor blocking agent without significant membrane stabilizing activity or intrinsic sympathomimetic activity in its therapeutic dosage range. Cardioselectivity is not absolute, however, and at higher doses (≥ 20 mg) bisoprolol fumarate also inhibits beta 2 -adrenoceptors, chiefly located in the bronchial and vascular musculature; to retain selectivity it is therefore important to use the lowest effective dose." ([DailyMed: bisoprolol fumarate prescribing information, ANI Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6517d564-ea55-4084-a8ab-34fea548c24e), label version 2026-11-11; accessed 2026-11-19.) Based on known pharmacology, bisoprolol is a beta-1 selective blocker whose efficacy in hypertension is established. Beta-1 blockade lowers heart rate and cardiac output and reduces renin release from the kidney.

Malignant hypertensive renal disease is a severe kidney complication of very high blood pressure. The link to the original indication is therefore plausible: the underlying problem is the same (raised blood pressure), and reduced renin release could in theory help. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

There is an important caution. Malignant hypertension is normally treated in acute care with intravenous agents, not oral beta-blockers, so the practical role of bisoprolol would be limited to long-term maintenance at most.

Other predictions in the same list were also reviewed:
- **Pulmonary hypertension owing to lung disease and/or hypoxia** (score 0.9993): 8 publications were retrieved, but they are preclinical or cardiac-focused and show no efficacy signal. Beta-blockers may impair right ventricular function in pulmonary hypertension.
- **Pulmonary hypertension with unclear multifactorial mechanism** (score 0.9993): no supporting evidence, and low biological plausibility.
- **Braddock syndrome** (score 0.9991): a very rare condition with no mechanistic or clinical link to bisoprolol.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available for the top-ranked prediction (malignant hypertensive renal disease).

For reference, the third-ranked prediction (pulmonary hypertension owing to lung disease and/or hypoxia) has indirect literature only:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [19789971](https://pubmed.ncbi.nlm.nih.gov/19789971/) | 2009 | Review | Cardiovasc Drugs Ther | Beta-blocker effects on lung function in heart failure; the older view that they are unsuitable with impaired lung function is being challenged |
| [23506636](https://pubmed.ncbi.nlm.nih.gov/23506636/) | 2013 | Clinical comparative study | Int J Cardiol | Carvedilol vs nebivolol vs bisoprolol in moderate heart failure (CARNEBI) |
| [23706341](https://pubmed.ncbi.nlm.nih.gov/23706341/) | 2013 | Physiological study | J Am Soc Echocardiogr | Left ventricular adaptation to acute hypoxia, with and without beta-1 blockade |
| [18845967](https://pubmed.ncbi.nlm.nih.gov/18845967/) | 2008 | Physiological study | Med Sci Sports Exerc | Beta-adrenergic blockade and chemoreflex contributions to exercise capacity |
| [32363697](https://pubmed.ncbi.nlm.nih.gov/32363697/) | 2020 | Preclinical (in vitro/in vivo) | Fundam Clin Pharmacol | Bisoprolol protected heart cells from ischemia-reperfusion injury via the PI3K/AKT/GSK3β pathway |
| [27687650](https://pubmed.ncbi.nlm.nih.gov/27687650/) | 2016 | Preclinical (in vitro) | Nan Fang Yi Ke Da Xue Xue Bao | Bisoprolol pretreatment and hypoxia/reoxygenation injury in cardiomyocytes |
| [39088923](https://pubmed.ncbi.nlm.nih.gov/39088923/) | 2024 | Preclinical (animal) | Int Immunopharmacol | Diosmin plus bisoprolol reduced cobalt chloride-induced cardiotoxicity in rats |
| [12887136](https://pubmed.ncbi.nlm.nih.gov/12887136/) | 2003 | Case report | Hypertens Res | Two cases of pheochromocytoma with tetralogy of Fallot |

None of these test bisoprolol in patients with pulmonary hypertension.

---

## Canada Market Information

The DINs in the table below are single-ingredient products; the table shows the current status of each in the DPD. Dosage form and approved indication text were not available in the data compiled for this report.

<!-- review:begin ca-lic-20261201s-bisoprolol-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Bisoprolol is marketed in Canada as 20 valid single-ingredient authorizations." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-bisoprolol-1 -->

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02256134 | APO-BISOPROLOL | BISOPROLOL FUMARATE | Marketed |
| 02256177 | APO-BISOPROLOL | BISOPROLOL FUMARATE | Marketed |
| 02267470 | TEVA-BISOPROLOL | BISOPROLOL FUMARATE | Marketed |
| 02267489 | TEVA-BISOPROLOL | BISOPROLOL FUMARATE | Marketed |
| 02306999 | PRO-BISOPROLOL - 5 | BISOPROLOL FUMARATE | Marketed |
| 02307006 | PRO-BISOPROLOL - 10 | BISOPROLOL FUMARATE | Marketed |
| 02391589 | BISOPROLOL | BISOPROLOL FUMARATE | Marketed |
| 02391597 | BISOPROLOL | BISOPROLOL FUMARATE | Marketed |
| 02465612 | MINT-BISOPROLOL | BISOPROLOL FUMARATE | Marketed |
| 02465620 | MINT-BISOPROLOL | BISOPROLOL FUMARATE | Marketed |
| 02494035 | SANDOZ BISOPROLOL TABLETS | BISOPROLOL FUMARATE | Marketed |
| 02494043 | SANDOZ BISOPROLOL TABLETS | BISOPROLOL FUMARATE | Marketed |
| 02495570 | BISOPROLOL TABLETS | BISOPROLOL FUMARATE | Marketed |
| 02518791 | JAMP BISOPROLOL | BISOPROLOL FUMARATE | Marketed |
| 02518805 | JAMP BISOPROLOL | BISOPROLOL FUMARATE | Marketed |
| 02521156 | AG-BISOPROLOL | BISOPROLOL FUMARATE | Marketed |
| 02541394 | PRZ-BISOPROLOL | BISOPROLOL FUMARATE | Marketed |
| 02541408 | PRZ-BISOPROLOL | BISOPROLOL FUMARATE | Marketed |
| 02544245 | SANDOZ BISOPROLOL TABLETS | BISOPROLOL FUMARATE | Marketed |
| 02544253 | SANDOZ BISOPROLOL TABLETS | BISOPROLOL FUMARATE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

The data contain only part of the DINs for this ingredient; the list may be incomplete.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-bisoprolol-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for APO-BISOPROLOL (DIN 02256134), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> APO-BISOPROLOL (bisoprolol fumarate) is indicated in the management of patients with mild to moderate hypertension. It may be used alone or in combination with other antihypertensive agents, particularly thiazide diuretics.

Source: [APO-BISOPROLOL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084194.PDF), section 1 INDICATIONS; DIN 02256134; product monograph date 2026-04-08; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-bisoprolol-1 -->

<!-- review:begin ca-lsmpcfr-20261225-bisoprolol-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for APO-BISOPROLOL (DIN 02256134), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> APO-BISOPROLOL (fumarate de bisoprolol) est indiqué dans la prise en charge des patients souffrant d’hypertension légère à modérée. Il peut être utilisé seul ou en association avec d’autres agents antihypertenseurs, notamment les diurétiques thiazidiques.

Source: [APO-BISOPROLOL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084490.PDF), section 1 INDICATIONS (French product monograph); DIN 02256134; product monograph date 2026-04-08; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-bisoprolol-1 -->

## Safety Considerations

- **Contraindications suggested by the knowledge graph** (model-derived, not label text): anxiety disorder, kidney disease, liver disease, pancreatitis, gallbladder disease, asthma (including intrinsic and allergic), diabetes mellitus and diabetic ketoacidosis, systemic lupus erythematosus, psoriasis, gout, myasthenia gravis, hepatic coma/encephalopathy, anuria, and several metabolic conditions (potassium deficiency, hypercalcemia, hyperparathyroidism, phosphorus metabolism disease). Kidney disease appears on this list, which is relevant to the proposed renal indication and needs careful review.
- **Drug Interactions**: 100 interactions were found in total. Most of those listed are Moderate, including epinephrine, corticosteroids (hydrocortisone, dexamethasone, betamethasone, budesonide, triamcinolone), anticholinergics (atropine, hyoscyamine, methscopolamine), bupropion, morphine, acetohexamide, and calcium salts. Minor interactions include acetylsalicylic acid, aluminum hydroxide and attapulgite.
- **Disease-specific concern**: beta-blockers may impair right ventricular function and exercise capacity in pulmonary hypertension.

Please refer to the package insert for label warnings and contraindications, which were not available for this report.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by the TxGNN model score (evidence level L5), with no clinical trials or publications for the top-ranked indication. Malignant hypertension is managed with intravenous agents in acute care, and the knowledge graph itself lists kidney disease as a contraindication.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Mechanism of action data (for example from DrugBank) to support the mechanistic link
- A targeted literature search on beta-blockers in malignant or renovascular hypertension and hypertensive nephropathy
- Clinical evidence in the target population, and a clear role for oral bisoprolol compared with standard acute and long-term therapy
- Assessment of whether pulmonary hypertension predictions are worth pursuing at all, given the safety concern

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: bisoprolol fumarate prescribing information, ANI Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6517d564-ea55-4084-a8ab-34fea548c24e) |
| 2026-12-01 | „Bisoprolol is marketed in Canada as 20 valid single-ingredient authorizations.“ → „The DINs in the table below are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for APO-BISOPROLOL added as a quotation | Added a sourced section | [APO-BISOPROLOL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084194.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for APO-BISOPROLOL added as a quotation | Added a sourced section | [APO-BISOPROLOL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084490.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

