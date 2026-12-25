---
layout: default
title: Insulin Human
parent: Model Prediction Only (L5)
nav_order: 485
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Insulin Human: predicted new indication Autoimmune oophoritis (evidence level L5). Approved use: Type 2 diabetes mellitus, type 1 diabetes mellitus…"
monitor_inn: "Insulin human"
predicted_indications: ["autoimmune oophoritis", "focal stiff limb syndrome", "classic stiff person syndrome", "thiamine-responsive dysfunction syndrome", "opsismodysplasia", "drug-induced localized lipodystrophy", "centrifugal lipodystrophy", "pressure-induced localized lipoatrophy", "pancreatic agenesis", "idiopathic localized lipodystrophy"]
---

# Insulin Human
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

## Insulin Human: From Type 2 Diabetes Mellitus to Autoimmune Oophoritis
{: .text-alpha }

## One-Sentence Summary

Insulin human is a replacement hormone originally used to control blood glucose in type 1 and type 2 diabetes mellitus and diabetic ketoacidosis.
The TxGNN model predicts it may be effective for **autoimmune oophoritis**, but there are currently **0 clinical trials** and **0 publications** supporting this prediction.
This looks like a model-based association rather than a true therapeutic signal.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Type 2 diabetes mellitus, type 1 diabetes mellitus, diabetic ketoacidosis (the Canadian licence records contain no indication text) |
| Predicted New Indication | Autoimmune oophoritis |
| TxGNN Prediction Score | 0.9984 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for insulin human: "Regulation of glucose metabolism is the primary activity of insulins, including HUMULIN R U-500. Insulins lower blood glucose by stimulating peripheral glucose uptake by skeletal muscle and fat, and by inhibiting hepatic glucose production." ([DailyMed: Humulin R U-500 Kwikpen (insulin human) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b60e8dd0-1d48-4dc9-87fd-e14675255e8c), label version 2026-07-01; accessed 2026-11-19.) Based on known information, insulin human is a recombinant replacement hormone whose efficacy in diabetes is well established. It lowers blood glucose by replacing deficient insulin.

Autoimmune oophoritis often occurs alongside autoimmune polyglandular syndromes, which include type 1 diabetes. The model score most likely reflects this shared autoimmune background. Insulin treats the diabetic component, but it has no known effect on the ovarian autoimmune process itself. The score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

The other top predictions follow similar patterns:
- **Stiff person syndrome (classic and focal forms):** linked through anti-GAD65 autoimmunity and its frequent coexistence with type 1 diabetes. This is comorbidity, not treatment.
- **Thiamine-responsive dysfunction syndrome:** diabetes is a core feature, but the underlying disorder is treated with thiamine. Insulin would only manage the diabetes.
- **Pancreatic agenesis:** insulin replacement is standard care for the resulting insulin deficiency. This extends the approved use rather than being new repurposing, and it cannot be verified from the data compiled for this report.
- **Opsismodysplasia:** INPPL1 (SHIP2) regulates insulin/PI3K signalling, so there is a pathway-level link. There is no evidence that insulin would help skeletal outcomes.
- **Localized lipodystrophies (drug-induced, centrifugal, pressure-induced, idiopathic):** insulin injections themselves are a recognized cause of localized lipohypertrophy and lipoatrophy. Insulin would be expected to cause these conditions, not treat them.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00795879 | HUMULIN 30/70 (INSULIN HUMAN BIOSYNTH INJ) | INSULIN; INSULIN ISOPHANE (NPH) | Marketed |
| 02529602 | MYXREDLIN | INSULIN (HUMAN) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-insulin_human-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for MYXREDLIN (DIN 02529602), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Indications have been granted on the basis of similarity between MYXREDLIN and the reference biologic drug Novolin ge Toronto.
> MYXREDLIN (Insulin Human in 0.9% Sodium Chloride Injection) is indicated for:
>  The treatment of patients with diabetes mellitus who require insulin by intravenous administration for the control of hyperglycemia.

Source: [MYXREDLIN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00066928.PDF), section 1 INDICATIONS; DIN 02529602; product monograph date 2022-08-03; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-insulin_human-1 -->

<!-- review:begin ca-lsmpcfr-20261225-insulin_human-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for MYXREDLIN (DIN 02529602), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Des indications ont été accordées sur la base de la similarité entre MYXREDLIN et le médicament biologique de référence Novolin®ge Toronto.
> MYXREDLIN (insuline humaine dans du chlorure de sodium à 0,9 % injectable) est indiquée pour :
> • Le traitement des patients atteints de diabète sucré qui ont besoin d’insuline par voie intraveineuse pour maîtriser l’hyperglycémie.

Source: [MYXREDLIN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082846.PDF), section 1 INDICATIONS (French product monograph); DIN 02529602; product monograph date 2022-08-03; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-insulin_human-1 -->

## Safety Considerations

- **Drug Interactions:** 100 interactions were identified, and the 20 listed in the data compiled for this report are mostly Moderate, with a few Minor. Main ones:
  - **Other antidiabetic agents (additive hypoglycaemia risk):** metformin, pioglitazone, alogliptin, albiglutide
  - **Sympathomimetics (may reduce glucose-lowering effect):** epinephrine, phenylephrine, pseudoephedrine, salbutamol
  - **Corticosteroids (may raise blood glucose):** hydrocortisone (Moderate); topical hydrocortisone and topical alclometasone (Minor)
  - **Beta-blockers (may mask hypoglycaemia symptoms):** acebutolol
  - **Others:** ethanol, hydrochlorothiazide, acetazolamide, estradiol, ethinylestradiol, doxycycline, benazepril, alpelisib
- **Injection-site effects:** insulin injections can cause localized lipohypertrophy and lipoatrophy. This is directly relevant to the lipodystrophy predictions.

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a model score alone (L5), with no clinical trials or literature. The plausible explanation is shared autoimmune comorbidity with type 1 diabetes, not a treatment effect on the ovarian disease. Package insert safety data are also not yet available.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Mechanism of action data for insulin human
- Indication text and dosage forms for the two Canadian authorizations
- Targeted literature and trial searches on insulin in autoimmune oophoritis, to rule out a comorbidity artifact
- If any lead is pursued, pancreatic agenesis is the only prediction where insulin has a clear role. It is best treated as an extension of the existing indication, not new repurposing.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Humulin R U-500 Kwikpen (insulin human) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b60e8dd0-1d48-4dc9-87fd-e14675255e8c) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for MYXREDLIN added as a quotation | Added a sourced section | [MYXREDLIN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00066928.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for MYXREDLIN added as a quotation | Added a sourced section | [MYXREDLIN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082846.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

