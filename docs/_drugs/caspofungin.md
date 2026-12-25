---
layout: default
title: Caspofungin
parent: Model Prediction Only (L5)
nav_order: 162
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Caspofungin: predicted new indication Gastrin secretion abnormality (evidence level L5). Approved use: Esophageal candidiasis, candidemia"
monitor_inn: "Caspofungin"
predicted_indications: ["gastrin secretion abnormality"]
---

# Caspofungin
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

## Caspofungin: From Esophageal Candidiasis and Candidemia to Gastrin Secretion Abnormality
{: .text-alpha }

## One-Sentence Summary

Caspofungin is an echinocandin antifungal originally used to treat esophageal candidiasis and candidemia.
The TxGNN model predicts it may be effective for **gastrin secretion abnormality**, but **0 clinical trials** and **0 publications** support this prediction, so it is a computational signal only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Esophageal candidiasis, candidemia |
| Predicted New Indication | Gastrin secretion abnormality |
| TxGNN Prediction Score | 0.9944 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 5 of 6; cancelled: 1) |
| Number of DINs | 6 (marketed: 5) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for caspofungin: "Caspofungin is an echinocandin antifungal drug. […] Caspofungin, an echinocandin, inhibits the synthesis of beta (1,3)-D-glucan, an essential component of the cell wall of susceptible Aspergillus species and Candida species. Beta (1,3)-D-glucan is not present in mammalian cells." ([DailyMed: Cancidas (caspofungin acetate) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3bad23a6-09a6-4194-9182-093ed61bc71c), label version 2024-10-11; accessed 2026-11-19.) Caspofungin is known to inhibit beta-(1,3)-D-glucan synthase, an enzyme that fungi need to build their cell walls. This explains its efficacy against Candida infections.

The relationship between the original and new indications is weak. Gastrin is a hormone regulating gastric acid secretion, and humans have no beta-(1,3)-D-glucan synthase pathway. The review of the data found no known mechanism linking caspofungin to gastrin regulation.

The high TxGNN score (0.9944) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. It should be treated as a hypothesis only.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

The table below lists each DIN with its current status in the DPD.

<!-- review:begin ca-lic-20261105-caspofungin-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Six valid single-ingredient authorizations are listed in Canada. The five main ones are shown below." Removed: the number or status of DINs stated here did not match the Health Canada DPD data (the Health Canada Drug Product Database as of 2026-11-05). The Quick Overview and the table under Canada Market Information show the current number and status of DINs. Revised 2026-11-24: the number of DINs and any reference to the earlier licence table, which showed only some of the DINs, were removed from the corrected sentence. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261105-caspofungin-1 -->

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02244266 | CANCIDAS | CASPOFUNGIN (CASPOFUNGIN ACETATE) | Marketed |
| 02460947 | CASPOFUNGIN FOR INJECTION | CASPOFUNGIN (CASPOFUNGIN ACETATE) | Marketed |
| 02460955 | CASPOFUNGIN FOR INJECTION | CASPOFUNGIN (CASPOFUNGIN ACETATE) | Marketed |
| 02486989 | CASPOFUNGIN FOR INJECTION | CASPOFUNGIN (CASPOFUNGIN ACETATE) | Marketed |
| 02486997 | CASPOFUNGIN FOR INJECTION | CASPOFUNGIN (CASPOFUNGIN ACETATE) | Marketed |
| 02244265 | CANCIDAS | CASPOFUNGIN (CASPOFUNGIN ACETATE) | Cancelled post market |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-caspofungin-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for CANCIDAS (DIN 02244266), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> CANCIDAS® is indicated for use in adults and children 12 months and older for:
>  Empirical therapy for presumed fungal infections in febrile, neutropenic patients (see CLINICAL TRIALS).

Source: [CANCIDAS — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00039081.PDF), section 1 INDICATIONS; DIN 02244266; product monograph date 2017-04-28; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-caspofungin-1 -->

<!-- review:begin ca-lsmpcfr-20261225-caspofungin-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for CANCIDAS (DIN 02244266), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> CANCIDAS® est indiqué chez les adultes et les enfants de 12 mois et plus dans les cas suivants :
> • Traitement empirique des infections fongiques présumées chez les patients neutropéniques fébriles (voir ÉTUDES CLINIQUES).
> • Traitement de la candidose invasive, y compris la candidémie, les abcès intra- abdominaux, la péritonite et les infections de la cavité pleurale. CANCIDAS® n’a pas été évalué dans le traitement de l’endocardite, de l’ostéomyélite et de la méningite causées par Candida (voir ÉTUDES CLINIQUES).
> • Traitement de la candidose œsophagienne (voir ÉTUDES CLINIQUES).
> • Traitement de l’aspergillose invasive chez les patients qui ne répondent pas à d’autres traitements ou qui ne les tolèrent pas. Cette indication est fondée sur les résultats d’une étude non comparative menée au su auprès de 69 adultes présentant une aspergillose invasive établie, qui n’avaient pas répondu aux traitements antifongiques antérieurs ou qui ne les avaient pas tolérés. CANCIDAS® n’a pas été évalué dans le traitement initial de l’aspergillose invasive (voir ÉTUDES CLINIQUES).

Source: [CANCIDAS — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00039208.PDF), section 1 INDICATIONS (French product monograph); DIN 02244266; product monograph date 2017-04-28; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-caspofungin-1 -->

## Safety Considerations

- **Contraindications flagged in the knowledge graph** (these come from drug-disease relationship data, not from label text): liver disease, gallbladder disease, potassium deficiency disease.
- **Drug Interactions**: 81 interactions were identified.
  - Major: dexamethasone
  - Moderate: naltrexone
  - Unclassified severity: many others, including amphotericin B, vancomycin, simvastatin, the proton pump inhibitors (omeprazole, pantoprazole, lansoprazole), and several corticosteroids (prednisone, prednisolone, hydrocortisone)

Please refer to the package insert for complete warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no supporting trials or literature and no plausible mechanism, so it is a model output alone (L5). The product is well established in Canada for its antifungal uses, but that does not support this new indication.

Among the other predictions from the same analysis, **neonatal candidiasis** is much better supported. It has two Phase 2 neonatal trials (NCT00330395 and NCT01945281), a pediatric echinocandin meta-analysis, and a strong mechanistic fit. It would be a more productive candidate to pursue, although it sits close to the existing antifungal indication.

**To proceed with gastrin secretion abnormality, the following is needed:**
- A plausible biological hypothesis linking caspofungin to gastrin regulation
- Preclinical or mechanistic studies, as no human data exist
- Complete safety data from the Canadian package insert, including warnings and contraindications
- Mechanism of action data entered into the dataset

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "Six valid single-ingredient authorizations are listed in Canada"; revised 2026-11-24 to remove the DIN count and the reference to the earlier licence table | Corrected (revised 2026-11-24; earlier version kept in the record) | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Cancidas (caspofungin acetate) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3bad23a6-09a6-4194-9182-093ed61bc71c) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for CANCIDAS added as a quotation | Added a sourced section | [CANCIDAS — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00039081.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for CANCIDAS added as a quotation | Added a sourced section | [CANCIDAS — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00039208.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

