---
layout: default
title: Insulin Detemir
parent: Model Prediction Only (L5)
nav_order: 482
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "INSULIN DETEMIR"
predicted_indications: ["autoimmune oophoritis", "opsismodysplasia", "thiamine-responsive dysfunction syndrome", "focal stiff limb syndrome", "classic stiff person syndrome", "pancreatic agenesis", "drug-induced localized lipodystrophy", "centrifugal lipodystrophy", "pressure-induced localized lipoatrophy"]
description: "Insulin Detemir: predicted new indication Autoimmune oophoritis (evidence level L5). In Canada: 1 DIN (0 marketed, 1 dormant)"
---

# Insulin Detemir
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **9** 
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

## Insulin Detemir: Autoimmune oophoritis
{: .text-alpha }

## One-Sentence Summary

Insulin detemir is a long-acting basal insulin analogue, originally used to treat diabetes mellitus and diabetic ketoacidosis.
The TxGNN model predicts it for **autoimmune oophoritis**, with **40 clinical trials** and **20 publications** compiled for this direction.
Type 1 diabetes is an established, on-label use of this drug, so this result confirms existing use rather than a new repurposing opportunity.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Autoimmune oophoritis |
| TxGNN Prediction Score | 0.9967 |
| Evidence Level | L5 |
| Canada Market Status | Approved but not marketed (approvals on record: 1) |
| Number of DINs | 1 (marketed: 0) |
| Recommended Decision | Proceed with Guardrails |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for insulin detemir: "The primary activity of insulin, including LEVEMIR, is regulation of glucose metabolism. Insulins and its analogs lower blood glucose by stimulating peripheral glucose uptake, especially by skeletal muscle and fat, and by inhibiting hepatic glucose production." ([DailyMed: Levemir (insulin detemir) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=82192527-99aa-4b53-8ce9-9173668d309c), label version 2024-10-09; accessed 2026-11-19.) Based on published reviews, insulin detemir is a soluble, long-acting human insulin analogue. A 14-carbon fatty acid (myristic acid) is attached to the molecule, which lets it bind reversibly to albumin. This gives slow absorption and a prolonged, more predictable glucose-lowering effect of up to 24 hours. It acts through the insulin receptor.

Type 1 diabetes is a disease of insulin deficiency, so basal insulin replacement is the standard of care. The original indication (diabetes mellitus) already covers this condition. The high TxGNN score is consistent with the drug's known pharmacology, but it should be read as confirmation of existing use, not as a new repurposing claim.

---

## Clinical Trial Evidence

The compiled data lists 40 trials. The most relevant ones are shown below, ordered by relevance and study design.

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00595374](https://clinicaltrials.gov/study/NCT00595374) | Phase 3 | Completed | 114 | Detemir + aspart vs NPH + aspart in adults with T1D; efficacy and safety on blood glucose control |
| [NCT00447382](https://clinicaltrials.gov/study/NCT00447382) | Phase 3 | Completed | 330 | 12-month double-blind safety and efficacy comparison of detemir from two manufacturing processes in T1D |
| [NCT00312156](https://clinicaltrials.gov/study/NCT00312156) | Phase 3 | Completed | 347 | Detemir vs NPH insulin in children and adolescents with T1D |
| [NCT00184639](https://clinicaltrials.gov/study/NCT00184639) | Phase 3 | Completed | 71 | 32-week comparison of detemir and Semilente MC insulin in patients aged 6–21 with T1D |
| [NCT00978627](https://clinicaltrials.gov/study/NCT00978627) | Phase 3 | Completed | 548 | Degludec/aspart (IDegAsp) vs detemir + aspart in T1D, with extension |
| [NCT01835431](https://clinicaltrials.gov/study/NCT01835431) | Phase 3 | Completed | 362 | Degludec/aspart vs detemir plus mealtime aspart in children and adolescents with T1D |
| [NCT00117780](https://clinicaltrials.gov/study/NCT00117780) | Phase 4 | Completed | 520 | Detemir once vs twice daily in a basal-bolus regimen in T1D |
| [NCT01542463](https://clinicaltrials.gov/study/NCT01542463) | N/A | Completed | 4,464 | Large non-interventional study of safety, glycaemic control and weight in T1D/T2D |
| [NCT00322257](https://clinicaltrials.gov/study/NCT00322257) | Phase 3 | Terminated | 596 | Inhaled vs injected mealtime insulin, both with detemir as background basal insulin; early termination limits interpretation |
| [NCT01440439](https://clinicaltrials.gov/study/NCT01440439) | Phase 4 | Unknown | 30 | Detemir vs glargine on glycaemic control during exercise in T1D |

Several other Phase 3 trials (for example NCT01709929 and NCT01831765) used detemir as a safety study subject or as a background basal insulin. The remaining trials are mostly small pharmacokinetic studies or large observational safety studies.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [36623517](https://pubmed.ncbi.nlm.nih.gov/36623517/) | 2023 | RCT | Lancet Diabetes Endocrinol | EXPECT: non-inferiority trial of degludec vs detemir, both with aspart, in pregnant women with T1D |
| [33662147](https://pubmed.ncbi.nlm.nih.gov/33662147/) | 2021 | Cochrane systematic review | Cochrane Database Syst Rev | Ultra-long-acting insulin analogues in T1D, focusing on complications and hypoglycaemia |
| [23243636](https://pubmed.ncbi.nlm.nih.gov/23243636/) | 2012 | Systematic review | Drugs Today (Barc) | Insulin analogues, including detemir, for children and adolescents with T1D |
| [21878861](https://pubmed.ncbi.nlm.nih.gov/21878861/) | 2011 | Meta-analysis | Pol Arch Med Wewn | Detemir vs NPH insulin in T1D |
| [29477399](https://pubmed.ncbi.nlm.nih.gov/29477399/) | 2018 | Network meta-analysis | Value Health | Relative efficacy and safety of basal insulin regimens in adults with T1D |
| [36763996](https://pubmed.ncbi.nlm.nih.gov/36763996/) | 2022 | Meta-analysis | Clin Ther | Degludec vs other long-acting analogues (including detemir) in T1D and T2D |
| [17326333](https://pubmed.ncbi.nlm.nih.gov/17326333/) | 2006 | Review | Vasc Health Risk Manag | Detemir has a less variable pharmacokinetic profile than NPH and can reduce hypoglycaemia risk |
| [15516157](https://pubmed.ncbi.nlm.nih.gov/15516157/) | 2004 | Review | Drugs | More predictable and consistent effect than NPH, with up to 24 hours of action |
| [20539842](https://pubmed.ncbi.nlm.nih.gov/20539842/) | 2010 | Review | Vasc Health Risk Manag | Update on detemir as a basal analogue for T1D and T2D |
| [17881328](https://pubmed.ncbi.nlm.nih.gov/17881328/) | 2007 | Pharmacology review | Endocrinol Metab Clin North Am | Molecular properties and pharmacodynamics of detemir |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02271842 | LEVEMIR PENFILL | INSULIN DETEMIR | Dormant |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-insulin_detemir-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for LEVEMIR PENFILL (DIN 02271842), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> LEVEMIR® (insulin detemir) is indicated for:
>  the treatment of type 1 diabetes mellitus in adults, adolescent and children 2 years and above;

Source: [LEVEMIR PENFILL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00062477.PDF), section 1 INDICATIONS; DIN 02271842; product monograph date 2021-08-12; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-insulin_detemir-1 -->

<!-- review:begin ca-lsmpcfr-20261225-insulin_detemir-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for LEVEMIR PENFILL (DIN 02271842), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> LEVEMIR® (insuline détémir) est indiqué pour :
> • le traitement des adultes, des adolescents et des enfants de 2 ans ou plus atteints du diabète de type 1.
> • le traitement des adultes atteints du diabète de type 2 qui ont besoin d’insuline pour maîtriser l’hyperglycémie.
> • le traitement du diabète de type 2 en association avec des antidiabétiques oraux chez les adultes dont la régulation métabolique est inadéquate lorsque les antidiabétiques oraux sont administrés seuls. Pour des raisons de sécurité, l’utilisation d’insuline en association avec une thiazolidinédione n’est pas indiquée (voir la section Mises en garde et précautions);
> • le traitement du diabète de type 2 en association avec Victoza® (liraglutide) et la metformine chez les patients adultes où la bithérapie avec Victoza® et la metformine ne maîtrise pas adéquatement la glycémie (voir la section ESSAIS CLINIQUES).

Source: [LEVEMIR PENFILL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00062714.PDF), section 1 INDICATIONS (French product monograph); DIN 02271842; product monograph date 2021-08-12; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-insulin_detemir-1 -->

## Safety Considerations

**Drug Interactions**: The interaction screening returned 100 interactions in total. The first 20 returned were mostly Moderate, with a few Minor. Examples of Moderate interactions:
- Other glucose-lowering drugs: metformin, pioglitazone, alogliptin, albiglutide
- Sympathomimetics and β-agonists: epinephrine, phenylephrine, pseudoephedrine, salbutamol, formoterol
- β-blocker: acebutolol
- Hormones and corticosteroids: ethinylestradiol, estradiol, hydrocortisone
- Others: acetazolamide, hydrochlorothiazide, doxycycline, alpelisib, ethanol

Topical corticosteroids (hydrocortisone, alclometasone) are rated Minor.

**Other Considerations**:
- Standard monitoring for hypoglycaemia and weight change applies.
- Localized lipodystrophy at injection sites is a known adverse effect of injected insulin (the model also predicted it among its lower-ranked results), although detemir is reported to carry a relatively low risk.

Please refer to the package insert for warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Proceed with Guardrails**

**Rationale:**
Several completed Phase 3 trials and multiple systematic reviews and meta-analyses support insulin detemir in type 1 diabetes. This is an existing use, so the recommendation confirms current use and does not represent a new repurposing finding.

<!-- review:begin ca-lic-20261105-insulin_detemir-1 -->

> **Review correction (2026-11-05)**: Originally stated: "Several completed Phase 3 trials and multiple systematic reviews and meta-analyses support insulin detemir in type 1 diabetes, and the drug is marketed in Canada." Removed: its description of the Canadian products did not match the Health Canada DPD data (the Health Canada Drug Product Database as of 2026-11-05). The Quick Overview and the table under Canada Market Information show the current number and status of DINs. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261105-insulin_detemir-1 -->

**To proceed, the following is needed:**
- Package insert warnings and contraindications from Health Canada (the data compiled for this report does not include them)
- Mechanism-of-action data from DrugBank
- Dosage form and approved indication text for the Canadian licence (DIN 02271842)
- Review of the other nine predictions: none has trial or literature support. Pancreatic agenesis is mechanistically plausible, so it is best treated as a research question. The rest, including autoimmune oophoritis, opsismodysplasia and stiff person syndromes, are likely TxGNN model (deep learning) artifacts or comorbidity associations and should stay on Hold.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "and the drug is marketed in Canada" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-11-19 | "Detailed mechanism-of-action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Levemir (insulin detemir) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=82192527-99aa-4b53-8ce9-9173668d309c) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for LEVEMIR PENFILL added as a quotation | Added a sourced section | [LEVEMIR PENFILL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00062477.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for LEVEMIR PENFILL added as a quotation | Added a sourced section | [LEVEMIR PENFILL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00062714.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

