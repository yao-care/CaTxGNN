---
layout: default
title: Posaconazole
parent: Model Prediction Only (L5)
nav_order: 754
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Posaconazole: predicted new indication Pneumocystosis (evidence level L5). Approved use: Chromomycosis, coccidioidomycosis, aspergillosis, sporotrichosis…"
monitor_inn: "POSACONAZOLE"
predicted_indications: ["pneumocystosis"]
---

# Posaconazole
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

## Posaconazole: From Invasive Fungal Infections to Pneumocystosis
{: .text-alpha }

## One-Sentence Summary

Posaconazole is a triazole antifungal, originally used for fungal infections such as aspergillosis, candidiasis, histoplasmosis and sporotrichosis.
The TxGNN model predicts it may be effective for **pneumocystosis**, but the supporting evidence is weak: **1 clinical trial** (which tests a different drug) and **5 publications** (guidelines, reviews and a cohort study, none showing direct efficacy) are currently linked to this direction.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Chromomycosis, coccidioidomycosis, aspergillosis, sporotrichosis, histoplasmosis, fusariosis, mycetoma, candidiasis, oral candidiasis and other fungal infections (no approved indication text is available from the Canadian licence records) |
| Predicted New Indication | Pneumocystosis |
| TxGNN Prediction Score | 0.9977 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 8 of 8) |
| Number of DINs | 8 (marketed: 8) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for posaconazole: "Posaconazole is an azole antifungal agent. […] Posaconazole blocks the synthesis of ergosterol, a key component of the fungal cell membrane, through the inhibition of cytochrome P-450 dependent enzyme lanosterol 14α-demethylase responsible for the conversion of lanosterol to ergosterol in the fungal cell membrane. This results in an accumulation of methylated sterol precursors and a depletion of ergosterol within the cell membrane thus weakening the structure and function of the fungal cell membrane." ([DailyMed: Noxafil (posaconazole) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b073b082-7b57-4423-8c06-4fd4263d6f84), label version 2026-02-13; accessed 2026-11-19.) Based on known pharmacology, posaconazole is a triazole antifungal that inhibits fungal lanosterol 14-alpha-demethylase (CYP51), which blocks ergosterol synthesis in the fungal cell membrane. Its efficacy in a range of invasive fungal diseases is established, and the TxGNN model (deep learning) may have learned a similarity between those diseases and pneumocystosis, which is probably why it predicts this indication.

The mechanistic link is weak, however. *Pneumocystis jirovecii* has no ergosterol in its cell membrane and uses cholesterol and other sterols instead, so the azole mechanism has no clear target in this organism. The very high TxGNN score (0.9977) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence or a validated mechanism.

The literature gathered so far is indirect. It consists of guidelines and reviews on invasive fungal disease, a study of antifungal penetration into lung epithelial lining fluid, and a cohort study of infections after liver transplantation. None of it shows posaconazole efficacy against Pneumocystis.

---

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT04368559](https://clinicaltrials.gov/study/NCT04368559) | Phase 3 | Completed | 602 | Rezafungin versus the standard antimicrobial regimen for preventing invasive fungal disease after allogeneic blood and marrow transplantation (ReSPECT). The study tests rezafungin, not posaconazole, so it gives no direct evidence for posaconazole in pneumocystosis. The comparator and endpoints should be verified. |

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [41232547](https://pubmed.ncbi.nlm.nih.gov/41232547/) | 2026 | Guideline | The Lancet Infectious Diseases | British Society for Medical Mycology 2025 update on best-practice recommendations for diagnosing serious fungal diseases; diagnosis-focused |
| [41362140](https://pubmed.ncbi.nlm.nih.gov/41362140/) | 2025 | Guideline | Zhonghua Jie He He Hu Xi Za Zhi | 2025 Chinese guidelines for diagnosing and managing invasive pulmonary fungal disease |
| [26901377](https://pubmed.ncbi.nlm.nih.gov/26901377/) | 2016 | Review | Swiss Medical Weekly | Overview of invasive candidiasis, aspergillosis, cryptococcosis and Pneumocystis pneumonia; notes that mould-active posaconazole prophylaxis reduced invasive fungal disease in high-risk haemato-oncology patients |
| [21973267](https://pubmed.ncbi.nlm.nih.gov/21973267/) | 2011 | Review | Clinical Pharmacokinetics | Penetration of antifungal and other anti-infective agents into pulmonary epithelial lining fluid |
| [35596686](https://pubmed.ncbi.nlm.nih.gov/35596686/) | 2022 | Cohort | Transplant Infectious Disease | Infectious complications and antimicrobial management in acute graft-versus-host disease after liver transplantation |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02293404 | POSANOL | POSACONAZOLE | Marketed |
| 02424622 | POSANOL | POSACONAZOLE | Marketed |
| 02432676 | POSANOL | POSACONAZOLE | Marketed |
| 02496259 | SANDOZ POSACONAZOLE | POSACONAZOLE | Marketed |
| 02530333 | JAMP POSACONAZOLE | POSACONAZOLE | Marketed |
| 02542021 | GLN-POSACONAZOLE | POSACONAZOLE | Marketed |
| 02543311 | TARO-POSACONAZOLE | POSACONAZOLE | Marketed |
| 02544644 | MINT-POSACONAZOLE | POSACONAZOLE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The DINs in the table above are single-ingredient products; the table shows the current status of each in the DPD.

<!-- review:begin ca-lic-20261201s-posaconazole-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Eight single-ingredient authorizations are currently valid in total." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-posaconazole-1 -->

---

<!-- review:begin ca-lsmpc-20261225-posaconazole-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for POSANOL (DIN 02293404), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> POSANOL® (posaconazole) Solution for Injection, Delayed-Release Tablets and Oral Suspension are indicated for:
>  Prophylaxis of Aspergillus and Candida infections in patients who are at high risk of developing these infections, such as patients with prolonged neutropenia or hematopoietic stem cell transplant (HSCT) recipients.

Source: [POSANOL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00064506.PDF), section 1 INDICATIONS; DIN 02293404; product monograph date 2022-01-04; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-posaconazole-1 -->

<!-- review:begin ca-lsmpcfr-20261225-posaconazole-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for POSANOL (DIN 02293404), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> La solution pour injection, les comprimés à libération retardée et la suspension orale POSANOL® (posaconazole) sont indiqués dans :
> • la prévention des infections à Aspergillus et à Candida chez les patients qui ont un risque élevé de présenter de telles infections, tels que les patients présentant une neutropénie prolongée ou ceux ayant reçu une greffe de cellules souches hématopoïétiques (GCSH);
> • le traitement de l’aspergillose invasive chez les patients dont la maladie est réfractaire à l’amphotéricine B ou à l’itraconazole, ou chez les patients qui ne tolèrent pas ces médicaments;

Source: [POSANOL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00064507.PDF), section 1 INDICATIONS (French product monograph); DIN 02293404; product monograph date 2022-01-04; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-posaconazole-1 -->

## Safety Considerations

**Drug Interactions:** The interaction screening returned 100 interacting drugs in total. The records examined here include the following:

- **Major:** loperamide, triamcinolone, budesonide
- **Moderate:** famotidine, ranitidine, cimetidine, omeprazole, rabeprazole, hydrocortisone, dexamethasone, betamethasone, aprepitant, clarithromycin, saxagliptin, bisacodyl, picosulfuric acid, polyethylene glycol (3350 with electrolytes)

Please refer to the package insert for warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is very high, but it rests on posaconazole's general link to fungal diseases. Pneumocystis lacks the ergosterol target of azoles, and no study shows posaconazole efficacy against pneumocystosis. The only registered trial tests a different drug. The evidence is at the model-prediction and indirect-literature level (L4).

**To proceed, the following is needed:**
- Mechanism of action data, plus an explanation of how an azole could act on an organism that lacks ergosterol
- Direct preclinical or clinical studies of posaconazole in Pneumocystis infection, including comparison with the standard treatment (trimethoprim-sulfamethoxazole)
- Package insert warnings and contraindications from Health Canada
- Approved indication text and dosage form for the Canadian licences
- A review of the major drug interactions, especially with corticosteroids, which are often co-prescribed in pneumocystosis

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Noxafil (posaconazole) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b073b082-7b57-4423-8c06-4fd4263d6f84) |
| 2026-12-01 | „Eight single-ingredient authorizations are currently valid in total.“ → „The DINs in the table above are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for POSANOL added as a quotation | Added a sourced section | [POSANOL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00064506.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for POSANOL added as a quotation | Added a sourced section | [POSANOL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00064507.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

