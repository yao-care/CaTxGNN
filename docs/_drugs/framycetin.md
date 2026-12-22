---
layout: default
title: Framycetin
parent: Model Prediction Only (L5)
nav_order: 417
drugbank_id: DB00452
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
description: "Framycetin: predicted new indication Sclerosing cholangitis (evidence level L5). Approved use: Not specified in the Canadian licence data compiled for this report"
monitor_inn: "Framycetin"
predicted_indications: ["sclerosing cholangitis", "urinary tract infection (disease)", "congenital prothrombin deficiency", "Ureaplasma urethritis", "gonococcal urethritis", "uterine inflammatory disease", "xanthogranulomatous pyelonephritis"]
---

# Framycetin
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **7** 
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

## Framycetin: From an Antibacterial Aminoglycoside to Sclerosing Cholangitis
{: .text-alpha }

## One-Sentence Summary

Framycetin is an aminoglycoside antibiotic marketed in Canada in several topical products (nasal spray, ointment, suppositories and combination-type preparations). The TxGNN model predicts it may be effective for **sclerosing cholangitis**, but **no clinical trials and no publications** were found to support this prediction. The evidence is model prediction only.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not specified in the Canadian licence data compiled for this report |
| Predicted New Indication | Sclerosing cholangitis |
| TxGNN Prediction Score | 0.9966 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 5 of 5) |
| Number of DINs | 5 (marketed: 5) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

Currently, detailed mechanism of action data is not available for framycetin. Based on known information, framycetin is an aminoglycoside antibiotic, a class that inhibits bacterial protein synthesis by binding the 30S ribosomal subunit. It is poorly absorbed when taken orally, so any effect would stay mostly within the gut.

That property offers a speculative link to sclerosing cholangitis. Oral vancomycin is being explored in primary sclerosing cholangitis on the "gut-liver axis" idea, in which changes in intestinal flora may influence bile duct inflammation. A poorly absorbed antibiotic could act in a similar way.

This link rests only on the TxGNN prediction. The high score is not corroborated by any trial or publication. It should be treated as a hypothesis to test, not as supported efficacy.

**Other predictions in the list** (all L5, all Hold):

| Predicted Indication | TxGNN Score | Assessment |
|------|------|------|
| Urinary tract infection | 0.9942 | Biologically plausible class effect (other aminoglycosides are used), but poor systemic absorption means inadequate urinary levels |
| Congenital prothrombin deficiency | 0.9941 | No plausible mechanism; likely a TxGNN model (deep learning) artifact |
| Ureaplasma urethritis | 0.9928 | Weak link; tetracyclines or macrolides are usual treatment |
| Gonococcal urethritis | 0.9928 | Class-level rationale only; not a recognized treatment |
| Uterine inflammatory disease | 0.9918 | Class-level rationale in polymicrobial infections; tissue levels doubtful |
| Xanthogranulomatous pyelonephritis | 0.9918 | Renal tissue penetration implausible; nephrotoxicity is a class concern |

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
| 02224623 | SOFRACORT | DEXAMETHASONE (DEXAMETHASONE SODIUM METASULPHOBENZOATE); FRAMYCETIN SULFATE; GRAMICIDIN | Marketed |
| 02224860 | SOFRAMYCIN NASAL SPRAY | FRAMYCETIN SULFATE; GRAMICIDIN; PHENYLEPHRINE HYDROCHLORIDE | Marketed |
| 02226383 | TEVA-PROCTOSONE | DIBUCAINE HYDROCHLORIDE; ESCULIN; FRAMYCETIN SULFATE; HYDROCORTISONE (HYDROCORTISONE ACETATE) | Marketed |
| 02247322 | PROCTOL OINTMENT | DIBUCAINE HYDROCHLORIDE; ESCULIN; FRAMYCETIN SULFATE; HYDROCORTISONE | Marketed |
| 02247882 | PROCTOL SUPPOSITORIES | DIBUCAINE HYDROCHLORIDE; ESCULIN; FRAMYCETIN SULFATE; HYDROCORTISONE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The table above lists each DIN with its current status in the DPD. The product names suggest nasal, ointment and suppository forms.

<!-- review:begin ca-lic-20261106-framycetin-1 -->

> **Review correction (2026-11-24)**: Originally stated: "All five licences are valid and single-ingredient." Removed: it described the products as single-ingredient or combination products in a way that did not match the Health Canada DPD data (the Health Canada Drug Product Database as of 2026-11-06). Revised 2026-11-24: the number of DINs and any reference to the earlier licence table, which showed only some of the DINs, were removed from the corrected sentence; the Quick Overview and the table under Canada Market Information show the current number and status of DINs. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261106-framycetin-1 -->

---

## Safety Considerations

Please refer to the package insert for safety information.

No drug interactions were found in the data compiled for this report. As a class concern, aminoglycosides can be nephrotoxic and ototoxic, which matters if systemic exposure were increased.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by the TxGNN score (0.9966), with no clinical trials or publications. The mechanism is speculative, and the available Canadian products are topical forms that do not match the likely route needed for a biliary or gut-liver indication.

**To proceed, the following is needed:**
- Mechanism of action data and a review of the gut-liver axis rationale
- A literature search for aminoglycosides or gut-restricted antibiotics in sclerosing cholangitis
- Package insert warnings and contraindications from Health Canada, and the approved indications for each DIN
- Route and formulation compatibility assessment (current products are topical, not oral)
- Preclinical or pilot evidence before any clinical development

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "and single-ingredient"; revised 2026-11-24 to remove the DIN count and the reference to the earlier licence table | Corrected (revised 2026-11-24; earlier version kept in the record) | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

