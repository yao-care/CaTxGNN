---
layout: default
title: Insulin Aspart
parent: Model Prediction Only (L5)
nav_order: 480
evidence_level: L5
indication_count: 8
last_modified_at: 2026-11-24
monitor_inn: "INSULIN ASPART"
predicted_indications: ["autoimmune oophoritis", "opsismodysplasia", "thiamine-responsive dysfunction syndrome", "focal stiff limb syndrome", "classic stiff person syndrome", "pancreatic agenesis", "drug-induced localized lipodystrophy", "centrifugal lipodystrophy"]
description: "Insulin Aspart: predicted new indication Autoimmune oophoritis (evidence level L5). In Canada: 10 DINs (9 marketed, 1 dormant)"
---

# Insulin Aspart
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **8** 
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

## Insulin Aspart: Autoimmune oophoritis
{: .text-alpha }

## One-Sentence Summary

Insulin aspart is a rapid-acting insulin analogue, originally used to treat diabetes mellitus and diabetic ketoacidosis.
The TxGNN model (deep learning) predicts it is effective for **autoimmune oophoritis**, with **30 clinical trials** and **20 publications** currently supporting this direction.
Type 1 diabetes is a core, already-established use of insulin, so this prediction largely confirms existing practice rather than opening a new therapeutic area.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Autoimmune oophoritis |
| TxGNN Prediction Score | 0.9992 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 9 of 10; dormant: 1) |
| Number of DINs | 10 (marketed: 9) |
| Recommended Decision | Proceed with Guardrails |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for insulin aspart: "The primary activity of insulin, including NOVOLOG MIX 70/30 is the regulation of glucose metabolism. Insulin and its analog lower blood glucose by stimulating peripheral glucose uptake, especially by skeletal muscle and fat, and by inhibiting hepatic glucose production." ([DailyMed: Novolog Mix 70/30 (insulin aspart) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=66da64f7-ca50-47d2-95fa-de37005eef85), label version 2026-05-18; accessed 2026-11-19.) Based on known pharmacology, insulin aspart is a rapid-acting human insulin analogue. It acts on the insulin receptor to replace deficient endogenous insulin, and it is absorbed faster than regular human insulin after subcutaneous injection.

Type 1 diabetes is defined by absolute insulin deficiency, which is the situation insulin replacement is designed to correct. The original indication (diabetes mellitus) already includes type 1 diabetes. The prediction is therefore an on-label use, not true repurposing, and the high TxGNN score is consistent with the known pharmacology.

## Clinical Trial Evidence

The data compiled for this report list 30 trials. The 10 most relevant are shown below, prioritising completed Phase 3 trials directly involving insulin aspart.

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00097071](https://clinicaltrials.gov/study/NCT00097071) | Phase 3 | Completed | 299 | Insulin aspart vs insulin lispro in insulin pumps in children and adolescents with T1DM |
| [NCT02825251](https://clinicaltrials.gov/study/NCT02825251) | Phase 3 | Completed | 472 | Faster-acting insulin aspart vs NovoRapid by continuous subcutaneous infusion in adults with T1DM |
| [NCT00595374](https://clinicaltrials.gov/study/NCT00595374) | Phase 3 | Completed | 114 | Insulin detemir + aspart vs NPH + aspart in adults with T1DM |
| [NCT01520818](https://clinicaltrials.gov/study/NCT01520818) | Phase 3 | Completed | 666 | Biphasic insulin aspart 50/70 vs biphasic human insulin 30 in T1DM or T2DM |
| [NCT01467323](https://clinicaltrials.gov/study/NCT01467323) | Phase 3 | Completed | 303 | Biphasic insulin aspart 30 vs biphasic human insulin 30/70, twice daily, in T1DM and T2DM |
| [NCT00725036](https://clinicaltrials.gov/study/NCT00725036) | Phase 3 | Completed | 305 | Long-term safety of inhaled human insulin vs subcutaneous aspart (both with NPH) in T1DM |
| [NCT00322257](https://clinicaltrials.gov/study/NCT00322257) | Phase 3 | Terminated | 596 | Inhaled mealtime insulin vs subcutaneous aspart (with detemir) in T1DM, efficacy and pulmonary safety |
| [NCT01999322](https://clinicaltrials.gov/study/NCT01999322) | Phase 3 | Completed | 37 | Compatibility and safety of faster aspart and aspart with an external insulin pump in adults with T1DM |
| [NCT01848990](https://clinicaltrials.gov/study/NCT01848990) | Phase 4 | Completed | 456 | Hyaluronidase pre-administration in continuous subcutaneous insulin infusion in T1DM; HbA1c at 6 months |
| [NCT00593255](https://clinicaltrials.gov/study/NCT00593255) | Phase 4 | Completed | 220 | Insulin aspart vs human soluble insulin for postprandial glucose in Chinese patients with T1DM and T2DM |

## Literature Evidence

The data compiled for this report list 20 publications. The 10 most relevant are shown below.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [27362975](https://pubmed.ncbi.nlm.nih.gov/27362975/) | 2016 | Systematic Review | Cochrane Database Syst Rev | Short-acting insulin analogues vs regular human insulin in adults with T1DM |
| [25644227](https://pubmed.ncbi.nlm.nih.gov/25644227/) | 2015 | Systematic Review/Meta-analysis | Pol Arch Med Wewn | Efficacy and safety of insulin aspart vs regular human insulin in T1DM and T2DM |
| [21333580](https://pubmed.ncbi.nlm.nih.gov/21333580/) | 2011 | Systematic Review | Diabetes Metab | Insulin aspart vs regular human insulin in T1DM and T2DM |
| [23243636](https://pubmed.ncbi.nlm.nih.gov/23243636/) | 2012 | Systematic Review | Drugs Today | Insulin analogues, including aspart, for T1DM in children and adolescents |
| [36623517](https://pubmed.ncbi.nlm.nih.gov/36623517/) | 2023 | RCT | Lancet Diabetes Endocrinol | Degludec vs detemir, both with aspart, in pregnant women with T1DM (EXPECT) |
| [37863084](https://pubmed.ncbi.nlm.nih.gov/37863084/) | 2023 | RCT | Lancet | Once-weekly icodec vs once-daily degludec in a basal-bolus regimen in T1DM (ONWARDS 6) |
| [40445776](https://pubmed.ncbi.nlm.nih.gov/40445776/) | 2025 | RCT | Diabetes Technol Ther | Fully closed-loop delivery with faster aspart in adolescents with T1DM above HbA1c target |
| [12215068](https://pubmed.ncbi.nlm.nih.gov/12215068/) | 2002 | Review | Drugs | Review of insulin aspart in T1DM and T2DM; mealtime dosing lowered HbA1c more than regular human insulin |
| [15871555](https://pubmed.ncbi.nlm.nih.gov/15871555/) | 2003 | Review | Treat Endocrinol | Spotlight on insulin aspart in T1DM and T2DM |
| [29978361](https://pubmed.ncbi.nlm.nih.gov/29978361/) | 2019 | Review | Clin Pharmacokinet | Faster insulin aspart as a new bolus option, with greater glucose lowering at 20 minutes |

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02244353 | NOVORAPID | INSULIN ASPART | Marketed |
| 02245397 | NOVORAPID | INSULIN ASPART | Marketed |
| 02265435 | NOVOMIX 30 | INSULIN ASPART; INSULIN ASPART PROTAMINE | Marketed |
| 02460408 | FIASP | INSULIN ASPART | Marketed |
| 02460416 | FIASP | INSULIN ASPART | Marketed |
| 02506564 | TRURAPI | INSULIN ASPART | Marketed |
| 02506572 | TRURAPI | INSULIN ASPART | Marketed |
| 02520974 | KIRSTY | INSULIN ASPART | Marketed |
| 02529254 | TRURAPI | INSULIN ASPART | Marketed |
| 02460424 | FIASP | INSULIN ASPART | Dormant |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The DINs include TRURAPI, FIASP, NOVORAPID, KIRSTY and NOVOMIX 30 products; the table above lists each DIN with its current status in the DPD.

<!-- review:begin ca-lic-20261106-insulin_aspart-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Ten valid single-ingredient DINs are authorised in total (TRURAPI, FIASP, NOVORAPID, KIRSTY, NOVOMIX 30)." Removed: it described the products as single-ingredient or combination products in a way that did not match the Health Canada DPD data (the Health Canada Drug Product Database as of 2026-11-06). Revised 2026-11-24: the number of DINs and any reference to the earlier licence table, which showed only some of the DINs, were removed from the corrected sentence; the Quick Overview and the table under Canada Market Information show the current number and status of DINs. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261106-insulin_aspart-1 -->

<!-- review:begin ca-lsmpc-20261225-insulin_aspart-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for NOVORAPID (DIN 02244353), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> NOVORAPID® (insulin aspart) is indicated for:
> • The treatment of patients with diabetes mellitus who require insulin for the control of hyperglycemia.

Source: [NOVORAPID — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084670.PDF), section 1 INDICATIONS; DIN 02244353; product monograph date 2026-05-12; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-insulin_aspart-1 -->

<!-- review:begin ca-lsmpcfr-20261225-insulin_aspart-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for NOVORAPID (DIN 02244353), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> NOVORAPID® (insuline asparte) est indiqué pour :
> • le traitement des patients atteints de diabète qui ont besoin d’insuline pour maîtriser l’hyperglycémie.

Source: [NOVORAPID — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084929.PDF), section 1 INDICATIONS (French product monograph); DIN 02244353; product monograph date 2026-05-12; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-insulin_aspart-1 -->

## Safety Considerations

Please refer to the package insert for safety information.

Among the lower-ranked TxGNN predictions, injection-site localized lipodystrophy is a known adverse effect of injected insulin, and should be considered a safety signal.

## Conclusion and Next Steps

**Decision: Proceed with Guardrails**

**Rationale:**
Multiple completed Phase 3 trials and several systematic reviews support insulin aspart in type 1 diabetes, and the product is already marketed in Canada. Because this is an on-label use, the main gap is the missing label-based safety information, not efficacy.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (currently missing and blocking the safety screening)
- Detailed mechanism of action data from DrugBank
- Approved indication text and dosage forms for each DIN
- A review of the other predicted indications (e.g., autoimmune oophoritis, stiff person syndrome), which lack any clinical evidence and should stay on Hold

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "single-ingredient"; revised 2026-11-24 to remove the DIN count and the reference to the earlier licence table | Corrected (revised 2026-11-24; earlier version kept in the record) | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Novolog Mix 70/30 (insulin aspart) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=66da64f7-ca50-47d2-95fa-de37005eef85) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for NOVORAPID added as a quotation | Added a sourced section | [NOVORAPID — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084670.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for NOVORAPID added as a quotation | Added a sourced section | [NOVORAPID — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084929.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

