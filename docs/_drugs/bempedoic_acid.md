---
layout: default
title: Bempedoic Acid
parent: Model Prediction Only (L5)
nav_order: 98
evidence_level: L5
indication_count: 9
monitor_inn: "Bempedoic acid"
predicted_indications: ["hyperthyroidism", "resistance to thyroid hormone due to a mutation in thyroid hormone receptor beta", "malignant catarrh", "infectious bovine rhinotracheitis", "cytomegalovirus infection", "hyperthyroxinemia", "drug-induced osteoporosis", "multiple endocrine neoplasia", "pregnancy associated osteoporosis"]
last_modified_at: 2026-11-24
description: "Bempedoic Acid: predicted new indication hyperthyroidism (evidence level L5). In Canada: 1 DIN (1 marketed)"
---

# Bempedoic Acid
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

## Bempedoic acid: ATP-citrate lyase inhibitor → hyperthyroidism
{: .text-alpha }

## One-Sentence Summary

Bempedoic acid is an oral lipid-lowering drug that inhibits ATP-citrate lyase (ACL) and is listed in the Health Canada Drug Product Database (DPD) as NILEMDO.
The TxGNN model predicts it may be relevant to **hyperthyroidism**, but this is a model prediction only,
with **0 clinical trials** and **0 publications** currently supporting it.

<!-- review:begin ca-lic-20261201s-bempedoic_acid-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Bempedoic acid is an oral lipid-lowering drug that inhibits ATP-citrate lyase (ACL) and is marketed in Canada as NILEMDO." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-bempedoic_acid-1 -->

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | hyperthyroidism |
| TxGNN Prediction Score | 0.9961 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for bempedoic acid: "Bempedoic acid is an adenosine triphosphate-citrate lyase (ACL) inhibitor that lowers LDL-C by inhibition of cholesterol synthesis in the liver. ACL is an enzyme upstream of 3-hydroxy-3-methyl-glutaryl-coenzyme A (HMG-CoA) reductase in the cholesterol biosynthesis pathway." ([DailyMed: Nexletol (bempedoic acid) prescribing information, Esperion Therapeutics, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=88d06d89-a3da-40b4-b273-8f4f7d56c4c9), label version 2026-06-25; accessed 2026-11-19.) From general pharmacology, bempedoic acid inhibits ACL, an enzyme upstream of HMG-CoA reductase in hepatic cholesterol synthesis, and thereby lowers LDL cholesterol.

No clear mechanistic link to hyperthyroidism has been identified. Thyroid hormone status influences lipid metabolism, but that does not imply that an ACL inhibitor would treat excess thyroid hormone production. The high score is a model-based prediction only and is not backed by any trial or publication. The prediction should be treated as a hypothesis, not as evidence of benefit.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02562782 | NILEMDO | BEMPEDOIC ACID | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-bempedoic_acid-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for NILEMDO (DIN 02562782), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Primary Hyperlipidemia

Source: [NILEMDO — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082429.PDF), section 1 INDICATIONS; DIN 02562782; product monograph date 2025-11-14; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-bempedoic_acid-1 -->

<!-- review:begin ca-lsmpcfr-20261225-bempedoic_acid-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for NILEMDO (DIN 02562782), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Hyperlipidémie primaire

Source: [NILEMDO — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082768.PDF), section 1 INDICATIONS (French product monograph); DIN 02562782; product monograph date 2025-11-14; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-bempedoic_acid-1 -->

## Safety Considerations

- **Drug Interactions**: 23 interactions were recorded in total; the 20 listed in the compiled data include:
  - **Major**: systemic corticosteroids (hydrocortisone, prednisone, prednisolone, methylprednisolone, dexamethasone, betamethasone, triamcinolone, budesonide, deflazacort, fludrocortisone), levofloxacin, and simvastatin.
  - **Moderate**: rosuvastatin, empagliflozin, glyburide, repaglinide, rifaximin, selexipag, fexofenadine, and revefenacin.

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a model score. No clinical trials or publications address hyperthyroidism, and no plausible mechanistic link exists, so the evidence level is L5.

**To proceed, the following is needed:**
- Mechanistic or preclinical evidence linking ACL inhibition to thyroid hormone excess
- Any clinical or observational data on bempedoic acid in thyroid disease
- Package insert warnings and contraindications from Health Canada
- Detailed mechanism-of-action data and a review of the interaction profile

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Nexletol (bempedoic acid) prescribing information, Esperion Therapeutics, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=88d06d89-a3da-40b4-b273-8f4f7d56c4c9) |
| 2026-12-01 | „Bempedoic acid is an oral lipid-lowering drug that inhibits ATP-citrate lyase (ACL) and i…“ → „Bempedoic acid is an oral lipid-lowering drug that inhibits ATP-citrate lyase (ACL) and i…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for NILEMDO added as a quotation | Added a sourced section | [NILEMDO — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082429.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for NILEMDO added as a quotation | Added a sourced section | [NILEMDO — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082768.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

