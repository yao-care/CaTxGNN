---
layout: default
title: Nadolol
parent: Model Prediction Only (L5)
nav_order: 639
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
monitor_inn: "NADOLOL"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "Braddock syndrome"]
description: "Nadolol: predicted new indication Malignant hypertensive renal disease (evidence level L5). In Canada: 5 DINs (5 marketed)"
---

# Nadolol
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

## Nadolol: Malignant hypertensive renal disease
{: .text-alpha }

## One-Sentence Summary

Nadolol is a non-selective beta-blocker originally used to treat hypertension.
The TxGNN model predicts it may be effective for **malignant hypertensive renal disease**,
but **no clinical trials and no publications** currently support this specific prediction, so it rests on model output alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Malignant hypertensive renal disease |
| TxGNN Prediction Score | 0.9959 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 5 of 5) |
| Number of DINs | 5 (marketed: 5) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for nadolol: "Nadolol is a nonselective beta-adrenergic receptor blocking agent. Clinical pharmacology studies have demonstrated beta-blocking activity by showing reduction in heart rate and cardiac output at rest and on exercise, reduction of systolic and diastolic blood pressure at rest and on exercise, inhibition of isoproterenol-induced tachycardia, and reduction of reflex orthostatic tachycardia." ([DailyMed: nadolol prescribing information, BluePoint Laboratories](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f11553f1-18ec-41b0-a7ad-1c9f21ef2c9f), label version 2026-09-07; accessed 2026-11-19.) Based on known pharmacology, nadolol is a non-selective beta-blocker. Its efficacy in hypertension is established, and it is mechanistically plausible that it also applies to renovascular hypertension.

Beta-1 blockade reduces renin release from the juxtaglomerular apparatus. Renovascular hypertension is driven largely by the renin-angiotensin system, so this link is reasonable.

However, malignant renovascular hypertension is essentially a severe subtype of the already-approved hypertension indication, so this is not true repurposing. Malignant hypertension also usually needs acute parenteral treatment rather than oral nadolol.

**Other predictions (all Hold):**

| Predicted Indication | Score | Evidence Level | Comment |
|------|------|------|------|
| Malignant hypertensive renal disease | 0.9959 | L5 | No trials or literature. Nadolol is renally cleared, so dose adjustment would be needed in renal impairment. |
| Pulmonary hypertension owing to lung disease and/or hypoxia | 0.9953 | L5 | Only indirect preclinical literature. Non-selective beta-blockers carry bronchoconstriction risk in chronic lung disease. |
| Pulmonary hypertension with unclear multifactorial mechanism | 0.9953 | L5 | No evidence. Beta-blockers are generally not recommended in pulmonary hypertension. |
| Braddock syndrome | 0.9943 | L5 | No mechanistic rationale. The disease annotation should be verified. |

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for malignant renovascular hypertension.

For the third-ranked prediction (pulmonary hypertension owing to lung disease and/or hypoxia), only indirect and preclinical papers were retrieved. None tests nadolol in pulmonary hypertension in humans:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [6488695](https://pubmed.ncbi.nlm.nih.gov/6488695/) | 1984 | Animal study (dog) | Clin Physiol Biochem | Chronic propranolol lowered pulmonary artery pressure in conscious dogs. Nadolol, a structurally different beta-blocker, had a similar effect on pulmonary vascular resistance. |
| [25350545](https://pubmed.ncbi.nlm.nih.gov/25350545/) | 2014 | Preclinical | PLoS One | β2-adrenergic receptor-dependent attenuation of hypoxic pulmonary vasoconstriction in intermittent hypoxic rats. |
| [24795691](https://pubmed.ncbi.nlm.nih.gov/24795691/) | 2014 | Preclinical | Front Neurol | β1-blockers lower norepinephrine release by inhibiting presynaptic β1-adrenoceptors in rats. |
| [2566504](https://pubmed.ncbi.nlm.nih.gov/2566504/) | 1989 | Preclinical | Eur J Pharmacol | Cardioprotective effect of beta-blockers against anoxia in isolated guinea pig hearts. |
| [8729060](https://pubmed.ncbi.nlm.nih.gov/8729060/) | 1996 | Preclinical | J Mol Cell Cardiol | Nadolol and chloride-current blockers studied in action potential shortening in hypoxic rabbit hearts. |

The remaining retrieved papers concern myocardial ischemia, arrhythmia, ischemic stroke, or non-mammalian species (goldfish, turtle), and are not relevant to this indication.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00782467 | APO-NADOLOL | NADOLOL | Marketed |
| 00782475 | APO-NADOLOL | NADOLOL | Marketed |
| 00782505 | APO-NADOLOL | NADOLOL | Marketed |
| 02496380 | MINT-NADOLOL | NADOLOL | Marketed |
| 02496399 | MINT-NADOLOL | NADOLOL | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The DINs in the table above are single-ingredient products; the table shows the current status of each in the DPD.

<!-- review:begin ca-lic-20261201s-nadolol-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All 5 licences are valid single-ingredient products." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-nadolol-1 -->

<!-- review:begin ca-lsmpc-20261225-nadolol-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for APO-NADOLOL (DIN 00782467), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Angina:
> APO-NADOLOL (nadolol) is indicated for prophylaxis of angina pectoris.

Source: [APO-NADOLOL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00057965.PDF), section 1 INDICATIONS; DIN 00782467; product monograph date 2020-08-27; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-nadolol-1 -->

<!-- review:begin ca-lsmpcfr-20261225-nadolol-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for APO-NADOLOL (DIN 00782467), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Angine de poitrine
> APO-NADOLOL (nadolol) est indiqué dans le traitement prophylactique de l’angine de poitrine.

Source: [APO-NADOLOL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00058669.PDF), section 1 INDICATIONS (French product monograph); DIN 00782467; product monograph date 2020-08-27; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-nadolol-1 -->

## Safety Considerations

- **Contraindication-related conditions (from the knowledge graph, not label text):** anxiety and neurotic disorders, dysthymic disorder, kidney disease, anuria, liver disease, hepatic coma and encephalopathy, pancreatitis, gallbladder disease, systemic lupus erythematosus, diabetes mellitus and diabetic ketoacidosis, gout and hyperuricaemia, hyperparathyroidism, hypercalcaemia, nephrocalcinosis, potassium deficiency, phosphorus metabolism disease, myasthenia gravis and other neuromuscular junction disease, atrioventricular block, pulmonary emphysema, and bronchial disease.
- **Drug Interactions:** 100 interactions were found in total. The list reviewed here shows:
  - **Major:** epinephrine.
  - **Moderate:** corticosteroids (hydrocortisone, dexamethasone, betamethasone, triamcinolone, budesonide), anticholinergics (atropine, hyoscyamine, methscopolamine), bupropion, morphine, cimetidine, canagliflozin, dapagliflozin, chlorpropamide, calcium acetate and calcium phosphate.
  - **Minor:** acetylsalicylic acid, clarithromycin, magnesium oxide.
- **Predicted-indication cautions:** Non-selective beta-blockers can cause bronchoconstriction in chronic lung disease, and beta-blockers are generally cautioned against in pulmonary hypertension.

Please also refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The predictions rest on model output alone (L5 for the top indication), with no supporting trials or literature. The top two predictions are subtypes of the already-approved hypertension indication, and the pulmonary hypertension predictions carry safety concerns.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from Health Canada (a blocking gap for safety screening)
- Detailed mechanism of action data (for example, from DrugBank)
- Clinical or observational evidence of nadolol in renovascular hypertension, if this indication is pursued
- Clarification of whether the malignant hypertension predictions add value beyond the existing hypertension indication
- Verification of the Braddock syndrome disease annotation before any further work

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: nadolol prescribing information, BluePoint Laboratories](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f11553f1-18ec-41b0-a7ad-1c9f21ef2c9f) |
| 2026-12-01 | „All 5 licences are valid single-ingredient products.“ → „The DINs in the table above are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for APO-NADOLOL added as a quotation | Added a sourced section | [APO-NADOLOL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00057965.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for APO-NADOLOL added as a quotation | Added a sourced section | [APO-NADOLOL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00058669.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

