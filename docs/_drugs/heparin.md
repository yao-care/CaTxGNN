---
layout: default
title: Heparin
parent: Model Prediction Only (L5)
nav_order: 449
drugbank_id: DB01109
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Heparin: predicted new indication Thrombophilia due to protein C deficiency, autosomal recessive (evidence level L5). Approved use: Pulmonary embolism, disseminated intravascular coagulation…"
monitor_inn: "HEPARIN"
predicted_indications: ["thrombophilia due to protein C deficiency, autosomal recessive", "primary release disorder of platelets"]
---

# Heparin
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **2** 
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

## Heparin: From Pulmonary Embolism to thrombophilia due to protein C deficiency, autosomal recessive
{: .text-alpha }

## One-Sentence Summary

Heparin is an injectable anticoagulant originally used for pulmonary embolism, disseminated intravascular coagulation and purpura fulminans.
The TxGNN model predicts it may be effective for **thrombophilia due to protein C deficiency (autosomal recessive)**,
but **no clinical trials and no publications** currently support this specific direction, so the prediction rests on the model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Pulmonary embolism, disseminated intravascular coagulation, purpura fulminans, acquired purpura fulminans (licence indication text is not available in the data compiled for this report) |
| Predicted New Indication | Thrombophilia due to protein C deficiency, autosomal recessive |
| TxGNN Prediction Score | 0.9929 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 14 of 14) |
| Number of DINs | 14 (marketed: 14) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for heparin: "Heparin interacts with the naturally occurring plasma protein, antithrombin III, to induce a conformational change, which markedly enhances the serine protease activity of antithrombin III, thereby inhibiting the activated coagulation factors involved in the closing sequence, particularly Xa and IIa. Small amounts of heparin inhibit Factor Xa, and larger amounts inhibit thrombin (Factor IIa)." ([DailyMed: Heparin Sodium And Dextrose (heparin sodium) prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=eede8a0c-5ae6-4166-84b3-12081405f08e), label version 2026-05-25; accessed 2026-11-19.) Based on general pharmacological knowledge, heparin enhances antithrombin-mediated inhibition of thrombin and factor Xa, which reduces clot formation.

Protein C deficiency removes a natural brake on coagulation, leaving patients prone to thrombosis. Heparin's anticoagulant action could plausibly offset this hypercoagulable state. This is consistent with its existing use in purpura fulminans, a severe manifestation of homozygous or severe protein C deficiency.

However, this link is theoretical. No trials or publications for this indication were found. Standard care (protein C concentrate, with anticoagulation as a bridge or adjunct) was not assessed in the data, so no conclusion about added benefit can be drawn. The high score is a computational prediction only.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for the top predicted indication (protein C deficiency).

For context, the second-ranked prediction (primary release disorder of platelets, score 0.9906) returned 20 publications, but they are tangential (heparin-induced thrombocytopenia, cirrhosis coagulation, cancer-associated VTE) and none evaluates heparin as a treatment for that condition. The mechanism there is arguably contradictory: heparin would be expected to worsen, not treat, a bleeding-prone platelet function defect. This second prediction is not recommended for pursuit.

## Canada Market Information

Heparin is marketed in Canada as single-ingredient injectables. Dosage form and approved indication text are not available in the compiled data.

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00453811 | HEPARIN LEO INJ 1000UNIT/ML | HEPARIN SODIUM | Marketed |
| 00727520 | HEPARIN LEO 100UNIT/ML | HEPARIN SODIUM | Marketed |
| 00828750 | HEPARIN SOD AND 0.9% SOD CHLORIDE INJ | HEPARIN (HEPARIN SODIUM); SODIUM CHLORIDE | Marketed |
| 01935941 | HEPARIN SODIUM IN 5% DEXTROSE INJECTION, 25000UNIT/500ML | CITRIC ACID; DEXTROSE; HEPARIN SODIUM; SODIUM PHOSPHATE DIBASIC | Marketed |
| 01990748 | HEPARIN SODIUM IN 0.9% SODIUM CHLORIDE INJECTION | HEPARIN SODIUM | Marketed |
| 02209713 | HEPARIN SODIUM 20000UNITS IN 5% DEXTROSE INJ | DEXTROSE; HEPARIN SODIUM | Marketed |
| 02209721 | HEPARIN SODIUM 25000UNITS IN 5% DEXTROSE INJ | DEXTROSE; HEPARIN SODIUM | Marketed |
| 02264307 | HEPARIN SODIUM INJECTION, USP | HEPARIN SODIUM | Marketed |
| 02264315 | HEPARIN SODIUM INJECTION, USP | HEPARIN SODIUM | Marketed |
| 02303086 | HEPARIN SODIUM INJECTION USP (MULTIDOSE VIAL-WITH PRESERVATIVE) | HEPARIN SODIUM | Marketed |
| 02382326 | HEPARIN SODIUM INJECTION USP | HEPARIN SODIUM | Marketed |
| 02392453 | HEPARIN SODIUM INJECTION, USP | HEPARIN SODIUM | Marketed |
| 02456958 | HEPARIN SODIUM INJECTION USP | HEPARIN SODIUM | Marketed |
| 02548488 | HEPARIN SODIUM INJECTION USP | HEPARIN SODIUM | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-heparin-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for HEPARIN SODIUM IN 0.9% SODIUM CHLORIDE INJECTION (DIN 01990748), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> HEPARIN SODIUM IN 0.9% SODIUM CHLORIDE INJECTION (2 USP Heparin Units/mL) is indicated as an anticoagulant in hemodialysis procedures.

Source: [HEPARIN SODIUM IN 0.9% SODIUM CHLORIDE INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00083882.PDF), section 1 INDICATIONS; DIN 01990748; product monograph date 2026-02-04; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-heparin-1 -->

<!-- review:begin ca-lsmpcfr-20261225-heparin-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for HEPARIN SODIUM IN 0.9% SODIUM CHLORIDE INJECTION (DIN 01990748), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> HÉPARINE SODIQUE AVEC CHLORURE DE SODIUM À 0,9 % INJECTABLE (2 unités d’héparine USP/mL) est indiqué comme anticoagulant au cours de l’hémodialyse.

Source: [HEPARIN SODIUM IN 0.9% SODIUM CHLORIDE INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00083883.PDF), section 1 INDICATIONS (French product monograph); DIN 01990748; product monograph date 2026-02-04; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-heparin-1 -->

## Safety Considerations

Package insert warnings and contraindications were not available in the compiled data. Please refer to the package insert for authoritative safety information.

- **Contraindications suggested by the knowledge graph (not label text):** liver failure, thrombocytopenia (including heparin-induced thrombocytopenia), haemophilia and other blood coagulation diseases, antithrombin III deficiency, intracranial or intracerebral haemorrhage, active peptic ulcer disease, ulcerative colitis and inflammatory bowel disease, infective endocarditis, retinal disease (including diabetic and hypertensive retinopathy), placental abruption, Glanzmann thrombasthenia and qualitative platelet defects, osteoporosis, biliary tract disease and obstructive jaundice.
- **Drug interactions:** 100 interactions were identified. Moderate-level interactions listed include acetylsalicylic acid (aspirin), several sulfonylurea and glinide antidiabetics (chlorpropamide, glimepiride, glipizide, glyburide, tolbutamide, tolazamide, acetohexamide, repaglinide, nateglinide), and the weight-loss agents fenfluramine, dexfenfluramine and sibutramine. Others (e.g., levocarnitine, mannitol, calcitriol, vitamin A, pantoprazole, mesalazine, doxycycline) have an unknown severity level.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is mechanistically plausible and aligns with heparin's existing use in purpura fulminans. However, it has no clinical trials or literature behind it (L5), and the established standard of care for protein C deficiency was not evaluated.

**To proceed, the following is needed:**
- A targeted literature and trial search on heparin in severe congenital protein C deficiency and purpura fulminans
- Comparison with standard care (protein C concentrate, warfarin or other anticoagulation)
- Mechanism of action data and Health Canada package insert warnings and contraindications
- Review of the bleeding-risk profile and the knowledge-graph contraindications in the target population

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Heparin Sodium And Dextrose (heparin sodium) prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=eede8a0c-5ae6-4166-84b3-12081405f08e) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for HEPARIN SODIUM IN 0.9% SODIUM CHLORIDE INJECTION added as a quotation | Added a sourced section | [HEPARIN SODIUM IN 0.9% SODIUM CHLORIDE INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00083882.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for HEPARIN SODIUM IN 0.9% SODIUM CHLORIDE INJECTION added as a quotation | Added a sourced section | [HEPARIN SODIUM IN 0.9% SODIUM CHLORIDE INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00083883.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

