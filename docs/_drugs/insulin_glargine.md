---
layout: default
title: Insulin Glargine
parent: Model Prediction Only (L5)
nav_order: 483
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "INSULIN GLARGINE"
predicted_indications: ["autoimmune oophoritis", "thiamine-responsive dysfunction syndrome", "focal stiff limb syndrome", "classic stiff person syndrome", "opsismodysplasia", "pancreatic agenesis", "drug-induced localized lipodystrophy", "centrifugal lipodystrophy", "pressure-induced localized lipoatrophy", "idiopathic localized lipodystrophy"]
description: "Insulin Glargine: predicted new indication Autoimmune oophoritis (evidence level L5). In Canada: 9 DINs (9 marketed)"
---

# Insulin Glargine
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

## Insulin Glargine: Autoimmune oophoritis
{: .text-alpha }

## One-Sentence Summary

Insulin glargine is a long-acting basal insulin originally used to treat type 1 and type 2 diabetes mellitus.
The TxGNN model predicts it may be effective for **autoimmune oophoritis**, but there are currently **0 clinical trials** and **0 publications** supporting this prediction.
It is a model-only prediction, and the likely link is a comorbidity association rather than a therapeutic effect.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Autoimmune oophoritis |
| TxGNN Prediction Score | 0.9988 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 9 of 9) |
| Number of DINs | 9 (marketed: 9) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for insulin glargine: "The primary activity of insulin, including insulin glargine products, is regulation of glucose metabolism. Insulin and its analogs lower blood glucose by stimulating peripheral glucose uptake, especially by skeletal muscle and fat, and by inhibiting hepatic glucose production." ([DailyMed: Langlara (insulin glargine-aldy) prescribing information, Lanexa Biologics, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5328761e-59d3-ca7a-e063-6394a90ae810), label version 2026-10-15; accessed 2026-11-19.) Based on known information, insulin glargine is a basal insulin analogue whose efficacy in diabetes mellitus is well established as glucose-lowering replacement therapy.

The prediction for autoimmune oophoritis is most likely explained by disease co-occurrence. Autoimmune oophoritis often appears within autoimmune polyendocrine syndromes, which can include insulin-requiring diabetes. In that setting, insulin glargine would treat the co-existing diabetes, not the ovarian autoimmune process itself. This link is plausible but unvalidated.

Other high-scoring predictions follow a similar pattern: the scores come from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence of a therapeutic mechanism:
- **Thiamine-responsive dysfunction syndrome, focal stiff limb syndrome and classic stiff person syndrome**: insulin would manage the accompanying diabetes only.
- **Pancreatic agenesis**: insulin replacement is mechanistically coherent, but it is the same replacement role as the existing diabetes indication, not a new use. Of the 10 predictions, this is the only one with any retrieved literature, and that literature is indirect.
- **Opsismodysplasia**: a speculative connection through SHIP2 and insulin/PI3K signalling, with no data showing benefit.
- **Localized lipodystrophies** (drug-induced, centrifugal, pressure-induced, idiopathic): insulin injection is itself a known cause of injection-site lipodystrophy, so these predictions may reflect an adverse-effect association and the drug could worsen the condition.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available for autoimmune oophoritis.

For reference, the only literature retrieved across the 10 predictions was for pancreatic agenesis (rank 6). It is indirect and does not demonstrate efficacy:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [12150359](https://pubmed.ncbi.nlm.nih.gov/12150359/) | 2002 | Review | J Am Pharm Assoc | Review of insulin therapy in type 2 diabetes and practical aspects of starting it |
| [19322513](https://pubmed.ncbi.nlm.nih.gov/19322513/) | 2009 | Review | Acta Diabetol | Secondary diabetes associated with endocrine diseases such as acromegaly and Cushing syndrome |
| [32871938](https://pubmed.ncbi.nlm.nih.gov/32871938/) | 2020 | Case report | Medicine | MODY5 case treated with a GLP-1 receptor agonist |
| [25818213](https://pubmed.ncbi.nlm.nih.gov/25818213/) | 2015 | Veterinary cohort | J Vet Intern Med | Pancreatic enzymes and ultrasound findings in diabetic cats |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02245689 | LANTUS | INSULIN GLARGINE | Marketed |
| 02251930 | LANTUS | INSULIN GLARGINE | Marketed |
| 02294338 | LANTUS | INSULIN GLARGINE | Marketed |
| 02441829 | TOUJEO SOLOSTAR | INSULIN GLARGINE | Marketed |
| 02444844 | BASAGLAR | INSULIN GLARGINE | Marketed |
| 02461528 | BASAGLAR | INSULIN GLARGINE | Marketed |
| 02478293 | SOLIQUA | INSULIN GLARGINE; LIXISENATIDE | Marketed |
| 02493373 | TOUJEO DOUBLESTAR | INSULIN GLARGINE | Marketed |
| 02526441 | SEMGLEE | INSULIN GLARGINE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lic-20261124b-insulin_glargine-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The other four are LANTUS (02251930), BASAGLAR (02444844), SEMGLEE (02526441) and SOLIQUA (02478293)." Removed: it referred to the earlier licence table, which showed only some of the DINs (for example "the sixth", "the remaining …", "shown here"). The table under Canada Market Information is now generated from the Health Canada DPD data and lists every DIN in the data with its current status. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261124b-insulin_glargine-1 -->

The table above lists each DIN with its current status in the DPD.

<!-- review:begin ca-lic-20261106-insulin_glargine-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Nine DINs are valid in total (all single-ingredient products)." Removed: the number or status of DINs stated here did not match the Health Canada DPD data (the Health Canada Drug Product Database as of 2026-11-06). The Quick Overview and the table under Canada Market Information show the current number and status of DINs. Revised 2026-11-24: the number of DINs and any reference to the earlier licence table, which showed only some of the DINs, were removed from the corrected sentence. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261106-insulin_glargine-1 -->

---

<!-- review:begin ca-lsmpc-20261225-insulin_glargine-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for LANTUS (DIN 02245689), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> LANTUS \[insulin glargine injection (rDNA origin)\] is a recombinant human insulin analog indicated for once-daily subcutaneous administration in the treatment of patients over 17 years of age with Type 1 or Type 2 diabetes mellitus who require basal (long-acting) insulin for the control of hyperglycemia.
> LANTUS is also indicated in the treatment of pediatric patients (˃6 years old) with Type 1 diabetes mellitus who require basal (long-acting) insulin for the control of hyperglycemia .

Source: [LANTUS — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00063800.PDF), section 1 INDICATIONS; DIN 02245689; product monograph date 2021-12-01; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-insulin_glargine-1 -->

<!-- review:begin ca-lsmpcfr-20261225-insulin_glargine-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for LANTUS (DIN 02245689), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> LANTUS (insuline glargine injectable \[ADN recombiné\]) est un analogue de l’insuline humaine obtenu par recombinaison génétique pour administration uniquotidienne par voie sous-cutanée, indiqué dans le traitement des patients de plus de 17 ans atteints de diabète de type 1 ou de type 2 devant prendre de l’insuline basale (à action prolongée) afin de maîtriser leur glycémie.
> LANTUS est aussi indiqué dans le traitement des enfants (> 6 ans) atteints de diabète de type 1 devant prendre de l’insuline basale (à action prolongée) afin de maîtriser leur glycémie.

Source: [LANTUS — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00064845.PDF), section 1 INDICATIONS (French product monograph); DIN 02245689; product monograph date 2021-12-01; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-insulin_glargine-1 -->

## Safety Considerations

- **Drug Interactions**: The interaction screening returned 100 interacting drugs. Most of those listed are Moderate, with a few Minor. Main examples:
  - **Other glucose-lowering agents** (metformin, pioglitazone, alogliptin, albiglutide): may add to the glucose-lowering effect.
  - **Beta-agonists and sympathomimetics** (salbutamol, formoterol, epinephrine, phenylephrine, pseudoephedrine): may alter glycaemic control.
  - **Corticosteroids** (hydrocortisone, plus minor topical interactions with hydrocortisone and alclometasone): may raise blood glucose.
  - **Estrogens** (estradiol, ethinylestradiol), **thiazides** (hydrochlorothiazide), **acetazolamide**, **doxycycline**, **acebutolol**, **alpelisib** and **ethanol**: Moderate-level interactions.
- **Injection-site lipodystrophy**: Insulin injection can cause localized lipohypertrophy or lipoatrophy. This matters especially for the lipodystrophy predictions, where the drug could worsen the condition.

Please refer to the package insert for warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a high model score alone (0.9988), with no clinical trials or literature. The plausible link is a diabetes comorbidity, not treatment of autoimmune oophoritis. All 10 top predictions are Hold, and for the lipodystrophy conditions the drug may cause harm.

**To proceed, the following is needed:**
- Direct clinical or literature evidence for insulin glargine in autoimmune oophoritis, rather than only in co-existing diabetes
- Package insert warnings and contraindications from Health Canada, which are a blocking gap for safety screening
- Mechanism of action data
- Approved indication text, dosage forms and manufacturers for the Canadian licences
- Clarification of whether any predicted use differs from standard diabetes replacement therapy

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "(all single-ingredient products)"; revised 2026-11-24 to remove the DIN count and the reference to the earlier licence table | Corrected (revised 2026-11-24; earlier version kept in the record) | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Langlara (insulin glargine-aldy) prescribing information, Lanexa Biologics, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5328761e-59d3-ca7a-e063-6394a90ae810) |
| 2026-11-24 | Removed: "The other four are LANTUS (02251930), BASAGLAR (02444844), SEMGLEE (02526441) and SOLIQUA (02478293)." | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for LANTUS added as a quotation | Added a sourced section | [LANTUS — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00063800.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for LANTUS added as a quotation | Added a sourced section | [LANTUS — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00064845.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

