---
layout: default
title: Heparin Sodium
parent: Model Prediction Only (L5)
nav_order: 526
evidence_level: L5
indication_count: 2
drugbank_id: DB01109
monitor_inn: "Heparin"
predicted_indications: ["thrombophilia due to protein C deficiency, autosomal recessive", "primary release disorder of platelets"]
last_modified_at: 2026-12-22
description: "Heparin Sodium: predicted new indication Thrombophilia due to protein C deficiency, autosomal recessive (evidence level L5). In Canada: 14 DINs (14 marketed)"
---

# Heparin Sodium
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

## Heparin Sodium: Thrombophilia due to protein C deficiency, autosomal recessive
{: .text-alpha }

## One-Sentence Summary

Heparin sodium is an injectable anticoagulant that enhances antithrombin activity and is marketed in Canada.
The TxGNN model predicts it may be relevant to **thrombophilia due to protein C deficiency, autosomal recessive**, but **no clinical trials** and **no publications** directly studying this disease were compiled, so the prediction rests on the model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Thrombophilia due to protein C deficiency, autosomal recessive |
| TxGNN Prediction Score | 0.9929 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 14 of 14) |
| Number of DINs | 14 (marketed: 14) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for heparin sodium: "Heparin interacts with the naturally occurring plasma protein, antithrombin III, to induce a conformational change, which markedly enhances the serine protease activity of antithrombin III, thereby inhibiting the activated coagulation factors involved in the closing sequence, particularly Xa and IIa. Small amounts of heparin inhibit Factor Xa, and larger amounts inhibit thrombin (Factor IIa)." ([DailyMed: Heparin Sodium And Dextrose (heparin sodium) prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=eede8a0c-5ae6-4166-84b3-12081405f08e), label version 2026-11-24; accessed 2026-12-21.) Heparin is generally known to potentiate antithrombin and thereby inhibit thrombin and factor Xa.

In principle, this could counteract the hypercoagulable state caused by loss of protein C anticoagulant activity. However, the score is a computational prediction only. No data were found on heparin in severe congenital protein C deficiency (for example purpura fulminans or warfarin-induced skin necrosis). Standard management of this condition, such as protein C concentrate and careful anticoagulant bridging, cannot be compared with heparin using the available data. The mechanistic link is therefore plausible but unproven.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for this indication.

## Canada Market Information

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

Fourteen licences are recorded in total (10 single-ingredient, 4 combination products); only the first five single-ingredient products are shown here.

## Safety Considerations

Please refer to the package insert for safety information. Note that heparin carries a known risk of bleeding and of heparin-induced thrombocytopenia, which is relevant to any new use.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is high, but no clinical trial or publication directly studies heparin in this disease, so the evidence level is L5. Safety information from the package insert has not yet been reviewed.

**To proceed, the following is needed:**
- Review of Health Canada package insert warnings and contraindications
- Mechanism-of-action data from DrugBank
- A targeted literature search on heparin use in severe congenital protein C deficiency, compared with protein C concentrate and standard anticoagulant bridging
- Clinical expert input on whether a prospective study is feasible in this rare condition

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism-of-action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Heparin Sodium And Dextrose (heparin sodium) prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=eede8a0c-5ae6-4166-84b3-12081405f08e) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

