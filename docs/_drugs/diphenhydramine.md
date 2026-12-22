---
layout: default
title: Diphenhydramine
parent: Model Prediction Only (L5)
nav_order: 289
drugbank_id: DB01075
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Diphenhydramine: predicted new indication Rosacea conjunctivitis (evidence level L5). Approved use: Allergic rhinitis, vasomotor rhinitis…"
monitor_inn: "Diphenhydramine"
predicted_indications: ["rosacea conjunctivitis"]
---

# Diphenhydramine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **1** 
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

## Diphenhydramine: From Allergic Rhinitis and Conjunctivitis to Rosacea Conjunctivitis
{: .text-alpha }

## One-Sentence Summary

Diphenhydramine is a first-generation H1 antihistamine, originally used for allergic rhinitis, several forms of allergic conjunctivitis (atopic, vernal, papillary), vasomotor rhinitis and insomnia.
The TxGNN model predicts it may be effective for **rosacea conjunctivitis**, but **no clinical trials and no publications** currently support this direction, so the prediction rests on the model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Allergic rhinitis, vasomotor rhinitis, atopic/vernal/papillary conjunctivitis, insomnia (the Canadian licence records contain no indication text) |
| Predicted New Indication | Rosacea conjunctivitis |
| TxGNN Prediction Score | 0.9920 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs on record: at least 19; dormant: 1) |
| Number of DINs | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for diphenhydramine: "Diphenhydramine hydrochloride is an antihistamine with anticholinergic (drying) and sedative side effects. Antihistamines appear to compete with histamine for cell receptor sites on effector cells. Diphenhydramine hydrochloride in the injectable form has a rapid onset of action." ([DailyMed: diphenhydramine hydrochloride prescribing information, Henry Schein, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=af972e71-62ab-40c6-925a-cbcb4d6720a4), label version 2026-10-28; accessed 2026-11-19.) Based on general pharmacology, diphenhydramine is a first-generation H1 receptor antagonist. It blocks histamine-mediated itching, redness and vasodilation, and its use in allergic, atopic, vernal and papillary conjunctivitis is established.

Ocular rosacea shares some features with these conditions, namely surface inflammation and vascular dilation. Symptom relief through H1 blockade is therefore plausible. The model's high score (0.992) probably reflects similarity to the existing conjunctivitis indications.

The link is indirect, though. Ocular rosacea is driven mainly by meibomian gland dysfunction, tear film instability, microbial and Demodex factors, and innate immune and neurovascular dysregulation. Histamine plays at most a minor role. Any benefit would probably be limited to symptom relief rather than treatment of the underlying disease.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

The DINs in the table below are single-ingredient products; the table shows the current status of each in the DPD. The data compiled for this report do not include dosage form or approved indication text for these products.

<!-- review:begin ca-lic-20261201s-diphenhydramine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Diphenhydramine has 20 valid single-ingredient authorizations in Canada and no cancelled ones." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-diphenhydramine-1 -->

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00489867 | DORMIPHEN EXTRA-FORT CAPSULE | DIPHENHYDRAMINE HYDROCHLORIDE | Marketed |
| 00583332 | EXTRA STRENGTH NYTOL TAB 50MG | DIPHENHYDRAMINE HYDROCHLORIDE | Marketed |
| 00596612 | DIPHENHYDRAMINE HYDROCHLORIDE INJECTION USP | DIPHENHYDRAMINE HYDROCHLORIDE | Marketed |
| 00757683 | PDP-DIPHENHYDRAMINE | DIPHENHYDRAMINE HYDROCHLORIDE | Marketed |
| 01934414 | NYTOL EXTRA STRENGTH SLEEP AID CAPLET 50MG | DIPHENHYDRAMINE HYDROCHLORIDE | Marketed |
| 02019698 | CHILDREN'S BENADRYL ALLERGY LIQUID | DIPHENHYDRAMINE HYDROCHLORIDE | Marketed |
| 02141728 | ALLERGY FORMULA CAPLETS | DIPHENHYDRAMINE HYDROCHLORIDE | Marketed |
| 02219336 | DIPHENIST | DIPHENHYDRAMINE HYDROCHLORIDE | Marketed |
| 02304252 | BENADRYL ALLERGY LIQUIGELS | DIPHENHYDRAMINE HYDROCHLORIDE | Marketed |
| 02306352 | ALLERGY FORMULA LIQUID CAPSULES | DIPHENHYDRAMINE HYDROCHLORIDE | Marketed |
| 02365685 | REGULAR STRENGTH SLEEP AID | DIPHENHYDRAMINE HYDROCHLORIDE | Marketed |
| 02369567 | DIPHENHYDRAMINE HYDROCHLORIDE INJECTION, USP | DIPHENHYDRAMINE HYDROCHLORIDE | Marketed |
| 02409224 | EXTRA STRENGTH DORMEX CAPSULES | DIPHENHYDRAMINE HYDROCHLORIDE | Marketed |
| 02409259 | EXTRA STRENGTH DORMEX CAPLETS | DIPHENHYDRAMINE HYDROCHLORIDE | Marketed |
| 02470144 | EXTRA STRENGTH BENADRYL ALLERGY | DIPHENHYDRAMINE HYDROCHLORIDE | Marketed |
| 02474867 | SLEEP-EZE EZE-FREE | DIPHENHYDRAMINE HYDROCHLORIDE | Marketed |
| 02478757 | SLEEP-EZE EXTRA STRENGTH MINIS | DIPHENHYDRAMINE HYDROCHLORIDE | Marketed |
| 02479710 | ALLERGY FORMULA CAPLETS | DIPHENHYDRAMINE HYDROCHLORIDE | Marketed |
| 02490943 | ALLERGY FORMULA EXTRA STRENGTH | DIPHENHYDRAMINE HYDROCHLORIDE | Marketed |
| 02239029 | NADRYL 25MG | DIPHENHYDRAMINE HYDROCHLORIDE | Dormant |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

The data contain only part of the DINs for this ingredient; the list may be incomplete.

<!-- licenses:end -->

The product names suggest both allergy and sleep-aid products, which is consistent with the original indications.

## Safety Considerations

**Drug Interactions:** The interaction screen is complete and returned 100 interacting drugs. Most are rated Moderate. Two examples rated **Major** are:
- Potassium citrate
- Eliglustat

Many Moderate interactions involve anticholinergic agents (e.g. atropine, hyoscyamine, glycopyrronium, dicyclomine) and CNS-depressant or opioid agents (e.g. morphine, nabilone, dronabinol). Other examples include loperamide, bupropion, metoclopramide and lorcaserin. These interactions are additive effects of diphenhydramine's anticholinergic and sedative properties.

Please refer to the package insert for warnings and contraindications, because that information is not available in the data compiled for this report.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by a model score (Evidence Level L5). No clinical trials or publications exist, and the mechanistic link is indirect, since histamine is not a primary driver of ocular rosacea. The package-insert safety information is also missing, which prevents safety screening.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (this blocks safety screening)
- Mechanism of action data for diphenhydramine
- A literature and trial search for antihistamines in ocular rosacea
- Assessment of route compatibility (e.g. an ophthalmic formulation versus the oral and injectable products currently marketed)
- Preclinical or pilot clinical data showing a symptomatic benefit in ocular rosacea

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: diphenhydramine hydrochloride prescribing information, Henry Schein, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=af972e71-62ab-40c6-925a-cbcb4d6720a4) |
| 2026-12-01 | „Diphenhydramine has 20 valid single-ingredient authorizations in Canada and no cancelled …“ → „The DINs in the table below are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

