---
layout: default
title: Cefazolin
parent: Model Prediction Only (L5)
nav_order: 164
evidence_level: L5
indication_count: 8
monitor_inn: "CEFAZOLIN"
predicted_indications: ["infectious otitis media", "bronchitis", "middle ear disease", "chronic otitis media", "suppurative otitis media", "otosalpingitis", "non-suppurative otitis media", "allergic otitis media"]
last_modified_at: 2026-11-24
description: "Cefazolin: predicted new indication infectious otitis media (evidence level L5). In Canada: 16 DINs (15 marketed)"
---

# Cefazolin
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

## Cefazolin: first-generation cephalosporin (bacterial cell wall synthesis inhibitor) → infectious otitis media
{: .text-alpha }

## One-Sentence Summary

Cefazolin is a first-generation cephalosporin antibiotic that inhibits bacterial cell wall synthesis.
The TxGNN model predicts it may be useful for **infectious otitis media**, but **no clinical trials** and only **2 publications** (a case report and an unrelated review) were retrieved, and neither directly studies cefazolin as a treatment for this disease.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | infectious otitis media |
| TxGNN Prediction Score | 0.9944 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 15 of 16; cancelled: 1) |
| Number of DINs | 16 (marketed: 15) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for cefazolin: "Cefazolin is an antibacterial drug. […] Cefazolin is a bactericidal agent that acts by inhibition of bacterial cell wall synthesis." ([DailyMed: Cefazolin (cefazolin sodium) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d91a8d13-99a0-4d87-88dc-71cbd37922b4), label version 2026-08-31; accessed 2026-11-19.) Cefazolin is known to be a first-generation cephalosporin that binds penicillin-binding proteins and blocks bacterial cell wall synthesis. It is active against streptococci and methicillin-susceptible *Staphylococcus aureus*, which can cause otitis media.

The mechanistic link is only partial. Cefazolin has limited activity against the most common otitis pathogens, *Haemophilus influenzae* and *Moraxella catarrhalis*. This weakens the rationale compared with agents designed to cover those organisms.

The retrieved literature does not close this gap. One paper is a 2025 pediatric case report of Gradenigo syndrome (a complication of otitis media) treated with a ceftazidime–cefazolin empiric combination. The other is a 1986 review of Stevens-Johnson syndrome management that mentions otitis media only incidentally. Neither studies cefazolin for infectious otitis media itself, so the evidence level is L5 (model prediction only).

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [39567876](https://pubmed.ncbi.nlm.nih.gov/39567876/) | 2025 | Case report | Annals of Otology, Rhinology, and Laryngology | Pediatric Gradenigo syndrome (petrous apicitis after acute otitis media) managed with empiric ceftazidime–cefazolin; a complicated condition, not uncomplicated otitis media, and a combination regimen |
| [3742953](https://pubmed.ncbi.nlm.nih.gov/3742953/) | 1986 | Review | Clinical Pharmacy | Review of Stevens-Johnson syndrome management; otitis media appears only as part of one patient's history, so it is not relevant to efficacy |

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02108119 | CEFAZOLIN FOR INJECTION | CEFAZOLIN (CEFAZOLIN SODIUM) | Marketed |
| 02108127 | CEFAZOLIN FOR INJECTION | CEFAZOLIN (CEFAZOLIN SODIUM) | Marketed |
| 02237138 | CEFAZOLIN FOR INJECTION, USP | CEFAZOLIN (CEFAZOLIN SODIUM) | Marketed |
| 02237140 | CEFAZOLIN FOR INJECTION, USP | CEFAZOLIN (CEFAZOLIN SODIUM) | Marketed |
| 02308932 | CEFAZOLIN FOR INJECTION USP | CEFAZOLIN (CEFAZOLIN SODIUM) | Marketed |
| 02308959 | CEFAZOLIN FOR INJECTION USP | CEFAZOLIN (CEFAZOLIN SODIUM) | Marketed |
| 02308967 | CEFAZOLIN FOR INJECTION USP | CEFAZOLIN (CEFAZOLIN SODIUM) | Marketed |
| 02401029 | CEFAZOLIN FOR INJECTION, USP | CEFAZOLIN (CEFAZOLIN SODIUM) | Marketed |
| 02437104 | CEFAZOLIN FOR INJECTION | CEFAZOLIN (CEFAZOLIN SODIUM) | Marketed |
| 02437112 | CEFAZOLIN FOR INJECTION | CEFAZOLIN (CEFAZOLIN SODIUM) | Marketed |
| 02437120 | CEFAZOLIN FOR INJECTION | CEFAZOLIN (CEFAZOLIN SODIUM) | Marketed |
| 02465469 | CEFAZOLIN SODIUM FOR INJECTION BP | CEFAZOLIN (CEFAZOLIN SODIUM) | Marketed |
| 02465477 | CEFAZOLIN SODIUM FOR INJECTION BP | CEFAZOLIN (CEFAZOLIN SODIUM) | Marketed |
| 02496313 | CEFAZOLIN IN DEXTROSE INJECTION, USP | CEFAZOLIN (CEFAZOLIN SODIUM) | Marketed |
| 02524791 | CEFAZOLIN SODIUM FOR INJECTION BP | CEFAZOLIN (CEFAZOLIN SODIUM) | Marketed |
| 02108135 | CEFAZOLIN FOR INJECTION | CEFAZOLIN (CEFAZOLIN SODIUM) | Cancelled post market |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The approved indication text is not recorded in the local data.

<!-- review:begin ca-lic-20261105-cefazolin-1 -->

> **Review correction (2026-11-05)**: Originally stated: "The approved indication text is not recorded in the local data. Sixteen single-ingredient licences are valid; this table lists five of them." Removed: the number or status of DINs stated here did not match the Health Canada DPD data (the Health Canada Drug Product Database as of 2026-11-05). The Quick Overview and the table under Canada Market Information show the current number and status of DINs. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261105-cefazolin-1 -->

<!-- review:begin ca-lsmpc-20261225-cefazolin-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for CEFAZOLIN FOR INJECTION (DIN 02108119), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> CEFAZOLIN FOR INJECTION (cefazolin sodium) is indicated in the treatment of the following infections when caused by susceptible strains of the listed organisms:
> Respiratory Tract Infections caused by Streptococcus pneumoniae, Klebsiella pneumoniae, Hemophilus influenzae, Staphylococcus aureus (penicillin-sensitive and penicillin-resistant) and group A beta- haemolytic streptococci.

Source: [CEFAZOLIN FOR INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082995.PDF), section 1 INDICATIONS; DIN 02108119; product monograph date 2025-12-29; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-cefazolin-1 -->

<!-- review:begin ca-lsmpcfr-20261225-cefazolin-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for CEFAZOLIN FOR INJECTION (DIN 02108119), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> CÉFAZOLINE POUR INJECTION (céfazoline sodique) est indiqué pour le traitement des infections ci-dessous causées par des souches de microorganismes sensibles :
> Infections des voies respiratoires causées par Streptococcus pneumoniæ, Klebsiella pneumoniæ, Hæmophilus influenzæ, Staphylococcus aureus (sensible ou résistant à la pénicilline) et par des streptocoques bêta-hémolytiques du groupe A.

Source: [CEFAZOLIN FOR INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00083287.PDF), section 1 INDICATIONS (French product monograph); DIN 02108119; product monograph date 2025-12-29; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-cefazolin-1 -->

## Safety Considerations

- **Drug Interactions**: The interaction check completed with 100 records. The first entries were rated Moderate for the aminoglycosides kanamycin, neomycin and streptomycin, and for picosulfuric acid. Other listed interactions (for example calcitriol, epinephrine, amphotericin B, mannitol, acetylsalicylic acid, amoxicillin, metformin and omeprazole) have an unknown severity level.

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is high, but there are no registered trials and no published study directly evaluating cefazolin for infectious otitis media. Cefazolin's spectrum also misses key otitis pathogens, so the clinical case is weak at this stage.

**To proceed, the following is needed:**
- Direct clinical or microbiological evidence of cefazolin efficacy in infectious otitis media, including coverage of *H. influenzae* and *M. catarrhalis*
- Comparison against guideline-recommended agents for otitis media
- Package insert warnings and contraindications from Health Canada
- Mechanism-of-action data from DrugBank

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "Sixteen single-ingredient licences are valid; this table lists five of them" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-11-19 | "Detailed mechanism-of-action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Cefazolin (cefazolin sodium) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d91a8d13-99a0-4d87-88dc-71cbd37922b4) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for CEFAZOLIN FOR INJECTION added as a quotation | Added a sourced section | [CEFAZOLIN FOR INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082995.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for CEFAZOLIN FOR INJECTION added as a quotation | Added a sourced section | [CEFAZOLIN FOR INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00083287.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

