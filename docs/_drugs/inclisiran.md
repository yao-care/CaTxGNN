---
layout: default
title: Inclisiran
parent: Model Prediction Only (L5)
nav_order: 476
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Inclisiran: predicted new indication Potassium deficiency disease (evidence level L5). Approved use: Not available in the compiled data"
monitor_inn: "Inclisiran"
predicted_indications: ["potassium deficiency disease", "esophageal disease", "atypical coarctation of aorta", "migraine disorder", "non-syndromic esophageal malformation", "migraine with brainstem aura", "aortic malformation", "esophageal ulcer", "Raynaud disease"]
---

# Inclisiran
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

## Inclisiran: From an Unspecified Original Indication to Potassium Deficiency Disease
{: .text-alpha }

## One-Sentence Summary

Inclisiran is a small interfering RNA (siRNA) listed in the Health Canada Drug Product Database (DPD) as LEQVIO. Its approved indication text was not available in the data compiled for this report, although its known pharmacology is LDL-cholesterol lowering.
The TxGNN model predicts it may be effective for **potassium deficiency disease**, but **no clinical trials and no publications** currently support this prediction, so it should be treated as a computational hypothesis only.

<!-- review:begin ca-lic-20261201s-inclisiran-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Inclisiran is a small interfering RNA (siRNA) marketed in Canada as LEQVIO." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-inclisiran-1 -->

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not available in the compiled data (the Canadian licence record has no indication text) |
| Predicted New Indication | Potassium deficiency disease |
| TxGNN Prediction Score | 0.9993 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for inclisiran: "Inclisiran is a double-stranded small interfering ribonucleic acid (siRNA), conjugated on the sense strand with triantennary N-Acetylgalactosamine (GalNAc) to facilitate uptake by hepatocytes. In hepatocytes, inclisiran utilizes the RNA interference mechanism and directs catalytic breakdown of mRNA for PCSK9." ([DailyMed: Leqvio (inclisiran) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6fc0afca-4513-4c35-b594-6544aee29a44), label version 2026-08-19; accessed 2026-11-19.) Based on general knowledge, inclisiran is an siRNA that silences hepatic PCSK9 expression. This increases LDL-receptor recycling and lowers LDL-C.

Review of the prediction finds **no plausible mechanistic link** between PCSK9 silencing and potassium homeostasis. The very high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. No trial or literature data back it up.

The other top-ranked predictions show the same pattern. These include esophageal disease, migraine disorders, atypical coarctation of the aorta, Raynaud disease and others. None has a clear mechanistic rationale, and none has supporting evidence.

---

## Clinical Trial Evidence

Currently no related clinical trials are registered for potassium deficiency disease.

For context, two Phase 3 inclisiran trials appeared under a lower-ranked prediction (aortic malformation). They are pediatric familial hypercholesterolemia studies, and the link to that prediction is likely a matching artifact:

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT06597019](https://clinicaltrials.gov/study/NCT06597019) | Phase 3 | Recruiting | 60 | Safety, tolerability and efficacy of inclisiran vs placebo, then open-label, in children aged 6 to <12 years with heterozygous familial hypercholesterolemia |
| [NCT06597006](https://clinicaltrials.gov/study/NCT06597006) | Phase 3 | Recruiting | 9 | Same design in children aged 2 to <12 years with homozygous familial hypercholesterolemia |

These trials do not support the potassium deficiency prediction.

---

## Literature Evidence

Currently no related literature available.

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02518376 | LEQVIO | INCLISIRAN (INCLISIRAN SODIUM) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-inclisiran-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for LEQVIO (DIN 02518376), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Primary hypercholesterolemia
> LEQVIO® (inclisiran injection) is indicated as an adjunct to lifestyle changes, including diet, to further reduce low-density lipoprotein cholesterol (LDL-C) level in adults with the following conditions who are on maximally tolerated dose of a statin, with or without other LDL-C -lowering therapies:
> • Heterozygous familial hypercholesterolemia (HeFH), or
> • Non-familial hypercholesterolemia with atherosclerotic cardiovascular disease (ASCVD) The effect of LEQVIO on cardiovascular morbidity and mortality has not been determined.

Source: [LEQVIO — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085938.PDF), section 1 INDICATIONS; DIN 02518376; product monograph date 2026-08-27; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-inclisiran-1 -->

<!-- review:begin ca-lsmpcfr-20261225-inclisiran-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for LEQVIO (DIN 02518376), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Hypercholestérolémie primaire
> LEQVIOMD (inclisiran pour injection) est indiqué chez l’adulte en complément de changements des habitudes de vie, notamment le régime alimentaire, afin de réduire davantage le taux de cholestérol des lipoprotéines de basse densité (C-LDL) chez les personnes présentant l’une ou l’autre des affections suivantes et prenant la dose maximale tolérée d’une statine, avec ou sans autre traitement de réduction du taux de C-LDL :
> • Hypercholestérolémie familiale (HF) hétérozygote; ou
> • Hypercholestérolémie non familiale avec maladie cardiovasculaire athéroscléreuse (MCVA).

Source: [LEQVIO — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086111.PDF), section 1 INDICATIONS (French product monograph); DIN 02518376; product monograph date 2026-08-27; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-inclisiran-1 -->

## Safety Considerations

Please refer to the package insert for safety information. No drug interaction records were found in the compiled data.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a very high model score but no trials, no literature and no plausible mechanistic link between PCSK9 silencing and potassium homeostasis. The evidence level is L5 (model prediction only). Safety screening cannot proceed because Canadian package insert data are missing.

**To proceed, the following is needed:**
- The Health Canada package insert, including approved indication, warnings and contraindications
- Mechanism of action data from DrugBank
- A credible biological rationale linking PCSK9 silencing to potassium deficiency, followed by supporting preclinical or clinical data
- Consideration of whether other candidates are better supported, such as lipid- or vascular-related conditions, although the current data show no evidence for any of the top 10 predictions

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Leqvio (inclisiran) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6fc0afca-4513-4c35-b594-6544aee29a44) |
| 2026-12-01 | „Inclisiran is a small interfering RNA (siRNA) marketed in Canada as LEQVIO.“ → „Inclisiran is a small interfering RNA (siRNA) listed in the Health Canada Drug Product Da…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for LEQVIO added as a quotation | Added a sourced section | [LEQVIO — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085938.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for LEQVIO added as a quotation | Added a sourced section | [LEQVIO — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086111.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

