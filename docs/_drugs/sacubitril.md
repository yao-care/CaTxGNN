---
layout: default
title: Sacubitril
parent: Model Prediction Only (L5)
nav_order: 831
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
description: "Sacubitril: predicted new indication Diabetic nephropathy (evidence level L5). Approved use: Not available in the data compiled for this report"
monitor_inn: "SACUBITRIL"
predicted_indications: ["brain small vessel disease 1 with or without ocular anomalies", "autosomal dominant familial hematuria-retinal arteriolar tortuosity-contractures syndrome", "diabetic nephropathy", "rheumatoid arthritis", "hemoglobinopathy"]
---

# Sacubitril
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

## Sacubitril: From Cardiovascular Use to Diabetic Nephropathy
{: .text-alpha }

## One-Sentence Summary

Sacubitril is a neprilysin inhibitor, marketed in Canada in combination with valsartan (for example, ENTRESTO). The TxGNN model's top-ranked predictions are rare genetic disorders with no supporting evidence. The best-supported candidate is **diabetic nephropathy** (TxGNN rank 3), backed by **1 registered clinical trial** and **15 publications**, mostly preclinical or indirect. This report evaluates diabetic nephropathy as the most actionable prediction. The two highest-scoring predictions have essentially no supporting evidence.

<!-- review:begin ca-lic-20261124b-sacubitril-1 -->

> **Review correction (2026-11-24)**: Originally stated: "marketed in Canada as a single-ingredient product (for example, ENTRESTO) and used in combination with valsartan" Corrected: in the Health Canada DPD data, the DINs for this drug on this page are combination products (or include combination products), so describing them as single-ingredient products did not match. The Quick Overview and the table under Canada Market Information show the current number and status of DINs. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261124b-sacubitril-1 -->

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not available in the data compiled for this report (indication text is blank in the Canadian license records) |
| Predicted New Indication | Diabetic nephropathy (best-supported of the top 5 predictions; the top-ranked prediction is brain small vessel disease 1 with or without ocular anomalies) |
| TxGNN Prediction Score | 0.9950 (diabetic nephropathy); top-ranked prediction: 0.9958 |
| Evidence Level | L5 (preclinical and indirect/observational support plus one unreported Phase 4 trial) |
| Canada Market Status | Marketed (marketed DINs: 9 of 9) |
| Number of DINs | 9 (marketed: 9) |
| Recommended Decision | Hold (research question; see Conclusion) |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for sacubitril and valsartan (a combination product containing sacubitril): "Sacubitril and valsartan contains a neprilysin inhibitor, sacubitril, and an angiotensin receptor blocker, valsartan. Sacubitril and valsartan inhibits neprilysin (neutral endopeptidase; NEP) via LBQ657, the active metabolite of the prodrug sacubitril, and blocks the angiotensin II type-1 (AT 1 ) receptor via valsartan." ([DailyMed: sacubitril and valsartan prescribing information, Novadoz Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=44db8114-622e-41f6-96a1-447d47b0267c), label version 2026-10-30; accessed 2026-11-19.) Based on known pharmacology, sacubitril is a prodrug whose active metabolite inhibits neprilysin, an enzyme that breaks down natriuretic peptides. It is marketed together with valsartan, an angiotensin receptor blocker (ARB).

For diabetic nephropathy, the rationale is biologically plausible:

- **Valsartan** blocks the renin-angiotensin system, which is already a cornerstone of diabetic kidney disease management.
- **Sacubitril** raises natriuretic peptide levels, which may reduce glomerular hypertension, oxidative stress, NF-κB-mediated inflammation, and fibrosis.
- Several rodent studies (db/db mice, KKAy mice, Zucker obese rats, streptozotocin-type models) report improved renal injury markers, and a podocyte cell study points to an Nrf2/HO-1 antioxidant pathway.
- A secondary analysis of the PARADIGM-HF trial examined renal function in patients with type 2 diabetes and heart failure, which provides indirect human data.

The other top predictions have weaker support. For brain small vessel disease 1 and the autosomal dominant hematuria-retinal arteriolar tortuosity-contractures syndrome, both rare COL4A1-related basement membrane disorders, no mechanism has been established. Rheumatoid arthritis and hemoglobinopathy likewise show no clear mechanistic link. These are model predictions only.

---

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT06501651](https://clinicaltrials.gov/study/NCT06501651) | Phase 4 | Unknown | 297 | Hyper-Save study: randomized, controlled, multicenter comparison of sacubitril/valsartan versus valsartan over 12 weeks in patients with essential hypertension and type 2 diabetic nephropathy (2:1 randomization). No results posted. |

No clinical trials are registered for the other four predicted indications.

---

## Literature Evidence

Selected publications for diabetic nephropathy (15 retrieved in total):

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [37549515](https://pubmed.ncbi.nlm.nih.gov/37549515/) | 2023 | Clinical study (design not confirmed) | International Immunopharmacology | 112 diabetic nephropathy patients with hypertension; nifedipine plus sacubitril/valsartan compared with nifedipine plus valsartan |
| [29661699](https://pubmed.ncbi.nlm.nih.gov/29661699/) | 2018 | Secondary analysis of PARADIGM-HF | Lancet Diabetes & Endocrinology | Effect of neprilysin inhibition on renal function in patients with type 2 diabetes and heart failure |
| [40416927](https://pubmed.ncbi.nlm.nih.gov/40416927/) | 2025 | Clinical imaging study | Diabetes, Metabolic Syndrome and Obesity | BOLD-MRI assessment of sacubitril/valsartan renal effects in diabetic nephropathy patients |
| [34734359](https://pubmed.ncbi.nlm.nih.gov/34734359/) | 2023 | Review/Observational | Heart Failure Reviews | Disease-modifying drugs in diabetic patients with heart failure with reduced ejection fraction |
| [37625003](https://pubmed.ncbi.nlm.nih.gov/37625003/) | 2023 | Review | Diabetes Care | Update on therapy pillars slowing diabetic nephropathy progression |
| [35165832](https://pubmed.ncbi.nlm.nih.gov/35165832/) | 2022 | Review | Current Hypertension Reports | Newer drugs for blood pressure reduction and hypertensive target organ damage |
| [35992034](https://pubmed.ncbi.nlm.nih.gov/35992034/) | 2022 | Preclinical (rat) | Diabetes, Metabolic Syndrome and Obesity | Improved early diabetic nephropathy via NLRP3 inflammasome inhibition |
| [36589853](https://pubmed.ncbi.nlm.nih.gov/36589853/) | 2022 | Preclinical (mouse) | Frontiers in Endocrinology | Improved diabetic kidney disease and modulated gut microbiota |
| [33870733](https://pubmed.ncbi.nlm.nih.gov/33870733/) | 2021 | Preclinical (mouse) | Am J Physiol Renal Physiol | Differential effects versus valsartan in db/db and KKAy mice |
| [32596035](https://pubmed.ncbi.nlm.nih.gov/32596035/) | 2020 | Preclinical (rat) | PeerJ | Reduced oxidative stress, NF-κB inflammation, and glomerulosclerosis |

For the top-ranked prediction (brain small vessel disease 1), the only publication retrieved ([PMID 37169551](https://pubmed.ncbi.nlm.nih.gov/37169551/), 2023, Heart) concerns sacubitril/valsartan in systemic right ventricular failure and is not relevant to the disease. For rheumatoid arthritis, the single publication ([PMID 42266390](https://pubmed.ncbi.nlm.nih.gov/42266390/), 2026) is a case report of golimumab-associated myocarditis, which does not support sacubitril efficacy.

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02446928 | ENTRESTO | SACUBITRIL (SACUBITRIL VALSARTAN SODIUM HYDRATE COMPLEX); VALSARTAN (SACUBITRIL VALSARTAN SODIUM HYDRATE COMP… | Marketed |
| 02446936 | ENTRESTO | SACUBITRIL (SACUBITRIL VALSARTAN SODIUM HYDRATE COMPLEX); VALSARTAN (SACUBITRIL VALSARTAN SODIUM HYDRATE COMP… | Marketed |
| 02446944 | ENTRESTO | SACUBITRIL (SACUBITRIL VALSARTAN SODIUM HYDRATE COMPLEX); VALSARTAN (SACUBITRIL VALSARTAN SODIUM HYDRATE COMP… | Marketed |
| 02549018 | SANDOZ SACUBITRIL-VALSARTAN | SACUBITRIL (SACUBITRIL VALSARTAN SODIUM HYDRATE COMPLEX); VALSARTAN (SACUBITRIL VALSARTAN SODIUM HYDRATE COMP… | Marketed |
| 02549026 | SANDOZ SACUBITRIL-VALSARTAN | SACUBITRIL (SACUBITRIL VALSARTAN SODIUM HYDRATE COMPLEX); VALSARTAN (SACUBITRIL VALSARTAN SODIUM HYDRATE COMP… | Marketed |
| 02549034 | SANDOZ SACUBITRIL-VALSARTAN | SACUBITRIL (SACUBITRIL VALSARTAN SODIUM HYDRATE COMPLEX); VALSARTAN (SACUBITRIL VALSARTAN SODIUM HYDRATE COMP… | Marketed |
| 02564432 | PMS-SACUBITRIL-VALSARTAN | SACUBITRIL (SACUBITRIL VALSARTAN SODIUM COMPLEX); VALSARTAN (SACUBITRIL VALSARTAN SODIUM COMPLEX) | Marketed |
| 02564440 | PMS-SACUBITRIL-VALSARTAN | SACUBITRIL (SACUBITRIL VALSARTAN SODIUM COMPLEX); VALSARTAN (SACUBITRIL VALSARTAN SODIUM COMPLEX) | Marketed |
| 02564459 | PMS-SACUBITRIL-VALSARTAN | SACUBITRIL (SACUBITRIL VALSARTAN SODIUM COMPLEX); VALSARTAN (SACUBITRIL VALSARTAN SODIUM COMPLEX) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The table above lists each DIN (ENTRESTO, PMS-SACUBITRIL-VALSARTAN and SANDOZ SACUBITRIL-VALSARTAN products) with its current status in the DPD. Dosage form and indication details are not available in the compiled data.

<!-- review:begin ca-lic-20261201s-sacubitril-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Nine valid licenses are listed in total (ENTRESTO, PMS-SACUBITRIL-VALSARTAN, and SANDOZ SACUBITRIL-VALSARTAN products)." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-sacubitril-1 -->

---

## Safety Considerations

**Drug Interactions** (6 moderate-level interactions identified):

- Nitisinone
- Rosuvastatin
- Simvastatin
- Cobicistat
- Revefenacin
- Alpelisib

Please refer to the package insert for warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold** (diabetic nephropathy may be advanced as a research question)

**Rationale:**
- Diabetic nephropathy has a plausible mechanism and consistent preclinical support, but human evidence is indirect and the only registered Phase 4 trial has unknown status and no posted results. This falls short of Phase 2/3 RCT-level proof (L3).
- The two highest-scoring predictions (COL4A1-related disorders) and the rheumatoid arthritis and hemoglobinopathy predictions rest on model scores alone (L5) and should not be pursued.
- Safety label data (warnings and contraindications) could not be retrieved, so safety screening cannot yet proceed.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from Health Canada, plus approved indication and dosage form details for each DIN
- Mechanism of action data from DrugBank
- Results or a status update for NCT06501651, and verification of its exact population and endpoints
- Full-text review of the clinical studies (PMID 37549515, 40416927, and the PARADIGM-HF secondary analysis) to confirm design and renal outcomes
- Safety considerations specific to diabetic nephropathy patients, such as renal function, potassium, and hypotension monitoring, in light of the identified drug interactions

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: sacubitril and valsartan prescribing information, Novadoz Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=44db8114-622e-41f6-96a1-447d47b0267c) |
| 2026-11-24 | Reworded: "marketed in Canada as a single-ingredient product (for example, ENTRESTO) and used in combination with valsartan" | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-01 | „Nine valid licenses are listed in total (ENTRESTO, PMS-SACUBITRIL-VALSARTAN, and SANDOZ S…“ → „The table above lists each DIN (ENTRESTO, PMS-SACUBITRIL-VALSARTAN and SANDOZ SACUBITRIL-…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

