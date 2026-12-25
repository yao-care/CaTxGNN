---
layout: default
title: Elosulfase Alfa
parent: Model Prediction Only (L5)
nav_order: 322
evidence_level: L5
indication_count: 8
last_modified_at: 2026-11-24
description: "Elosulfase Alfa: predicted new indication Scheie syndrome (evidence level L5). Approved use: Mucopolysaccharidosis (MPS IVA, Morquio A syndrome)"
monitor_inn: "ELOSULFASE ALFA"
predicted_indications: ["Scheie syndrome", "Hurler syndrome", "Sanfilippo syndrome", "camptodactyly, myopia, and fibrosis of the medial rectus muscle of eye", "ptosis-vocal cord paralysis syndrome", "ptosis-strabismus-ectopic pupils syndrome", "ptosis-upper ocular movement limitation-absence of lacrimal punctum syndrome", "congenital Horner syndrome (disease)"]
---

# Elosulfase Alfa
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

## Elosulfase Alfa: From Mucopolysaccharidosis to Scheie Syndrome
{: .text-alpha }

## One-Sentence Summary

Elosulfase alfa is an enzyme replacement therapy originally used to treat mucopolysaccharidosis (specifically MPS IVA, Morquio A syndrome).
The TxGNN model predicts it may be effective for **Scheie syndrome**, but there are currently **no clinical trials and no publications** supporting this specific prediction.
The score reflects network proximity within the MPS disease family, not demonstrated efficacy.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Mucopolysaccharidosis (MPS IVA, Morquio A syndrome) |
| Predicted New Indication | Scheie syndrome |
| TxGNN Prediction Score | 0.9990 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for elosulfase alfa: "Mucopolysaccharidoses comprise a group of lysosomal storage disorders caused by the deficiency of specific lysosomal enzymes required for the catabolism of glycosaminoglycans (GAG). Mucopolysaccharidosis IVA (MPS IVA, Morquio A Syndrome) is characterized by the absence or marked reduction in N -acetylgalactosamine-6-sulfatase activity. […] Elosulfase alfa uptake by cells into lysosomes is mediated by the binding of mannose-6-phosphate-terminated oligosaccharide chains of elosulfase alfa to mannose-6-phosphate receptors." ([DailyMed: Vimizim (elosulfase alfa) prescribing information, BioMarin Pharmaceutical Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0caa2565-12b2-0ad0-1f9a-273e81c3d4cc), label version 2025-10-30; accessed 2026-11-19.) Based on known information, elosulfase alfa replaces the enzyme N-acetylgalactosamine-6-sulfatase (GALNS), which breaks down keratan sulfate and chondroitin-6-sulfate. Its efficacy in MPS IVA is established.

Scheie syndrome (attenuated MPS I) is caused by a deficiency of a different enzyme, alpha-L-iduronidase. This leads to accumulation of dermatan sulfate and heparan sulfate, not the substrates that elosulfase alfa acts on. The two diseases therefore have different enzyme defects and different substrates. The only shared feature is that both are lysosomal storage disorders treated by enzyme replacement.

The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases within the MPS family, not biological evidence or a shared enzymatic mechanism. The prediction is plausible only as a class-level association and is not mechanistically supported.

---

## Clinical Trial Evidence

Currently no related clinical trials registered for Scheie syndrome.

For context, the next-ranked prediction, Hurler syndrome (severe MPS I), has one registered trial: [NCT04532047](https://clinicaltrials.gov/study/NCT04532047) (PEARL), a Phase 1 trial of prenatal enzyme replacement for lysosomal storage disorders (recruiting, 10 participants). It is an early safety study, the enzymes tested are likely disease-specific, and it does not show elosulfase alfa efficacy in MPS I.

---

## Literature Evidence

Currently no related literature available for Scheie syndrome.

The literature retrieved for other predicted indications concerns almost entirely Morquio A syndrome (MPS IVA), the original indication. It supports the existing use and not a new one. Key examples:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [24810369](https://pubmed.ncbi.nlm.nih.gov/24810369/) | 2014 | RCT | J Inherit Metab Dis | Phase 3 randomised placebo-controlled study of elosulfase alfa in Morquio A syndrome |
| [25284089](https://pubmed.ncbi.nlm.nih.gov/25284089/) | 2015 | RCT | Mol Genet Metab | Multi-domain impact of elosulfase alfa in the pivotal Phase 3 trial |
| [27380995](https://pubmed.ncbi.nlm.nih.gov/27380995/) | 2016 | Cohort | Mol Genet Metab | Long-term endurance and safety over 96 weeks in a Phase 3 extension study |
| [41088244](https://pubmed.ncbi.nlm.nih.gov/41088244/) | 2025 | Review | Orphanet J Rare Dis | Recent advances in MPS IVA treatment; ERT is currently the only approved therapy |
| [42363262](https://pubmed.ncbi.nlm.nih.gov/42363262/) | 2026 | Cohort | Orphanet J Rare Dis | Long-term follow-up and response to elosulfase alfa in a Czech MPS IVA cohort |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02427184 | VIMIZIM | ELOSULFASE ALFA | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-elosulfase_alfa-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for VIMIZIM (DIN 02427184), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Vimizim (elosulfase alfa) is indicated for long-term enzyme replacement therapy in patients with a confirmed diagnosis of Mucopolysaccharidosis IVA (Morquio A syndrome, or MPS IVA).
> Vimizim treatment should be supervised by a physician or health professional experienced in the management of patients with mucopolysaccharidoses. Administration of Vimizim should be carried out by an appropriately trained health professional with the ability to manage medical emergencies.

Source: [VIMIZIM — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00035674.PDF), section 1 INDICATIONS; DIN 02427184; product monograph date 2016-07-14; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-elosulfase_alfa-1 -->

<!-- review:begin ca-lsmpcfr-20261225-elosulfase_alfa-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for VIMIZIM (DIN 02427184), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Vimizim (élosulfase alpha) est indiqué pour une enzymothérapie substitutive à long terme chez des patients pour lesquels un diagnostic de mucopolysaccharidose de type IVA (maladie de Morquio de type A ou MPS IVA) a été confirmé.
> Le traitement par Vimizim doit être supervisé par un médecin ou professionnel de la santé qualifié ayant l’expérience du traitement des patients atteints d’une mucopolysaccharidose.

Source: [VIMIZIM — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00035865.PDF), section 1 INDICATIONS (French product monograph); DIN 02427184; product monograph date 2016-07-14; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-elosulfase_alfa-1 -->

## Safety Considerations

Please refer to the package insert for safety information. No drug interactions were found in the data compiled for this report.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The Scheie syndrome prediction has no clinical trials or publications behind it (L5). Elosulfase alfa targets GALNS and its substrates, whereas Scheie syndrome involves alpha-L-iduronidase deficiency and different substrates, so there is no direct mechanistic rationale. Other top predictions are either the original indication (MPS IVA) or are unsupported by mechanism or evidence.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from Health Canada, which are currently missing and block safety screening
- Detailed mechanism-of-action data
- Preclinical evidence on whether GALNS replacement has any effect on dermatan sulfate or heparan sulfate accumulation
- Any clinical or literature evidence of elosulfase alfa use in MPS I; established MPS I enzyme therapy (alpha-L-iduronidase replacement) should be the comparator

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Vimizim (elosulfase alfa) prescribing information, BioMarin Pharmaceutical Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0caa2565-12b2-0ad0-1f9a-273e81c3d4cc) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for VIMIZIM added as a quotation | Added a sourced section | [VIMIZIM — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00035674.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for VIMIZIM added as a quotation | Added a sourced section | [VIMIZIM — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00035865.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

