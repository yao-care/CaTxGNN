---
layout: default
title: Chloramphenicol
parent: Model Prediction Only (L5)
nav_order: 181
evidence_level: L5
indication_count: 8
last_modified_at: 2026-11-24
monitor_inn: "CHLORAMPHENICOL"
predicted_indications: ["diffuse scleroderma", "postinfectious vasculitis", "post-bacterial disorder", "post-infectious syndrome", "infective urethral stricture", "Chagas cardiomyopathy", "infection-related hemolytic uremic syndrome", "punctate epithelial keratoconjunctivitis"]
description: "Chloramphenicol: predicted new indication Diffuse scleroderma (evidence level L5). In Canada: 1 DIN (1 marketed)"
---

# Chloramphenicol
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

## Chloramphenicol: Diffuse scleroderma
{: .text-alpha }

## One-Sentence Summary

Chloramphenicol is an antibiotic listed in the Health Canada Drug Product Database (DPD) as a single-ingredient product.
The TxGNN model predicts it may be effective for **diffuse scleroderma**, but the data compiled for this report contain **no clinical trials** and only **4 basic-research publications** on the disease biology, none of which tests chloramphenicol as a treatment.

<!-- review:begin ca-lic-20261201s-chloramphenicol-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Chloramphenicol is an antibiotic with one valid single-ingredient licence in Canada." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-chloramphenicol-1 -->

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Diffuse scleroderma |
| TxGNN Prediction Score | 0.9965 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology and Microbiology sections of the US FDA-approved prescribing information for chloramphenicol: "Chloramphenicol is a broad-spectrum antibiotic originally isolated from Streptomyces venezuelae. It inhibits bacterial protein synthesis by interfering with the transfer of activated amino acids from soluble RNA to ribosomes." ([DailyMed: chloramphenicol sodium succinate prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=aed29594-211d-49ef-813f-131975a8d0e3), label version 2024-10-10; accessed 2026-11-19.) Chloramphenicol is a broad-spectrum antibacterial that acts on bacterial protein synthesis, so its known role is in treating infections.

Diffuse scleroderma (diffuse systemic sclerosis) is an autoimmune, fibrotic disease, not an infection. The four publications linked to this prediction study how skin fibroblasts from patients overproduce collagen (alpha1(I) procollagen gene activation, Smad3/Sp1/p300 and TGF-beta signaling). None of them shows an effect of chloramphenicol on the disease. Chloramphenicol is most likely mentioned in them as a laboratory reagent used in reporter assays, not as a therapy.

There is therefore no plausible therapeutic mechanism supported by the available data. The high TxGNN score most likely reflects an association in the literature rather than a real treatment signal.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [8702443](https://pubmed.ncbi.nlm.nih.gov/8702443/) | 1996 | Basic research (in vitro) | Arthritis and Rheumatism | Transcriptional activation of the alpha1(I) procollagen gene in dermal fibroblasts from patients with diffuse systemic sclerosis; role of intronic sequences |
| [9811061](https://pubmed.ncbi.nlm.nih.gov/9811061/) | 1998 | Basic research (in vitro) | Arthritis and Rheumatism | Promoter elements and transcription factors behind up-regulated alpha1(I) procollagen expression in systemic sclerosis |
| [11229480](https://pubmed.ncbi.nlm.nih.gov/11229480/) | 2001 | Basic research (in vitro) | Arthritis and Rheumatism | Blocking TGF-beta signaling prevents up-regulated collagen synthesis in scleroderma fibroblasts |
| [16319104](https://pubmed.ncbi.nlm.nih.gov/16319104/) | 2006 | Basic research (in vitro) | Rheumatology (Oxford) | Constitutively phosphorylated Smad3 interacts with Sp1 and p300 in scleroderma fibroblasts |

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00312363 | CHLOROMYCETIN SUCCINATE INJECTION | CHLORAMPHENICOL (CHLORAMPHENICOL SODIUM SUCCINATE) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-chloramphenicol-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for CHLOROMYCETIN SUCCINATE INJECTION (DIN 00312363), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Chloramphenicol must not be used in the treatment of trivial infections.
> In accordance with the concepts in the ‘Warning’ and this Indications section, chloramphenicol should be used only in those conditions for which it may be the antibiotic of choice. These would include:
> 1. Acute infections caused by Salmonella typhi. It is not recommended for the routine treatment of the typhoid ‘carrier’ state.
> 2. Serious infections caused by susceptible strains:
> (a) Salmonella species with systemic involvement.
> (b) H. influenzae, specifically meningeal infections.
> (c) Rickettsia; psittacosis in children.
> (d) Various Gram-negative bacteria causing bacteremia, meningitis or other serious Gram-negative infections.

Source: [CHLOROMYCETIN SUCCINATE INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00067906.PDF), section 1 INDICATIONS; DIN 00312363; product monograph date 2022-10-17; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-chloramphenicol-1 -->

<!-- review:begin ca-lsmpcfr-20261225-chloramphenicol-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for CHLOROMYCETIN SUCCINATE INJECTION (DIN 00312363), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Le chloramphénicol ne doit pas être employé pour le traitement des infections banales.
> Conformément aux directives énoncées sous la rubrique Mises en garde et sous la présente rubrique, le chloramphénicol ne doit être employé que dans les cas où il s’avère le meilleur choix, c’est-à-dire :
> 1. Les infections aiguës causées par Salmonella typhi; le chloramphénicol n’est pas recommandé pour le traitement habituel des « porteurs » de germes typhiques.
> 2. Les infections graves causées par les souches sensibles des micro-organismes suivants :
> (a) les espèces du genre Salmonella avec atteinte générale;
> (b) H. influenzae, particulièrement dans les infections méningées;
> (c) les espèces du genre Rickettsia; la psittacose chez l’enfant;
> (d) différentes bactéries Gram– causant une bactériémie, une méningite ou d’autres infections graves;

Source: [CHLOROMYCETIN SUCCINATE INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00067907.PDF), section 1 INDICATIONS (French product monograph); DIN 00312363; product monograph date 2022-10-17; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-chloramphenicol-1 -->

## Cytotoxicity

Chloramphenicol is an antibacterial, not an antineoplastic drug, so cytotoxic-drug classification does not apply.

## Safety Considerations

- **Drug Interactions**: 100 interactions were found in the interaction screening; the main ones listed here are examples.
  - Major: cisapride, naloxegol
  - Moderate: sulfonylurea antidiabetics (acetohexamide, chlorpropamide, glimepiride, glipizide, glyburide), repaglinide, saxagliptin, rosuvastatin, simvastatin, aprepitant, metronidazole, budesonide, iron, eliglustat, naldemedine, nitisinone, balsalazide
- **Conditions of concern**: Chloramphenicol is recorded as a concern in people with blood disorders (anemia, aplastic anemia, neutropenia, agranulocytosis, thrombocytopenia, paroxysmal nocturnal hemoglobinuria), kidney disease, liver disease, gallbladder disease, peripheral neuropathy, optic neuritis and acute intermittent porphyria. These come from drug-disease relation data, not from the label text.

Please refer to the package insert for the full warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by in vitro studies of scleroderma fibroblast biology, which do not test chloramphenicol. There are no clinical trials, no plausible therapeutic mechanism, and the drug's known bone marrow toxicity is a serious concern for a long-term disease. The evidence level is L5.

**To proceed, the following is needed:**
- Evidence that chloramphenicol has an actual effect on the fibrotic or immune pathways of diffuse scleroderma (for example, dedicated preclinical studies)
- Mechanism of action data
- Package insert warnings and contraindications from Health Canada
- A risk-benefit assessment of hematologic toxicity for a chronic, non-infectious condition

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available for this drug" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: chloramphenicol sodium succinate prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=aed29594-211d-49ef-813f-131975a8d0e3) |
| 2026-12-01 | „Chloramphenicol is an antibiotic with one valid single-ingredient licence in Canada.“ → „Chloramphenicol is an antibiotic listed in the Health Canada Drug Product Database (DPD) …“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for CHLOROMYCETIN SUCCINATE INJECTION added as a quotation | Added a sourced section | [CHLOROMYCETIN SUCCINATE INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00067906.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for CHLOROMYCETIN SUCCINATE INJECTION added as a quotation | Added a sourced section | [CHLOROMYCETIN SUCCINATE INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00067907.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

