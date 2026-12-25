---
layout: default
title: Itraconazole
parent: Model Prediction Only (L5)
nav_order: 505
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Itraconazole: predicted new indication Pneumocystosis (evidence level L5). Approved use: Fungal infections (esophageal candidiasis, candidemia, histoplasmosis…"
monitor_inn: "ITRACONAZOLE"
predicted_indications: ["pneumocystosis"]
---

# Itraconazole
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

## Itraconazole: From Fungal Infections to Pneumocystosis
{: .text-alpha }

## One-Sentence Summary

Itraconazole is an azole antifungal originally used for fungal infections such as candidiasis, histoplasmosis, aspergillosis, blastomycosis and sporotrichosis.
The TxGNN model predicts it may be effective for **pneumocystosis**, but the data compiled for this report show **0 registered clinical trials** and only **20 publications**, none of which directly tests itraconazole as a treatment for pneumocystosis.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Fungal infections (esophageal candidiasis, candidemia, histoplasmosis, aspergillosis, blastomycosis, coccidioidomycosis, sporotrichosis, fusariosis, and others). The Canadian licence records contain no indication text. |
| Predicted New Indication | Pneumocystosis |
| TxGNN Prediction Score | 0.9934 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 3 of 4; cancelled: 1) |
| Number of DINs | 4 (marketed: 3) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for itraconazole: "In vitro studies have demonstrated that itraconazole inhibits the cytochrome P450-dependent synthesis of ergosterol, which is a vital component of fungal cell membranes." ([DailyMed: Sporanox (itraconazole) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a4d555fa-787c-40fb-bb7d-b0d4f7318fd0), label version 2026-07-13; accessed 2026-11-19.) Based on general knowledge, itraconazole inhibits fungal CYP51 (lanosterol 14-alpha-demethylase). This blocks ergosterol synthesis and disrupts the fungal cell membrane.

This mechanism raises doubts about the prediction. *Pneumocystis jirovecii* has little or no ergosterol in its membrane and relies mainly on cholesterol and other sterols. An azole is therefore not expected to act directly against it. The very high TxGNN score most likely reflects network proximity to other antifungal indications rather than a validated mechanism.

The literature signal appears to come from itraconazole's use in broad antifungal prophylaxis for immunocompromised patients, such as those with HIV, transplants or febrile neutropenia. In these settings, *Pneumocystis* prophylaxis is usually given by other agents, typically trimethoprim-sulfamethoxazole. The link to the original indications is therefore weak, and the prediction should be treated as a hypothesis only.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

The publications retrieved are mostly reviews and case series about opportunistic infections in immunocompromised patients. None demonstrates that itraconazole treats pneumocystosis. The table lists the most relevant ones.

<!-- review:begin ca-lic-20261105-itraconazole-1 -->

> **Review correction (2026-11-05)**: Originally stated: "All four authorisations are valid single-ingredient products." Removed: the number or status of DINs stated here did not match the Health Canada DPD data (the Health Canada Drug Product Database as of 2026-11-05). The Quick Overview and the table under Canada Market Information show the current number and status of DINs. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261105-itraconazole-1 -->

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [11737382](https://pubmed.ncbi.nlm.nih.gov/11737382/) | 2001 | Randomized, double-blind, placebo-controlled phase III trial | HIV Medicine | Itraconazole capsules tested for preventing deep fungal infections in HIV-infected, immunodeficient patients. This is general antifungal prophylaxis, not pneumocystosis-specific. |
| [21973267](https://pubmed.ncbi.nlm.nih.gov/21973267/) | 2011 | Review | Clinical Pharmacokinetics | Penetration of antifungal and other anti-infective agents into pulmonary epithelial lining fluid. |
| [21418688](https://pubmed.ncbi.nlm.nih.gov/21418688/) | 2010 | Review | BMJ Clinical Evidence | Primary and secondary prophylaxis of opportunistic infections in HIV. |
| [15250025](https://pubmed.ncbi.nlm.nih.gov/15250025/) | 2004 | Review | Clinical Infectious Diseases | Antimicrobial prophylaxis in febrile neutropenia. Trimethoprim-sulfamethoxazole is highly effective against *Pneumocystis* pneumonia. |
| [8397916](https://pubmed.ncbi.nlm.nih.gov/8397916/) | 1993 | Review | Current Clinical Topics in Infectious Diseases | Prophylaxis and treatment of infection in bone marrow transplant recipients. |
| [8016481](https://pubmed.ncbi.nlm.nih.gov/8016481/) | 1993 | Review | Seminars in Respiratory Infections | Infection after lung transplantation. |
| [2121456](https://pubmed.ncbi.nlm.nih.gov/2121456/) | 1990 | Review | Drugs | Therapy and prophylaxis of systemic protozoan infections, including *Pneumocystis carinii*. |
| [26036497](https://pubmed.ncbi.nlm.nih.gov/26036497/) | 2015 | Cohort | Transplantation Proceedings | Single-centre experience of invasive fungal infections after kidney transplantation. |
| [2233233](https://pubmed.ncbi.nlm.nih.gov/2233233/) | 1990 | Case series | Medicine | Disseminated histoplasmosis in AIDS: clinical findings, diagnosis and treatment. |
| [36891307](https://pubmed.ncbi.nlm.nih.gov/36891307/) | 2023 | Case report and review | Frontiers in Immunology | *Talaromyces marneffei* and *Pneumocystis jirovecii* coinfection in a child with a STAT1 mutation. |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02462559 | MINT-ITRACONAZOLE | ITRACONAZOLE | Marketed |
| 02484315 | JAMP ITRACONAZOLE ORAL SOLUTION | ITRACONAZOLE | Marketed |
| 02495988 | ODAN ITRACONAZOLE | ITRACONAZOLE | Marketed |
| 02047454 | SPORANOX | ITRACONAZOLE | Cancelled post market |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-itraconazole-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for MINT-ITRACONAZOLE (DIN 02462559), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> MINT-ITRACONAZOLE (itraconazole) capsules are indicated for:
> • the treatment of the following systemic fungal infections in normal, predisposed or immunocompromised patients:
> 1. Invasive and non-invasive pulmonary aspergillosis.
> 2. Oral and/or esophageal candidiasis.
> 3. Chronic pulmonary histoplasmosis.
> 4. Cutaneous and lymphatic sporotrichosis.
> 5. Paracoccidioidomycosis.
> 6. Chromoblastomycosis.(formerly chromomycosis)

Source: [MINT-ITRACONAZOLE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086638.PDF), section 1 INDICATIONS; DIN 02462559; product monograph date 2026-11-05; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-itraconazole-1 -->

<!-- review:begin ca-lsmpcfr-20261225-itraconazole-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for JAMP ITRACONAZOLE ORAL SOLUTION (DIN 02484315), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> La solution orale JAMP Itraconazole Oral Solution (itraconazole) à 10 mg/mL est indiquée pour :
> • le traitement des candidoses buccales et/ou œsophagiennes chez les patients adultes séropositifs au VIH ou autrement immunodéprimés.

Source: [JAMP ITRACONAZOLE ORAL SOLUTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00074720.PDF), section 1 INDICATIONS (French product monograph); DIN 02484315; product monograph date 2024-02-02; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-itraconazole-1 -->

## Safety Considerations

- **Contraindications suggested by the knowledge graph** (these come from drug-disease relationships, not from package insert text):
  - Cardiac: long QT syndrome (including familial), torsades de pointes, congestive heart failure, heart failure, cardiomyopathy, hypertrophic cardiomyopathy, myocardial ischemia, coronary artery disease, heart valve disease.
  - Liver and kidney: liver disease, drug-induced liver injury, kidney disease, impaired renal function.
  - Other: chronic obstructive pulmonary disease, peripheral neuropathy, hearing loss, vision disorders.
  - The graph also lists several metabolic and other conditions, including potassium deficiency, hypercalcaemia and achlorhydria.
- **Drug Interactions**: 100 interactions were recorded. The major ones are:
  - Loperamide
  - Triamcinolone
  - Budesonide
- **Moderate interactions** include:
  - Acid-reducing agents (famotidine, ranitidine, cimetidine, omeprazole, rabeprazole)
  - Corticosteroids (hydrocortisone, dexamethasone, betamethasone)
  - Alosetron
  - Aprepitant
- **Minor interactions** include metformin, pioglitazone, chlorpropamide and amphotericin B.

Package insert warnings and contraindications were not available in the data compiled for this report. Please refer to the Health Canada package insert.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
- The TxGNN score is high (0.9934), but the evidence is at L4: there are no registered trials and no study directly supports itraconazole for pneumocystosis.
- *Pneumocystis* has little or no ergosterol, so the azole mechanism is not expected to work. The score likely reflects network proximity rather than real activity.
- Established agents such as trimethoprim-sulfamethoxazole already cover prophylaxis and treatment.

**To proceed, the following is needed:**
- Preclinical data (in vitro or animal models) showing activity of itraconazole against *Pneumocystis*.
- A mechanistic rationale that explains activity without ergosterol dependence.
- Package insert warnings and contraindications from Health Canada, which are currently missing and block safety screening.
- Mechanism-of-action data and approved-indication text for the Canadian licences.
- A review of cardiac and hepatic risks and of the major drug interactions, if the project advances.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "All four authorisations are valid single-ingredient products" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-11-19 | "Detailed mechanism-of-action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Sporanox (itraconazole) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a4d555fa-787c-40fb-bb7d-b0d4f7318fd0) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for MINT-ITRACONAZOLE added as a quotation | Added a sourced section | [MINT-ITRACONAZOLE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086638.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for JAMP ITRACONAZOLE ORAL SOLUTION added as a quotation | Added a sourced section | [JAMP ITRACONAZOLE ORAL SOLUTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00074720.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

