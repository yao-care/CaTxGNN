---
layout: default
title: Telmisartan
parent: Model Prediction Only (L5)
nav_order: 885
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Telmisartan: predicted new indication Prinzmetal angina (evidence level L5). Approved use: Hypertension"
monitor_inn: "TELMISARTAN"
predicted_indications: ["Prinzmetal angina", "brain stem infarction", "ABri amyloidosis", "cerebral artery occlusion", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "malignant hypertensive renal disease", "intracerebral hemorrhage", "Braddock syndrome"]
---

# Telmisartan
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

## Telmisartan: From Hypertension to Prinzmetal Angina
{: .text-alpha }

## One-Sentence Summary

Telmisartan is an angiotensin receptor blocker originally used to treat hypertension and to reduce stroke and cerebral infarction risk.
The TxGNN model predicts it may be effective for **Prinzmetal angina** (top-ranked prediction, score 0.9998), but **no clinical trials or publications** currently support this specific prediction.
Among the other top-10 predictions, the best-supported is **intracerebral hemorrhage** (a Phase 3 combination-therapy trial and a 2026 NEJM publication), followed by **cerebral artery occlusion** (mainly preclinical evidence).

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Hypertension; stroke and cerebral infarction risk reduction (approved indication text is not available in the Canadian license records) |
| Predicted New Indication | Prinzmetal angina |
| TxGNN Prediction Score | 0.9998 |
| Evidence Level | L5 (model prediction only) |
| Canada Market Status | Marketed (marketed DINs on record: at least 20) |
| Number of DINs | at least 20 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for telmisartan: "Angiotensin II is formed from angiotensin I in a reaction catalyzed by angiotensin-converting enzyme (ACE, kininase II). Angiotensin II is the principal pressor agent of the reninangiotensin system, with effects that include vasoconstriction, stimulation of synthesis and release of aldosterone, cardiac stimulation, and renal reabsorption of sodium. […] Telmisartan blocks the vasoconstrictor and aldosterone-secreting effects of angiotensin II by selectively blocking the binding of angiotensin II to the AT 1 receptor in many tissues, such as vascular smooth muscle and the adrenal gland." ([DailyMed: telmisartan prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=56a72ddf-c2a2-45ce-91b1-1fcfbff52c10), label version 2026-11-02; accessed 2026-11-19.) Based on known pharmacology, telmisartan blocks the angiotensin II type 1 (AT1) receptor and is also a partial PPAR-gamma agonist. These actions could plausibly improve endothelial function and reduce vasospasm, which is relevant to Prinzmetal (vasospastic) angina.

This link is a hypothesis only. No trials or literature were found for Prinzmetal angina, so the prediction rests on the model score and mechanistic plausibility.

Other predictions in the top 10 show different levels of support:

- **Intracerebral hemorrhage (score 0.9993, L2):** Blood pressure lowering is the main mechanism for preventing recurrent hemorrhage. Telmisartan is a component of the low-dose triple-pill strategy tested in TRIDENT. Its independent contribution cannot be separated from the combination.
- **Cerebral artery occlusion (score 0.9995, L2 with caveats):** Rodent ischemia models show reduced infarct volume, oxidative stress and inflammation. Direct clinical evidence in acute occlusion is lacking.
- **Brain stem infarction, malignant renovascular hypertension and malignant hypertensive renal disease:** These are largely restatements of, or subtypes of, existing indications, with no condition-specific evidence.
- **Pulmonary hypertension (two entries) and the rare conditions ABri amyloidosis and Braddock syndrome:** Evidence is absent or only indirect.

---

## Clinical Trial Evidence

No clinical trials are registered for Prinzmetal angina (the top-ranked prediction).

The following trials are relevant to the better-supported predictions (cerebral artery occlusion and intracerebral hemorrhage):

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT02699645](https://clinicaltrials.gov/study/NCT02699645) | Phase 3 | Completed | 1671 | TRIDENT: low-dose triple-pill BP-lowering strategy for secondary prevention after intracerebral hemorrhage. The effect is of the combination, not telmisartan alone. |
| [NCT01075698](https://clinicaltrials.gov/study/NCT01075698) | Phase 4 | Completed | 1228 | Open-label PROBE study of telmisartan vs ordinary therapy in high-risk hypertensive patients, assessing biomarkers and cardiovascular events. Results not shown. |
| [NCT03783754](https://clinicaltrials.gov/study/NCT03783754) | NA | Terminated | 4 | TRIDENT MRI sub-study. Too small to inform efficacy. |
| [NCT03785067](https://clinicaltrials.gov/study/NCT03785067) | Phase 3 | Terminated | 1 | TRIDENT cognitive sub-study. No usable efficacy data. |

---

## Literature Evidence

No literature is available for Prinzmetal angina. The table below covers the better-supported predictions (cerebral artery occlusion and intracerebral hemorrhage).

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [42019018](https://pubmed.ncbi.nlm.nih.gov/42019018/) | 2026 | RCT (combination therapy) | N Engl J Med | Three low-dose antihypertensives in a single pill after intracerebral hemorrhage. Appears to be the main TRIDENT report. Outcomes are not shown in the data compiled. |
| [34994269](https://pubmed.ncbi.nlm.nih.gov/34994269/) | 2022 | Trial design | Int J Stroke | TRIDENT rationale, design and progress. |
| [24636673](https://pubmed.ncbi.nlm.nih.gov/24636673/) | 2014 | Post-hoc RCT analysis | Int J Stroke | Ischemic and hemorrhagic recurrence rates by race-ethnic group in the PRoFESS secondary stroke prevention trial. |
| [17538008](https://pubmed.ncbi.nlm.nih.gov/17538008/) | 2007 | Preclinical | J Pharmacol Exp Ther | AT1 blockade with telmisartan reduced apoptosis, inflammation and oxidative stress in rats with intracerebral hemorrhage. |
| [19604102](https://pubmed.ncbi.nlm.nih.gov/19604102/) | 2009 | Preclinical | J Neurotrauma | Telmisartan reduced cerebral infarct volume and peri-infarct cPLA2 in rat MCAO. |
| [21901125](https://pubmed.ncbi.nlm.nih.gov/21901125/) | 2011 | Preclinical | PLoS One | Telmisartan, ramipril and their combination in rat stroke prevention and neuroprotection models. |
| [24650592](https://pubmed.ncbi.nlm.nih.gov/24650592/) | 2014 | Preclinical | Pharmacol Biochem Behav | Non-hypotensive telmisartan plus nimodipine showed synergistic neuroprotection in cerebral ischemia. |
| [20498620](https://pubmed.ncbi.nlm.nih.gov/20498620/) | 2010 | Preclinical | J Hypertens | Low-dose telmisartan prevented ischemic brain damage via PPAR-gamma activation in diabetic mice. |
| [27078703](https://pubmed.ncbi.nlm.nih.gov/27078703/) | 2016 | Preclinical | Neurol Res | Telmisartan reduced oxidative stress and subarachnoid haemorrhage-induced cerebral vasospasm. |
| [41341617](https://pubmed.ncbi.nlm.nih.gov/41341617/) | 2025 | Preclinical | Toxicol Rep | Telmisartan attenuated cerebral ischemia-reperfusion neurotoxicity via Nrf2/HO-1 modulation. |

---

## Canada Market Information

The DINs in the table below are single-ingredient products; the table shows the current status of each in the DPD. Dosage form and approved indication text are not available in the records compiled.

<!-- review:begin ca-lic-20261201s-telmisartan-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Telmisartan has 20 valid single-ingredient authorizations in Canada." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-telmisartan-1 -->

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02240770 | MICARDIS 80MG TAB | TELMISARTAN | Marketed |
| 02320177 | TEVA-TELMISARTAN | TELMISARTAN | Marketed |
| 02320185 | TEVA-TELMISARTAN | TELMISARTAN | Marketed |
| 02375966 | SANDOZ TELMISARTAN | TELMISARTAN | Marketed |
| 02386755 | JAMP TELMISARTAN | TELMISARTAN | Marketed |
| 02386763 | JAMP TELMISARTAN | TELMISARTAN | Marketed |
| 02388952 | TELMISARTAN | TELMISARTAN | Marketed |
| 02390345 | TELMISARTAN | TELMISARTAN | Marketed |
| 02390353 | TELMISARTAN | TELMISARTAN | Marketed |
| 02395223 | TELMISARTAN | TELMISARTAN | Marketed |
| 02395231 | TELMISARTAN | TELMISARTAN | Marketed |
| 02407485 | ACH-TELMISARTAN | TELMISARTAN | Marketed |
| 02407493 | ACH-TELMISARTAN | TELMISARTAN | Marketed |
| 02453568 | AURO-TELMISARTAN | TELMISARTAN | Marketed |
| 02453576 | AURO-TELMISARTAN | TELMISARTAN | Marketed |
| 02484544 | AG-TELMISARTAN | TELMISARTAN | Marketed |
| 02486369 | MINT-TELMISARTAN | TELMISARTAN | Marketed |
| 02499622 | PMS-TELMISARTAN | TELMISARTAN | Marketed |
| 02503794 | NRA-TELMISARTAN | TELMISARTAN | Marketed |
| 02503808 | NRA-TELMISARTAN | TELMISARTAN | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

The data contain only part of the DINs for this ingredient; the list may be incomplete.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-telmisartan-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for MICARDIS 80MG TAB (DIN 02240770), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Treatment of Essential Hypertension
> MICARDIS (telmisartan) is indicated for the treatment of mild to moderate essential hypertension in adults.

Source: [MICARDIS 80MG TAB — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00067655.PDF), section 1 INDICATIONS; DIN 02240770; product monograph date 2022-10-04; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-telmisartan-1 -->

<!-- review:begin ca-lsmpcfr-20261225-telmisartan-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for MICARDIS 80MG TAB (DIN 02240770), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Traitement de l’hypertension essentielle
> MICARDIS (telmisartan) est indiqué pour le traitement de l’hypertension essentielle légère à modérée chez les adultes.

Source: [MICARDIS 80MG TAB — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00067876.PDF), section 1 INDICATIONS (French product monograph); DIN 02240770; product monograph date 2022-10-04; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-telmisartan-1 -->

## Safety Considerations

- **Disease-related cautions (from the knowledge graph, not label text):** Telmisartan is flagged as contraindicated or to be used with caution in conditions including liver failure, kidney disease, anuria, renal artery obstruction, hypotensive disorder, potassium deficiency, diabetes mellitus and diabetic ketoacidosis, gout, hypercalcemia, systemic lupus erythematosus, pancreatitis, gallbladder disease, and cholestasis.
- **Drug Interactions:** 100 interactions were identified. Major interactions include **potassium citrate** and **potassium bicarbonate** (risk of hyperkalaemia). Moderate interactions include corticosteroids (hydrocortisone, dexamethasone, betamethasone, triamcinolone, budesonide), SGLT2 inhibitors (canagliflozin, dapagliflozin, empagliflozin), insulin and exenatide, acetylsalicylic acid, morphine, bupropion, dronabinol, and bowel-preparation agents.
- **Renovascular disease:** ARBs can cause acute renal function decline in bilateral renal artery stenosis. This is relevant to the malignant renovascular hypertension prediction.

Please refer to the package insert for official warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The top-ranked prediction, Prinzmetal angina, rests on a model score and mechanistic plausibility alone (L5), with no trials or literature. Telmisartan is already widely marketed in Canada, so access is not a barrier. The more promising direction is secondary prevention after intracerebral hemorrhage (Phase 3 TRIDENT trial, completed). That trial tests a three-drug combination, so telmisartan's own contribution is unknown.

**To proceed, the following is needed:**
- A literature and trial search specific to telmisartan in vasospastic (Prinzmetal) angina
- The TRIDENT primary results (PMID 42019018), plus analysis of telmisartan's contribution within the triple pill
- Mechanism of action data (MOA) in the data set
- Health Canada package insert warnings and contraindications, to complete the safety screening
- Renal and potassium safety monitoring plans for any new-indication population
- Approved indication text and dosage forms for the Canadian DINs

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: telmisartan prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=56a72ddf-c2a2-45ce-91b1-1fcfbff52c10) |
| 2026-12-01 | „Telmisartan has 20 valid single-ingredient authorizations in Canada.“ → „The DINs in the table below are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for MICARDIS 80MG TAB added as a quotation | Added a sourced section | [MICARDIS 80MG TAB — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00067655.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for MICARDIS 80MG TAB added as a quotation | Added a sourced section | [MICARDIS 80MG TAB — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00067876.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

