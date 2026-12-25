---
layout: default
title: Nebivolol
parent: Model Prediction Only (L5)
nav_order: 645
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
description: "Nebivolol: predicted new indication Malignant hypertensive renal disease (evidence level L5). Approved use: Hypertension (hypertensive disorder)"
monitor_inn: "NEBIVOLOL"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "Braddock syndrome"]
---

# Nebivolol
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

## Nebivolol: From Hypertension to Malignant Hypertensive Renal Disease
{: .text-alpha }

## One-Sentence Summary

Nebivolol is a beta-blocker originally used to treat hypertension.
The TxGNN model predicts it may be effective for **malignant hypertensive renal disease**, but **no clinical trials and no directly relevant publications** currently support this prediction, so it rests on model output alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Hypertension (hypertensive disorder) |
| Predicted New Indication | Malignant hypertensive renal disease |
| TxGNN Prediction Score | 0.9942 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 9 of 9) |
| Number of DINs | 9 (marketed: 9) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for nebivolol: "The mechanism of action of the antihypertensive response of BYSTOLIC has not been definitively established. Possible factors that may be involved include: decreased heart rate, decreased myocardial contractility, diminution of tonic sympathetic outflow to the periphery from cerebral vasomotor centers, suppression of renin activity and vasodilation and decreased peripheral vascular resistance." ([DailyMed: Bystolic (nebivolol hydrochloride) prescribing information, Allergan, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8b8ad213-1dc8-454e-a524-075685c0e1a8), label version 2024-08-01; accessed 2026-11-19.) Based on known information, nebivolol is a highly selective beta-1 blocker that also promotes nitric oxide-mediated vasodilation. Its efficacy in hypertension is established, and mechanistically it may be relevant to hypertensive end-organ damage.

Malignant hypertensive renal disease is a severe kidney complication of extreme blood pressure elevation, so it is closely related to the original indication. Blood pressure control and endothelial protection are plausible links. However, the connection rests on nebivolol's approved antihypertensive use, not on direct evidence in this kidney condition.

Other predictions with similarly high scores include two forms of pulmonary hypertension (0.9939 each) and Braddock syndrome (0.9914). None has clinical trial support. For pulmonary hypertension in particular, beta-blockers may reduce cardiac output and right ventricular function, so safety in this setting is unestablished. For Braddock syndrome, no clear mechanistic connection can be identified, and the score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available for malignant hypertensive renal disease.

For reference, the publications retrieved for the lower-ranked prediction of pulmonary hypertension are mostly indirect (preclinical organ-protection studies, beta-blocker studies in heart failure and at altitude), and none studies pulmonary hypertension directly. The most relevant human studies are:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [23506636](https://pubmed.ncbi.nlm.nih.gov/23506636/) | 2013 | Randomized comparative study | Int J Cardiol | CARNEBI trial: carvedilol vs nebivolol vs bisoprolol in moderate heart failure |
| [21883997](https://pubmed.ncbi.nlm.nih.gov/21883997/) | 2012 | Randomized placebo-controlled trial | Cardiovasc Ther | Nebivolol vs carvedilol on exercise performance in healthy subjects at high-altitude hypoxia |
| [21045724](https://pubmed.ncbi.nlm.nih.gov/21045724/) | 2011 | Clinical study | J Hypertens | Selective vs nonselective beta-blockade on 24-hour blood pressure under hypobaric hypoxia |
| [19789971](https://pubmed.ncbi.nlm.nih.gov/19789971/) | 2009 | Review | Cardiovasc Drugs Ther | Effects of beta-blockers on lung function in heart failure patients |
| [32128711](https://pubmed.ncbi.nlm.nih.gov/32128711/) | 2020 | Preclinical (animal) | Pharmacol Rep | Nebivolol protected against acute renal injury in rats, possibly via SGLT2 and the ERK-HIF1α pathway |
| [36947849](https://pubmed.ncbi.nlm.nih.gov/36947849/) | 2023 | Preclinical (animal) | Can J Physiol Pharmacol | Nebivolol reduced methotrexate nephrotoxicity in rats via AKT1/Hif-1α/eNOS signaling |
| [34693844](https://pubmed.ncbi.nlm.nih.gov/34693844/) | 2022 | Preclinical (animal) | Drug Chem Toxicol | Nebivolol alleviated methotrexate-induced liver damage via AKT1/Hif1α/eNOS signaling |
| [35202159](https://pubmed.ncbi.nlm.nih.gov/35202159/) | 2022 | Preclinical (in vitro) | Toxins | Nebivolol protected endothelial cells from aristolochic acid-induced oxidative stress |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02398990 | BYSTOLIC | NEBIVOLOL (NEBIVOLOL HYDROCHLORIDE) | Marketed |
| 02399008 | BYSTOLIC | NEBIVOLOL (NEBIVOLOL HYDROCHLORIDE) | Marketed |
| 02399016 | BYSTOLIC | NEBIVOLOL (NEBIVOLOL HYDROCHLORIDE) | Marketed |
| 02399024 | BYSTOLIC | NEBIVOLOL (NEBIVOLOL HYDROCHLORIDE) | Marketed |
| 02543508 | JAMP NEBIVOLOL | NEBIVOLOL (NEBIVOLOL HYDROCHLORIDE) | Marketed |
| 02548704 | PRZ-NEBIVOLOL | NEBIVOLOL (NEBIVOLOL HYDROCHLORIDE) | Marketed |
| 02548712 | PRZ-NEBIVOLOL | NEBIVOLOL (NEBIVOLOL HYDROCHLORIDE) | Marketed |
| 02548720 | PRZ-NEBIVOLOL | NEBIVOLOL (NEBIVOLOL HYDROCHLORIDE) | Marketed |
| 02548739 | PRZ-NEBIVOLOL | NEBIVOLOL (NEBIVOLOL HYDROCHLORIDE) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The DINs in the table above are single-ingredient products; the table shows the current status of each in the DPD. Dosage form and approved indication text were not available for these entries.

<!-- review:begin ca-lic-20261201s-nebivolol-1 -->

> **Review correction (2026-12-01)**: Originally stated: "There are 9 valid single-ingredient licences in total (no combination products, none cancelled)." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-nebivolol-1 -->

---

<!-- review:begin ca-lsmpc-20261225-nebivolol-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for BYSTOLIC (DIN 02398990), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> BYSTOLIC® (nebivolol tablets) is indicated for:
>  The treatment of mild to moderate essential hypertension.

Source: [BYSTOLIC — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00068128.PDF), section 1 INDICATIONS; DIN 02398990; product monograph date 2022-11-07; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-nebivolol-1 -->

<!-- review:begin ca-lsmpcfr-20261225-nebivolol-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for BYSTOLIC (DIN 02398990), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> BYSTOLIC® (comprimés de nébivolol) est indiqué pour :
>  le traitement de l'hypertension essentielle légère ou modérée.

Source: [BYSTOLIC — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00068129.PDF), section 1 INDICATIONS (French product monograph); DIN 02398990; product monograph date 2022-11-07; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-nebivolol-1 -->

## Safety Considerations

**Contraindications / conditions of concern (from the drug-disease knowledge graph, not label text):**
liver failure, liver disease, gallbladder disease, diabetes mellitus, diabetic ketoacidosis, peripheral vascular disease, intermittent claudication, peripheral arterial disease, hypoglycemia, atrioventricular block, bronchial disease, sick sinus syndrome, familial sick sinus syndrome.

**Drug Interactions:** The interaction query returned 100 records. Most of those listed are of Moderate severity, including:
- Epinephrine, morphine, bupropion, lorcaserin
- Corticosteroids (hydrocortisone, dexamethasone, betamethasone, budesonide, triamcinolone)
- Anticholinergics (atropine, hyoscyamine, glycopyrronium, dicyclomine)
- Antidiabetic agents (canagliflozin, dapagliflozin, chlorpropamide)
- Calcium salts (calcium phosphate, calcium acetate)

Minor interactions include acetylsalicylic acid and magnesium oxide.

**Additional caution:** Beta-blockade may be harmful in pulmonary hypertension because of right ventricular dependence on heart rate and contractility. A preclinical study also reported that high-dose selective beta-1 blockade impaired cerebral perfusion after hemodilution in rats.

Please refer to the package insert for full warnings, as label-based warnings and contraindications are not available in the data compiled for this report.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is high (0.9942), but there are no clinical trials and no direct literature for malignant hypertensive renal disease, so the evidence level is L5 (model prediction only). Nebivolol is already widely marketed in Canada for hypertension, which makes further evaluation feasible, but the prediction should not be acted on yet.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Mechanism of action data from DrugBank
- A targeted literature search and trial registry review for nebivolol in malignant hypertensive nephropathy
- Clinical data on nebivolol in severe or malignant hypertension with renal involvement
- Safety assessment for patients with the contraindicated conditions listed above, particularly bradyarrhythmias, hepatic impairment, and diabetes

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Bystolic (nebivolol hydrochloride) prescribing information, Allergan, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8b8ad213-1dc8-454e-a524-075685c0e1a8) |
| 2026-12-01 | „There are 9 valid single-ingredient licences in total (no combination products, none canc…“ → „The DINs in the table above are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for BYSTOLIC added as a quotation | Added a sourced section | [BYSTOLIC — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00068128.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for BYSTOLIC added as a quotation | Added a sourced section | [BYSTOLIC — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00068129.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

