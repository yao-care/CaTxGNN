---
layout: default
title: Zolpidem
parent: Model Prediction Only (L5)
nav_order: 997
drugbank_id: DB00425
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
monitor_inn: "Zolpidem"
predicted_indications: ["benign paroxysmal torticollis of infancy", "agoraphobia"]
description: "Zolpidem: predicted new indication Benign paroxysmal torticollis of infancy (evidence level L5). In Canada: 12 DINs (12 marketed)"
---

# Zolpidem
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

## Zolpidem: Benign paroxysmal torticollis of infancy
{: .text-alpha }

## One-Sentence Summary

Zolpidem is a sedative-hypnotic originally used to treat insomnia.
The TxGNN model predicts it may be effective for **benign paroxysmal torticollis of infancy**, with **no registered clinical trials** and **20 publications** (including network meta-analyses and clinical guidelines) currently supporting this direction.
Because this predicted indication is essentially the same as the drug's established use, it is better seen as confirmation of an existing indication than as true repurposing.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Benign paroxysmal torticollis of infancy |
| TxGNN Prediction Score | 0.9926 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 12 of 12) |
| Number of DINs | 12 (marketed: 12) |
| Recommended Decision | Proceed with Guardrails |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for zolpidem: "Zolpidem is a GABA A receptor positive modulator presumed to exert its therapeutic effects in the short-term treatment of insomnia through binding to the benzodiazepine site of α1 subunit containing GABA A receptors, increasing the frequency of chloride channel opening resulting in the inhibition of neuronal excitation." ([DailyMed: Ambien (zolpidem tartrate) prescribing information, Cosette Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=747949c5-2c91-4909-8a07-71b6826f8e97), label version 2025-02-07; accessed 2026-11-19.) Based on the mechanistic assessment, zolpidem is a positive allosteric modulator of the GABA-A receptor with preferential affinity for the alpha-1 subunit. This produces sedative-hypnotic effects.

The publications reviewed describe zolpidem as a "Z-drug" (with zopiclone, eszopiclone and zaleplon) that is widely used for insomnia. They also note that it carries risks of cognitive impairment, falls, dependence and next-day impairment, particularly in older adults.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [35843245](https://pubmed.ncbi.nlm.nih.gov/35843245/) | 2022 | Network meta-analysis | Lancet | Compared pharmacological treatments for acute and long-term management of insomnia disorder in adults |
| [27998379](https://pubmed.ncbi.nlm.nih.gov/27998379/) | 2017 | Clinical practice guideline (AASM) | J Clin Sleep Med | Recommendations for individual drugs used to treat chronic insomnia in adults |
| [31880796](https://pubmed.ncbi.nlm.nih.gov/31880796/) | 2019 | RCT (Phase 3) | JAMA Netw Open | Lemborexant vs placebo and zolpidem extended release (active comparator) in older adults with insomnia |
| [34121443](https://pubmed.ncbi.nlm.nih.gov/34121443/) | 2021 | Network meta-analysis | J Manag Care Spec Pharm | Compared efficacy and safety of lemborexant with other insomnia treatments |
| [37549414](https://pubmed.ncbi.nlm.nih.gov/37549414/) | 2023 | Review | J Fam Pract | Insomnia is underrecognized and undertreated in primary care; treating it improves outcomes |
| [29487083](https://pubmed.ncbi.nlm.nih.gov/29487083/) | 2018 | Review | Pharmacol Rev | Z-drugs are effective but have side effects including cognitive impairment, tolerance, falls, abuse and dependence |
| [27751669](https://pubmed.ncbi.nlm.nih.gov/27751669/) | 2016 | Review | Clin Ther | Safety and efficacy of sleep medicines in older adults |
| [30058034](https://pubmed.ncbi.nlm.nih.gov/30058034/) | 2018 | Review | Drugs Aging | Pharmacological management recommendations for insomnia in elderly patients |
| [22424586](https://pubmed.ncbi.nlm.nih.gov/22424586/) | 2012 | Review | Expert Opin Pharmacother | Zolpidem is a benzodiazepine receptor agonist and the most widely prescribed hypnotic in the US |
| [16696581](https://pubmed.ncbi.nlm.nih.gov/16696581/) | 2006 | Review | CNS Drugs | Zolpidem extended-release, a dual-layer formulation for sleep onset and maintenance |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02370433 | SUBLINOX | ZOLPIDEM TARTRATE | Marketed |
| 02391678 | SUBLINOX | ZOLPIDEM TARTRATE | Marketed |
| 02434946 | APO-ZOLPIDEM ODT | ZOLPIDEM TARTRATE | Marketed |
| 02436159 | APO-ZOLPIDEM ODT | ZOLPIDEM TARTRATE | Marketed |
| 02436175 | PMS-ZOLPIDEM ODT | ZOLPIDEM TARTRATE | Marketed |
| 02436183 | PMS-ZOLPIDEM ODT | ZOLPIDEM TARTRATE | Marketed |
| 02472821 | MINT-ZOLPIDEM ODT | ZOLPIDEM TARTRATE | Marketed |
| 02472848 | MINT-ZOLPIDEM ODT | ZOLPIDEM TARTRATE | Marketed |
| 02537346 | PRO-ZOLPIDEM ODT | ZOLPIDEM TARTRATE | Marketed |
| 02537354 | PRO-ZOLPIDEM ODT | ZOLPIDEM TARTRATE | Marketed |
| 02540592 | JAMP ZOLPIDEM ODT | ZOLPIDEM TARTRATE | Marketed |
| 02540606 | JAMP ZOLPIDEM ODT | ZOLPIDEM TARTRATE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The DINs in the table above are single-ingredient products; the table shows the current status of each in the DPD. The licences also include other zolpidem ODT products from JAMP, PRO and PMS.

<!-- review:begin ca-lic-20261124b-zolpidem-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The remaining seven are other zolpidem ODT products" Reworded without the reference to the earlier licence table, which showed only some of the DINs (and without its counts); the products named are unchanged. The table under Canada Market Information is now generated from the Health Canada DPD data and lists every DIN in the data with its current status. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261124b-zolpidem-1 -->

<!-- review:begin ca-lic-20261201s-zolpidem-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Twelve valid single-ingredient licences are held in total." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-zolpidem-1 -->

---

<!-- review:begin ca-lsmpc-20261225-zolpidem-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for SUBLINOX (DIN 02370433), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> SUBLINOX (zolpidem) is indicated for short-term (usually not exceeding 7-10 days) use for:
>  treatment and symptomatic relief of insomnia characterized by difficulty in falling asleep

Source: [SUBLINOX — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00065109.PDF), section 1 INDICATIONS; DIN 02370433; product monograph date 2022-03-17; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-zolpidem-1 -->

<!-- review:begin ca-lsmpcfr-20261225-zolpidem-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for SUBLINOX (DIN 02370433), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> SUBLINOX (tartrate de zolpidem) est indiqué pour une courte durée (normalement ne pas dépasser 7 à 10 jours) :
> • en traitement et pour soulager les symptômes de l’insomnie caractérisée par une difficulté d’endormissement
> • des réveils nocturnes fréquents et/ou des réveils matinaux précoces.

Source: [SUBLINOX — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00065569.PDF), section 1 INDICATIONS (French product monograph); DIN 02370433; product monograph date 2022-03-17; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-zolpidem-1 -->

## Safety Considerations

- **Contraindication signals (from the knowledge graph, not label text)**: anxiety disorder, neurotic disorder, dysthymic disorder, liver disease, gallbladder disease, obstructive sleep apnea syndrome, sleep apnea syndrome, congenital central hypoventilation syndrome, amnestic disorder, retrograde amnesia, substance-related disorder, substance abuse/dependence, and attention deficit hyperactivity disorder.
- **Key warnings (from the mechanistic assessment)**: complex sleep behaviors (boxed warning), next-day impairment, and increased risk in older adults.
- **Drug interactions**: 100 interactions were identified. Major interactions include **morphine** and **liposomal morphine**. Moderate interactions include opium, bupropion, aprepitant, dexamethasone, cimetidine, clarithromycin, dronabinol, nabilone, metoclopramide, miconazole and clotrimazole. The risk is greatest with other CNS depressants.

Please refer to the package insert for the full label warnings and contraindications.

---

## Other Predicted Indications (Low Evidence)

| Predicted Indication | TxGNN Score | Evidence Level | Decision | Comment |
|------|------|------|------|------|
| Benign paroxysmal torticollis of infancy | 0.9926 | L5 | Hold | No plausible mechanistic link. The condition is self-limiting and sedative-hypnotics raise safety concerns in infants. |
| Agoraphobia | 0.9925 | L5 | Hold | Only a weak rationale. Zolpidem has minimal anxiolytic activity, first-line treatments are established, and Z-drugs carry dependence and misuse potential. |

---

## Conclusion and Next Steps

**Decision: Proceed with Guardrails**

**Rationale:**
The predicted indication essentially matches zolpidem's established use in insomnia, and it is supported by network meta-analyses and clinical guidelines. It is also listed in the Health Canada Drug Product Database (DPD). No clinical trials are registered for this specific predicted indication, and the safety burden is significant.

<!-- review:begin ca-lic-20261201s-zolpidem-2 -->

> **Review correction (2026-12-01)**: Originally stated: "It is also marketed in Canada under 12 licences." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-zolpidem-2 -->

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Detailed mechanism of action data from DrugBank
- Approved indication text and dosage forms for the Canadian licences
- A risk-management plan for complex sleep behaviors, next-day impairment, use in older adults, and co-prescription with CNS depressants and opioids
- If true repurposing is intended, a clearly distinct target indication, since the two other predictions (benign paroxysmal torticollis of infancy and agoraphobia) lack supporting evidence and should remain on hold

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data was not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Ambien (zolpidem tartrate) prescribing information, Cosette Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=747949c5-2c91-4909-8a07-71b6826f8e97) |
| 2026-11-24 | Reworded: "The remaining seven are other zolpidem ODT products" | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-01 | „Twelve valid single-ingredient licences are held in total.“ → „The DINs in the table above are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-01 | „It is also marketed in Canada under 12 licences.“ → „It is also listed in the Health Canada Drug Product Database (DPD).“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for SUBLINOX added as a quotation | Added a sourced section | [SUBLINOX — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00065109.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for SUBLINOX added as a quotation | Added a sourced section | [SUBLINOX — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00065569.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

