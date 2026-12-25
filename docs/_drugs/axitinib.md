---
layout: default
title: Axitinib
parent: Model Prediction Only (L5)
nav_order: 88
evidence_level: L5
indication_count: 4
monitor_inn: "Axitinib"
predicted_indications: ["liposarcoma", "ovarian myxoid liposarcoma", "angiolipoma", "familial spontaneous pneumothorax"]
last_modified_at: 2026-11-24
description: "Axitinib: predicted new indication liposarcoma (evidence level L5). In Canada: 2 DINs (2 marketed)"
---

# Axitinib
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **4** 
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

## Axitinib: Tyrosine kinase inhibitor (VEGFR/PDGFR) → liposarcoma
{: .text-alpha }

## One-Sentence Summary

Axitinib is an oral kinase inhibitor marketed in Canada under the brand name INLYTA.
The TxGNN model predicts it may be effective for **liposarcoma**, but the support so far is **1 preclinical publication** and **no registered clinical trials** in the data compiled for this report.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | liposarcoma |
| TxGNN Prediction Score | 0.9987 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for axitinib: "Axitinib has been shown to inhibit receptor tyrosine kinases including vascular endothelial growth factor receptors (VEGFR)-1, VEGFR-2, and VEGFR-3 at therapeutic plasma concentrations. These receptors are implicated in pathologic angiogenesis, tumor growth, and cancer progression." ([DailyMed: Inlyta (axitinib) prescribing information, U.S. Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8a903e31-936e-4ed7-8a59-59f32374f338), label version 2026-03-12; accessed 2026-11-19.) Axitinib is generally understood to be an antiangiogenic kinase inhibitor acting on VEGFR and PDGFR pathways, which is the basis for the mechanistic link described below.

A 2016 laboratory study reported that axitinib had antiangiogenic and antitumour activity in myxoid liposarcoma cell lines, a rare form of soft-tissue sarcoma. This is consistent with VEGFR/PDGFR inhibition and suggests the prediction is biologically plausible.

However, that study addresses myxoid liposarcoma, one subtype, and is preclinical only. It does not show clinical benefit in patients with liposarcoma as a whole. Because no cited study directly tests axitinib in liposarcoma patients, the evidence level is held at L5 (model prediction with only indirect support).

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [27822137](https://pubmed.ncbi.nlm.nih.gov/27822137/) | 2016 | Preclinical (in vitro/in vivo) | Sarcoma | Axitinib showed antiangiogenic and antitumour activity against myxoid liposarcoma cell lines, identified in a screen of targeted and chemotherapy agents |

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02389630 | INLYTA | AXITINIB | Marketed |
| 02389649 | INLYTA | AXITINIB | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-axitinib-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for INLYTA (DIN 02389630), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> INLYTA (axitinib) is indicated:
> • for the treatment of patients with metastatic renal cell carcinoma (RCC) of clear cell histology after failure of prior systemic therapy with either a cytokine or the VEGFR-TKI, sunitinib.

Source: [INLYTA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084214.PDF), section 1 INDICATIONS; DIN 02389630; product monograph date 2026-04-07; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-axitinib-1 -->

<!-- review:begin ca-lsmpcfr-20261225-axitinib-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for INLYTA (DIN 02389630), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> INLYTA (axitinib) est indiqué :
> • pour le traitement de l’adénocarcinome rénal métastatique (ARM) à cellules claires après l’échec du traitement systémique par une cytokine ou le sunitinib, un inhibiteur de la tyrosine kinase associée au récepteur du facteur de croissance de l’endothélium vasculaire (VEGF).

Source: [INLYTA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084555.PDF), section 1 INDICATIONS (French product monograph); DIN 02389630; product monograph date 2026-04-07; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-axitinib-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (kinase inhibitor) |
| Myelosuppression Risk | Please refer to the package insert warnings and precautions |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Please refer to the package insert warnings and precautions |
| Handling Protection | Please refer to the package insert warnings and precautions |

## Safety Considerations

- **Drug Interactions**: 100 interacting drugs were identified. Major-level interactions include **clarithromycin** and **dexamethasone**. Moderate-level interactions include **aprepitant**, **clotrimazole**, **miconazole** and **naltrexone**. The remaining entries listed (acid reducers and antacids such as famotidine, ranitidine, rabeprazole, cimetidine, aluminium hydroxide and calcium carbonate) are Minor.

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The only supporting evidence is a single preclinical study in one liposarcoma subtype, with no clinical trials. The prediction is a research question rather than a candidate ready for development.

**To proceed, the following is needed:**
- Clinical data (trials or case series) in liposarcoma patients
- Mechanism-of-action data to strengthen the mechanistic analysis
- Package insert warnings and contraindications from Health Canada for safety screening
- A review of the clinically relevant major interactions (clarithromycin, dexamethasone)

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Inlyta (axitinib) prescribing information, U.S. Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8a903e31-936e-4ed7-8a59-59f32374f338) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for INLYTA added as a quotation | Added a sourced section | [INLYTA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084214.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for INLYTA added as a quotation | Added a sourced section | [INLYTA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084555.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

