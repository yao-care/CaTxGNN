---
layout: default
title: Terconazole
parent: Model Prediction Only (L5)
nav_order: 898
evidence_level: L5
indication_count: 8
last_modified_at: 2026-11-24
monitor_inn: "TERCONAZOLE"
predicted_indications: ["trichomonal vulvovaginitis", "vulvitis", "postmenopausal atrophic vaginitis", "herpetic vulvovaginitis", "ulceration of vulva", "vulvar neoplasm", "vaginal discharge", "bacterial vaginosis"]
description: "Terconazole: predicted new indication Trichomonal vulvovaginitis (evidence level L5). In Canada: 1 DIN (1 marketed)"
---

# Terconazole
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

## Terconazole: Trichomonal vulvovaginitis
{: .text-alpha }

## One-Sentence Summary

Terconazole is a topical triazole antifungal listed in the Health Canada Drug Product Database (DPD).
The TxGNN model predicts it may be effective for **trichomonal vulvovaginitis** (score 0.9986), but **no clinical trials** and **no studies that directly examine this condition** were found, so the prediction remains model-only.

<!-- review:begin ca-lic-20261201s-terconazole-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Terconazole is a topical triazole antifungal that is currently marketed in Canada." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-terconazole-1 -->

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Trichomonal vulvovaginitis |
| TxGNN Prediction Score | 0.9986 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for terconazole: "Terconazole is an antifungal agent. […] Terconazole inhibits the enzyme cytochrome P450 14α-demethylase which leads to inhibition of ergosterol synthesis, an essential component of the fungal cell membrane Activity in vitro Terconazole exhibits fungicidal activity in vitro against Candida albicans." ([DailyMed: Terconazole Vaginal Cream 0.8% (terconazole) prescribing information, E. Fougera & Co. a division of Fougera Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f59448bd-f730-46d2-a785-c2d6205579ff), label version 2026-01-28; accessed 2026-11-19.) Based on known pharmacology, terconazole is a triazole antifungal. It inhibits fungal lanosterol 14-alpha-demethylase (CYP51), which blocks ergosterol synthesis in the fungal cell membrane.

This mechanism does not carry over well to trichomonal infection. *Trichomonas vaginalis* is a protozoan, and it lacks ergosterol-dependent membrane biology comparable to fungi. No plausible mechanistic link to terconazole was identified. The very high TxGNN score most likely reflects the drug's closeness to other genital-tract infection conditions in the model's network, not a true pharmacological effect. Standard therapy for this infection is a nitroimidazole (metronidazole or tinidazole).

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [10546257](https://pubmed.ncbi.nlm.nih.gov/10546257/) | 1999 | Review | The Nurse Practitioner | General overview of lower genital tract infections of bacterial, fungal and protozoal origin, including symptoms and management. It does not report terconazole data for trichomonal infection. |
| [6617296](https://pubmed.ncbi.nlm.nih.gov/6617296/) | 1983 | Review | Chemotherapy | Describes terconazole as a broad-spectrum triazole antifungal with strong in vitro activity against yeasts and filamentous fungi. It reports no activity against protozoa. |

Neither publication directly studies terconazole in trichomonal vulvovaginitis.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02247651 | TARO-TERCONAZOLE | TERCONAZOLE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The DINs in the table above are single-ingredient products; the table shows the current status of each in the DPD.

<!-- review:begin ca-lic-20261201s-terconazole-2 -->

> **Review correction (2026-12-01)**: Originally stated: "Terconazole has one valid single-ingredient licence in Canada, and the drug is marketed." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-terconazole-2 -->

<!-- review:begin ca-lsmpc-20261225-terconazole-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for TARO-TERCONAZOLE (DIN 02247651), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> TARO-TERCONAZOLE (terconazole) Vaginal Cream 0.4% is indicated for the local treatment of vulvovaginal candidiasis (moniliasis). The diagnosis of monilial infection should be confirmed by

Source: [TARO-TERCONAZOLE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00064148.PDF), section 1 INDICATIONS; DIN 02247651; product monograph date 2021-12-23; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-terconazole-1 -->

<!-- review:begin ca-lsmpcfr-20261225-terconazole-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for TARO-TERCONAZOLE (DIN 02247651), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> La crème vaginale TARO-TERCONAZOLE (terconazole) à 0,4 % est indiquée pour le traitement local de la candidose (moniliase) vulvovaginale. On devrait confirmer le diagnostic de la candidose par l’examen microscopique d’un frottis au KOH et/ou par une culture.

Source: [TARO-TERCONAZOLE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00065472.PDF), section 1 INDICATIONS (French product monograph); DIN 02247651; product monograph date 2021-12-23; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-terconazole-1 -->

## Safety Considerations

Please refer to the package insert for safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a model score alone. No clinical trials or direct studies support it, and the drug's antifungal mechanism offers no plausible action against a protozoal pathogen. Established nitroimidazole therapy already exists for this infection.

**To proceed, the following is needed:**
- In vitro data showing any activity of terconazole against *Trichomonas vaginalis*
- Detailed mechanism-of-action data
- Package insert warnings and contraindications from Health Canada, which are needed for safety screening
- Preclinical or early clinical evidence directly addressing this condition before any further consideration

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Terconazole Vaginal Cream 0.8% (terconazole) prescribing information, E. Fougera & Co. a division of Fougera Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f59448bd-f730-46d2-a785-c2d6205579ff) |
| 2026-12-01 | „Terconazole is a topical triazole antifungal that is currently marketed in Canada.“ → „Terconazole is a topical triazole antifungal listed in the Health Canada Drug Product Dat…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-01 | „Terconazole has one valid single-ingredient licence in Canada, and the drug is marketed.“ → „The DINs in the table above are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for TARO-TERCONAZOLE added as a quotation | Added a sourced section | [TARO-TERCONAZOLE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00064148.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for TARO-TERCONAZOLE added as a quotation | Added a sourced section | [TARO-TERCONAZOLE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00065472.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

