---
layout: default
title: Propranolol
parent: Model Prediction Only (L5)
nav_order: 778
drugbank_id: DB00571
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-25
monitor_inn: "PROPRANOLOL"
predicted_indications: ["distal myopathy, Tateyama type", "congenital myopathy with excess of thin filaments", "chondroma", "cirrhotic cardiomyopathy"]
description: "Propranolol: predicted new indication Distal myopathy, Tateyama type (evidence level L5). In Canada: 17 DINs (17 marketed)"
---

# Propranolol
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

## Propranolol: Distal myopathy, Tateyama type
{: .text-alpha }

## One-Sentence Summary

Propranolol is a non-selective beta-blocker originally used for hypertension, atrial fibrillation, hypertrophic cardiomyopathy and infantile hemangioma.
The TxGNN model predicts it may be effective for **distal myopathy, Tateyama type**, but this is a model prediction only, with **0 clinical trials** and **0 publications** supporting this specific prediction.
The data compiled for this report show somewhat more (indirect) literature for two lower-ranked predictions, cirrhotic cardiomyopathy and cardiomyopathy, which are discussed below.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Distal myopathy, Tateyama type |
| TxGNN Prediction Score | 0.9940 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 17 of 17) |
| Number of DINs | 17 (marketed: 17) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for propranolol: "The mechanism of the antihypertensive effect of propranolol has not been established. Among factors that contribute to the antihypertensive action are: decreased cardiac output, inhibition of renin release by the kidneys, and diminution of tonic sympathetic nerve outflow from vasomotor centers in the brain." ([DailyMed: Inderal Xl (propranolol hydrochloride) prescribing information, ANI Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ac196ff5-9215-402b-bc57-69aa87f8bade), label version 2026-08-27; accessed 2026-11-19.) Based on known information, propranolol is a non-selective beta-adrenergic blocker. Its efficacy in cardiovascular conditions such as hypertension, arrhythmia and hypertrophic cardiomyopathy is established, and it also has anti-proliferative and anti-angiogenic effects in vascular tumours such as hemangioma.

For the top-ranked prediction, no plausible mechanistic link is established. Tateyama-type distal myopathy is a rare skeletal muscle disorder, and beta-adrenergic blockade has no known pathophysiological connection to it. The high score (0.994) should therefore be treated as a model output, not as evidence of benefit. The knowledge graph also lists myopathy, muscular disease and skeletal muscle disease as contraindications for propranolol, which points in the opposite direction.

Other predictions have more plausible links:

| Rank | Predicted Indication | Score | Evidence Level | Comment |
|------|------|------|------|------|
| 2 | Congenital myopathy with excess of thin filaments | 0.9930 | L5 | No plausible mechanism; no evidence |
| 4 | Chondroma | 0.9914 | L5 | No clear link; not angiogenesis-driven like hemangioma |
| 5 | Cirrhotic cardiomyopathy | 0.9912 | L5 | Mixed, indirect evidence (3 publications) |
| 6 | Cardiomyopathy | 0.9912 | L5 | Largely overlaps with the existing hypertrophic cardiomyopathy use |

## Clinical Trial Evidence

Currently no related clinical trials registered for the top-ranked prediction, or for any of the five predictions listed above.

## Literature Evidence

Currently no related literature available for the top-ranked prediction (distal myopathy, Tateyama type).

Indirect literature exists for lower-ranked predictions. For cirrhotic cardiomyopathy (rank 5):

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [38738176](https://pubmed.ncbi.nlm.nih.gov/38738176/) | 2024 | Clinical/cohort study | Frontiers in Pharmacology | Propranolol may correct prolonged QT intervals in patients with cirrhosis |
| [35763518](https://pubmed.ncbi.nlm.nih.gov/35763518/) | 2022 | Clinical study | PLoS One | Beta-blocker cardiovascular effects are blunted in cirrhosis; effect varies with disease severity |
| [32446716](https://pubmed.ncbi.nlm.nih.gov/32446716/) | 2020 | Clinical/observational | Journal of Hepatology | Non-selective beta-blockers may impair circulatory and renal function in refractory ascites |

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [6686544](https://pubmed.ncbi.nlm.nih.gov/6686544/) | 1983 | Clinical physiology study | European Heart Journal | Effects of IV propranolol and verapamil on diastolic stiffness in HCM |
| [7200796](https://pubmed.ncbi.nlm.nih.gov/7200796/) | 1982 | Clinical haemodynamic study | British Heart Journal | Nifedipine plus propranolol appeared superior to nifedipine alone in 12 patients with obstructive HCM |
| [7191199](https://pubmed.ncbi.nlm.nih.gov/7191199/) | 1980 | Clinical study | American Journal of Cardiology | Propranolol and arrhythmia in HCM |
| [28431779](https://pubmed.ncbi.nlm.nih.gov/28431779/) | 2017 | Review/monograph | Profiles of Drug Substances, Excipients, and Related Methodology | Overview of propranolol uses, including hypertension, arrhythmia and hypertrophic cardiomyopathy |
| [1094291](https://pubmed.ncbi.nlm.nih.gov/1094291/) | 1975 | Review | New England Journal of Medicine | General drug therapy review of propranolol |

Many other records for this prediction are generic "Propranolol" monographs with low specificity.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00496480 | TEVA-PROPRANOLOL | PROPRANOLOL HYDROCHLORIDE | Marketed |
| 00496499 | TEVA-PROPRANOLOL | PROPRANOLOL HYDROCHLORIDE | Marketed |
| 00496502 | TEVA-PROPRANOLOL | PROPRANOLOL HYDROCHLORIDE | Marketed |
| 00740675 | TEVA-PROPRANOLOL | PROPRANOLOL HYDROCHLORIDE | Marketed |
| 02225883 | PROPRANOLOL HYDROCHLORIDE INJECTION USP | PROPRANOLOL HYDROCHLORIDE | Marketed |
| 02457857 | HEMANGIOL | PROPRANOLOL (PROPRANOLOL HYDROCHLORIDE) | Marketed |
| 02491893 | LUPIN-PROPRANOLOL LA | PROPRANOLOL HYDROCHLORIDE | Marketed |
| 02491907 | LUPIN-PROPRANOLOL LA | PROPRANOLOL HYDROCHLORIDE | Marketed |
| 02491915 | LUPIN-PROPRANOLOL LA | PROPRANOLOL HYDROCHLORIDE | Marketed |
| 02491923 | LUPIN-PROPRANOLOL LA | PROPRANOLOL HYDROCHLORIDE | Marketed |
| 02550814 | PRZ-PROPRANOLOL | PROPRANOLOL HYDROCHLORIDE | Marketed |
| 02550822 | PRZ-PROPRANOLOL | PROPRANOLOL HYDROCHLORIDE | Marketed |
| 02550830 | PRZ-PROPRANOLOL | PROPRANOLOL HYDROCHLORIDE | Marketed |
| 02563053 | JAMP PROPRANOLOL | PROPRANOLOL HYDROCHLORIDE | Marketed |
| 02563061 | JAMP PROPRANOLOL | PROPRANOLOL HYDROCHLORIDE | Marketed |
| 02563088 | JAMP PROPRANOLOL | PROPRANOLOL HYDROCHLORIDE | Marketed |
| 02563096 | JAMP PROPRANOLOL | PROPRANOLOL HYDROCHLORIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The DINs in the table above are single-ingredient products; the table shows the current status of each in the DPD.

<!-- review:begin ca-lic-20261201s-propranolol-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All 17 licences are valid single-ingredient products." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-propranolol-1 -->

<!-- review:begin ca-lsmpc-20261225-propranolol-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for TEVA-PROPRANOLOL (DIN 00496480), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> A) HYPERTENSION
> TEVA-PROPRANOLOL (propranolol hydrochloride) is indicated in the treatment of mild to moderate hypertension. It is usually used in combination with other drugs, particularly a thiazide diuretic. TEVA-PROPRANOLOL may, however, in certain patients be used alone or as an initial agent in those patients in whom, in the judgment of the physician, treatment should be started with a beta-blocker rather than a diuretic.

Source: [TEVA-PROPRANOLOL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00014382.PDF), section 1 INDICATIONS; DIN 00496480; product monograph date 2011-09-19; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-propranolol-1 -->

<!-- review:begin ca-lsmpcfr-20261225-propranolol-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for TEVA-PROPRANOLOL (DIN 00496480), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> A) HYPERTENSION
> TEVA-PROPRANOLOL (chlorhydrate de propranolol) est indiqué dans le traitement de l’hypertension légère ou modérée. On l’administre généralement en association avec d’autres médicaments, en particulier des diurétiques thiazidiques. Il peut cependant être utilisé seul chez certains patients, ou encore être employé comme agent initial chez les patients chez qui, de l’avis du médecin, le traitement devrait être amorcé à l’aide d’un bêtabloquant plutôt que d’un diurétique.

Source: [TEVA-PROPRANOLOL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00015115.PDF), section 1 INDICATIONS (French product monograph); DIN 00496480; product monograph date 2011-09-19; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-propranolol-1 -->

## Safety Considerations

- **Knowledge-graph contraindications** (from drug-disease links, not label text): myopathy, muscular disease and skeletal muscle disease, familial periodic paralysis, myasthenia gravis, diabetes mellitus and diabetic ketoacidosis, kidney disease, liver disease and hepatic encephalopathy, pancreatitis, gallbladder disease, bronchitis, systemic lupus erythematosus, gout, hypercalcemia, hyperparathyroidism, anxiety and neurotic disorders, among others. The muscle disease entries are directly relevant to the top predictions.
- **Drug Interactions**: 100 interactions were recorded. Major: epinephrine. Moderate examples: hydrocortisone, dexamethasone, betamethasone, budesonide, triamcinolone, atropine, hyoscyamine, methscopolamine, bupropion, morphine, cimetidine, canagliflozin, chlorpropamide, lorcaserin, calcium acetate and calcium phosphate. Minor examples: aspirin, ascorbic acid and magnesium oxide.
- **Cirrhosis**: the cirrhotic cardiomyopathy literature suggests non-selective beta-blockers may impair circulatory and renal function in refractory ascites.

Please refer to the package insert for label warnings and contraindications, which were not available in the data compiled for this report.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The top-ranked prediction rests on model score alone (L5), with no trials, no literature, and no plausible mechanism. The score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. The only prediction with some supporting literature (cirrhotic cardiomyopathy) is mixed in benefit-risk.

**To proceed, the following is needed:**
- Mechanism of action data, to allow a proper mechanistic-link analysis
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Approved indication text, dosage forms and manufacturers for the Canadian licences
- For distal myopathy, Tateyama type: any preclinical or clinical rationale; otherwise deprioritise
- For cirrhotic cardiomyopathy: a controlled study clarifying benefit-risk (QT correction versus circulatory and renal harm), which may be a more productive research question

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Inderal Xl (propranolol hydrochloride) prescribing information, ANI Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ac196ff5-9215-402b-bc57-69aa87f8bade) |
| 2026-12-01 | „All 17 licences are valid single-ingredient products.“ → „The DINs in the table above are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for TEVA-PROPRANOLOL added as a quotation | Added a sourced section | [TEVA-PROPRANOLOL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00014382.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for TEVA-PROPRANOLOL added as a quotation | Added a sourced section | [TEVA-PROPRANOLOL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00015115.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

