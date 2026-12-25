---
layout: default
title: Insulin Degludec
parent: Model Prediction Only (L5)
nav_order: 481
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
monitor_inn: "INSULIN DEGLUDEC"
predicted_indications: ["autoimmune oophoritis", "opsismodysplasia", "thiamine-responsive dysfunction syndrome", "focal stiff limb syndrome", "classic stiff person syndrome"]
description: "Insulin Degludec: predicted new indication Autoimmune oophoritis (evidence level L5). In Canada: 4 DINs (3 marketed)"
---

# Insulin Degludec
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

## Insulin Degludec: Autoimmune oophoritis
{: .text-alpha }

## One-Sentence Summary

Insulin degludec is an ultra-long-acting basal insulin analogue, originally used to treat diabetes mellitus and diabetic ketoacidosis.
The TxGNN model predicts it may be effective for **autoimmune oophoritis**, with **40 clinical trials** and **19 publications** currently supporting this direction.
Note that type 1 diabetes falls within the drug's existing diabetes indication, so this prediction mainly confirms known use rather than opening a truly new therapeutic area.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Autoimmune oophoritis |
| TxGNN Prediction Score | 0.9923 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 3 of 4; cancelled: 1) |
| Number of DINs | 4 (marketed: 3) |
| Recommended Decision | Proceed with Guardrails |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for insulin degludec: "The primary activity of insulin, including TRESIBA, is regulation of glucose metabolism. Insulin and its analogs lower blood glucose by stimulating peripheral glucose uptake, especially by skeletal muscle and fat, and by inhibiting hepatic glucose production." ([DailyMed: Tresiba (insulin degludec) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e8ccd2f4-6ba9-4839-87f8-4742dc9b1c17), label version 2024-02-22; accessed 2026-11-19.) Based on known pharmacology, insulin degludec is a basal insulin analogue that binds the insulin receptor and replaces the insulin that people with type 1 diabetes can no longer produce. Published reviews describe it as having a long half-life (about 25 hours) and a duration of action beyond 42 hours, giving a flat and stable glucose-lowering profile.

Type 1 diabetes is a form of diabetes mellitus, so the prediction lines up with the drug's established use. The high TxGNN score is consistent with this. It should be read as confirmation of an existing indication, not as true repurposing.

Five other predicted conditions (autoimmune oophoritis, opsismodysplasia, thiamine-responsive dysfunction syndrome, focal stiff limb syndrome, classic stiff person syndrome) have no clinical trials or literature. They rest on computational prediction alone, and several are likely driven by comorbid diabetes rather than a true treatment effect. They are not recommended for further evaluation at this point (Hold).

---

## Clinical Trial Evidence

Forty trials are linked to this prediction. The table lists the most relevant ones, prioritising direct degludec studies and completed Phase 3 trials.

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT02034513](https://clinicaltrials.gov/study/NCT02034513) | Phase 3 | Completed | 501 | SWITCH 1: double-blind crossover comparing the safety and efficacy of degludec vs glargine, both with insulin aspart, in type 1 diabetes |
| [NCT02500706](https://clinicaltrials.gov/study/NCT02500706) | Phase 3 | Completed | 1108 | Faster-acting insulin aspart vs NovoRapid, both with degludec, in adults with type 1 diabetes |
| [NCT02670915](https://clinicaltrials.gov/study/NCT02670915) | Phase 3 | Completed | 834 | Faster-acting insulin aspart vs NovoRapid, both with degludec, in children and adolescents with type 1 diabetes |
| [NCT05463744](https://clinicaltrials.gov/study/NCT05463744) | Phase 3 | Completed | 692 | Weekly basal insulin efsitora alfa compared with degludec in type 1 diabetes on multiple daily injections |
| [NCT00978627](https://clinicaltrials.gov/study/NCT00978627) | Phase 3 | Completed | 548 | BOOST T1: degludec/aspart (IDegAsp) once daily plus aspart vs detemir plus aspart in type 1 diabetes |
| [NCT01835431](https://clinicaltrials.gov/study/NCT01835431) | Phase 3 | Completed | 362 | IDegAsp once daily plus aspart vs detemir plus aspart in children and adolescents with type 1 diabetes |
| [NCT01569841](https://clinicaltrials.gov/study/NCT01569841) | Phase 3 | Completed | 24 | Degludec vs glargine on glycaemic control using continuous glucose monitoring in type 1 diabetes |
| [NCT04075513](https://clinicaltrials.gov/study/NCT04075513) | Phase 4 | Completed | 343 | 12-week comparison of Toujeo and Tresiba (degludec) on time in range and variability by continuous glucose monitoring |
| [NCT03838783](https://clinicaltrials.gov/study/NCT03838783) | Phase 4 | Unknown | 30 | Degludec with insulin pump therapy in avidly exercising people with type 1 diabetes |
| [NCT00612040](https://clinicaltrials.gov/study/NCT00612040) | Phase 2 | Completed | 178 | Two degludec formulations vs glargine, all with insulin aspart, in a 16-week basal/bolus regimen in type 1 diabetes |

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [36623517](https://pubmed.ncbi.nlm.nih.gov/36623517/) | 2023 | RCT | Lancet Diabetes Endocrinol | EXPECT: degludec vs detemir, both with aspart, in pregnant women with type 1 diabetes (non-inferiority) |
| [39270686](https://pubmed.ncbi.nlm.nih.gov/39270686/) | 2024 | RCT | Lancet | QWINT-5: once-weekly efsitora vs once-daily degludec in adults with type 1 diabetes |
| [37863084](https://pubmed.ncbi.nlm.nih.gov/37863084/) | 2023 | RCT | Lancet | ONWARDS 6: once-weekly icodec vs once-daily degludec in type 1 diabetes |
| [36763996](https://pubmed.ncbi.nlm.nih.gov/36763996/) | 2022 | Meta-analysis | Clin Ther | Efficacy and tolerability of degludec vs other long-acting basal analogues in type 1 and type 2 diabetes |
| [33662147](https://pubmed.ncbi.nlm.nih.gov/33662147/) | 2021 | Systematic review | Cochrane Database Syst Rev | (Ultra-)long-acting insulin analogues for people with type 1 diabetes |
| [29477399](https://pubmed.ncbi.nlm.nih.gov/29477399/) | 2018 | Network meta-analysis | Value Health | Relative efficacy and safety of basal insulin regimens in adults with type 1 diabetes |
| [40903851](https://pubmed.ncbi.nlm.nih.gov/40903851/) | 2025 | Randomised trial (classified as cohort) | Diabetes Obes Metab | Early degludec added to intravenous insulin infusion vs infusion alone in diabetic ketoacidosis |
| [35147781](https://pubmed.ncbi.nlm.nih.gov/35147781/) | 2022 | Real-world study | Acta Diabetol | Pregnancy outcomes in women with type 1 diabetes using degludec vs other long-acting analogues |
| [25963320](https://pubmed.ncbi.nlm.nih.gov/25963320/) | 2015 | Review | Diabetes Res Clin Pract | Clinical use of degludec: long half-life, flat profile, lower hypoglycaemia concerns |
| [23620200](https://pubmed.ncbi.nlm.nih.gov/23620200/) | 2013 | Review | Drugs | Review of degludec and degludec/aspart in diabetes management |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02467860 | TRESIBA | INSULIN DEGLUDEC | Marketed |
| 02467879 | TRESIBA | INSULIN DEGLUDEC | Marketed |
| 02467887 | TRESIBA | INSULIN DEGLUDEC | Marketed |
| 02474875 | XULTOPHY | INSULIN DEGLUDEC; LIRAGLUTIDE | Cancelled post market |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-insulin_degludec-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for TRESIBA (DIN 02467860), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> TRESIBA® is indicated for once-daily treatment of adults with diabetes mellitus to improve glycemic control.

Source: [TRESIBA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00068133.PDF), section 1 INDICATIONS; DIN 02467860; product monograph date 2022-10-27; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-insulin_degludec-1 -->

<!-- review:begin ca-lsmpcfr-20261225-insulin_degludec-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for TRESIBA (DIN 02467860), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Tresiba® est indiqué dans le traitement en une seule prise quotidienne des adultes atteints de diabète sucré afin d’améliorer la maîtrise de la glycémie.

Source: [TRESIBA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00068706.PDF), section 1 INDICATIONS (French product monograph); DIN 02467860; product monograph date 2022-10-27; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-insulin_degludec-1 -->

## Safety Considerations

- **Drug Interactions**: The interaction screen returned 100 interacting drugs, mostly of Moderate or Minor severity. Examples of moderate interactions:
  - Glucose-lowering agents (metformin, pioglitazone, alogliptin, albiglutide), which may add to the glucose-lowering effect
  - Sympathomimetics and bronchodilators (epinephrine, phenylephrine, pseudoephedrine, salbutamol, formoterol)
  - Beta-blockers (acebutolol)
  - Hormones and corticosteroids (hydrocortisone, estradiol, levonorgestrel, norethisterone)
  - Others (hydrochlorothiazide, doxycycline, ethanol, alpelisib)
- Topical corticosteroids (hydrocortisone topical, alclometasone topical) were rated Minor.

Please refer to the package insert for warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Proceed with Guardrails**

**Rationale:**
Several completed Phase 3 trials, plus randomised trials, meta-analyses and a Cochrane review, support degludec in type 1 diabetes. This is an extension of an existing indication and not a new use. Package insert safety data and mechanism data are still missing.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Approved indication text, dosage forms and manufacturers for the four Canadian DINs
- Mechanism of action data from DrugBank
- A safety monitoring plan, especially for hypoglycaemia, and attention to the interacting drugs listed above
- For the five other predicted conditions: no action unless supporting clinical or mechanistic evidence emerges

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Tresiba (insulin degludec) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e8ccd2f4-6ba9-4839-87f8-4742dc9b1c17) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for TRESIBA added as a quotation | Added a sourced section | [TRESIBA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00068133.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for TRESIBA added as a quotation | Added a sourced section | [TRESIBA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00068706.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

