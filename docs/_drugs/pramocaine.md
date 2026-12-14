---
layout: default
title: Pramocaine
parent: Model Prediction Only (L5)
nav_order: 760
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-15
description: "Pramocaine: predicted new indication Papillary conjunctivitis (evidence level L5). Approved use: Dermatitis, exanthem, tinea infections, otitis externa, hemorrhoids…"
monitor_inn: "Pramocaine"
predicted_indications: ["papillary conjunctivitis"]
---

# Pramocaine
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

## Pramocaine: From Dermatitis and Pruritic Skin Conditions to Papillary Conjunctivitis
{: .text-alpha }

## One-Sentence Summary

Pramocaine (pramoxine) is a topical surface anesthetic originally used for symptomatic relief of itch and pain in skin and mucosal conditions such as dermatitis, burns and hemorrhoids.
The TxGNN model predicts it may be effective for **papillary conjunctivitis**,
but **no clinical trials and no publications** currently support this direction, so it rests on model prediction alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Dermatitis, exanthem, tinea infections, otitis externa, hemorrhoids, burns, proctitis and related conditions (approved-indication text is not available for the Canadian licences) |
| Predicted New Indication | Papillary conjunctivitis |
| TxGNN Prediction Score | 0.9915 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 13 of 13) |
| Number of DINs | 13 (marketed: 13) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Currently, detailed mechanism of action data is not available in the data compiled for this report. Pramocaine is generally known as a topical surface anesthetic that blocks voltage-gated sodium channels in sensory nerve endings, which reduces itch and pain signalling.

Its original indications (dermatitis, rash, burns, hemorrhoids, otitis externa) mostly involve itch or pain. Papillary conjunctivitis, typically allergic or contact lens-related, also involves ocular itching and inflammation. A symptom-relief rationale is therefore plausible in principle.

This link is speculative, though, for three reasons:
- The high TxGNN score is a model-derived prediction, with no supporting trial or publication.
- Numbing the eye would not treat the underlying allergic or immune-mediated inflammation.
- Pramoxine products are not approved for eye use, and topical anesthetics can damage the cornea with repeated use.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- review:begin ca-lic-20261124b-pramocaine-1 -->

> **Review correction (2026-11-24)**: Originally stated: ", so those columns are left blank" Removed: it described the columns of the earlier licence table; the table under Canada Market Information is now generated from the Health Canada DPD data and shows each DIN's product name, active ingredients and status. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261124b-pramocaine-1 -->

The table below lists each DIN with its current status in the DPD. The data compiled for this report do not include dosage forms or approved-indication text.

<!-- review:begin ca-lic-20261106-pramocaine-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Twelve single-ingredient licences are currently valid in Canada." Removed: it described the products as single-ingredient or combination products in a way that did not match the Health Canada DPD data (the Health Canada Drug Product Database as of 2026-11-06). Revised 2026-11-24: the number of DINs and any reference to the earlier licence table, which showed only some of the DINs, were removed from the corrected sentence; the Quick Overview and the table under Canada Market Information show the current number and status of DINs. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261106-pramocaine-1 -->

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00770957 | PRAMOX HC CREAM | HYDROCORTISONE (HYDROCORTISONE ACETATE); PRAMOXINE HYDROCHLORIDE | Marketed |
| 01945904 | ANUSOL PLUS SUPPOSITORIES | PRAMOXINE HYDROCHLORIDE; ZINC SULFATE | Marketed |
| 01945912 | ANUSOL PLUS OINTMENT | PRAMOXINE HYDROCHLORIDE; ZINC SULFATE | Marketed |
| 01954210 | PRAMOX HC LOTION | HYDROCORTISONE (HYDROCORTISONE ACETATE); PRAMOXINE HYDROCHLORIDE | Marketed |
| 02234466 | PROCTODAN-HC OINTMENT | HYDROCORTISONE ACETATE; PRAMOXINE HYDROCHLORIDE; ZINC SULFATE | Marketed |
| 02236991 | GOLD BOND MEDICATED ANTI-ITCH CREAM | MENTHOL; PRAMOXINE HYDROCHLORIDE | Marketed |
| 02240105 | AVEENO ANTI-ITCH LOTION | CALAMINE; PRAMOXINE HYDROCHLORIDE | Marketed |
| 02240851 | PROCTODAN-HC SUPPOSITORIES | HYDROCORTISONE ACETATE; PRAMOXINE HYDROCHLORIDE; ZINC SULFATE | Marketed |
| 02246156 | POLYSPORIN ITCH RELIEF | PRAMOXINE HYDROCHLORIDE; ZINC ACETATE | Marketed |
| 02318482 | GOLD BOND ANTI-ITCH LOTION | DIMETHICONE; MENTHOL; PRAMOXINE HYDROCHLORIDE | Marketed |
| 02484889 | ITCH RELIEF MOISTURIZING CREAM | PRAMOXINE HYDROCHLORIDE | Marketed |
| 02486881 | ITCH RELIEF MOISTURIZING LOTION | PRAMOXINE HYDROCHLORIDE | Marketed |
| 02562243 | PREPARATION H CREAM | GLYCERINE; PHENYLEPHRINE HYDROCHLORIDE; PRAMOXINE HYDROCHLORIDE; WHITE PETROLATUM | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

All current products are for topical or rectal use, and none is an ophthalmic product.

## Safety Considerations

No label-based warnings, contraindications or drug interaction data were available in the data compiled for this report.

A knowledge-graph analysis flagged potential disease-level contraindication signals. These are model-derived, not label text, and likely reflect the combination products (for example, those containing hydrocortisone) rather than pramocaine alone. The flagged conditions include:
- **Infections:** fungal infections, dermatophytosis, herpes simplex (including herpes simplex keratitis), varicella zoster, measles and other infectious diseases
- **Cardiometabolic:** hypertension, diabetes mellitus and diabetic ketoacidosis, coronary artery disease, sudden cardiac arrest
- **Endocrine and other systemic:** adrenocortical insufficiency, Addison disease, hypothyroidism, osteoporosis, kidney disease
- **Others:** open-angle glaucoma, contact dermatitis, psychotic disorders, benign prostatic hyperplasia

Several of these (herpes simplex keratitis, glaucoma, infections) are especially relevant to any ocular use.

Ocular safety is the main unresolved concern. Repeated use of topical anesthetics on the eye can cause corneal toxicity, and no ophthalmic safety data exist for pramocaine.

For other safety information, please refer to the package insert.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by the TxGNN model score (L5), with no clinical trials or publications. The mechanistic link is speculative, no ophthalmic formulation exists, and the corneal safety risk is significant. Safety screening cannot proceed until the package insert data are obtained.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from Health Canada (a blocking gap)
- Confirmed mechanism of action data from DrugBank
- A literature and trial search for topical anesthetics or antipruritics in allergic or papillary conjunctivitis
- Preclinical ocular tolerability and corneal toxicity data
- An assessment of whether a suitable ophthalmic formulation and route is feasible
- Evidence that symptom relief, rather than treatment of underlying inflammation, would be clinically meaningful, compared with established options such as antihistamines and mast cell stabilizers

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "single-ingredient"; revised 2026-11-24 to remove the DIN count and the reference to the earlier licence table | Corrected (revised 2026-11-24; earlier version kept in the record) | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-11-24 | Removed: ", so those columns are left blank" | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

