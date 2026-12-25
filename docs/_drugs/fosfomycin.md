---
layout: default
title: Fosfomycin
parent: Model Prediction Only (L5)
nav_order: 413
evidence_level: L5
indication_count: 8
monitor_inn: "FOSFOMYCIN"
predicted_indications: ["uterine inflammatory disease", "xanthogranulomatous pyelonephritis", "epiglottitis", "urogenital tuberculosis", "laryngitis", "polyclonal hyperviscosity syndrome", "hyperamylasemia", "pyelitis"]
last_modified_at: 2026-11-24
description: "Fosfomycin: predicted new indication Uterine inflammatory disease (evidence level L5). Approved use: Urinary tract infection"
---

# Fosfomycin
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **8** 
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

## Fosfomycin: From Urinary Tract Infection to Uterine Inflammatory Disease
{: .text-alpha }

## One-Sentence Summary

Fosfomycin is an antibiotic that inhibits bacterial cell wall synthesis, and a relation to urinary tract infection is recorded in the knowledge graph.
The TxGNN model predicts it may be effective for **uterine inflammatory disease**,
but only **2 clinical trials** (both general pediatric pharmacokinetic studies) and **1 publication** (on cystitis in endometriosis patients) were retrieved, and none directly studies this disease.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Urinary tract infection (relation recorded in the knowledge graph; the local licence records contain no indication text) |
| Predicted New Indication | Uterine inflammatory disease |
| TxGNN Prediction Score | 0.9998 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 3 of 3) |
| Number of DINs | 3 (marketed: 3) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for fosfomycin: "CONTEPO is an antibacterial drug. […] Fosfomycin is an epoxide antibacterial drug that disrupts bacterial cell wall synthesis by covalently binding and inhibiting phosphoenolpyruvate transferase (MurA), thereby blocking the synthesis of peptidoglycan. Fosfomycin is bactericidal against Enterobacterales." ([DailyMed: Contepo (fosfomycin disodium) prescribing information, Meitheal Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=855574f2-39f8-43bc-a3d2-79dbb578cb94), label version 2025-11-04; accessed 2026-11-19.) Based on general knowledge, fosfomycin inhibits the bacterial enzyme MurA, an early step in cell wall synthesis, and has broad Gram-negative and Gram-positive activity. This could plausibly cover pathogens found in pelvic or uterine infections.

Uterine inflammatory disease is bacterial in many cases. The prediction comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. However, no study retrieved tests fosfomycin in uterine or pelvic infection, so the link is a hypothesis only.

The two trials are general pediatric pharmacokinetic studies of understudied drugs. The single publication concerns cystitis, a urinary condition, in women with endometriosis treated with dienogest. None of these evaluates uterine inflammatory disease, so the evidence level is L5.

---

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT01431326](https://clinicaltrials.gov/study/NCT01431326) | N/A | Completed | 3,520 | Pharmacokinetics of understudied drugs given to children as standard of care; not specific to uterine disease and no efficacy testing |
| [NCT04278404](https://clinicaltrials.gov/study/NCT04278404) | N/A | Recruiting | 5,000 | Umbrella PK/PD and safety study of understudied drugs in children; not specific to fosfomycin or uterine disease |

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [35653789](https://pubmed.ncbi.nlm.nih.gov/35653789/) | 2022 | Cohort | J Obstet Gynaecol | Dienogest-related cystitis in women with endometriosis after laparoscopic surgery; a urinary outcome, not uterine infection |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02240335 | MONUROL | FOSFOMYCIN (FOSFOMYCIN TROMETHAMINE) | Marketed |
| 02473801 | JAMP-FOSFOMYCIN | FOSFOMYCIN (FOSFOMYCIN TROMETHAMINE) | Marketed |
| 02488086 | IVOZFO | FOSFOMYCIN (FOSFOMYCIN SODIUM) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The DINs in the table above are single-ingredient products; the table shows the current status of each in the DPD.

<!-- review:begin ca-lic-20261201s-fosfomycin-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All three are valid single-ingredient licences." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-fosfomycin-1 -->

---

<!-- review:begin ca-lsmpc-20261225-fosfomycin-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for MONUROL (DIN 02240335), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> MONUROL® (fosfomycin tromethamine) is indicated for the treatment of acute uncomplicated lower urinary tract infections (acute cystitis) in women of 18 years of age and older caused by the following susceptible pathogens: Escherichia coli, Enterococcus faecalis.
> MONUROL is not indicated for the treatment of pyelonephritis or perinephric abscess.

Source: [MONUROL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084141.PDF), section 1 INDICATIONS; DIN 02240335; product monograph date 2026-04-01; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-fosfomycin-1 -->

<!-- review:begin ca-lsmpcfr-20261225-fosfomycin-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for MONUROL (DIN 02240335), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> MONUROLMD (fosfomycine trométramine) est indiqué pour le traitement des infections non compliquées des voies urinaires inférieures (cystites aiguës) chez les femmes âgées de 18 ans et plus, et qui sont causées par les pathogènes sensibles suivants : Escherichia coli, Enterococcus faecalis.
> MONUROL n’est pas indiqué pour le traitement de la pyélonéphrite ou du phlegmon périnéphrétique.

Source: [MONUROL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084142.PDF), section 1 INDICATIONS (French product monograph); DIN 02240335; product monograph date 2026-04-01; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-fosfomycin-1 -->

## Safety Considerations

- **Relations recorded in the knowledge graph (not label text)**: contraindication relations are recorded for kidney disease, pyoureter, *Clostridium difficile* colitis and perinatal necrotizing enterocolitis.
- **Drug Interactions** (3 found):
  - Balsalazide: Moderate
  - Picosulfuric acid: Moderate
  - Metoclopramide: Minor

Please refer to the package insert for warnings and label contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is high, but no retrieved trial or publication studies fosfomycin in uterine inflammatory disease. The existing evidence is indirect and unrelated to efficacy in this condition, so this remains a model prediction only.

**To proceed, the following is needed:**
- Studies or case data on fosfomycin in uterine or pelvic infection, including tissue penetration
- Detailed mechanism of action data
- Package insert warnings and contraindications from Health Canada
- Confirmation of formulations and routes, since the dosage forms are not listed in the licence records

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Contepo (fosfomycin disodium) prescribing information, Meitheal Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=855574f2-39f8-43bc-a3d2-79dbb578cb94) |
| 2026-12-01 | „All three are valid single-ingredient licences.“ → „The DINs in the table above are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for MONUROL added as a quotation | Added a sourced section | [MONUROL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084141.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for MONUROL added as a quotation | Added a sourced section | [MONUROL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084142.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

