---
layout: default
title: Venetoclax
parent: Model Prediction Only (L5)
nav_order: 970
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
description: "Venetoclax: predicted new indication Hodgkins lymphoma (evidence level L5). Approved use: Acute lymphoblastic/lymphocytic leukemia"
monitor_inn: "VENETOCLAX"
predicted_indications: ["Hodgkins lymphoma", "chronic myelogenous leukemia, BCR-ABL1 positive", "Ewing sarcoma", "follicular lymphoma", "metastatic neoplasm", "malignant spiradenoma"]
---

# Venetoclax
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **6** 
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

## Venetoclax: From Acute Lymphoblastic Leukemia and Richter Syndrome to Hodgkins lymphoma
{: .text-alpha }

## One-Sentence Summary

Venetoclax is an oral BCL-2 inhibitor. The data compiled for this report list acute lymphoblastic leukemia and Richter syndrome as its original indications.
The TxGNN model predicts it may be effective for **chronic lymphocytic leukemia/small lymphocytic lymphoma (CLL/SLL) with immunoglobulin heavy chain variable-region gene somatic hypermutation**.
No clinical trials or publications are currently linked to this specific subtype, so the evidence is model prediction plus indirect mechanistic reasoning.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Acute lymphoblastic/lymphocytic leukemia; Richter syndrome (Canadian label indication text was not available) |
| Predicted New Indication | CLL/SLL with immunoglobulin heavy chain variable-region gene somatic hypermutation |
| TxGNN Prediction Score | 0.9951 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 4 of 4) |
| Number of DINs | 4 (marketed: 4) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for venetoclax: "Venetoclax is a selective and orally bioavailable small-molecule inhibitor of BCL-2, an anti-apoptotic protein. Overexpression of BCL-2 has been demonstrated in CLL and AML cells where it mediates tumor cell survival and has been associated with resistance to chemotherapeutics." ([DailyMed: Venclexta (venetoclax) prescribing information, AbbVie Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b118a40d-6b56-cee3-10f6-ded821a97018), label version 2026-05-20; accessed 2026-11-19.) Based on known information, venetoclax is a selective BCL-2 inhibitor. It restores apoptosis in cells that depend on BCL-2 for survival.

The predicted indication is a molecular subtype (IGHV-mutated) of CLL/SLL, a disease in which BCL-2 overexpression is a central feature. Venetoclax is already marketed in Canada, and the analysis of this prediction notes that it is established for CLL/SLL in general. This supports a strong mechanistic rationale.

The prediction therefore looks more like a subtype of an established indication than a true repurposing signal. No trials or literature in the compiled data address the IGHV-mutated subtype specifically, so the high score is not independently confirmed.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available.

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02458039 | VENCLEXTA | VENETOCLAX | Marketed |
| 02458047 | VENCLEXTA | VENETOCLAX | Marketed |
| 02458055 | VENCLEXTA | VENETOCLAX | Marketed |
| 02458063 | VENCLEXTA | VENETOCLAX | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The DINs in the table above are single-ingredient products; the table shows the current status of each in the DPD. Dosage form and approved indication text were not available.

<!-- review:begin ca-lic-20261201s-venetoclax-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All four authorizations are valid single-ingredient products." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-venetoclax-1 -->

---

<!-- review:begin ca-lsmpc-20261225-venetoclax-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for VENCLEXTA (DIN 02458039), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> • VENCLEXTA (venetoclax), in combination with obinutuzumab, is indicated for the treatment of patients with previously untreated chronic lymphocytic leukemia (CLL).
> • VENCLEXTA, in combination with ibrutinib, is indicated for the treatment of adult patients with previously untreated CLL.

Source: [VENCLEXTA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084496.PDF), section 1 INDICATIONS; DIN 02458039; product monograph date 2026-04-28; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-venetoclax-1 -->

<!-- review:begin ca-lsmpcfr-20261225-venetoclax-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for VENCLEXTA (DIN 02458039), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> • VENCLEXTA (vénétoclax) en association avec l’obinutuzumab est indiqué pour le traitement des patients atteints de leucémie lymphoïde chronique (LLC) n’ayant jamais été traités.
> • VENCLEXTA en association avec l’ibrutinib est indiqué pour le traitement des adultes atteints de leucémie lymphoïde chronique (LLC) n’ayant jamais été traités.

Source: [VENCLEXTA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084778.PDF), section 1 INDICATIONS (French product monograph); DIN 02458039; product monograph date 2026-04-28; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-venetoclax-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (BCL-2 inhibitor, BH3 mimetic) |
| Myelosuppression Risk | Please refer to the package insert warnings and precautions (neutropenia is generally recognised with this class) |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | CBC with differential; tumour lysis syndrome laboratory monitoring (electrolytes, uric acid, creatinine) is generally advised |
| Handling Protection | Please refer to the package insert warnings and precautions |

---

## Safety Considerations

**Drug Interactions:** The interaction screening completed with 100 interactions in total. The 20 shown in the compiled data include these Major-level interactions:

- Aprepitant
- Dexamethasone
- Clarithromycin
- Eliglustat
- Rolapitant
- Fidaxomicin
- Cobicistat
- Deferiprone
- Samarium (153Sm) lexidronam

Moderate-level interactions include alvimopan, loperamide, cimetidine, naldemedine, metreleptin, miconazole, rifaximin, clotrimazole, troglitazone and deferasirox. Naloxegol is rated Minor.

For other safety information (warnings, contraindications), please refer to the package insert. Label warnings and contraindications were not available in the compiled data.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The predicted indication has a plausible BCL-2-based mechanism and sits within a disease area where venetoclax is already marketed. However, no trials or publications are linked to this specific subtype. The prediction is therefore not an independent repurposing signal at this stage.

**To proceed, the following is needed:**
- Subtype-specific evidence, such as IGHV-stratified analyses from existing CLL/SLL venetoclax trials
- Canadian package insert text (indications, warnings and contraindications) to confirm current labelled use
- Detailed mechanism of action data (MOA)
- A drug-interaction management plan, especially for strong CYP3A inhibitors, and a monitoring plan for tumour lysis syndrome and myelosuppression

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Venclexta (venetoclax) prescribing information, AbbVie Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b118a40d-6b56-cee3-10f6-ded821a97018) |
| 2026-12-01 | „All four authorizations are valid single-ingredient products.“ → „The DINs in the table above are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for VENCLEXTA added as a quotation | Added a sourced section | [VENCLEXTA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084496.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for VENCLEXTA added as a quotation | Added a sourced section | [VENCLEXTA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084778.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

