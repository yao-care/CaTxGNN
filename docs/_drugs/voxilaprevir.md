---
layout: default
title: Voxilaprevir
parent: Model Prediction Only (L5)
nav_order: 984
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Voxilaprevir: predicted new indication Hepatitis B virus infection (evidence level L5). Approved use: Chronic hepatitis C virus infection"
monitor_inn: "VOXILAPREVIR"
predicted_indications: ["hepatitis B virus infection", "hepatitis E virus infection", "hepatitis, viral, animal", "hepatitis A virus infection", "Omsk hemorrhagic fever", "Kyasanur forest disease", "HIV infectious disease", "chronic hepatitis B virus infection", "feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection"]
---

# Voxilaprevir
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

## Voxilaprevir: From Chronic Hepatitis C Infection to Hepatitis B Virus Infection
{: .text-alpha }

## One-Sentence Summary

Voxilaprevir is a hepatitis C virus (HCV) protease inhibitor, originally used to treat chronic hepatitis C infection.
The TxGNN model predicts it may be effective for **hepatitis B virus infection**, but **no clinical trials** and **no HBV-specific publications** support this direction.
The 9 publications retrieved all concern HCV retreatment, resistance, pricing, or epidemiology.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Chronic hepatitis C virus infection |
| Predicted New Indication | Hepatitis B virus infection |
| TxGNN Prediction Score | 0.9984 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of voxilaprevir as: Hepatitis C virus serine protease, NS3/NS4A inhibitor ([ChEMBL CHEMBL3707372 (voxilaprevir): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3707372), CC BY-SA 3.0; accessed 2026-11-19.) Based on known pharmacology, voxilaprevir is an HCV NS3/4A protease inhibitor. It is formulated as part of the fixed-dose combination sofosbuvir/velpatasvir/voxilaprevir, which is used mainly to retreat patients who failed earlier direct-acting antiviral therapy.

<!-- review:begin ca-lic-20261201s-voxilaprevir-1 -->

> **Review correction (2026-12-01)**: Originally stated: "It is marketed as part of the fixed-dose combination sofosbuvir/velpatasvir/voxilaprevir, which is used mainly to retreat patients who failed earlier direct-acting antiviral therapy." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-voxilaprevir-1 -->

The mechanistic link to hepatitis B is weak. HBV has no NS3/4A protease counterpart. It replicates through a reverse transcriptase/polymerase and follows a different replication cycle. The high score (0.9984) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

The other top predictions point the same way. Hepatitis A, hepatitis E, HIV, feline and simian immunodeficiency viruses, and chronic HBV use proteases or other targets unrelated to HCV NS3/4A. Omsk hemorrhagic fever and Kyasanur forest disease are caused by flaviviruses with an NS2B/NS3 protease. They offer only a speculative, family-level rationale, and no experimental evidence exists for them.

## Clinical Trial Evidence

Currently no related clinical trials are registered for hepatitis B virus infection.

## Literature Evidence

None of the publications below tests voxilaprevir in HBV. HBV appears only as a co-topic. Because none is HBV-specific, they are listed by study type (cohort, then review, then other) rather than by relevance.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [35248212](https://pubmed.ncbi.nlm.nih.gov/35248212/) | 2022 | Cohort (single-arm trial) | Lancet Gastroenterol Hepatol | Sofosbuvir-velpatasvir-voxilaprevir retreatment of HCV after DAA failure in Rwanda (SHARED-3) |
| [36535062](https://pubmed.ncbi.nlm.nih.gov/36535062/) | 2022 | Cohort | J Gastrointestin Liver Dis | Real-world efficacy and safety of SOF/VEL/VOX in Romanian genotype 1b patients who failed prior DAA therapy |
| [40611935](https://pubmed.ncbi.nlm.nih.gov/40611935/) | 2025 | Cohort | J Clin Exp Hepatol | Resistance-associated substitutions and predictors of DAA treatment failure in an HCV elimination cohort |
| [41570233](https://pubmed.ncbi.nlm.nih.gov/41570233/) | 2025 | Cohort | Vopr Virusol | Prevalence of HIV, HBV, and HCV markers among dental patients (epidemiology only) |
| [31041789](https://pubmed.ncbi.nlm.nih.gov/31041789/) | 2019 | Review | Semin Liver Dis | Retreatment of HCV patients after DAA failure |
| [31114957](https://pubmed.ncbi.nlm.nih.gov/31114957/) | 2019 | Review | Clin Pharmacokinet | Pharmacokinetic and pharmacodynamic considerations for HCV therapy, including SOF/VEL/VOX |
| [29369303](https://pubmed.ncbi.nlm.nih.gov/29369303/) | 2018 | Review | AIDS Rev | Report from the International Conference on Viral Hepatitis 2017 |
| [30964552](https://pubmed.ncbi.nlm.nih.gov/30964552/) | 2019 | Other | Hepatology | Evolution of HCV protease inhibitor escape variants |
| [40414600](https://pubmed.ncbi.nlm.nih.gov/40414600/) | 2025 | Other | Ann Hepatol | Global comparison of hepatitis B and C drug pricing |

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02467542 | VOSEVI | SOFOSBUVIR; VELPATASVIR; VOXILAPREVIR | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

## Safety Considerations

- **Drug Interactions**: 19 interactions were identified. Three are rated **Major**: rosuvastatin, edoxaban, and cyclosporine. The other 16 are rated Moderate, including eluxadoline, obeticholic acid, cobicistat, apixaban, eltrombopag, artesunate, afatinib, bosutinib, cobimetinib, ethinylestradiol, idelalisib, lapatinib, lenvatinib, olaparib, pazopanib, and teriflunomide.

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on model output alone (Evidence Level L5). There are no HBV clinical trials or HBV-specific publications, and the mechanism does not support activity against HBV. Voxilaprevir targets the HCV NS3/4A protease, which HBV lacks. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

**To proceed, the following is needed:**
- Mechanism of action data (MOA) to support a formal mechanistic-link analysis
- Package insert warnings and contraindications from Health Canada, which are required before safety screening
- In vitro evidence that voxilaprevir has any anti-HBV activity
- Review of the Canadian product listing, since dosage form and approved indication text are missing

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL3707372 (voxilaprevir): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3707372) |
| 2026-12-01 | „It is marketed as part of the fixed-dose combination sofosbuvir/velpatasvir/voxilaprevir,…“ → „It is formulated as part of the fixed-dose combination sofosbuvir/velpatasvir/voxilaprevi…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

