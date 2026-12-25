---
layout: default
title: Prasterone
parent: Model Prediction Only (L5)
nav_order: 761
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "PRASTERONE"
predicted_indications: ["heparin cofactor 2 deficiency", "factor 5 excess with spontaneous thrombosis", "antithrombin deficiency type 2", "thrombophilia", "severe nonproliferative diabetic retinopathy", "thrombophilia due to protein S deficiency, autosomal recessive", "scleroderma (disease)", "complement component 4a deficiency", "pseudo-von Willebrand disease", "primary release disorder of platelets"]
description: "Prasterone: predicted new indication Heparin cofactor 2 deficiency (evidence level L5). In Canada: 1 DIN (1 marketed)"
---

# Prasterone
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **10** 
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

## Prasterone: Heparin cofactor 2 deficiency
{: .text-alpha }

## One-Sentence Summary

Prasterone (DHEA) is a steroid hormone precursor, originally associated with systemic lupus erythematosus and with painful intercourse (dyspareunia) linked to vulvar and vaginal atrophy.
The TxGNN model predicts it may be effective for **heparin cofactor 2 deficiency**, but there are currently **0 clinical trials** and **0 publications** supporting this prediction. It rests on a model score alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Heparin cofactor 2 deficiency |
| TxGNN Prediction Score | 0.9999 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for prasterone: "Prasterone is an inactive endogenous steroid and is converted into active androgens and/or estrogens. The mechanism of action of INTRAROSA in postmenopausal women with vulvar and vaginal atrophy is not fully established." ([DailyMed: Intrarosa (prasterone) prescribing information, Millicent US, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ada639d4-bac0-2ad0-e053-2a95a90afce7), label version 2026-07-17; accessed 2026-11-19.) Prasterone is the pharmaceutical form of dehydroepiandrosterone (DHEA), a steroid hormone precursor. It is approved in the US for moderate to severe dyspareunia due to vulvar and vaginal atrophy. Pharmacology data also list the glycine receptor as one of its targets.

Heparin cofactor II deficiency is a rare inherited disorder of a serpin (SERPIND1) involved in blood clotting regulation. No documented mechanistic connection exists between prasterone and this protein. The high score (0.9999) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

The other top predictions are mostly inherited clotting disorders (factor 5 excess, antithrombin deficiency type 2, thrombophilia, protein S deficiency). Hormonal agents can alter thrombotic risk, so these predictions call for caution rather than enthusiasm. A pro-thrombotic signal would be a safety concern, not a benefit.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02493500 | INTRAROSA | PRASTERONE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-prasterone-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for INTRAROSA (DIN 02493500), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Intrarosa® (prasterone vaginal ovules) is indicated for:
>  Treatment of postmenopausal vulvovaginal atrophy.

Source: [INTRAROSA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00072421.PDF), section 1 INDICATIONS; DIN 02493500; product monograph date 2023-09-08; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-prasterone-1 -->

<!-- review:begin ca-lsmpcfr-20261225-prasterone-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for INTRAROSA (DIN 02493500), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Intrarosa® (ovules vaginaux de prastérone) est indiqué pour :
> • Le traitement de l'atrophie vulvovaginale post-ménopause.

Source: [INTRAROSA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00072422.PDF), section 1 INDICATIONS (French product monograph); DIN 02493500; product monograph date 2023-09-08; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-prasterone-1 -->

## Safety Considerations

**Drug Interactions / Pharmacology:**
- One pharmacology record lists the glycine receptor (all subtypes) as a target of DHEA. This is a target association, not a drug-drug interaction with a clinical severity rating.

**Additional note from the predictions:**
- Hormonal therapies can alter thrombotic risk. This is relevant because the top predicted indications are coagulation disorders.

For full warnings and contraindications, please refer to the package insert.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by the model score. There are no clinical trials or publications, no known mechanism linking prasterone to heparin cofactor II deficiency, and a plausible thrombotic safety concern for hormonal agents in clotting disorders. The same holds for the other nine predicted indications, all at evidence level L5.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from Health Canada (currently missing, and a blocking gap for safety screening)
- Mechanism of action data for prasterone (for example from DrugBank)
- Any preclinical or clinical evidence linking DHEA to SERPIND1/heparin cofactor II function
- Review of thrombotic risk with hormonal therapy in patients with inherited coagulation disorders
- Dosage form, route and approved indication details for the Canadian product, to assess route compatibility

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Intrarosa (prasterone) prescribing information, Millicent US, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ada639d4-bac0-2ad0-e053-2a95a90afce7) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for INTRAROSA added as a quotation | Added a sourced section | [INTRAROSA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00072421.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for INTRAROSA added as a quotation | Added a sourced section | [INTRAROSA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00072422.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

