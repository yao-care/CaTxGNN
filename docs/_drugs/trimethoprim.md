---
layout: default
title: Trimethoprim
parent: Model Prediction Only (L5)
nav_order: 949
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-25
description: "Trimethoprim: predicted new indication Punctate epithelial keratoconjunctivitis (evidence level L5). Approved use: Urinary tract infection"
monitor_inn: "TRIMETHOPRIM"
predicted_indications: ["punctate epithelial keratoconjunctivitis"]
---

# Trimethoprim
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

## Trimethoprim: From Urinary Tract Infection to Punctate Epithelial Keratoconjunctivitis
{: .text-alpha }

## One-Sentence Summary

Trimethoprim is an antibacterial originally used for urinary tract infections, otitis media, pneumocystosis, shigellosis and bacterial conjunctivitis.
The TxGNN model predicts it may be effective for **punctate epithelial keratoconjunctivitis**,
but **no clinical trials and no publications** currently support this specific prediction, so it rests on the model score alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Urinary tract infection (the Canadian licence records compiled for this report contain no indication text, so this comes from the drug's known indications) |
| Predicted New Indication | Punctate epithelial keratoconjunctivitis |
| TxGNN Prediction Score | 0.9957 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 10 of 10) |
| Number of DINs | 10 (marketed: 10) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for trimethoprim: "Trimethoprim blocks the production of tetrahydrofolic acid from dihydrofolic acid by binding to and reversibly inhibiting the required enzyme, dihydrofolate reductase. This binding is very much stronger for the bacterial enzyme than for the corresponding mammalian enzyme." ([DailyMed: trimethoprim prescribing information, SQUARE PHARMACEUTICALS PLC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e53ccf1b-315f-4454-824e-f69769908597), label version 2026-11-15; accessed 2026-11-19.) Based on general pharmacological knowledge (not the data compiled for this report), trimethoprim is an antibacterial that inhibits bacterial dihydrofolate reductase. Its efficacy in bacterial infections, including conjunctivitis and blepharoconjunctivitis, is established, and it is used in ophthalmic solutions, typically combined with polymyxin B.

The prediction is plausible mainly because punctate epithelial keratoconjunctivitis is close to the ocular indications already linked to the drug. There is an important caveat: this condition is often viral or immune-mediated (for example adenoviral), so an antibacterial mechanism may not address the main cause. The score is high, but it is a model prediction with no supporting studies for this indication.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for punctate epithelial keratoconjunctivitis.

For the closely related, already-established indication of conjunctivitis, the compiled literature includes the following. These do not support the predicted indication directly:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [19043945](https://pubmed.ncbi.nlm.nih.gov/19043945/) | 2008 | Clinical comparative study | J Pediatr Ophthalmol Strabismus | Multicenter comparison of polymyxin B/trimethoprim and moxifloxacin ophthalmic solutions for speed of clinical efficacy in bacterial conjunctivitis |
| [6204534](https://pubmed.ncbi.nlm.nih.gov/6204534/) | 1984 | Clinical evaluation | Am J Ophthalmol | Trimethoprim combined with sulfacetamide and polymyxin B, or with polymyxin B alone, evaluated for efficacy and safety in bacterial conjunctivitis or blepharitis |
| [8595639](https://pubmed.ncbi.nlm.nih.gov/8595639/) | 1995 | Survey | Clin Ther | Survey of children with acute bacterial conjunctivitis treated with trimethoprim-polymyxin B ophthalmic solution |
| [2418736](https://pubmed.ncbi.nlm.nih.gov/2418736/) | 1985 | Clinical study | Ann Ophthalmol | Trimethoprim-polymyxin B compared with a multi-agent combination in surface ocular bacterial infections |
| [16491721](https://pubmed.ncbi.nlm.nih.gov/16491721/) | 2006 | Review | J Pediatr Ophthalmol Strabismus | Controlling contagious bacterial conjunctivitis and limiting transmission |
| [20084257](https://pubmed.ncbi.nlm.nih.gov/20084257/) | 2001 | Review | Paediatr Child Health | Etiology, clinical features and management of acute infectious conjunctivitis in children |
| [30007329](https://pubmed.ncbi.nlm.nih.gov/30007329/) | 2018 | Systematic review/Meta-analysis | J Pediatric Infect Dis Soc | Antibiotic treatments for neonatal chlamydial conjunctivitis; trimethoprim not specifically assessed |

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00445266 | SULFATRIM PEDIATRIC | SULFAMETHOXAZOLE; TRIMETHOPRIM | Marketed |
| 00445274 | SULFATRIM | SULFAMETHOXAZOLE; TRIMETHOPRIM | Marketed |
| 00445282 | SULFATRIM DS | SULFAMETHOXAZOLE; TRIMETHOPRIM | Marketed |
| 00550086 | SEPTRA INJECTION | SULFAMETHOXAZOLE; TRIMETHOPRIM | Marketed |
| 02239234 | SANDOZ POLYTRIMETHOPRIM | POLYMYXIN B SULFATE; TRIMETHOPRIM (TRIMETHOPRIM SULFATE) | Marketed |
| 02243116 | TRIMETHOPRIM TABLETS | TRIMETHOPRIM | Marketed |
| 02243117 | TRIMETHOPRIM TABLETS | TRIMETHOPRIM | Marketed |
| 02525917 | SULFAMETHOXAZOLE AND TRIMETHOPRIM FOR INJECTION, USP | SULFAMETHOXAZOLE; TRIMETHOPRIM | Marketed |
| 02534746 | SULFAMETHOXAZOLE AND TRIMETHOPRIM FOR INJECTION, USP | SULFAMETHOXAZOLE; TRIMETHOPRIM | Marketed |
| 02563495 | SEPTRA PEDIATRIC ORAL SUSPENSION | SULFAMETHOXAZOLE; TRIMETHOPRIM | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The table above lists each DIN with its current status in the DPD. None of the listed products is documented as an ophthalmic formulation in the compiled data.

<!-- review:begin ca-lic-20261106-trimethoprim-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Eight valid single-ingredient authorizations are listed in total; the five above are shown." Removed: it described the products as single-ingredient or combination products in a way that did not match the Health Canada DPD data (the Health Canada Drug Product Database as of 2026-11-06). Revised 2026-11-24: the number of DINs and any reference to the earlier licence table, which showed only some of the DINs, were removed from the corrected sentence; the Quick Overview and the table under Canada Market Information show the current number and status of DINs. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261106-trimethoprim-1 -->

<!-- review:begin ca-lsmpc-20261225-trimethoprim-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for TRIMETHOPRIM TABLETS (DIN 02243116), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> For the treatment of acute, uncomplicated urinary tract infections due to susceptible strains of Escherichia coli and Klebsiella pneumoniae. Limited clinical experience suggests the probability of therapeutic response in infections due to susceptible strains of Proteus mirabilis and Enterobacter species.

Source: [TRIMETHOPRIM TABLETS — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00025165.PDF), section 1 INDICATIONS; DIN 02243116; product monograph date 2014-05-14; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-trimethoprim-1 -->

## Safety Considerations

- **Contraindications and disease associations (from the knowledge graph, not label text):** inherited porphyria and other porphyrin metabolism disorders, kidney disease, liver disease, gallbladder disease, thrombocytopenia, neutropenia, agranulocytosis, *Clostridium difficile* colitis, perinatal necrotizing enterocolitis, G6PD deficiency, glycogen storage disease, cystinuria, galactosemia, and folic acid deficiency anemia.
- **Drug Interactions:** 100 interactions were found. The **Major** ones are all potassium products: potassium citrate, potassium bicarbonate, potassium chloride and potassium gluconate (hyperkalaemia risk is the likely concern). **Moderate** interactions include metformin, pioglitazone, rosiglitazone, repaglinide, balsalazide, picosulfuric acid and sapropterin. Several others, such as pantoprazole, doxycycline, omeprazole and simvastatin, have an unclassified severity level.

Please refer to the package insert for warnings and label-based contraindications, which were not available in the data compiled for this report.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The TxGNN score is very high (0.9957), but this is a model prediction with no registered trials or publications for punctate epithelial keratoconjunctivitis (evidence level L5). The condition is frequently viral or immune-mediated, so an antibacterial agent may not address the main cause. The conjunctivitis literature supports the existing indication but does not extend to this one.

**To proceed, the following is needed:**
- Mechanism of action data, and a clear link between trimethoprim's antibacterial action and the causes of this condition
- Clinical or observational evidence specific to punctate epithelial keratoconjunctivitis, including the proportion of cases with a bacterial cause
- Health Canada package insert warnings and contraindications, which are currently missing and block safety screening
- Confirmation of the available routes and formulations (especially ophthalmic) and the approved indication text for the Canadian products

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "single-ingredient"; revised 2026-11-24 to remove the DIN count and the reference to the earlier licence table | Corrected (revised 2026-11-24; earlier version kept in the record) | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: trimethoprim prescribing information, SQUARE PHARMACEUTICALS PLC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e53ccf1b-315f-4454-824e-f69769908597) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for TRIMETHOPRIM TABLETS added as a quotation | Added a sourced section | [TRIMETHOPRIM TABLETS — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00025165.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

