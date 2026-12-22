---
layout: default
title: Loperamide Hydrochloride
parent: Model Prediction Only (L5)
nav_order: 662
evidence_level: L5
indication_count: 10
drugbank_id: DB00836
monitor_inn: "Loperamide"
predicted_indications: ["acute contagious conjunctivitis", "amebic dysentery", "conjunctivitis", "gastroduodenitis", "pseudomembranous conjunctivitis", "serous conjunctivitis except viral", "parasitic conjunctivitis", "chronic follicular conjunctivitis", "conjunctival folliculosis", "Angelucci syndrome"]
last_modified_at: 2026-12-22
description: "Loperamide Hydrochloride: predicted new indication Acute contagious conjunctivitis (evidence level L5). In Canada: 15 DINs (15 marketed)"
---

# Loperamide Hydrochloride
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

## Loperamide Hydrochloride: Acute contagious conjunctivitis
{: .text-alpha }

## One-Sentence Summary

Loperamide hydrochloride is a gut-acting antimotility agent marketed in Canada in many single-ingredient products.
The TxGNN model predicts it may be effective for **acute contagious conjunctivitis**, but the data compiled for this report contain **no clinical trials and no publications** for this disease, so the prediction is supported by the model score alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Acute contagious conjunctivitis |
| TxGNN Prediction Score | 0.9997 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 15 of 15) |
| Number of DINs | 15 (marketed: 15) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for loperamide hydrochloride: "In vitro and animal studies show that loperamide hydrochloride acts by slowing intestinal motility and by affecting water and electrolyte movement through the bowel. Loperamide binds to the opiate receptor in the gut wall." ([DailyMed: loperamide hydrochloride prescribing information, Major Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1be585e2-ef49-4210-8a2d-22a326e4cc1b), label version 2026-11-13; accessed 2026-12-21.) From general pharmacology, loperamide is a peripheral mu-opioid receptor agonist that acts on the myenteric neurons of the gut to slow motility.

No plausible mechanistic link to this disease was identified. Loperamide has no known antimicrobial, anti-inflammatory or antiviral activity relevant to the conjunctiva. The very high model score therefore looks like an artifact of how the model relates diseases and drugs, not a signal backed by clinical or literature evidence. The prediction cannot currently be considered reasonable on mechanistic grounds.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02016095 | PMS-LOPERAMIDE HYDROCHLORIDE SOLUTION.2MG/ML | LOPERAMIDE HYDROCHLORIDE | Marketed |
| 02132591 | TEVA-LOPERAMIDE | LOPERAMIDE HYDROCHLORIDE | Marketed |
| 02225182 | LOPERAMIDE-2 | LOPERAMIDE HYDROCHLORIDE | Marketed |
| 02228351 | PMS-LOPERAMIDE - CAPLET 2MG | LOPERAMIDE HYDROCHLORIDE | Marketed |
| 02230542 | IMODIUM QUICK DISSOLVE | LOPERAMIDE HYDROCHLORIDE | Marketed |
| 02238211 | RIVA-LOPERAMIDE | LOPERAMIDE HYDROCHLORIDE | Marketed |
| 02245185 | IMODIUM COMPLETE | LOPERAMIDE HYDROCHLORIDE; SIMETHICONE | Marketed |
| 02248994 | DIARRHEA RELIEF | LOPERAMIDE HYDROCHLORIDE | Marketed |
| 02256452 | DIARRHEA RELIEF | LOPERAMIDE HYDROCHLORIDE | Marketed |
| 02291800 | IMODIUM CALMING LIQUID | LOPERAMIDE HYDROCHLORIDE | Marketed |
| 02376016 | IMODIUM LIQUI-GELS | LOPERAMIDE HYDROCHLORIDE | Marketed |
| 02499517 | DIARRHEA RELIEF FAST DISSOLVE | LOPERAMIDE HYDROCHLORIDE | Marketed |
| 02544989 | JAMP LOPERAMIDE | LOPERAMIDE HYDROCHLORIDE | Marketed |
| 02552337 | DIARRHEA RELIEF LIQUID GELS | LOPERAMIDE HYDROCHLORIDE | Marketed |
| 02553139 | DIARRHEA RELIEF LIQUID GELS | LOPERAMIDE HYDROCHLORIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

Of the 15 licences, 14 are single-ingredient products and 1 is a combination product; all are valid. Only the first five are listed here.

## Safety Considerations

Please refer to the package insert for safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
There are no clinical trials or publications for acute contagious conjunctivitis, and no plausible mechanism links a gut-restricted opioid agonist to conjunctival infection or inflammation. The evidence level is L5 and the high score is unsupported.

**To proceed, the following is needed:**
- Any direct preclinical or clinical evidence for the predicted disease, together with a credible mechanistic rationale
- Mechanism-of-action data and package insert warnings and contraindications
- Assessment of whether an ocular route of administration would be feasible, since the available products are for oral use

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism-of-action data were not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: loperamide hydrochloride prescribing information, Major Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1be585e2-ef49-4210-8a2d-22a326e4cc1b) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

