---
layout: default
title: Warfarin Sodium
parent: Model Prediction Only (L5)
nav_order: 1174
evidence_level: L5
indication_count: 7
drugbank_id: DB00682
monitor_inn: "Warfarin"
predicted_indications: ["heparin cofactor 2 deficiency", "factor 5 excess with spontaneous thrombosis", "antithrombin deficiency type 2", "thrombophilia", "rheumatoid arthritis", "breast fibrocystic disease", "benign mammary dysplasia"]
last_modified_at: 2026-12-22
description: "Warfarin Sodium: predicted new indication Heparin cofactor 2 deficiency (evidence level L5). In Canada: 16 DINs (16 marketed)"
---

# Warfarin Sodium
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **7** 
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

## Warfarin Sodium: Heparin cofactor 2 deficiency
{: .text-alpha }

## One-Sentence Summary

Warfarin sodium is an oral vitamin K antagonist anticoagulant that reduces the production of vitamin K-dependent clotting factors.
The TxGNN model predicts it may be useful for **heparin cofactor 2 deficiency**.
Support is limited to **3 case or family reports** and **no registered clinical trials**.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Heparin cofactor 2 deficiency |
| TxGNN Prediction Score | 0.9987 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 16 of 16) |
| Number of DINs | 16 (marketed: 16) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for warfarin sodium: "Warfarin acts by inhibiting the synthesis of vitamin K-dependent clotting factors, which include Factors II, VII, IX, and X, and the anticoagulant proteins C and S. Vitamin K is an essential cofactor for the post ribosomal synthesis of the vitamin K-dependent clotting factors. Vitamin K promotes the biosynthesis of γ-carboxyglutamic acid residues in the proteins that are essential for biological activity." ([DailyMed: Jantoven (warfarin sodium) prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=19a69a72-ac5d-45d5-a94d-a5aaecbe4730), label version 2026-10-28; accessed 2026-12-21.) Based on general pharmacology, warfarin inhibits vitamin K-dependent synthesis of clotting factors II, VII, IX and X, and of proteins C and S. This lowers thrombin generation.

Heparin cofactor II is a natural inhibitor of thrombin. When it is deficient, thrombin is cleared less effectively and the risk of thrombosis rises. Long-term vitamin K antagonist therapy is therefore biologically plausible for preventing recurrent clots in these patients.

The supporting reports are in Japanese and describe individual patients or single families. They show that patients with this deficiency were treated with warfarin, but they cannot show how well it works compared with other approaches. No controlled data are available.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [2033902](https://pubmed.ncbi.nlm.nih.gov/2033902/) | 1991 | Case report | Nihon Kyobu Shikkan Gakkai zasshi | A 48-year-old woman with congenital antithrombin II (heparin cofactor II) deficiency and repeated venous thrombosis and pulmonary infarction had been on warfarin for 7 years. Warfarin was stopped on admission and low-dose heparin was given instead. |
| [2214444](https://pubmed.ncbi.nlm.nih.gov/2214444/) | 1990 | Case report | Kyobu geka | A 14-year-old girl with familial heparin cofactor II deficiency had a large right ventricular thrombus that was initially mistaken for a myxoma and was surgically removed. |
| [11570053](https://pubmed.ncbi.nlm.nih.gov/11570053/) | 2001 | Case report (family) | Journal of UOEH | A family with multiple thromboses, including an infant death. One child was started on warfarin at age 2 and still had a further deep vein thrombosis at age 7. |

## Canada Market Information

Approved indication text is not recorded in the local data. Five of the listed single-ingredient authorizations are shown below.

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02242680 | TARO-WARFARIN | WARFARIN SODIUM | Marketed |
| 02242681 | TARO-WARFARIN | WARFARIN SODIUM | Marketed |
| 02242682 | TARO-WARFARIN | WARFARIN SODIUM | Marketed |
| 02242683 | TARO-WARFARIN | WARFARIN SODIUM | Marketed |
| 02242684 | TARO-WARFARIN | WARFARIN SODIUM | Marketed |
| 02242685 | TARO-WARFARIN | WARFARIN SODIUM | Marketed |
| 02242686 | TARO-WARFARIN | WARFARIN SODIUM | Marketed |
| 02242687 | TARO-WARFARIN | WARFARIN SODIUM | Marketed |
| 02242697 | TARO-WARFARIN | WARFARIN SODIUM | Marketed |
| 02242924 | APO-WARFARIN | WARFARIN SODIUM | Marketed |
| 02242925 | APO-WARFARIN | WARFARIN SODIUM | Marketed |
| 02242926 | APO-WARFARIN | WARFARIN SODIUM | Marketed |
| 02242927 | APO-WARFARIN | WARFARIN SODIUM | Marketed |
| 02242928 | APO-WARFARIN | WARFARIN SODIUM | Marketed |
| 02242929 | APO-WARFARIN | WARFARIN SODIUM | Marketed |
| 02245618 | APO-WARFARIN | WARFARIN SODIUM | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

## Safety Considerations

Please refer to the package insert for safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The mechanism is plausible and warfarin is already marketed in Canada. However, the only support for heparin cofactor 2 deficiency is three small case or family reports. One of them describes a child who developed a new thrombosis while on warfarin. There are no trials and no controlled data. The package insert warnings and contraindications have not been reviewed.

**To proceed, the following is needed:**
- Review of the Health Canada package insert warnings and contraindications
- Detailed mechanism of action data
- Registries, cohort studies or controlled studies of long-term anticoagulation in heparin cofactor II deficiency
- A comparison of warfarin with other anticoagulants in this population
- A monitoring plan covering INR, bleeding risk, interacting drugs and pregnancy

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Jantoven (warfarin sodium) prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=19a69a72-ac5d-45d5-a94d-a5aaecbe4730) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

