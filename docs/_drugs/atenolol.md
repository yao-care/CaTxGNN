---
layout: default
title: Atenolol
parent: Model Prediction Only (L5)
nav_order: 78
evidence_level: L5
indication_count: 5
monitor_inn: "ATENOLOL"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "Braddock syndrome", "chronic pulmonary heart disease"]
last_modified_at: 2026-12-01
description: "Atenolol: predicted new indication Malignant hypertensive renal disease (evidence level L5). Approved use: Hypertension"
---

# Atenolol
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

## Atenolol: From Hypertension to Malignant Hypertensive Renal Disease
{: .text-alpha }

## One-Sentence Summary

Atenolol is a beta-1 selective blocker, with hypertension and myocardial infarction among the uses recorded for it in the knowledge graph.
The TxGNN model predicts it may be effective for **malignant hypertensive renal disease**.
This prediction has **no clinical trials and no publications** supporting it so far, so it rests on the model score alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Hypertension (a relation recorded in the knowledge graph; the Canadian licence records provide no indication text) |
| Predicted New Indication | Malignant hypertensive renal disease |
| TxGNN Prediction Score | 0.9985 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs on record: at least 15; dormant: 3; cancelled: 2) |
| Number of DINs | at least 20 |
| Number of approvals | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for atenolol: "TENORMIN is a beta 1 -selective (cardioselective) beta-adrenergic receptor blocking agent without membrane stabilizing or intrinsic sympathomimetic (partial agonist) activities. This preferential effect is not absolute, however, and at higher doses, TENORMIN inhibits beta 2 -adrenoreceptors, chiefly located in the bronchial and vascular musculature." ([DailyMed: Tenormin (atenolol) prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6e850b1e-28a4-4ff8-8ed7-bb0b29faa28a), label version 2025-09-18; accessed 2026-11-19.) Based on known information, atenolol is a beta-1 selective blocker that lowers blood pressure and reduces renin release. This is plausibly relevant to hypertensive kidney injury, because activation of the renin-angiotensin system drives malignant hypertension.

The link between the original and new indication is therefore a shared blood-pressure and renin pathway. However, this reasoning rests only on the TxGNN score. No trials or publications were found for this disease.

There are also practical concerns. Atenolol is cleared by the kidneys and needs dose adjustment in renal impairment. Malignant hypertension is usually managed with titratable intravenous agents, so an oral beta-blocker is unlikely to be first-line.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for malignant hypertensive renal disease.

Other predicted indications were also screened. Pulmonary hypertension owing to lung disease or hypoxia and chronic pulmonary heart disease returned literature. It was mostly preclinical or concerned hypertension and lung comorbidity, and it did not directly address malignant hypertensive renal disease.

## Canada Market Information

The atenolol DINs in the table below are single-ingredient products; the table shows the current status of each in the DPD. No dosage form or indication text was available in the records.

<!-- review:begin ca-lic-20261201s-atenolol-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Health Canada records show atenolol single-ingredient products as valid and marketed." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-atenolol-1 -->

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00773689 | APO-ATENOL TAB 50MG | ATENOLOL | Marketed |
| 02171791 | TEVA-ATENOLOL | ATENOLOL | Marketed |
| 02171805 | TEVA-ATENOLOL | ATENOLOL | Marketed |
| 02237600 | PMS-ATENOLOL | ATENOLOL | Marketed |
| 02237601 | PMS-ATENOLOL | ATENOLOL | Marketed |
| 02238316 | ATENOLOL | ATENOLOL | Marketed |
| 02238318 | ATENOLOL | ATENOLOL | Marketed |
| 02246581 | PMS-ATENOLOL | ATENOLOL | Marketed |
| 02266660 | TEVA-ATENOLOL | ATENOLOL | Marketed |
| 02267985 | TARO-ATENOLOL | ATENOLOL | Marketed |
| 02267993 | TARO-ATENOLOL | ATENOLOL | Marketed |
| 02367572 | JAMP-ATENOLOL | ATENOLOL | Marketed |
| 02368021 | MINT-ATENOL | ATENOLOL | Marketed |
| 02373963 | TARO-ATENOLOL | ATENOLOL | Marketed |
| 02541564 | ATENOLOL | ATENOLOL | Marketed |
| 02242093 | RIVA-ATENOLOL | ATENOLOL | Dormant |
| 02242094 | RIVA-ATENOLOL | ATENOLOL | Dormant |
| 02277379 | RIVA-ATENOLOL | ATENOLOL | Dormant |
| 02466465 | ATENOLOL | ATENOLOL | Cancelled post market |
| 02466473 | ATENOLOL | ATENOLOL | Cancelled post market |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

The data contain only part of the DINs for this ingredient; the list may be incomplete.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-atenolol-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for APO-ATENOL (DIN 00773689), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> APO-ATENOL (atenolol) is indicated for:
> • patients with mild or moderate hypertension.
> • the long-term management of patients with angina pectoris due to ischemic heart disease.

Source: [APO-ATENOL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00074716.PDF), section 1 INDICATIONS; DIN 00773689; product monograph date 2024-02-02; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-atenolol-1 -->

<!-- review:begin ca-lsmpcfr-20261225-atenolol-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for APO-ATENOL (DIN 00773689), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> APO-ATENOL (aténolol) est indiqué pour:
> • les patients atteints d’hypertension légère ou modérée.
> • le traitement à long-terme des patients atteints d’angine de poitrine causée par une cardiopathie ischémique.

Source: [APO-ATENOL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00074740.PDF), section 1 INDICATIONS (French product monograph); DIN 00773689; product monograph date 2024-02-02; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-atenolol-1 -->

## Safety Considerations

- **Relations recorded in the knowledge graph (not label text):** The knowledge graph links atenolol with contraindication to several conditions. These include asthma, atrioventricular block, diabetes mellitus (types 1 and 2) and diabetic ketoacidosis, Raynaud disease, anaphylaxis, liver failure, pancreatitis, systemic lupus erythematosus, psoriasis, gout, anuria, and anxiety-related disorders. These should be checked against the official label.
- **Drug Interactions:** 100 interactions were found. Those shown include moderate-level interactions with epinephrine, hydrocortisone, hyoscyamine, bupropion, triamcinolone, morphine, atropine, betamethasone, budesonide, and several calcium salts. Interactions with acetylsalicylic acid and aluminum hydroxide are minor.
- **Other considerations:** Atenolol needs dose adjustment in renal impairment. Beta-blockade may worsen bronchospasm and hypoxic states.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a very high model score but no trials or publications on malignant hypertensive renal disease, so the evidence level is L5. Kidney clearance of atenolol and its usual place behind parenteral agents in this condition further weaken the case.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Mechanism of action data
- Targeted literature review and any clinical data on beta-blockers in malignant hypertension with kidney involvement
- Renal dosing and safety evaluation in this population

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not currently available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Tenormin (atenolol) prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6e850b1e-28a4-4ff8-8ed7-bb0b29faa28a) |
| 2026-12-01 | „Health Canada records show atenolol single-ingredient products as valid and marketed.“ → „The atenolol DINs in the table below are single-ingredient products; the table shows the …“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for APO-ATENOL added as a quotation | Added a sourced section | [APO-ATENOL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00074716.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for APO-ATENOL added as a quotation | Added a sourced section | [APO-ATENOL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00074740.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

