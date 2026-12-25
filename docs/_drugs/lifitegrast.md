---
layout: default
title: Lifitegrast
parent: Model Prediction Only (L5)
nav_order: 549
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
description: "Lifitegrast: predicted new indication Penile fibromatosis (evidence level L5). Approved use: Dry eye syndrome (xerophthalmia)"
monitor_inn: "LIFITEGRAST"
predicted_indications: ["penile fibromatosis", "palmar fibromatosis", "Ledderhose disease", "infantile digital fibromatosis", "severe nonproliferative diabetic retinopathy", "diabetic retinopathy"]
---

# Lifitegrast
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

## Lifitegrast: From Dry Eye Syndrome to Penile Fibromatosis
{: .text-alpha }

## One-Sentence Summary

Lifitegrast is a topical eye medicine originally used to treat dry eye syndrome (keratoconjunctivitis sicca).
The TxGNN model predicts it may be effective for **penile fibromatosis**, but this rests only on a model score, with **0 clinical trials** and **0 publications** supporting this specific prediction.
Among the other predictions, only diabetic retinopathy has any related literature (1 paper, indirect).

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Dry eye syndrome (xerophthalmia) |
| Predicted New Indication | Penile fibromatosis |
| TxGNN Prediction Score | 0.9959 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

Lifitegrast is an LFA-1 (integrin alpha-L, ITGAL) antagonist. In laboratory assays it blocks T-cell adhesion to ICAM-1 (IC50 about 3 nM in Jurkat cells and 9 nM in HuT 78 cells) and reduces the release of inflammatory mediators. It was designed for minimal systemic exposure, so that it acts mainly at the site of application. The mechanism described here comes from pharmacology data on the drug's target. According to the Mechanism of Action section of the US FDA-approved prescribing information for lifitegrast: "Lifitegrast binds to the integrin LFA-1, a cell surface protein found on leukocytes and blocks the interaction of LFA-1 with its cognate ligand intercellular adhesion molecule-1 (ICAM-1). ICAM-1 may be overexpressed in corneal and conjunctival tissues in DED." ([DailyMed: Xiidra (lifitegrast) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8589d376-ac10-4ddb-9c53-2e0c8d5675c4), label version 2025-08-18; accessed 2026-11-19.)

Dry eye disease is driven partly by T-cell-mediated inflammation on the ocular surface. Fibromatoses such as Peyronie's disease involve fibroblast proliferation and chronic inflammation. A link through inflammation is therefore conceivable, but it is speculative. No preclinical or clinical data were found to support it.

The same caution applies to the other top predictions, including palmar fibromatosis (Dupuytren's contracture), Ledderhose disease and infantile digital fibromatosis. Their scores come from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence, so they are not independent evidence. A further concern is that lifitegrast is a topical eye drop with deliberately low systemic exposure, so reaching tissues such as the penis, palm or foot is doubtful.

The most biologically plausible alternative is **diabetic retinopathy** (score 0.9903). ICAM-1/LFA-1-mediated leukocyte adhesion contributes to retinal inflammation and capillary leukostasis. Delivery to the back of the eye from an eye drop remains a major uncertainty.

---

## Clinical Trial Evidence

Currently no related clinical trials registered for penile fibromatosis or any of the other predicted indications.

---

## Literature Evidence

For the top prediction (penile fibromatosis), currently no related literature is available.

For the diabetic retinopathy prediction, one paper was identified:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [41158172](https://pubmed.ncbi.nlm.nih.gov/41158172/) | 2025 | Genetic/proteomic association study | International Journal of Ophthalmology | Mendelian randomization combining plasma proteomics and genome-wide association data to identify therapeutic targets for retinal neurodegenerative diseases. It is a target-prioritization study, not a clinical study of lifitegrast, so the evidence is indirect. |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02471027 | XIIDRA | LIFITEGRAST | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-lifitegrast-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for XIIDRA (DIN 02471027), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> XIIDRA® (Lifitegrast) is indicated for the treatment of the signs and symptoms of dry eye disease.

Source: [XIIDRA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00076733.PDF), section 1 INDICATIONS; DIN 02471027; product monograph date 2024-08-20; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-lifitegrast-1 -->

<!-- review:begin ca-lsmpcfr-20261225-lifitegrast-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for XIIDRA (DIN 02471027), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> XIIDRAMD (lifitegrast) est indiqué pour le traitement des signes et des symptômes de la sécheresse oculaire.

Source: [XIIDRA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00076734.PDF), section 1 INDICATIONS (French product monograph); DIN 02471027; product monograph date 2024-08-20; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-lifitegrast-1 -->

## Safety Considerations

**Drug Interactions**
- The interaction data compiled for this report contain only a pharmacology entry: lifitegrast's target is LFA-1 (ITGAL, integrin alpha-L). No drug-drug interactions were recorded.

Please refer to the package insert for warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction for penile fibromatosis has a very high model score (0.9959) but no trials, no literature and no confirmed mechanistic link. Evidence is at the lowest level (L5). The topical ocular formulation, with minimal systemic exposure, makes reaching the diseased tissue doubtful.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications, which are currently missing and block safety screening
- Detailed mechanism of action data
- Preclinical proof of concept, for example LFA-1 antagonism in fibroblast or fibrosis models, or in a retinal inflammation model (the most plausible follow-up, for diabetic retinopathy)
- Assessment of a suitable route and formulation for the target tissue, since route compatibility has not yet been evaluated
- Pediatric safety data if infantile digital fibromatosis is considered

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-20 | "Note that the formal mechanism-of-action field was not available in the data compiled for this report. The mechanism described here comes from pharmacology data on the drug's target" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt (revised 2026-11-20; earlier version kept in the record) | [DailyMed: Xiidra (lifitegrast) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8589d376-ac10-4ddb-9c53-2e0c8d5675c4) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for XIIDRA added as a quotation | Added a sourced section | [XIIDRA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00076733.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for XIIDRA added as a quotation | Added a sourced section | [XIIDRA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00076734.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

