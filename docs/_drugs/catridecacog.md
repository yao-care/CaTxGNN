---
layout: default
title: Catridecacog
parent: Model Prediction Only (L5)
nav_order: 163
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
description: "Catridecacog: predicted new indication Primary release disorder of platelets (evidence level L5). Approved use: Factor XIII A-subunit deficiency"
monitor_inn: "CATRIDECACOG"
predicted_indications: ["primary release disorder of platelets", "pseudo-von Willebrand disease", "Glanzmann thrombasthenia"]
---

# Catridecacog
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **3** 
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

## Catridecacog: From Factor XIII A-Subunit Deficiency to Primary Release Disorder of Platelets
{: .text-alpha }

## One-Sentence Summary

Catridecacog is a recombinant factor XIII A-subunit, originally used to treat congenital factor XIII A-subunit deficiency.
The TxGNN model predicts it may be effective for **primary release disorder of platelets**, but **no clinical trials and no publications** were found to support this prediction. It rests on computational prediction alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Factor XIII A-subunit deficiency |
| Predicted New Indication | Primary release disorder of platelets |
| TxGNN Prediction Score | 0.9929 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of catridecacog as: Coagulation factor XIII exogenous protein ([ChEMBL CHEMBL2108282 (catridecacog): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2108282), CC BY-SA 3.0; accessed 2026-11-19.) Based on known information, catridecacog is a recombinant factor XIII A-subunit. Factor XIII cross-links fibrin and stabilizes the blood clot, and its replacement is established for factor XIII A-subunit deficiency.

Platelet release (secretion) disorders impair primary haemostasis through defective granule release. The link to factor XIII A-subunit replacement is therefore indirect. Better clot stability might partly offset a platelet-function defect, but it would not correct the underlying secretion abnormality.

The high TxGNN score (0.9929) is a computational prediction only. Two other predictions scored similarly and share the same weakness:

- **Pseudo-von Willebrand disease** (score 0.9929): This is caused by a gain-of-function defect in platelet GPIbα that increases binding to von Willebrand factor. Factor XIII-A acts downstream on fibrin cross-linking and does not address this interaction. Any benefit would be nonspecific clot stabilization.
- **Glanzmann thrombasthenia** (score 0.9915): This is caused by deficiency or dysfunction of integrin αIIbβ3, which blocks platelet aggregation. Factor XIII-A could in theory make clots firmer, but fibrinogen-dependent platelet aggregation would remain defective. Standard care is platelet transfusion, recombinant factor VIIa and antifibrinolytics. The biological rationale for catridecacog is weak.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available.

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02389975 | TRETTEN | CATRIDECACOG | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-catridecacog-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for TRETTEN (DIN 02389975), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Tretten® (catridecacog) is indicated for routine prophylaxis for bleeding in adult and pediatric patients with congenital Factor XIII A-subunit deficiency.

Source: [TRETTEN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080154.PDF), section 1 INDICATIONS; DIN 02389975; product monograph date 2024-09-24; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-catridecacog-1 -->

<!-- review:begin ca-lsmpcfr-20261225-catridecacog-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for TRETTEN (DIN 02389975), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Tretten® (catridécacog) est indiqué pour la prophylaxie de routine des saignements chez les patients adultes et pédiatriques atteints d’un déficit congénital en sous-unité A du facteur XIII.

Source: [TRETTEN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080155.PDF), section 1 INDICATIONS (French product monograph); DIN 02389975; product monograph date 2024-09-24; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-catridecacog-1 -->

## Safety Considerations

Please refer to the package insert for safety information. No drug-interaction records were found for catridecacog in the data compiled for this report.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no clinical trial or literature support (Evidence Level L5). The mechanistic link is indirect, because factor XIII A-subunit replacement does not correct the underlying platelet defect. Safety data from the Canadian label are also missing.

**To proceed, the following is needed:**
- Health Canada package insert (warnings, contraindications), to enable safety screening. This is currently a blocking gap.
- Mechanism of action data from DrugBank, to support a proper mechanistic analysis.
- Preclinical or mechanistic studies showing that factor XIII A-subunit replacement improves clot stability in platelet release disorders.
- A literature and trial search for the other two predicted indications (pseudo-von Willebrand disease and Glanzmann thrombasthenia) before prioritizing among the three.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL2108282 (catridecacog): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2108282) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for TRETTEN added as a quotation | Added a sourced section | [TRETTEN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080154.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for TRETTEN added as a quotation | Added a sourced section | [TRETTEN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080155.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

