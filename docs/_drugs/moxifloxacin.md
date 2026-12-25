---
layout: default
title: Moxifloxacin
parent: Model Prediction Only (L5)
nav_order: 633
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "MOXIFLOXACIN"
predicted_indications: ["polyclonal hyperviscosity syndrome", "hyperamylasemia", "congenital analbuminemia", "blood group incompatibility", "premalignant hematological system disease", "monoclonal gammopathy", "hematological disease associated with an acquired peripheral neuropathy", "congenital hematological disorder", "hematopoietic and lymphoid system neoplasm"]
description: "Moxifloxacin: predicted new indication Polyclonal hyperviscosity syndrome (evidence level L5). In Canada: 14 DINs (13 marketed, 1 dormant)"
---

# Moxifloxacin
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **9** 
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

## Moxifloxacin: Polyclonal hyperviscosity syndrome
{: .text-alpha }

## One-Sentence Summary

Moxifloxacin is a fluoroquinolone antibiotic originally used for bacterial infections such as streptococcal infection, bacterial pneumonia, peritonitis, conjunctivitis and plague.
The TxGNN model gives its top prediction as **Polyclonal Hyperviscosity Syndrome**, but **no clinical trials and no publications** support this prediction.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Polyclonal hyperviscosity syndrome |
| TxGNN Prediction Score | 0.9998 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 13 of 14; dormant: 1) |
| Number of DINs | 14 (marketed: 13) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for moxifloxacin: "Moxifloxacin Tablet is a member of the fluoroquinolone class of antibacterial agents. […] The bactericidal action of moxifloxacin results from inhibition of the topoisomerase II (DNA gyrase) and topoisomerase IV required for bacterial DNA replication, transcription, repair, and recombination." ([DailyMed: Moxifloxacin (moxifloxacin hydrochloride) prescribing information, Kesin Pharma Corportation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5a6d3ff1-e853-a3d8-e063-6394a90a18f5), label version 2026-11-06; accessed 2026-11-19.) Moxifloxacin belongs to the fluoroquinolone class, which inhibits bacterial DNA gyrase and topoisomerase IV. Its efficacy in bacterial infections is well established.

For the top-ranked prediction, polyclonal hyperviscosity syndrome, no plausible mechanistic link was identified. An antibacterial has no known effect on serum viscosity or immunoglobulin levels, so the high score (0.9998) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. The same applies to most other top predictions, such as hyperamylasemia, congenital analbuminemia, blood group incompatibility, premalignant hematological disease, and hematopoietic and lymphoid neoplasm. All have no or only indirect evidence.

## Clinical Trial Evidence

No clinical trials are registered for the top-ranked prediction (polyclonal hyperviscosity syndrome). The trials below were linked to other predicted indications, and none tests moxifloxacin as a treatment for the predicted disease.

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00324324](https://clinicaltrials.gov/study/NCT00324324) | Phase 3 | Terminated | 240 | Placebo-controlled trial of moxifloxacin to prevent bacterial infections after allogeneic stem cell transplant (linked to congenital hematological disorder; indirect) |
| [NCT00062231](https://clinicaltrials.gov/study/NCT00062231) | NA | Terminated | 351 | Moxifloxacin alone vs ciprofloxacin plus amoxicillin/clavulanic acid for fever in low-risk neutropenic cancer patients (linked to monoclonal gammopathy; indirect) |
| [NCT07023029](https://clinicaltrials.gov/study/NCT07023029) | Phase 1 | Completed | 33 | Etavopivat cardiac repolarisation study in healthy participants; moxifloxacin is likely the QT positive control, so there is no efficacy evidence |

## Literature Evidence

No publications are available for the top-ranked prediction.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [15555886](https://pubmed.ncbi.nlm.nih.gov/15555886/) | 2004 | Preclinical (animal) | Int J Antimicrob Agents | Moxifloxacin, gatifloxacin and ciprofloxacin gave full protection in mouse models of systemic and pneumonic plague |
| [20052916](https://pubmed.ncbi.nlm.nih.gov/20052916/) | 2009 | Preclinical (animal) | Antibiot Khimioter | Levofloxacin and moxifloxacin were effective in mice infected with *Y. pestis* (ED50 5.5–14.0 mg/kg) |
| [21115791](https://pubmed.ncbi.nlm.nih.gov/21115791/) | 2011 | Preclinical (in vitro) | Antimicrob Agents Chemother | A pharmacodynamic model was used to derive a moxifloxacin regimen that kills *Y. pestis* and prevents resistance |
| [21486959](https://pubmed.ncbi.nlm.nih.gov/21486959/) | 2011 | Preclinical (in vitro) | Antimicrob Agents Chemother | Comparative in vitro efficacy of candidate antibiotics against *Y. pestis* |
| [29623187](https://pubmed.ncbi.nlm.nih.gov/29623187/) | 2018 | Case report (adverse event) | Ther Adv Drug Saf | Moxifloxacin-induced tinnitus in an older adult; relevant to safety only |

## Canada Market Information

The DINs in the table below are single-ingredient products; the table shows the current status of each in the DPD. Dosage form and approved indication text are not available in the data compiled for this report.

<!-- review:begin ca-lic-20261201s-moxifloxacin-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Moxifloxacin is marketed in Canada under 14 valid single-ingredient DINs." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-moxifloxacin-1 -->

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02252260 | VIGAMOX | MOXIFLOXACIN (MOXIFLOXACIN HYDROCHLORIDE) | Marketed |
| 02375702 | TEVA-MOXIFLOXACIN | MOXIFLOXACIN (MOXIFLOXACIN HYDROCHLORIDE) | Marketed |
| 02383381 | SANDOZ MOXIFLOXACIN | MOXIFLOXACIN (MOXIFLOXACIN HYDROCHLORIDE) | Marketed |
| 02406373 | APO-MOXIFLOXACIN | MOXIFLOXACIN (MOXIFLOXACIN HYDROCHLORIDE) | Marketed |
| 02411520 | SANDOZ MOXIFLOXACIN | MOXIFLOXACIN (MOXIFLOXACIN HYDROCHLORIDE) | Marketed |
| 02432218 | PMS-MOXIFLOXACIN | MOXIFLOXACIN (MOXIFLOXACIN HYDROCHLORIDE) | Marketed |
| 02432242 | AURO-MOXIFLOXACIN | MOXIFLOXACIN (MOXIFLOXACIN HYDROCHLORIDE) | Marketed |
| 02433087 | MOXIFLOXACIN INJECTION | MOXIFLOXACIN (MOXIFLOXACIN HYDROCHLORIDE) | Marketed |
| 02443929 | JAMP-MOXIFLOXACIN | MOXIFLOXACIN (MOXIFLOXACIN HYDROCHLORIDE) | Marketed |
| 02462974 | MOXIFLOXACIN | MOXIFLOXACIN (MOXIFLOXACIN HYDROCHLORIDE) | Marketed |
| 02472791 | M-MOXIFLOXACIN | MOXIFLOXACIN (MOXIFLOXACIN HYDROCHLORIDE) | Marketed |
| 02520710 | MOXIFLOXACIN | MOXIFLOXACIN (MOXIFLOXACIN HYDROCHLORIDE) | Marketed |
| 02529076 | MOXIFLOXACIN | MOXIFLOXACIN (MOXIFLOXACIN HYDROCHLORIDE) | Marketed |
| 02404923 | APO-MOXIFLOXACIN | MOXIFLOXACIN (MOXIFLOXACIN HYDROCHLORIDE) | Dormant |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

Other authorisations include VIGAMOX, SANDOZ MOXIFLOXACIN, APO-MOXIFLOXACIN, MOXIFLOXACIN INJECTION, JAMP-MOXIFLOXACIN and AURO-MOXIFLOXACIN.

<!-- review:begin ca-lsmpc-20261225-moxifloxacin-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for VIGAMOX (DIN 02252260), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> VIGAMOX® (moxifloxacin ophthalmic solution) is indicated for the treatment of patients 1 year of age and older with bacterial conjunctivitis caused by susceptible strains of the following organisms:

Source: [VIGAMOX — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00042774.PDF), section 1 INDICATIONS; DIN 02252260; product monograph date 2017-12-01; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-moxifloxacin-1 -->

<!-- review:begin ca-lsmpcfr-20261225-moxifloxacin-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for VIGAMOX (DIN 02252260), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> VIGAMOXMD (solution ophtalmique de moxifloxacine) est indiqué pour le traitement de la conjonctivite bactérienne causée par des souches sensibles des organismes suivants chez les patients à partir de 1 an :

Source: [VIGAMOX — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00042784.PDF), section 1 INDICATIONS (French product monograph); DIN 02252260; product monograph date 2017-12-01; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-moxifloxacin-1 -->

## Safety Considerations

**Contraindications (from knowledge graph drug-disease edges, not label text):**
- Cardiac: long QT syndrome (including familial), torsades de pointes, sudden cardiac arrest, heart conduction disease, myocardial ischemia, coronary artery disease
- Neurological and neuromuscular: epilepsy, myasthenia gravis (including adult-onset), neuromuscular junction disease, peripheral neuropathy, peripheral nervous system disease
- Musculoskeletal: tendinitis, periarthritis, exostosis
- Liver: cirrhosis of the liver, drug-induced liver injury
- Gastrointestinal and metabolic: *Clostridium difficile* colitis, perinatal necrotizing enterocolitis, potassium deficiency disease

**Drug Interactions:** 100 interactions were identified. Examples are listed below.
- **Major:** hydrocortisone, dexamethasone, betamethasone, triamcinolone (corticosteroids, which raise tendon-injury risk with fluoroquinolones), bupropion, chlorpropamide
- **Moderate:** antidiabetic agents (metformin, pioglitazone, alogliptin, canagliflozin, acarbose, albiglutide), famotidine, loperamide, acetylsalicylic acid, balsalazide, bisacodyl, calcium acetate, calcium phosphate, potassium citrate

Safety is also relevant to some predictions. Fluoroquinolones carry a labelled risk of peripheral neuropathy, which argues against use in neuropathy-associated hematological disease. Rare associations with pancreatitis argue against use in hyperamylasemia. Package insert warnings and precautions should be consulted for full safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The top-ranked predictions, including polyclonal hyperviscosity syndrome, are supported only by model scores. They have no trials, no relevant literature and no plausible mechanism, so the scores come from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications, to complete the safety screening
- Mechanism of action data from DrugBank
- For bubonic plague: confirmation of whether the current Canadian label already covers plague, and review of human clinical or guideline evidence
- For all other predictions: de-prioritise unless independent clinical evidence appears

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Moxifloxacin (moxifloxacin hydrochloride) prescribing information, Kesin Pharma Corportation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5a6d3ff1-e853-a3d8-e063-6394a90a18f5) |
| 2026-12-01 | „Moxifloxacin is marketed in Canada under 14 valid single-ingredient DINs.“ → „The DINs in the table below are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for VIGAMOX added as a quotation | Added a sourced section | [VIGAMOX — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00042774.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for VIGAMOX added as a quotation | Added a sourced section | [VIGAMOX — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00042784.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

