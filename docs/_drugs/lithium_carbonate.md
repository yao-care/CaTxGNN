---
layout: default
title: Lithium Carbonate
parent: Model Prediction Only (L5)
nav_order: 553
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "LITHIUM CARBONATE"
predicted_indications: ["pseudoachondroplasia", "acromesomelic dysplasia, Hunter-Thompson type", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "brachyolmia", "myosclerosis", "brachyolmia-amelogenesis imperfecta syndrome", "brachydactyly-syndactyly syndrome", "Behr syndrome", "WHIM syndrome", "combined immunodeficiency due to moesin deficiency"]
description: "Lithium Carbonate: predicted new indication Pseudoachondroplasia (evidence level L5). In Canada: 9 DINs (7 marketed, 2 dormant)"
---

# Lithium Carbonate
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

## Lithium Carbonate: Pseudoachondroplasia
{: .text-alpha }

## One-Sentence Summary

Lithium carbonate is a long-established mood stabiliser, originally used for bipolar disorder and manic affective disorders.
The TxGNN model predicts it may be effective for **pseudoachondroplasia**, a rare skeletal dysplasia,
but **no clinical trials and no publications** currently support this prediction. It is a computational signal only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Pseudoachondroplasia |
| TxGNN Prediction Score | 0.9998 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 7 of 9; dormant: 2) |
| Number of DINs | 9 (marketed: 7) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of lithium carbonate as: Inositol-1(or 4)-monophosphatase 1 inhibitor; Glycogen synthase kinase-3 inhibitor ([ChEMBL CHEMBL1200826 (lithium carbonate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200826), CC BY-SA 3.0; accessed 2026-12-01.) Based on known information, lithium is a long-used mood-stabilising agent whose efficacy in bipolar disorder is well established. Its pharmacology is commonly linked to inhibition of glycogen synthase kinase-3 (GSK-3) and modulation of Wnt/beta-catenin signalling, which may in principle be relevant to skeletal biology.

Pseudoachondroplasia is caused by mutations in the COMP gene, leading to endoplasmic reticulum stress in chondrocytes and defects in the cartilage extracellular matrix. The link to lithium is speculative: Wnt pathway modulation could theoretically influence chondrocyte behaviour, but no data compiled for this report show a therapeutic effect.

The very high TxGNN score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related skeletal and joint disorders, not biological evidence. The other top-ranked predictions are also rare skeletal dysplasias with similarly sparse evidence.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for pseudoachondroplasia.

(For context, one general review on genetic skeletal disorders, [31888683](https://pubmed.ncbi.nlm.nih.gov/31888683/), Orphanet J Rare Dis, 2019, was retrieved for a different lower-ranked prediction, brachyolmia-amelogenesis imperfecta syndrome. It covers therapeutic approaches to genetic skeletal disorders in general and is not specific to lithium.)

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00406775 | LITHANE | LITHIUM CARBONATE | Marketed |
| 00461733 | CARBOLITH | LITHIUM CARBONATE | Marketed |
| 02011239 | CARBOLITH | LITHIUM CARBONATE | Marketed |
| 02013231 | LITHANE | LITHIUM CARBONATE | Marketed |
| 02216132 | PMS-LITHIUM CARBONATE - CAP 150MG | LITHIUM CARBONATE | Marketed |
| 02242837 | APO-LITHIUM CARBONATE | LITHIUM CARBONATE | Marketed |
| 02266695 | LITHMAX | LITHIUM CARBONATE | Marketed |
| 00236683 | CARBOLITH | LITHIUM CARBONATE | Dormant |
| 02242838 | APO-LITHIUM CARBONATE | LITHIUM CARBONATE | Dormant |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The DINs in the table above are single-ingredient products; the table shows the current status of each in the DPD.

<!-- review:begin ca-lic-20261201s-lithium_carbonate-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Nine valid single-ingredient licences exist in total." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-lithium_carbonate-1 -->

<!-- review:begin ca-lsmpc-20261225-lithium_carbonate-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for LITHANE (DIN 00406775), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> LITHANE (lithium carbonate) is indicated for:
>  the treatment of acute manic episodes in patients with manic-depressive disorders.

Source: [LITHANE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00067512.PDF), section 1 INDICATIONS; DIN 00406775; product monograph date 2022-09-21; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-lithium_carbonate-1 -->

<!-- review:begin ca-lsmpcfr-20261225-lithium_carbonate-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for LITHANE (DIN 00406775), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> LITHANE (carbonate de lithium) est indiqué pour :
> • le traitement des phases aiguës de manie chez les patients atteints de troubles maniacodépressifs.

Source: [LITHANE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00083070.PDF), section 1 INDICATIONS (French product monograph); DIN 00406775; product monograph date 2022-09-21; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-lithium_carbonate-1 -->

## Safety Considerations

- **Contraindications / risk conditions (from the knowledge graph, not label text):** kidney disease, hypothyroidism (including myxedema and congenital hypothyroidism), diabetes insipidus (central and neurohypophyseal), cognitive disorder, psoriasis and parapsoriasis, sudden cardiac arrest, heart conduction disease, and pyoureter.
- **Drug Interactions:** 100 interactions were identified. Examples of those listed:
  - **Major:** bupropion, lorcaserin
  - **Moderate:** metformin, pioglitazone, alogliptin, albiglutide, canagliflozin, chlorpropamide, acarbose, famotidine, loperamide, mesalazine, balsalazide, morphine, metronidazole, clarithromycin, potassium citrate
  - **Minor:** doxycycline, epinephrine, acetylsalicylic acid
- **Additional consideration:** Lithium is known to be teratogenic in some contexts, which matters for any developmental or paediatric skeletal indication. It also has a narrow therapeutic window requiring serum level monitoring.

Please refer to the package insert for the full warnings and contraindications, as the label text was not available for this report.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests entirely on a model score, with no clinical trials, no supporting publications, and only a speculative mechanistic link. Lithium's known renal, thyroid and cardiac risks, along with its narrow therapeutic index, raise the bar for justifying any new use, especially in a paediatric rare-disease setting.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Mechanism of action data to assess a credible link to COMP-related chondrocyte pathology
- Preclinical evidence (for example, cell or animal models of pseudoachondroplasia) showing a lithium effect
- A targeted literature search on lithium and skeletal dysplasia or chondrocyte ER stress
- A paediatric safety and teratogenicity risk assessment before any clinical consideration

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt (revised 2026-12-01; earlier version kept in the record) | [ChEMBL CHEMBL1200826 (lithium carbonate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200826) |
| 2026-12-01 | „Nine valid single-ingredient licences exist in total.“ → „The DINs in the table above are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for LITHANE added as a quotation | Added a sourced section | [LITHANE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00067512.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for LITHANE added as a quotation | Added a sourced section | [LITHANE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00083070.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

