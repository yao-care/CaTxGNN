---
layout: default
title: Ziprasidone
parent: Model Prediction Only (L5)
nav_order: 994
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "ZIPRASIDONE"
predicted_indications: ["trichotillomania", "hydranencephaly (disease)", "congenital disorder of glycosylation with defective fucosylation", "myopia X-linked", "retinal dystrophy with or without extraocular anomalies", "Tourette syndrome", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "myopia 26, X-linked, female-limited", "syndromic myopia"]
description: "Ziprasidone: predicted new indication Trichotillomania (evidence level L5). In Canada: 8 DINs (8 marketed)"
---

# Ziprasidone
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

## Ziprasidone: Trichotillomania
{: .text-alpha }

## One-Sentence Summary

Ziprasidone is an atypical antipsychotic marketed in Canada. The TxGNN model predicts it may be effective for **trichotillomania**, but **no clinical trials and no publications** were found for this disease, so the prediction rests on the model score alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Trichotillomania |
| TxGNN Prediction Score | 0.9983 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 8 of 8) |
| Number of DINs | 8 (marketed: 8) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for ziprasidone: "The mechanism of action of ziprasidone in the treatment of the listed indications could be mediated through a combination of dopamine type 2 (D 2 ) and serotonin type 2 (5HT 2 ) antagonism." ([DailyMed: Ziprasidone Mesylate 20 Mg/Ml (ziprasidone mesylate) prescribing information, Armas Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c5c27f0f-4e45-4bca-bb9a-2d3f1c243348), label version 2026-09-18; accessed 2026-11-19.) Based on general pharmacology, ziprasidone blocks dopamine D2 and serotonin 5-HT2A receptors. Both pathways are involved in repetitive and compulsive behaviours, which are central features of trichotillomania.

This link is plausible but unproven. No trial or publication in the compiled data studies ziprasidone in trichotillomania, so the mechanistic argument is a hypothesis, not a finding. The high model score should be read as a prompt for further investigation, not as evidence of efficacy.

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
| 02298597 | ZELDOX | ZIPRASIDONE (ZIPRASIDONE HYDROCHLORIDE MONOHYDRATE) | Marketed |
| 02298600 | ZELDOX | ZIPRASIDONE (ZIPRASIDONE HYDROCHLORIDE MONOHYDRATE) | Marketed |
| 02298619 | ZELDOX | ZIPRASIDONE (ZIPRASIDONE HYDROCHLORIDE MONOHYDRATE) | Marketed |
| 02298627 | ZELDOX | ZIPRASIDONE (ZIPRASIDONE HYDROCHLORIDE MONOHYDRATE) | Marketed |
| 02449544 | AURO-ZIPRASIDONE | ZIPRASIDONE (ZIPRASIDONE HYDROCHLORIDE MONOHYDRATE) | Marketed |
| 02449552 | AURO-ZIPRASIDONE | ZIPRASIDONE (ZIPRASIDONE HYDROCHLORIDE MONOHYDRATE) | Marketed |
| 02449560 | AURO-ZIPRASIDONE | ZIPRASIDONE (ZIPRASIDONE HYDROCHLORIDE MONOHYDRATE) | Marketed |
| 02449579 | AURO-ZIPRASIDONE | ZIPRASIDONE (ZIPRASIDONE HYDROCHLORIDE MONOHYDRATE) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The DINs in the table above are single-ingredient products; the table shows the current status of each in the DPD.

<!-- review:begin ca-lic-20261201s-ziprasidone-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Eight single-ingredient licences are currently valid, and none are cancelled." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-ziprasidone-1 -->

---

## Safety Considerations

- **Drug Interactions**: The interaction screen returned 100 records. Major-level interactions in the listed sample include hydrocortisone, amphotericin B (including the lipid complex form), bupropion and morphine. Several moderate interactions involve antidiabetic drugs (acarbose, metformin, pioglitazone, alogliptin, albiglutide) and anticholinergic agents (atropine, hyoscyamine, glycopyrronium).
- **Conditions flagged as cautions for ziprasidone** include long QT syndrome, torsades de pointes, sudden cardiac arrest, heart conduction disease, myocardial infarction, orthostatic hypotension, epilepsy, neutropenia, agranulocytosis, diabetes and diabetic ketoacidosis, liver failure and kidney disease. These come from a drug–disease relationship dataset, not from label text.

Please refer to the package insert for full warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction for trichotillomania is supported only by a high model score. No trials or literature address this disease, so the evidence level is L5. The D2/5-HT2A mechanism is plausible but untested.

**To proceed, the following is needed:**
- Mechanism-of-action data for ziprasidone
- Package insert warnings and contraindications from Health Canada, including QTc-related cautions
- A literature search and, if warranted, preclinical or small exploratory clinical data in trichotillomania
- A comparison against existing treatment options for the condition before any clinical development decision

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Ziprasidone Mesylate 20 Mg/Ml (ziprasidone mesylate) prescribing information, Armas Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c5c27f0f-4e45-4bca-bb9a-2d3f1c243348) |
| 2026-12-01 | „Eight single-ingredient licences are currently valid, and none are cancelled.“ → „The DINs in the table above are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

