---
layout: default
title: Ceftriaxone
parent: Model Prediction Only (L5)
nav_order: 170
evidence_level: L5
indication_count: 5
monitor_inn: "CEFTRIAXONE"
predicted_indications: ["polyclonal hyperviscosity syndrome", "hyperamylasemia", "congenital analbuminemia", "blood group incompatibility", "chronic otitis media"]
last_modified_at: 2026-11-24
description: "Ceftriaxone: predicted new indication polyclonal hyperviscosity syndrome (evidence level L5). In Canada: 13 DINs (13 marketed)"
---

# Ceftriaxone
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **5** 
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

## Ceftriaxone: Third-generation cephalosporin antibiotic → polyclonal hyperviscosity syndrome
{: .text-alpha }

## One-Sentence Summary

Ceftriaxone is an injectable cephalosporin antibiotic that is already marketed in Canada.
The TxGNN model predicts it may be relevant to **polyclonal hyperviscosity syndrome**, with a score of **0.9939**.
The data compiled for this report contain **no clinical trials and no publications** on this prediction, so the evidence is **model prediction only**.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | polyclonal hyperviscosity syndrome |
| TxGNN Prediction Score | 0.9939 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 13 of 13) |
| Number of DINs | 13 (marketed: 13) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for ceftriaxone: "Ceftriaxone is an antibacterial drug. […] Ceftriaxone is a bactericidal agent that acts by inhibition of bacterial cell wall synthesis. Ceftriaxone has activity in the presence of some beta-lactamases, both penicillinases and cephalosporinases, of Gram-negative and Gram-positive bacteria." ([DailyMed: Ceftriaxone And Dextrose (ceftriaxone) prescribing information, B. Braun Medical Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=67153914-16bc-490d-82d7-638061618467), label version 2022-01-13; accessed 2026-11-19.) Ceftriaxone is a bactericidal beta-lactam antibiotic that kills bacteria by interfering with cell-wall synthesis.

Polyclonal hyperviscosity syndrome is a different kind of problem. It is a rheologic disorder in which high levels of immunoglobulins or other proteins make the blood abnormally thick. It is not an infection, and an antibacterial would not be expected to act on the cause.

We found **no plausible mechanistic link** between the drug and this condition. The high TxGNN score comes from network-based pattern matching and has no clinical or literature support. It should be read as a hypothesis-generating signal only.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02289695 | CEFTRIAXONE FOR INJECTION | CEFTRIAXONE (CEFTRIAXONE SODIUM) | Marketed |
| 02289709 | CEFTRIAXONE FOR INJECTION | CEFTRIAXONE (CEFTRIAXONE SODIUM) | Marketed |
| 02292262 | CEFTRIAXONE SODIUM FOR INJECTION BP | CEFTRIAXONE (CEFTRIAXONE SODIUM) | Marketed |
| 02292270 | CEFTRIAXONE SODIUM FOR INJECTION BP | CEFTRIAXONE (CEFTRIAXONE SODIUM) | Marketed |
| 02292289 | CEFTRIAXONE SODIUM FOR INJECTION BP | CEFTRIAXONE (CEFTRIAXONE SODIUM) | Marketed |
| 02292297 | CEFTRIAXONE SODIUM FOR INJECTION BP | CEFTRIAXONE (CEFTRIAXONE SODIUM) | Marketed |
| 02325594 | CEFTRIAXONE SODIUM FOR INJECTION BP | CEFTRIAXONE (CEFTRIAXONE SODIUM) | Marketed |
| 02325616 | CEFTRIAXONE SODIUM FOR INJECTION BP | CEFTRIAXONE (CEFTRIAXONE SODIUM) | Marketed |
| 02325624 | CEFTRIAXONE SODIUM FOR INJECTION BP | CEFTRIAXONE (CEFTRIAXONE SODIUM) | Marketed |
| 02325632 | CEFTRIAXONE SODIUM FOR INJECTION BP | CEFTRIAXONE (CEFTRIAXONE SODIUM) | Marketed |
| 02409968 | CEFTRIAXONE FOR INJECTION | CEFTRIAXONE (CEFTRIAXONE SODIUM) | Marketed |
| 02499711 | CEFTRIAXONE INJECTION, USP | CEFTRIAXONE (CEFTRIAXONE SODIUM) | Marketed |
| 02499738 | CEFTRIAXONE INJECTION, USP | CEFTRIAXONE (CEFTRIAXONE SODIUM) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The ceftriaxone DINs in the table above are single-ingredient injectable products; the table shows the current status of each in the DPD. The licence table is generated separately by the site program.

<!-- review:begin ca-lic-20261201s-ceftriaxone-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Ceftriaxone is marketed in Canada as a single-ingredient injectable product. All licences on record are valid, and none are cancelled." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-ceftriaxone-1 -->

<!-- review:begin ca-lsmpc-20261225-ceftriaxone-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for CEFTRIAXONE FOR INJECTION (DIN 02289695), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Ceftriaxone for Injection is indicated for the treatment of the following infections when caused by susceptible strains of the designated micro-organisms:
> • Lower Respiratory tract infections caused by E. coli, H. influenzae, K. pneumoniae and species, Staph. aureus, Strep. pneumoniae and species (excluding enterococci).
> • Urinary tract infections (complicated and uncomplicated) caused by E. coli, Klebsiella species, P. mirabilis and P. vulgaris.
> • Bacterial Septicemia caused by E. coli, H. influenzae, K. pneumoniae, Staph. aureus and Strep.

Source: [CEFTRIAXONE FOR INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00071552.PDF), section 1 INDICATIONS; DIN 02289695; product monograph date 2023-05-15; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-ceftriaxone-1 -->

<!-- review:begin ca-lsmpcfr-20261225-ceftriaxone-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for CEFTRIAXONE FOR INJECTION (DIN 02289695), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> La Ceftriaxone pour injection est indiquée pour le traitement des infections indiquées ci-dessous, lorsque celles-ci sont causées par des souches sensibles des germes énumérés :
> • Infections des voies respiratoires inférieures causées par E. coli, H. influenzae, K. pneumoniae et espèces, Staphylococcus aureus, Streptococcus pneumoniae et espèces (à l’exception des entérocoques).
> • Infections urinaires (avec ou sans complications) causées par E. coli, des espèces de Klebsiella, P.

Source: [CEFTRIAXONE FOR INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00071894.PDF), section 1 INDICATIONS (French product monograph); DIN 02289695; product monograph date 2023-05-15; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-ceftriaxone-1 -->

## Safety Considerations

- **Drug Interactions** (100 interactions were found in total; the main ones are listed below):
  - **Major:** calcium-containing products (calcium chloride, calcium gluconate, calcium glucoheptonate).
  - **Moderate:** aminoglycosides (kanamycin, neomycin, streptomycin) and picosulfuric acid.

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a model score. There are no clinical trials or publications, and no credible mechanism links an antibacterial to a protein-driven hyperviscosity disorder. At Evidence Level L5, the risks of exposing patients to an antibiotic with no expected benefit outweigh any potential value.

**To proceed, the following is needed:**
- A plausible mechanistic hypothesis, supported by preclinical or laboratory data
- Any published case-level or observational data on ceftriaxone in this condition
- Detailed mechanism-of-action data for ceftriaxone
- Package insert warnings and contraindications from Health Canada, for a safety review

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data for ceftriaxone are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Ceftriaxone And Dextrose (ceftriaxone) prescribing information, B. Braun Medical Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=67153914-16bc-490d-82d7-638061618467) |
| 2026-12-01 | „Ceftriaxone is marketed in Canada as a single-ingredient injectable product. All licences…“ → „The ceftriaxone DINs in the table above are single-ingredient injectable products; the ta…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for CEFTRIAXONE FOR INJECTION added as a quotation | Added a sourced section | [CEFTRIAXONE FOR INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00071552.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for CEFTRIAXONE FOR INJECTION added as a quotation | Added a sourced section | [CEFTRIAXONE FOR INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00071894.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

