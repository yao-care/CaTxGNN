---
layout: default
title: Milrinone
parent: Model Prediction Only (L5)
nav_order: 618
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "MILRINONE"
predicted_indications: ["alopecia", "hypotrichosis simplex of the scalp", "congenital hypotrichosis milia", "diffuse alopecia areata", "headache disorder", "migraine disorder", "migraine with brainstem aura", "trigeminal autonomic cephalalgia", "acute pulmonary heart disease"]
description: "Milrinone: predicted new indication Alopecia (evidence level L5). In Canada: 2 DINs (2 marketed)"
---

# Milrinone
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

## Milrinone: Alopecia
{: .text-alpha }

## One-Sentence Summary

Milrinone is an injectable PDE3 inhibitor used for congestive heart failure. The TxGNN model predicts it may be effective for **alopecia**, but **no clinical trials and no publications** currently support this direction, so the prediction rests on the model score alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Alopecia |
| TxGNN Prediction Score | 0.9991 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for milrinone: "Milrinone is a positive inotrope and vasodilator, with little chronotropic activity different in structure and mode of action from either the digitalis glycosides or catecholamines." ([DailyMed: Milrinone Lactate In Dextrose (milrinone lactate) prescribing information, Gland Pharma Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=838da14b-c070-4c09-b088-99e7c64d9964), label version 2021-08-25; accessed 2026-11-19.) The pharmacology data shows that milrinone acts on phosphodiesterases, mainly PDE3A and PDE3B, with additional recorded activity at PDE2A and PDE5A. PDE3 inhibition raises cyclic AMP (cAMP). In the heart this strengthens contraction, and in vascular smooth muscle it causes vasodilation and lowers preload and afterload.

The link to alopecia is weak and speculative. The only plausible argument is that vasodilation might improve scalp or hair follicle blood flow, similar to the proposed role of minoxidil. Nothing in the data shows milrinone reaching hair follicles or influencing hair growth.

The same prediction run also placed three other hair disorders among the top four results: hypotrichosis simplex of the scalp, congenital hypotrichosis milia and diffuse alopecia areata. None has a credible PDE3/cAMP connection. For alopecia areata, an autoimmune condition, PDE4 inhibition has the better-established rationale. The high score therefore appears to be a computational pattern rather than a pharmacological signal.

Milrinone is also given as an intravenous infusion for acute heart failure, which is a poor fit for a chronic hair condition.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available.

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02244622 | MILRINONE LACTATE INJECTION, USP | MILRINONE (MILRINONE LACTATE) | Marketed |
| 02521407 | MILRINONE LACTATE INJECTION USP | MILRINONE (MILRINONE LACTATE) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-milrinone-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for MILRINONE LACTATE INJECTION, USP (DIN 02244622), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Milrinone Lactate Injection, USP is indicated for the short-term management of severe congestive heart failure including low output states following cardiac surgery. The majority of experience with the drug has been in patients receiving digoxin and diuretics. In some patients, milrinone lactate injection has been shown to increase ventricular ectopy (see WARNINGS).

Source: [MILRINONE LACTATE INJECTION, USP — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00054387.PDF), section 1 INDICATIONS; DIN 02244622; product monograph date 2019-12-16; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-milrinone-1 -->

<!-- review:begin ca-lsmpcfr-20261225-milrinone-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for MILRINONE LACTATE INJECTION, USP (DIN 02244622), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Le Lactate de milrinone injectable, USP est indiqué dans le traitement à court terme de l'insuffisance cardiaque congestive sévère, y compris les états de faible débit après une chirurgie cardiaque. La plupart des expériences portant sur ce médicament ont été menées auprès de patients traités par la digoxine et les diurétiques. Il a été montré que chez certains patients, le lactate de milrinone injectable augmente l'activité ectopique ventriculaire (voir MISES EN GARDE).

Source: [MILRINONE LACTATE INJECTION, USP — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00054566.PDF), section 1 INDICATIONS (French product monograph); DIN 02244622; product monograph date 2019-12-16; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-milrinone-1 -->

## Safety Considerations

- **Contraindication signals (knowledge-graph derived, not label text):** Prior-knowledge links flag kidney disease, hypotensive disorder, myocardial infarction, coronary thrombosis, sudden cardiac arrest, heart conduction disease, hypertrophic cardiomyopathy (including familial), pulmonary valve stenosis, hemoglobinopathy and pyoureter. These should be confirmed against the official package insert.
- **Drug Interactions (9 records):** Five moderate-level interactions are recorded, with amifostine, diatrizoate, anagrelide, ozanimod and procarbazine. The other four records are target-pharmacology entries (PDE2A, PDE3A, PDE3B, PDE5A) rather than interacting drugs.

Package insert warnings and contraindications were not available for this report. Please refer to the Health Canada package insert for the full safety profile.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The alopecia prediction has a very high model score but no supporting trials, no literature and no clear mechanistic link. The drug's cardiovascular risks (arrhythmia, hypotension, renal dose adjustment) and its infusion-only form make it an unlikely candidate for a non-life-threatening hair condition.

For context, other predictions for milrinone in the same run have far more support. Congestive heart failure (L2) is effectively an established use. Headache disorder (L4) is supported only by case reports in reversible cerebral vasoconstriction syndrome. If the goal is a productive repurposing direction, these are better places to focus than alopecia.

**To proceed, the following is needed:**
- Any preclinical or mechanistic evidence that PDE3 inhibition or cAMP elevation affects hair follicle biology
- A plausible non-systemic route, such as a topical formulation, since the available products are injections
- Package insert warnings and contraindications from Health Canada to complete the safety screening
- Detailed mechanism-of-action data (MOA) to support the mechanistic-link analysis

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action text is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Milrinone Lactate In Dextrose (milrinone lactate) prescribing information, Gland Pharma Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=838da14b-c070-4c09-b088-99e7c64d9964) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for MILRINONE LACTATE INJECTION, USP added as a quotation | Added a sourced section | [MILRINONE LACTATE INJECTION, USP — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00054387.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for MILRINONE LACTATE INJECTION, USP added as a quotation | Added a sourced section | [MILRINONE LACTATE INJECTION, USP — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00054566.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

