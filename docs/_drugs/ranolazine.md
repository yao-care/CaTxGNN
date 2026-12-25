---
layout: default
title: Ranolazine
parent: Model Prediction Only (L5)
nav_order: 796
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-15
description: "Ranolazine: predicted new indication Nephrogenic syndrome of inappropriate antidiuresis (evidence level L5). Approved use: Not stated in the Canadian license records compiled for this report (…"
monitor_inn: "RANOLAZINE"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis"]
---

# Ranolazine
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

## Ranolazine: From Chronic Angina to Nephrogenic Syndrome of Inappropriate Antidiuresis
{: .text-alpha }

## One-Sentence Summary

Ranolazine is a drug marketed in Canada, and it is known to be used for chronic angina. The TxGNN model predicts it may be effective for **nephrogenic syndrome of inappropriate antidiuresis (NSIAD)**, but **no clinical trials and no publications** currently support this direction, so the prediction rests on the computational model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the Canadian license records compiled for this report (chronic angina is the commonly known use) |
| Predicted New Indication | Nephrogenic syndrome of inappropriate antidiuresis |
| TxGNN Prediction Score | 0.9965 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 5 of 5) |
| Number of DINs | 5 (marketed: 5) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for ranolazine: "The mechanism of action of ranolazine's antianginal effects has not been determined. Ranolazine has anti-ischemic and antianginal effects that do not depend upon reductions in heart rate or blood pressure. It does not affect the rate-pressure product, a measure of myocardial work, at maximal exercise." ([DailyMed: Aspruzyo Sprinkle (ranolazine) prescribing information, SUN PHARMACEUTICAL INDUSTRIES, INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dd9f81e4-50da-4551-aed5-559d304df42e), label version 2025-01-29; accessed 2026-11-19.) Based on general pharmacological knowledge, ranolazine inhibits the late sodium current (INaL) and, to a lesser degree, the rapid delayed rectifier potassium current (IKr). Its efficacy in chronic angina is established.

NSIAD is a rare genetic disorder caused by gain-of-function mutations in the vasopressin V2 receptor gene (AVPR2). The receptor is constitutively active, which leads to unregulated water reabsorption in the kidney collecting duct. A direct link between ranolazine's sodium-channel activity and V2 receptor signalling has not been established. Any connection would be speculative, for example through indirect effects on renal ion transport or cAMP-mediated aquaporin-2 signalling.

The very high score (0.9965) should be read with caution. It comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. Because NSIAD is rare, the chance of finding trial data is also low.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02510219 | CORZYNA | RANOLAZINE | Marketed |
| 02510227 | CORZYNA | RANOLAZINE | Marketed |
| 02558947 | CORZYNA | RANOLAZINE | Marketed |
| 02558955 | CORZYNA | RANOLAZINE | Marketed |
| 02562448 | MAR-RANOLAZINE XR | RANOLAZINE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-ranolazine-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for CORZYNA (DIN 02510219), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> CORZYNA (ranolazine extended-release tablets) is indicated, as add-on therapy, for symptomatic treatment of adult patients with stable angina pectoris who are inadequately controlled or intolerant to first-line antianginal therapies, including beta-blockers and calcium channel blockers.

Source: [CORZYNA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080946.PDF), section 1 INDICATIONS; DIN 02510219; product monograph date 2025-06-30; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-ranolazine-1 -->

<!-- review:begin ca-lsmpcfr-20261225-ranolazine-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for CORZYNA (DIN 02510219), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> CORZYNA (comprimés à libération prolongée de ranolazine) indiqué, comme traitement d’appoint, pour le traitement symptomatique des patients adultes souffrant d’angine de poitrine stable qui sont insuffisamment contrôlés ou intolérants aux traitements antiangineux de première intention (y compris les bêtabloquants et les inhibiteurs calciques).

Source: [CORZYNA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00081226.PDF), section 1 INDICATIONS (French product monograph); DIN 02510219; product monograph date 2025-06-30; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-ranolazine-1 -->

## Safety Considerations

- **Contraindications suggested by the knowledge graph** (these come from drug-disease relationship data, not from package insert text): long QT syndrome, familial long QT syndrome, torsades de pointes, kidney disease, pyoureter, cirrhosis of liver.
- **Drug Interactions**: 100 interactions were identified. Examples are listed below.
  - **Major**: aprepitant, dexamethasone, clarithromycin, dolasetron, eliglustat
  - **Moderate**: famotidine, metformin, loperamide, bisacodyl, budesonide, canagliflozin, dapagliflozin, empagliflozin, and others
  - **Minor**: bupropion, lorcaserin, cimetidine

The kidney disease flag deserves particular attention, because the predicted indication is a renal water-handling disorder. The QT-related flags are consistent with ranolazine's known effect on cardiac repolarisation. Please refer to the package insert for full warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by a computational score. There are no clinical trials or publications, the mechanistic link to V2 receptor-driven antidiuresis is speculative, and the knowledge graph flags kidney disease as a contraindication. The safety review also cannot proceed without the package insert data.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Mechanism of action data, for example from DrugBank, to allow a proper mechanistic analysis
- Approved indication text and dosage forms for the Canadian licences
- Preclinical or mechanistic evidence linking late sodium current inhibition to AVPR2 or aquaporin-2 signalling
- A literature search for any case reports or small studies in NSIAD
- A review of renal safety and QT risk in the target population

<!-- review:begin ca-lic-20261125b-ranolazine-1 -->

> **Review correction (2026-11-25)**: Originally stated: "dosage forms for the two CORZYNA licenses" Corrected: DINs marketed after the March 2026 DPD extract were added to the evidence for this page (same matching rule as the original collector), so the earlier count no longer applies. The current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261125b-ranolazine-1 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Aspruzyo Sprinkle (ranolazine) prescribing information, SUN PHARMACEUTICAL INDUSTRIES, INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dd9f81e4-50da-4551-aed5-559d304df42e) |
| 2026-11-25 | Corrected: "dosage forms for the two CORZYNA licenses" | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for CORZYNA added as a quotation | Added a sourced section | [CORZYNA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080946.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for CORZYNA added as a quotation | Added a sourced section | [CORZYNA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00081226.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

