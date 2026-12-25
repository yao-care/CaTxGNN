---
layout: default
title: Bacitracin
parent: Model Prediction Only (L5)
nav_order: 92
evidence_level: L5
indication_count: 10
monitor_inn: "BACITRACIN"
predicted_indications: ["punctate epithelial keratoconjunctivitis", "exposure keratitis", "non-human animal disease", "otitis externa", "postinfectious vasculitis", "post-bacterial disorder", "infective urethral stricture", "post-infectious syndrome", "infection-related hemolytic uremic syndrome", "Chagas cardiomyopathy"]
last_modified_at: 2026-11-24
description: "Bacitracin: predicted new indication punctate epithelial keratoconjunctivitis (evidence level L5). In Canada: 5 DINs (5 marketed)"
---

# Bacitracin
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

## Bacitracin: Cell wall synthesis–inhibiting topical antibiotic → punctate epithelial keratoconjunctivitis
{: .text-alpha }

## One-Sentence Summary

Bacitracin is a topical polypeptide antibiotic that acts against Gram-positive bacteria.
The TxGNN model predicts it may be useful for **punctate epithelial keratoconjunctivitis**,
but **no clinical trials and no publications** directly studying this disease were found, so the prediction rests on model output alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | punctate epithelial keratoconjunctivitis |
| TxGNN Prediction Score | 1.0000 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 5 of 5) |
| Number of DINs | 5 (marketed: 5) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of bacitracin as: C55-isoprenyl pyrophosphate inhibitor ([ChEMBL CHEMBL1200558 (bacitracin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200558), CC BY-SA 3.0; accessed 2026-11-19.) Bacitracin is generally known as a polypeptide antibiotic that inhibits bacterial cell wall synthesis and is most active against Gram-positive organisms. It is used in topical products, mainly ointments.

The prediction is plausibly an extension of bacitracin's use in superficial eye infections. However, punctate epithelial keratoconjunctivitis is often viral (for example adenoviral) or non-infectious (for example toxic), and a Gram-positive-directed antibiotic would be expected to offer limited benefit in those cases. The score is high (0.9999918937683104 before rounding), but a score is a model output and not evidence of clinical benefit. No study supports this specific use.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for punctate epithelial keratoconjunctivitis.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00584908 | BACITIN | BACITRACIN | Marketed |
| 00621366 | BIODERM OINTMENT | BACITRACIN; POLYMYXIN B (POLYMYXIN B SULFATE) | Marketed |
| 02236917 | OZONOL ANTIBIOTICS PLUS | BACITRACIN; LIDOCAINE HYDROCHLORIDE; POLYMYXIN B (POLYMYXIN B SULFATE) | Marketed |
| 02245571 | BACIJECT | BACITRACIN | Marketed |
| 02451026 | BACITRACIN OINTMENT | BACITRACIN (BACITRACIN ZINC) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The table above lists each DIN with its current status in the DPD.

<!-- review:begin ca-lic-20261106-bacitracin-1 -->

> **Review correction (2026-11-24)**: Originally stated: "All five listed authorizations are single-ingredient products with valid status." Removed: it described the products as single-ingredient or combination products in a way that did not match the Health Canada DPD data (the Health Canada Drug Product Database as of 2026-11-06). Revised 2026-11-24: the number of DINs and any reference to the earlier licence table, which showed only some of the DINs, were removed from the corrected sentence; the Quick Overview and the table under Canada Market Information show the current number and status of DINs. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261106-bacitracin-1 -->

<!-- review:begin ca-lsmpc-20261225-bacitracin-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for BACIJECT (DIN 02245571), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> BaciJect (Bacitracin for Injection USP) is indicated for:
> • The treatment of infants with pneumonia and empyema caused by staphylococci shown to be susceptible to the drug.
> • The treatment of secondarily infected wounds, ulcers, pyodermas and other superficial skin and eye infections when used as a topically applied solution.

Source: [BACIJECT — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00069588.PDF), section 1 INDICATIONS; DIN 02245571; product monograph date 2023-01-24; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-bacitracin-1 -->

<!-- review:begin ca-lsmpcfr-20261225-bacitracin-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for BACIJECT (DIN 02245571), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> BaciJect (Bacitracine pour injection USP) est indiqué pour :
> • Le traitement des nourrissons atteints de pneumonie ou d'empyème causés par des staphylocoques manifestement sensibles au médicament.
> • Des plaies secondairement infectées, des ulcères, des pyodermites et autres infections cutanées superficielles, de même que les infections superficielles de l'œil causées par des micro-organismes sensibles à la bacitracine, lorsqu'il est utilisé comme solution à application locale.

Source: [BACIJECT — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00069589.PDF), section 1 INDICATIONS (French product monograph); DIN 02245571; product monograph date 2023-01-24; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-bacitracin-1 -->

## Safety Considerations

Label-based warnings and contraindications were not available in the data compiled for this report. Please refer to the package insert for full safety information.

**Drug Interactions:** 84 interactions were identified in the interaction database. The main ones to note:
- **Major:** kanamycin, neomycin, streptomycin (other aminoglycosides, which raises concern for additive kidney and nerve toxicity), deferasirox, and the iodinated contrast agents diatrizoate, iodipamide, iodixanol and iohexol.
- **Moderate:** mesalazine, balsalazide, olsalazine, sulfasalazine, vancomycin, exenatide and picosulfuric acid.

**Conditions flagged as potential cautions (not from label text):** kidney disease, liver disease, myasthenia gravis and other neuromuscular junction disorders, epilepsy, and several eye conditions (such as herpes simplex keratitis, viral and fungal eye infections, glaucoma and ocular hypertension). These flags need to be checked against the official label before any clinical consideration.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no supporting trials or publications, and the likely causes of this condition (viral or non-infectious) do not match bacitracin's antibacterial mechanism. Evidence level is L5.

**To proceed, the following is needed:**
- Retrieval and review of the Health Canada package insert (warnings, contraindications, approved indications)
- Mechanism-of-action data
- Literature or clinical evidence that directly addresses punctate epithelial keratoconjunctivitis, including how often a bacterial cause is involved
- Confirmation that an ophthalmic formulation and route are available

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "single-ingredient"; revised 2026-11-24 to remove the DIN count and the reference to the earlier licence table | Corrected (revised 2026-11-24; earlier version kept in the record) | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-11-19 | "Detailed mechanism-of-action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1200558 (bacitracin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200558) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for BACIJECT added as a quotation | Added a sourced section | [BACIJECT — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00069588.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for BACIJECT added as a quotation | Added a sourced section | [BACIJECT — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00069589.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

