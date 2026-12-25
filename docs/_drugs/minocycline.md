---
layout: default
title: Minocycline
parent: Model Prediction Only (L5)
nav_order: 619
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
monitor_inn: "MINOCYCLINE"
predicted_indications: ["punctate epithelial keratoconjunctivitis", "exposure keratitis"]
description: "Minocycline: predicted new indication Punctate epithelial keratoconjunctivitis (evidence level L5). In Canada: 3 DINs (3 marketed)"
---

# Minocycline
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **2** 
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

## Minocycline: Punctate epithelial keratoconjunctivitis
{: .text-alpha }

## One-Sentence Summary

Minocycline is a tetracycline-class antibiotic originally used for infections such as urinary tract infection, bronchitis, gonorrhea and periodontitis, as well as for acne.
The TxGNN model predicts it may be effective for **punctate epithelial keratoconjunctivitis**,
but currently there are **0 clinical trials** and **0 publications** in the data compiled for this report, so the prediction rests on the model score alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Punctate epithelial keratoconjunctivitis |
| TxGNN Prediction Score | 0.9963 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 3 of 3) |
| Number of DINs | 3 (marketed: 3) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of minocycline as: Bacterial 70S ribosome inhibitor ([ChEMBL CHEMBL1200881 (minocycline hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200881), CC BY-SA 3.0; accessed 2026-12-01.) Based on known information, minocycline is a tetracycline-class antibiotic. Its efficacy in bacterial infections and acne is established, and mechanistically it may be applicable to inflammatory conditions of the ocular surface.

The plausible mechanisms below come from general knowledge of the drug, not from the data compiled for this report. They include anti-inflammatory activity (inhibition of matrix metalloproteinase-9 and reduced cytokine production) and antimicrobial activity against bacteria on the ocular surface. Tetracycline-class drugs are already used for ocular surface inflammation, which makes the prediction biologically plausible.

This link cannot be verified from the supplied data. The second-ranked prediction, **exposure keratitis** (score 0.9920), is even more speculative. Its main cause is corneal drying from incomplete eyelid closure, and lubrication and protection are the primary management. Any benefit from minocycline would be secondary, through reduced inflammation or prevention of secondary infection.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02084090 | MINOCYCLINE | MINOCYCLINE (MINOCYCLINE HYDROCHLORIDE) | Marketed |
| 02084104 | MINOCYCLINE | MINOCYCLINE (MINOCYCLINE HYDROCHLORIDE) | Marketed |
| 02278219 | ARESTIN MICROSPHERES | MINOCYCLINE (MINOCYCLINE HYDROCHLORIDE) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-minocycline-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for ARESTIN MICROSPHERES (DIN 02278219), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> ARESTIN MICROSPHERES (minocycline hydrochloride) is indicated:
> • as an adjunct to scaling and root planning (SRP) procedures to decrease pocket depth (PD) in adult patients with chronic periodontitis.

Source: [ARESTIN MICROSPHERES — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00076801.PDF), section 1 INDICATIONS; DIN 02278219; product monograph date 2024-08-15; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-minocycline-1 -->

<!-- review:begin ca-lsmpcfr-20261225-minocycline-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for ARESTIN MICROSPHERES (DIN 02278219), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> ARESTIN MICROSPHERES (chlorhydrate de minocycline) est indiqué:
> • comme traitement adjuvant au détartrage et au surfaçage radiculaire (DSR) pour réduire la profondeur de la poche parodontale chez les adultes présentant une parodontite chronique.

Source: [ARESTIN MICROSPHERES — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00081604.PDF), section 1 INDICATIONS (French product monograph); DIN 02278219; product monograph date 2024-08-15; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-minocycline-1 -->

## Safety Considerations

- **Disease associations flagged as contraindications in the knowledge graph** (not taken from label text): kidney disease, pyoureter, liver disease, gallbladder disease, *Clostridium difficile* colitis, perinatal necrotizing enterocolitis, pseudotumor cerebri, intracranial hypertension, and dyskinesia of esophagus.
- **Drug Interactions**: the interaction query was completed, with 100 interactions in total; 20 are listed in the data compiled for this report.
  - **Major**: isotretinoin and acitretin. Minocycline is also associated with intracranial hypertension, as noted above.
  - **Moderate**: ethinylestradiol, amoxicillin, ampicillin, aminolevulinic acid (topical), sodium citrate, calcium acetate, calcium phosphate, balsalazide, bismuth subcitrate potassium, brentuximab vedotin, cannabidiol, and the asparaginase products (*E. coli*, *Erwinia chrysanthemi*, and calaspargase pegol).
  - **Minor**: acetazolamide, hydrochlorothiazide, amiloride and bumetanide.

Package insert warnings and contraindications for the Canadian products have not been retrieved. Please refer to the package insert for full safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a high model score (0.9963) but no supporting clinical trials or publications (evidence level L5). Mechanism of action data and Canadian label safety information are also missing, so the prediction cannot yet be assessed beyond the model output.

**To proceed, the following is needed:**
- A systematic literature search on minocycline (oral or topical ocular) for punctate epithelial keratoconjunctivitis and related ocular surface inflammation
- Detailed mechanism of action data (MOA)
- Health Canada package insert warnings and contraindications, to complete safety screening
- Approved indication text and dosage forms for the three DINs
- Assessment of route compatibility, since no ocular formulation is identified in the Canadian licence data
- A review of the knowledge-graph contraindications (for example intracranial hypertension) against the planned patient population

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt (revised 2026-12-01; earlier version kept in the record) | [ChEMBL CHEMBL1200881 (minocycline hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200881) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for ARESTIN MICROSPHERES added as a quotation | Added a sourced section | [ARESTIN MICROSPHERES — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00076801.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for ARESTIN MICROSPHERES added as a quotation | Added a sourced section | [ARESTIN MICROSPHERES — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00081604.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

