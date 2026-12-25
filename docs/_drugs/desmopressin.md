---
layout: default
title: Desmopressin
parent: Model Prediction Only (L5)
nav_order: 263
evidence_level: L5
indication_count: 6
monitor_inn: "Desmopressin"
predicted_indications: ["congenital prothrombin deficiency", "inherited thrombophilia", "Glanzmann thrombasthenia", "primary release disorder of platelets", "Scott syndrome", "flood factor deficiency"]
last_modified_at: 2026-11-24
description: "Desmopressin: predicted new indication congenital prothrombin deficiency (evidence level L5). In Canada: 10 DINs (10 marketed)"
---

# Desmopressin
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **6** 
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

## Desmopressin: synthetic vasopressin analogue (V2 receptor agonist) → congenital prothrombin deficiency (congenital prothrombin deficiency)
{: .text-alpha }

## One-Sentence Summary

Desmopressin is a synthetic analogue of vasopressin that is marketed in Canada in several injectable, nasal and oral products.
The TxGNN model predicts it may be effective for **congenital prothrombin deficiency**, but there are **no clinical trials** and only **1 publication** (a 1993 general review of inherited bleeding disorders), so the evidence is very weak.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | congenital prothrombin deficiency |
| TxGNN Prediction Score | 0.9970 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 10 of 10) |
| Number of DINs | 10 (marketed: 10) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for desmopressin: "Desmopressin acetate increases plasma levels of factor VIII activity in patients with hemophilia and von Willebrand's disease Type I. The antidiuretic effects of desmopressin acetate are mediated by stimulation of vasopressin 2 (V2) receptors, thereby increasing water re-absorption in the kidney, and hence reducing urine production. Desmopressin acetate is a replacement hormone for antidiuretic hormone in the treatment of central diabetes insipidus." ([DailyMed: Ddavp (desmopressin acetate) prescribing information, Ferring Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=651f6fee-a2c7-431b-8d5d-58b156c72244), label version 2022-09-28; accessed 2026-11-19.) Based on general pharmacology, desmopressin acts on the V2 receptor and triggers release of von Willebrand factor (vWF) and factor VIII from endothelial stores.

Prothrombin (factor II) is not part of this pathway. Desmopressin does not raise prothrombin levels, so there is no clear mechanistic rationale for this prediction. The single article linked to it is a 1993 general review of congenital bleeding disorders, not a study of prothrombin deficiency. The high score most likely reflects the closeness of coagulation disorders in the model's training data rather than a true therapeutic link. No study directly addresses this disease, so the evidence level is L5.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [7684674](https://pubmed.ncbi.nlm.nih.gov/7684674/) | 1993 | Review | Drugs | General overview of treatment options for inherited bleeding disorders such as haemophilia A and von Willebrand disease; does not study prothrombin deficiency or show a benefit of desmopressin for it |

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00873993 | DDAVP INJ 4MCG/ML | DESMOPRESSIN ACETATE | Marketed |
| 02024179 | OCTOSTIM LIQ INJ. 15MCG/ML | DESMOPRESSIN ACETATE | Marketed |
| 02242465 | DESMOPRESSIN SPRAY | DESMOPRESSIN ACETATE | Marketed |
| 02284030 | APO-DESMOPRESSIN | DESMOPRESSIN ACETATE | Marketed |
| 02284049 | APO-DESMOPRESSIN | DESMOPRESSIN ACETATE | Marketed |
| 02284995 | DDAVP MELT | DESMOPRESSIN (DESMOPRESSIN ACETATE) | Marketed |
| 02285002 | DDAVP MELT | DESMOPRESSIN (DESMOPRESSIN ACETATE) | Marketed |
| 02304368 | PMS-DESMOPRESSIN | DESMOPRESSIN ACETATE (DESMOPRESSIN ACETATE TRIHYDRATE) | Marketed |
| 02304376 | PMS-DESMOPRESSIN | DESMOPRESSIN ACETATE (DESMOPRESSIN ACETATE TRIHYDRATE) | Marketed |
| 02513579 | BIPAZEN | DESMOPRESSIN ACETATE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-desmopressin-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for DDAVP INJ 4MCG/ML (DIN 00873993), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> DDAVP injection is indicated for prophylaxis of mild hemophilia A and mild von Willebrand’s disease Type I, and for the treatment of central diabetes insipidus.

Source: [DDAVP INJ 4MCG/ML — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00044657.PDF), section 1 INDICATIONS; DIN 00873993; product monograph date 2018-04-05; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-desmopressin-1 -->

<!-- review:begin ca-lsmpcfr-20261225-desmopressin-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for DDAVP INJ 4MCG/ML (DIN 00873993), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> L’utilisation du DDAVP pour injection est indiquée pour la prévention des formes légères de l’hémophilie A et de la maladie de von Willebrand de Type 1 et pour le traitement du diabète insipide central.

Source: [DDAVP INJ 4MCG/ML — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00045723.PDF), section 1 INDICATIONS (French product monograph); DIN 00873993; product monograph date 2018-04-05; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-desmopressin-1 -->

## Safety Considerations

- **Drug Interactions**: 100 interactions were found in the interaction screen. Examples include:
  - Major: hydrocortisone, triamcinolone, dexamethasone, beclomethasone dipropionate, betamethasone, budesonide, prednisolone, prednisone
  - Moderate: epinephrine, loperamide, morphine (including liposomal), opium, chlorpropamide
  - Minor: acetylsalicylic acid

Other safety details are not available here. Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
Desmopressin works through vWF and factor VIII release and has no known effect on prothrombin. There is no clinical trial and no study that directly addresses congenital prothrombin deficiency, so the score of 0.9970 is not backed by evidence.

**To proceed, the following is needed:**
- A mechanistic rationale showing how desmopressin could affect prothrombin levels or function
- Direct clinical or preclinical studies in congenital prothrombin deficiency
- Mechanism-of-action data and package insert warnings and contraindications from Health Canada
- A review of the interaction profile, especially with corticosteroids, before any further evaluation

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data is not currently available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Ddavp (desmopressin acetate) prescribing information, Ferring Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=651f6fee-a2c7-431b-8d5d-58b156c72244) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for DDAVP INJ 4MCG/ML added as a quotation | Added a sourced section | [DDAVP INJ 4MCG/ML — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00044657.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for DDAVP INJ 4MCG/ML added as a quotation | Added a sourced section | [DDAVP INJ 4MCG/ML — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00045723.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

