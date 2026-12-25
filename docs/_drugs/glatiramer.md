---
layout: default
title: Glatiramer
parent: Model Prediction Only (L5)
nav_order: 432
drugbank_id: DB05259
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Glatiramer: predicted new indication Hemoglobinopathy (evidence level L5). Approved use: Not available in the Canadian license data (glatiramer is generally u…"
monitor_inn: "Glatiramer"
predicted_indications: ["hemoglobinopathy"]
---

# Glatiramer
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

## Glatiramer: From Multiple Sclerosis to Hemoglobinopathy
{: .text-alpha }

## One-Sentence Summary

Glatiramer is an immunomodulating drug marketed in Canada (as COPAXONE and related products), and its original approved indication text is not available in the data compiled for this report. The TxGNN model predicts it may be effective for **hemoglobinopathy**, but there are **0 clinical trials** and only **1 loosely related publication** (a case report on natalizumab discontinuation in multiple sclerosis), so the prediction rests almost entirely on the model's score. The score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not available in the Canadian license data (glatiramer is generally used in multiple sclerosis, based on the literature retrieved) |
| Predicted New Indication | Hemoglobinopathy |
| TxGNN Prediction Score | 0.9903 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 4 of 4) |
| Number of DINs | 4 (marketed: 4) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for glatiramer: "The mechanism(s) by which glatiramer acetate exerts its effects in patients with MS are not fully understood. However, glatiramer acetate is thought to act by modifying immune processes that are believed to be responsible for the pathogenesis of MS." ([DailyMed: Glatopa (glatiramer acetate) prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0679689e-8930-4d6a-b922-5125082b2716), label version 2026-10-26; accessed 2026-11-19.) Based on general pharmacological knowledge, glatiramer is an immunomodulator, a random amino acid copolymer that shifts T-cell responses toward Th2/regulatory phenotypes and competes with myelin antigens for MHC presentation. This is the basis of its use in multiple sclerosis.

For hemoglobinopathy, however, **no credible mechanistic link was identified**. Hemoglobinopathies are inherited disorders of globin chain synthesis or structure and are not primarily immune-mediated. The only linked paper discusses immune disorders after natalizumab discontinuation in a patient with MS who also had beta thalassemia; it does not address treating hemoglobinopathy. The high TxGNN score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence; it has no clinical support.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [28372806](https://pubmed.ncbi.nlm.nih.gov/28372806/) | 2017 | Review/Commentary (case report) | Revue neurologique | Describes multiple immune disorders after natalizumab discontinuation in a woman with MS and a history of beta thalassemia; it does not evaluate glatiramer as a treatment for hemoglobinopathy |

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02245619 | COPAXONE | GLATIRAMER ACETATE | Marketed |
| 02456915 | COPAXONE | GLATIRAMER ACETATE | Marketed |
| 02460661 | GLATECT | GLATIRAMER ACETATE | Marketed |
| 02541440 | GLATIRAMER ACETATE INJECTION | GLATIRAMER ACETATE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-glatiramer-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for COPAXONE (DIN 02245619), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> COPAXONE (glatiramer acetate) is indicated for:
> 20 mg/mL once-daily:
> Treatment of ambulatory patients with Relapsing Remitting Multiple Sclerosis (RRMS), including patients who have experienced a single demyelinating event and have lesions typical of multiple sclerosis on brain MRI:
> • To decrease the frequency of clinical exacerbations
> • To reduce the number and volume of active brain lesions identified on Magnetic Resonance Imaging (MRI) scans.

Source: [COPAXONE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080212.PDF), section 1 INDICATIONS; DIN 02245619; product monograph date 2025-04-11; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-glatiramer-1 -->

<!-- review:begin ca-lsmpcfr-20261225-glatiramer-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for COPAXONE (DIN 02245619), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> COPAXONE (acétate de glatiramère) est indiqué pour :
> 20 mg/mL 1 fois par jour :
> Le traitement des patients ambulatoires atteints de sclérose en plaques (SP) rémittente, y compris ceux qui ont subi un événement démyélinisant unique et qui ont des lésions typiques de la SP détectées par examens d’imagerie par résonance magnétique (IRM) cérébrale :
> • pour diminuer la fréquence des poussées cliniques ;
> • pour réduire le nombre et le volume des lésions cérébrales actives détectées par examens d’IRM.

Source: [COPAXONE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080360.PDF), section 1 INDICATIONS (French product monograph); DIN 02245619; product monograph date 2025-04-11; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-glatiramer-1 -->

## Safety Considerations

- **Drug Interactions**: One interaction is on record. **Natalizumab** is flagged as a **Major** interaction (DDInter).

Please refer to the package insert for other safety information, including warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is model-only (L5). There are no registered trials, the single linked paper is not about treating hemoglobinopathy, and no mechanistic rationale connects an immunomodulator to disorders of globin synthesis. The same pattern holds for the other top-ranked predictions: most have no supporting data, and the breast carcinoma literature addresses cancer risk in MS patients rather than anti-tumour efficacy.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Mechanism of action data, to allow a proper mechanistic-link analysis
- Approved indication text, dosage forms and route information for the Canadian licenses
- Preclinical or mechanistic evidence that glatiramer has any effect in hemoglobinopathy
- A review of the Major interaction with natalizumab before any use alongside it

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Glatopa (glatiramer acetate) prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0679689e-8930-4d6a-b922-5125082b2716) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for COPAXONE added as a quotation | Added a sourced section | [COPAXONE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080212.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for COPAXONE added as a quotation | Added a sourced section | [COPAXONE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080360.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

