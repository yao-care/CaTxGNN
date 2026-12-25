---
layout: default
title: Miglustat
parent: Model Prediction Only (L5)
nav_order: 617
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-15
description: "Miglustat: predicted new indication Autosomal ichthyosis syndrome with fatal disease course (evidence level L5). Approved use: Gaucher disease"
monitor_inn: "Miglustat"
predicted_indications: ["autosomal ichthyosis syndrome with fatal disease course", "cholesteryl ester storage disease", "Krabbe disease", "metachromatic leukodystrophy", "Wolman disease with hypolipoproteinemia and acanthocytosis", "encephalopathy due to prosaposin deficiency", "Tay-Sachs disease", "benign neoplasm of adrenal gland", "recessive X-linked ichthyosis", "fatty acid hydroxylase-associated neurodegeneration"]
---

# Miglustat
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

## Miglustat: From Gaucher Disease to Autosomal Ichthyosis Syndrome with Fatal Disease Course
{: .text-alpha }

## One-Sentence Summary

Miglustat is an oral drug originally used for Gaucher disease and Niemann-Pick disease. The TxGNN model predicts it may be effective for **autosomal ichthyosis syndrome with fatal disease course**, but there are currently **0 clinical trials** and **0 publications** supporting this specific prediction, so it rests on computation alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Gaucher disease; Niemann-Pick disease |
| Predicted New Indication | Autosomal ichthyosis syndrome with fatal disease course |
| TxGNN Prediction Score | 0.9983 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 4 of 4) |
| Number of DINs | 4 (marketed: 4) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for miglustat: "Type 1 Gaucher disease is caused by a functional deficiency of glucocerebrosidase, the enzyme that mediates the degradation of the glycosphingolipid glucosylceramide. Miglustat functions as a competitive and reversible inhibitor of the enzyme glucosylceramide synthase, the initial enzyme in a series of reactions which results in the synthesis of most glycosphingolipids." ([DailyMed: Yargesa (miglustat) prescribing information, Edenbridge Pharmaceuticals LLC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2b371dfe-e2b0-47fe-b677-a7bde7149f87), label version 2025-12-17; accessed 2026-11-19.) Pharmacology data do show that miglustat targets UDP-glucose ceramide glucosyltransferase (glucosylceramide synthase, gene *UGCG*). By inhibiting this enzyme, it reduces the production of glucosylceramide-based glycosphingolipids. This is the basis for its use in Gaucher disease.

The original indications are lysosomal storage disorders, where lipids build up because they cannot be broken down. Ichthyosis syndromes affect the skin barrier, which depends on ceramides and related lipids. A link through glycosphingolipid or ceramide metabolism is conceivable. Reducing glucosylceramide synthesis could in principle influence the lipid balance in the skin.

This link is speculative. The data compiled for this report contain no clinical or literature evidence for this condition. The high score of 0.9983 is a computational output only and should not be read as proof of efficacy.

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
| 02250519 | ZAVESCA | MIGLUSTAT | Marketed |
| 02456257 | SANDOZ MIGLUSTAT | MIGLUSTAT | Marketed |
| 02556812 | OPFOLDA | MIGLUSTAT | Marketed |
| 02573490 | WAYMADE-MIGLUSTAT | MIGLUSTAT | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The table above lists each DIN with its current status in the DPD.

<!-- review:begin ca-lic-20261201s-miglustat-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All three licences are valid, and the drug is marketed in this country." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-miglustat-1 -->

---

<!-- review:begin ca-lsmpc-20261225-miglustat-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for ZAVESCA (DIN 02250519), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> ZAVESCA® (miglustat) is indicated for:
>  the treatment of adult patients with mild to moderate Type 1 Gaucher disease for whom enzyme replacement therapy is not a therapeutic option.

Source: [ZAVESCA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00064388.PDF), section 1 INDICATIONS; DIN 02250519; product monograph date 2022-01-17; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-miglustat-1 -->

<!-- review:begin ca-lsmpcfr-20261225-miglustat-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for ZAVESCA (DIN 02250519), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> ZAVESCA® (miglustat) est indiqué pour :
>  traiter les patients adultes atteints de la maladie de Gaucher de type 1 légère à modérée à qui la thérapie de remplacement enzymatique ne convient pas.

Source: [ZAVESCA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00064643.PDF), section 1 INDICATIONS (French product monograph); DIN 02250519; product monograph date 2022-01-17; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-miglustat-1 -->

## Safety Considerations

- **Conditions linked to contraindications in the knowledge graph** (these are graph associations, not label text): peripheral nervous system disease, peripheral neuropathy, and impaired renal function disease.
- **Drug Interactions**: Imiglucerase, rated Moderate.

For full warnings and contraindications, please refer to the package insert.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction for this condition has the highest model score but no supporting trials or publications, so it remains at the L5 (model prediction only) level. The proposed mechanism is plausible but unproven.

**To proceed, the following is needed:**
- Literature and trial searches specific to ichthyosis syndromes and ceramide or glycosphingolipid pathway biology
- Detailed mechanism of action data and a mechanistic comparison with the original indications
- Package insert warnings and contraindications from Health Canada
- Route and formulation compatibility assessment (oral drug versus skin-targeted disease)

**Additional observation:** Among the other predictions, **Tay-Sachs disease** (rank 7, score 0.9975) has considerably more support. It has 4 registered trials, including small Phase 2 and Phase 3 pharmacokinetic and safety studies and two terminated studies. It also has a randomized controlled study in late-onset Tay-Sachs (PMID 19346952) and a 2023 systematic review of GM2 gangliosidosis (PMID 37209042). This evidence is graded L2 and the stage is "Research Question". The trials are small and clear clinical benefit is not shown, so efficacy outcomes should be confirmed from the full publications. If the aim is to prioritize candidates, Tay-Sachs is the more evidence-supported direction and would merit its own report.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Yargesa (miglustat) prescribing information, Edenbridge Pharmaceuticals LLC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2b371dfe-e2b0-47fe-b677-a7bde7149f87) |
| 2026-12-01 | „All three licences are valid, and the drug is marketed in this country.“ → „The table above lists each DIN with its current status in the DPD.“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for ZAVESCA added as a quotation | Added a sourced section | [ZAVESCA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00064388.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for ZAVESCA added as a quotation | Added a sourced section | [ZAVESCA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00064643.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

