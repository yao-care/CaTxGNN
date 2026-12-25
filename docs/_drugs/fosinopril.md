---
layout: default
title: Fosinopril
parent: Model Prediction Only (L5)
nav_order: 414
drugbank_id: DB00492
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
monitor_inn: "Fosinopril"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "Braddock syndrome"]
description: "Fosinopril: predicted new indication Malignant hypertensive renal disease (evidence level L5). In Canada: 6 DINs (6 marketed)"
---

# Fosinopril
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

## Fosinopril: Malignant hypertensive renal disease
{: .text-alpha }

## One-Sentence Summary

Fosinopril is an ACE inhibitor originally used to treat hypertension.
The TxGNN model predicts it may be effective for **malignant hypertensive renal disease**,
but there are currently **0 clinical trials** and **0 directly relevant publications** supporting this direction, so the prediction rests on the model alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Malignant hypertensive renal disease |
| TxGNN Prediction Score | 0.9987 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 6 of 6) |
| Number of DINs | 6 (marketed: 6) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for fosinopril: "In animals and humans, fosinopril sodium is hydrolyzed by esterases to the pharmacologically active form, fosinoprilat, a specific competitive inhibitor of angiotensin-converting enzyme (ACE). ACE is a peptidyl dipeptidase that catalyzes the conversion of angiotensin I to the vasoconstrictor substance, angiotensin II." ([DailyMed: Fosinopril Sodium (fosinopril) prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fc38f1bb-f175-4a81-8ed9-c8701efdea35), label version 2023-11-27; accessed 2026-11-19.) Based on known information, fosinopril belongs to the ACE inhibitor class. These drugs lower angiotensin II and therefore blood pressure, and its efficacy in hypertension is established.

Renovascular hypertension depends heavily on the renin-angiotensin system, so blocking this pathway is mechanistically plausible. The high TxGNN score most likely reflects the close similarity between this disease and the approved hypertension indication, not new clinical evidence.

There is an important safety caveat. ACE inhibitors can precipitate acute renal failure in patients with bilateral renal artery stenosis or stenosis in a solitary kidney. This is a major concern for this particular predicted indication.

The other predictions follow the same pattern:
- **Malignant hypertensive renal disease** (0.9987): a plausible extension of the hypertension indication, since blocking the renin-angiotensin system may lower blood pressure and pressure inside the kidney's filtering units. No supporting studies were found.
- **Pulmonary hypertension** (two predictions, 0.9987): ACE inhibitors have not shown reliable benefit here, and systemic vasodilators may worsen oxygenation. The prediction appears to be driven by shared network features.
- **Braddock syndrome** (0.9981): no clear mechanistic rationale could be identified.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

For the top prediction (malignant hypertensive renal disease), no related literature is available.

The only publications retrieved were for the third-ranked prediction, pulmonary hypertension owing to lung disease and/or hypoxia. Neither supports efficacy:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [9923037](https://pubmed.ncbi.nlm.nih.gov/9923037/) | 1998 | Case report | Revue des maladies respiratoires | Two patients taking enalapril or fosinopril for hypertension developed hypoxic eosinophilic pneumonia with sub-acute respiratory failure. This is a safety signal, not efficacy evidence. |
| [31105790](https://pubmed.ncbi.nlm.nih.gov/31105790/) | 2019 | Preclinical/Bioinformatics | Experimental and Therapeutic Medicine | Gene-expression analysis in mouse mesangial cells in a diabetic nephropathy context. It is unrelated to pulmonary hypertension. |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02247802 | TEVA-FOSINOPRIL | FOSINOPRIL SODIUM | Marketed |
| 02247803 | TEVA-FOSINOPRIL | FOSINOPRIL SODIUM | Marketed |
| 02266008 | APO-FOSINOPRIL | FOSINOPRIL SODIUM | Marketed |
| 02266016 | APO-FOSINOPRIL | FOSINOPRIL SODIUM | Marketed |
| 02459388 | FOSINOPRIL | FOSINOPRIL SODIUM | Marketed |
| 02459396 | FOSINOPRIL | FOSINOPRIL SODIUM | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The DINs in the table above are single-ingredient products; the table shows the current status of each in the DPD.

<!-- review:begin ca-lic-20261201s-fosinopril-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All 6 licences are valid single-ingredient products with none cancelled." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-fosinopril-1 -->

---

<!-- review:begin ca-lsmpc-20261225-fosinopril-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for TEVA-FOSINOPRIL (DIN 02247802), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> TEVA-FOSINOPRIL (fosinopril sodium) is indicated in the treatment of mild to moderate essential hypertension. It may be used alone or in association with thiazide diuretics.

Source: [TEVA-FOSINOPRIL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00074853.PDF), section 1 INDICATIONS; DIN 02247802; product monograph date 2024-03-07; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-fosinopril-1 -->

<!-- review:begin ca-lsmpcfr-20261225-fosinopril-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for TEVA-FOSINOPRIL (DIN 02247802), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> TEVA-FOSINOPRIL (fosinopril sodique) est indiqué seul ou en association avec un diurétique thiazidique pour le traitement de l’hypertension essentielle légère ou modérée.
> Le risque d’œdème de Quincke doit être pris en considération lorsqu’on utilise TEVA- FOSINOPRIL (voir MISES EN GARDE).

Source: [TEVA-FOSINOPRIL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00075358.PDF), section 1 INDICATIONS (French product monograph); DIN 02247802; product monograph date 2024-03-07; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-fosinopril-1 -->

## Safety Considerations

- **Disease-level contraindication signals** (from the knowledge graph, not from label text):
  - Kidney disease and liver disease
  - Pancreatitis and gallbladder disease
  - Angioedema, including hereditary, acquired and RAAS-blocker-induced forms
  - Systemic lupus erythematosus and other connective tissue disease
  - Diabetes mellitus and diabetic ketoacidosis
  - Potassium deficiency and hyperparathyroidism
  - Neutropenia and agranulocytosis
  - Aortic stenosis and aortic valve disease
  - Hypotensive disorder
  - Hepatic coma and hepatic encephalopathy
  - Bone disease
- **Drug Interactions** (100 interactions recorded; examples shown):
  - **Major**: potassium bicarbonate and potassium citrate, which carry a risk of raised potassium.
  - **Moderate**: corticosteroids (hydrocortisone, dexamethasone, betamethasone, budesonide, triamcinolone), aspirin, and glucose-lowering drugs (metformin, alogliptin, saxagliptin, canagliflozin, dapagliflozin, empagliflozin, chlorpropamide). Others include bupropion, morphine, dronabinol, and bowel-preparation products.
- **Specific to the predicted indication**: ACE inhibitors may cause acute renal failure in bilateral renal artery stenosis or stenosis in a solitary kidney. Renal function and potassium monitoring would be required.

The package insert warnings and contraindications were not available. Please refer to the package insert for the full safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on the model score, with no clinical trials and no supporting literature (Evidence Level L5). The renal safety risk specific to renovascular disease is substantial, and the package insert safety information has not yet been reviewed.

**To proceed, the following is needed:**
- The Health Canada package insert, to complete warnings and contraindications review (this currently blocks safety screening)
- Mechanism of action data (for example from DrugBank)
- A targeted literature search on ACE inhibitors in renovascular and malignant hypertension, including renal safety in renal artery stenosis
- An assessment of whether the existing approved hypertension indication already covers severe or malignant forms
- A review of the biological plausibility of the lower-ranked predictions (pulmonary hypertension and Braddock syndrome) before any research question is framed

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available from the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Fosinopril Sodium (fosinopril) prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fc38f1bb-f175-4a81-8ed9-c8701efdea35) |
| 2026-12-01 | „All 6 licences are valid single-ingredient products with none cancelled.“ → „The DINs in the table above are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for TEVA-FOSINOPRIL added as a quotation | Added a sourced section | [TEVA-FOSINOPRIL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00074853.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for TEVA-FOSINOPRIL added as a quotation | Added a sourced section | [TEVA-FOSINOPRIL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00075358.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

