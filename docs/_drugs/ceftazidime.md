---
layout: default
title: Ceftazidime
parent: Model Prediction Only (L5)
nav_order: 167
evidence_level: L5
indication_count: 9
monitor_inn: "CEFTAZIDIME"
predicted_indications: ["hyperamylasemia", "polyclonal hyperviscosity syndrome", "congenital analbuminemia", "epiglottitis", "Ureaplasma urethritis", "gonococcal urethritis", "blood group incompatibility", "infectious otitis media", "Peptostreptococcus infectious disease"]
last_modified_at: 2026-11-24
description: "Ceftazidime: predicted new indication hyperamylasemia (evidence level L5). In Canada: 6 DINs (6 marketed)"
---

# Ceftazidime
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

## Ceftazidime: third-generation cephalosporin antibiotic → hyperamylasemia
{: .text-alpha }

## One-Sentence Summary

Ceftazidime is an injectable third-generation cephalosporin antibiotic that works by blocking bacterial cell wall synthesis.
The TxGNN model predicts it may be relevant to **hyperamylasemia**, but **no clinical trials and no publications** were found for this prediction.
This is a computational signal only and has no supporting clinical evidence so far.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | hyperamylasemia |
| TxGNN Prediction Score | 0.9951 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 6 of 6) |
| Number of DINs | 6 (marketed: 6) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for ceftazidime: "Ceftazidime is a bactericidal agent that acts by inhibition of bacterial cell wall synthesis. Ceftazidime has activity in the presence of some beta-lactamases, both penicillinases and cephalosporinases, of Gram-negative and Gram-positive bacteria." ([DailyMed: ceftazidime prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=112c5457-8d71-49f5-b531-9761d7d38c93), label version 2026-08-03; accessed 2026-11-19.) Ceftazidime is known to be a cephalosporin that binds penicillin-binding proteins and inhibits bacterial cell wall synthesis.

No plausible antibacterial mechanism links this action to hyperamylasemia, which is an elevated level of amylase in the blood. The high score reflects a pattern found by the TxGNN model, not a biological explanation or clinical observation. The data compiled for this report contain no study that tests this link, so the prediction should be treated as a hypothesis at most.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

The DINs in the table below are single-ingredient products; the table shows the current status of each in the DPD. The approved indication text is not recorded in the local data.

<!-- review:begin ca-lic-20261201s-ceftazidime-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Health Canada records show ceftazidime as marketed, with all six single-ingredient licences currently valid." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-ceftazidime-1 -->

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00886955 | CEFTAZIDIME FOR INJECTION, USP | CEFTAZIDIME | Marketed |
| 00886963 | CEFTAZIDIME FOR INJECTION, USP | CEFTAZIDIME | Marketed |
| 00886971 | CEFTAZIDIME FOR INJECTION, USP | CEFTAZIDIME | Marketed |
| 02437848 | CEFTAZIDIME FOR INJECTION BP | CEFTAZIDIME (CEFTAZIDIME PENTAHYDRATE) | Marketed |
| 02437856 | CEFTAZIDIME FOR INJECTION BP | CEFTAZIDIME (CEFTAZIDIME PENTAHYDRATE) | Marketed |
| 02437864 | CEFTAZIDIME FOR INJECTION BP | CEFTAZIDIME (CEFTAZIDIME PENTAHYDRATE) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

## Safety Considerations

- **Drug Interactions**: Interactions rated Moderate were flagged with amphotericin B (including its cholesteryl sulfate, lipid complex and liposomal forms), kanamycin, neomycin, streptomycin and picosulfuric acid. Several other drugs have interactions of unknown severity. The compiled data list 100 interaction records in total.

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a high model score but no clinical trials or publications, and no plausible mechanism links ceftazidime to hyperamylasemia. The evidence level is L5 (model prediction only).

**To proceed, the following is needed:**
- A mechanistic hypothesis explaining why an antibacterial agent would affect amylase levels
- Any clinical or observational data on amylase changes in patients treated with ceftazidime
- Package insert warnings and contraindications from Health Canada
- Detailed mechanism-of-action data from DrugBank

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: ceftazidime prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=112c5457-8d71-49f5-b531-9761d7d38c93) |
| 2026-12-01 | „Health Canada records show ceftazidime as marketed, with all six single-ingredient licenc…“ → „The DINs in the table below are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

