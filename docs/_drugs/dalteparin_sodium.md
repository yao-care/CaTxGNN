---
layout: default
title: Dalteparin Sodium
parent: Model Prediction Only (L5)
nav_order: 280
evidence_level: L5
indication_count: 5
drugbank_id: DB06779
monitor_inn: "Dalteparin"
predicted_indications: ["thrombophilia due to protein C deficiency, autosomal recessive", "primary release disorder of platelets", "pseudo-von Willebrand disease", "atypical hemolytic-uremic syndrome with thrombomodulin anomaly", "neuropathy, painful"]
last_modified_at: 2026-12-22
description: "Dalteparin Sodium: predicted new indication Thrombophilia due to protein C deficiency, autosomal recessive (evidence level L5). In Canada: 10 DINs (10 marketed)"
---

# Dalteparin Sodium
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

## Dalteparin Sodium: Thrombophilia due to protein C deficiency, autosomal recessive
{: .text-alpha }

## One-Sentence Summary

Dalteparin sodium is a low-molecular-weight heparin anticoagulant. The TxGNN model predicts it may be relevant to **thrombophilia due to protein C deficiency, autosomal recessive**, but the data compiled for this report contain **no clinical trials and no publications** for this disease, so the prediction rests on the model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Thrombophilia due to protein C deficiency, autosomal recessive |
| TxGNN Prediction Score | 0.9988 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 10 of 10) |
| Number of DINs | 10 (marketed: 10) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for dalteparin sodium: "Dalteparin is a low molecular weight heparin with antithrombotic properties. It acts by enhancing the inhibition of Factor Xa and thrombin by antithrombin. In humans, dalteparin potentiates preferentially the inhibition of coagulation Factor Xa, while only slightly affecting the activated partial thromboplastin time (APTT)." ([DailyMed: Fragmin (dalteparin sodium) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=23527b8b-9b28-4e6d-9751-33b143975ac7), label version 2026-12-08; accessed 2026-12-21.) Dalteparin is a low-molecular-weight heparin, a class known to potentiate antithrombin and inhibit factor Xa.

Protein C deficiency removes a natural brake on blood clotting, leaving the body prone to excess clot formation. An anticoagulant that dampens coagulation through a different route (antithrombin and factor Xa) is biologically plausible for this kind of hypercoagulable state.

This remains a hypothesis only. No study in the data addresses this indication, and dosing and safety in severe congenital deficiency (for example, neonatal purpura fulminans) are not covered. The high score (0.9988) is a model output and should not be read as evidence of benefit.

## Clinical Trial Evidence

Currently no related clinical trials registered for this disease.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

Indication text, dosage form and manufacturer are not recorded in the local data for these licences.

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02132621 | FRAGMIN | DALTEPARIN SODIUM | Marketed |
| 02132648 | FRAGMIN | DALTEPARIN SODIUM | Marketed |
| 02231171 | FRAGMIN | DALTEPARIN SODIUM | Marketed |
| 02352648 | FRAGMIN | DALTEPARIN SODIUM | Marketed |
| 02352656 | FRAGMIN | DALTEPARIN SODIUM | Marketed |
| 02352664 | FRAGMIN | DALTEPARIN SODIUM | Marketed |
| 02352672 | FRAGMIN | DALTEPARIN SODIUM | Marketed |
| 02352680 | FRAGMIN | DALTEPARIN SODIUM | Marketed |
| 02430789 | FRAGMIN | DALTEPARIN SODIUM | Marketed |
| 02494582 | FRAGMIN | DALTEPARIN SODIUM | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

## Safety Considerations

Please refer to the package insert for safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The only support for this prediction is the model score. There are no trials or publications for this disease, the mechanism is plausible but untested, and safety in congenital protein C deficiency has not been addressed.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from Health Canada
- Mechanism of action data (e.g., from DrugBank)
- A literature review for case reports or small series on low-molecular-weight heparin in congenital protein C deficiency
- Dosing and safety assessment for severe congenital deficiency, including neonatal presentations
- Preclinical or case-level support before any clinical study is considered

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism-of-action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Fragmin (dalteparin sodium) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=23527b8b-9b28-4e6d-9751-33b143975ac7) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

