---
layout: default
title: Acebutolol
parent: Model Prediction Only (L5)
nav_order: 16
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Acebutolol: predicted new indication Malignant hypertensive renal disease (evidence level L5). Approved use: Hypertension / hypertensive disorder"
monitor_inn: "ACEBUTOLOL"
predicted_indications: ["malignant hypertensive renal disease"]
---

# Acebutolol
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **1** 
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

## Acebutolol: From Hypertension to Malignant Hypertensive Renal Disease
{: .text-alpha }

## One-Sentence Summary

Acebutolol is a beta-blocker originally used to treat hypertension.
The TxGNN model predicts it may be effective for **malignant hypertensive renal disease** (and the related **malignant renovascular hypertension**), but this is a model prediction only, with **0 clinical trials** and **1 indirect publication** (from 1975) supporting the direction.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Hypertension / hypertensive disorder (the Health Canada licence records contain no indication text) |
| Predicted New Indication | Malignant hypertensive renal disease |
| TxGNN Prediction Score | 0.9910 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 6 of 6) |
| Number of DINs | 6 (marketed: 6) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for acebutolol: "Acebutolol is a cardioselective, β-adrenoreceptor blocking agent, which possesses mild intrinsic sympathomimetic activity (ISA) in its therapeutically effective dose range." ([DailyMed: acebutolol hydrochloride prescribing information, AvKARE](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fa40a564-a579-15c1-e053-6294a90ad8e9), label version 2026-01-13; accessed 2026-11-19.) Based on known pharmacology, acebutolol is a cardioselective beta-1 blocker with intrinsic sympathomimetic activity. Its efficacy in hypertension is established, and mechanistically it may be applicable to hypertensive renal disease.

Beta-1 blockade reduces renin release from the kidney and lowers blood pressure. Both effects are plausibly relevant to hypertension-related kidney damage and to renovascular hypertension, which is largely driven by activation of the renin-angiotensin system.

However, the high score (0.9910) most likely reflects the close semantic similarity between these conditions and the approved hypertension indication. It should not be read as independent evidence of benefit. Malignant hypertension is a hypertensive emergency, usually managed with parenteral agents and therapy targeting the renin-angiotensin system, so oral acebutolol would not be a standard choice.

A second predicted indication, **malignant renovascular hypertension**, has the same score (0.9910) and the same limitations.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Only one publication was found, and it relates to the second predicted indication (malignant renovascular hypertension). No literature was found for malignant hypertensive renal disease.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [768911](https://pubmed.ncbi.nlm.nih.gov/768911/) | 1975 | Clinical study (open, uncontrolled) | La Nouvelle presse medicale | In 50 hypertensive patients treated for one year with acebutolol alone or combined with other antihypertensives, results were good or moderate in 74% and treatment failed in 26%. The drug was well tolerated. This is indirect evidence for general arterial hypertension, not specifically for malignant renovascular hypertension. |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02147602 | APO-ACEBUTOLOL | ACEBUTOLOL (ACEBUTOLOL HYDROCHLORIDE) | Marketed |
| 02147610 | APO-ACEBUTOLOL | ACEBUTOLOL (ACEBUTOLOL HYDROCHLORIDE) | Marketed |
| 02147629 | APO-ACEBUTOLOL | ACEBUTOLOL (ACEBUTOLOL HYDROCHLORIDE) | Marketed |
| 02204517 | TEVA-ACEBUTOLOL | ACEBUTOLOL (ACEBUTOLOL HYDROCHLORIDE) | Marketed |
| 02204525 | TEVA-ACEBUTOLOL | ACEBUTOLOL (ACEBUTOLOL HYDROCHLORIDE) | Marketed |
| 02204533 | TEVA-ACEBUTOLOL | ACEBUTOLOL (ACEBUTOLOL HYDROCHLORIDE) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lic-20261124b-acebutolol-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Only the first five are listed here; the sixth is APO-ACEBUTOLOL (DIN 02147602)." Removed: it referred to the earlier licence table, which showed only some of the DINs (for example "the sixth", "the remaining …", "shown here"). The table under Canada Market Information is now generated from the Health Canada DPD data and lists every DIN in the data with its current status. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261124b-acebutolol-1 -->

The DINs in the table above are single-ingredient products; the table shows the current status of each in the DPD.

<!-- review:begin ca-lic-20261201s-acebutolol-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Six valid single-ingredient licences are held in total. No cancelled licences." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-acebutolol-1 -->

---

<!-- review:begin ca-lsmpc-20261225-acebutolol-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for APO-ACEBUTOLOL (DIN 02147602), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> APO-ACEBUTOLOL is indicated for the following:
>  Treatment of mild to moderate hypertension.

Source: [APO-ACEBUTOLOL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00047998.PDF), section 1 INDICATIONS; DIN 02147602; product monograph date 2018-10-24; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-acebutolol-1 -->

<!-- review:begin ca-lsmpcfr-20261225-acebutolol-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for APO-ACEBUTOLOL (DIN 02147602), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> APO-ACEBUTOLOL est indiqué pour :
> • le traitement de l’hypertension légère ou modérée;
> • le traitement à long terme des patients qui présentent une angine de poitrine due à une cardiopathie ischémique.

Source: [APO-ACEBUTOLOL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00048743.PDF), section 1 INDICATIONS (French product monograph); DIN 02147602; product monograph date 2018-10-24; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-acebutolol-1 -->

## Safety Considerations

Contraindications drawn from the knowledge graph (not from label text) cover the following disease areas:

- **Cardiovascular**: atrioventricular block, sick sinus syndrome, peripheral vascular disease (including intermittent claudication and peripheral arterial disease)
- **Respiratory**: asthma (intrinsic and allergic), pulmonary emphysema
- **Endocrine and metabolic**: diabetes mellitus, diabetic ketoacidosis, phaeochromocytoma and related adrenal or paraganglionic tumours
- **Neuromuscular**: myasthenia gravis and neuromuscular junction disease
- **Organ disease**: kidney disease, liver disease, gallbladder disease
- **Skin**: psoriasis and parapsoriasis
- **Psychiatric**: anxiety disorder, neurotic disorder, dysthymic disorder
- **Other**: pyoureter, and cancers of the duodenum, small intestine, heart and adrenal gland

Kidney disease appears in this list, which is directly relevant to a renal indication and needs careful review.

**Drug Interactions**: 100 interactions were identified; the first 20 retrieved are summarised here.
- **Moderate**: acetohexamide, chlorpropamide, canagliflozin, dapagliflozin (antidiabetic agents), atropine, clidinium, betamethasone, budesonide, bupropion, cimetidine, and calcium salts (acetate, carbonate, citrate, glubionate, gluconate, lactate, phosphate)
- **Minor**: aluminium hydroxide, acetylsalicylic acid, attapulgite

For package-insert warnings and contraindications, please refer to the product monograph, as this information is not available in the data compiled for this report.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on model output alone. No clinical trials exist, and the only publication is a 1975 uncontrolled study of general hypertension. Malignant hypertensive renal disease is an emergency normally treated with other agents, and kidney disease appears among the graph-derived contraindications.

**To proceed, the following is needed:**
- Package-insert warnings and contraindications from Health Canada (a blocking gap for safety screening)
- Mechanism of action data (for example, from DrugBank)
- Targeted literature review on beta-blockers in malignant hypertension and hypertensive nephropathy
- Assessment of whether acebutolol offers any advantage over current standard therapy
- Review of renal-safety implications, given that kidney disease appears among the contraindications

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: acebutolol hydrochloride prescribing information, AvKARE](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fa40a564-a579-15c1-e053-6294a90ad8e9) |
| 2026-11-24 | Removed: "Only the first five are listed here; the sixth is APO-ACEBUTOLOL (DIN 02147602)." | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-01 | „Six valid single-ingredient licences are held in total. No cancelled licences.“ → „The DINs in the table above are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for APO-ACEBUTOLOL added as a quotation | Added a sourced section | [APO-ACEBUTOLOL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00047998.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for APO-ACEBUTOLOL added as a quotation | Added a sourced section | [APO-ACEBUTOLOL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00048743.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

