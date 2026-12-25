---
layout: default
title: Nabumetone
parent: Model Prediction Only (L5)
nav_order: 638
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "NABUMETONE"
predicted_indications: ["acromesomelic dysplasia, Hunter-Thompson type", "brachyolmia-amelogenesis imperfecta syndrome", "myosclerosis", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "brachyolmia", "brachydactyly-syndactyly syndrome", "pseudoachondroplasia", "WHIM syndrome", "rheumatoid nodulosis"]
description: "Nabumetone: predicted new indication Acromesomelic dysplasia, Hunter-Thompson type (evidence level L5). In Canada: 1 DIN (1 marketed)"
---

# Nabumetone
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **9** 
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

## Nabumetone: Acromesomelic dysplasia, Hunter-Thompson type
{: .text-alpha }

## One-Sentence Summary

Nabumetone is a nonsteroidal anti-inflammatory drug (NSAID) originally used for rheumatoid arthritis, osteoarthritis and related joint conditions.
The TxGNN model predicts it may be effective for **acromesomelic dysplasia, Hunter-Thompson type**, but there are currently **0 clinical trials** and **0 publications** supporting this direction. The prediction rests on the model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Acromesomelic dysplasia, Hunter-Thompson type |
| TxGNN Prediction Score | 0.9999 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of nabumetone as: Cyclooxygenase-2 inhibitor ([ChEMBL CHEMBL1070 (nabumetone): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1070), CC BY-SA 3.0; accessed 2026-11-19.) Based on known information, nabumetone is a COX-2-preferential NSAID, and its efficacy in arthritis-related pain and inflammation is established.

Acromesomelic dysplasia, Hunter-Thompson type, is a rare skeletal dysplasia caused by mutations in the CDMP1/GDF5 gene, which disrupt BMP/GDF5 signalling during cartilage formation. No plausible mechanism links COX inhibition to correcting this defect. The high score most likely reflects the model's network proximity to other skeletal and joint conditions rather than a therapeutic rationale.

The other top-ranked predictions show the same pattern. Most are rare skeletal or developmental syndromes with no mechanistic connection to prostaglandin synthesis inhibition.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02238639 | NABUMETONE | NABUMETONE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-nabumetone-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for NABUMETONE (DIN 02238639), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> NABUMETONE (Nabumetone tablets) is indicated for:
>  Acute and chronic relief of the signs and symptoms of rheumatoid arthritis and osteoarthritis.

Source: [NABUMETONE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00070052.PDF), section 1 INDICATIONS; DIN 02238639; product monograph date 2023-03-24; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-nabumetone-1 -->

<!-- review:begin ca-lsmpcfr-20261225-nabumetone-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for NABUMETONE (DIN 02238639), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> NABUMETONE (comprimés de nabumétone) est indiqué pour :
> • le soulagement à court et à long terme des signes et des symptômes de la polyarthrite rhumatoïde et de l’arthrose.

Source: [NABUMETONE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00070053.PDF), section 1 INDICATIONS (French product monograph); DIN 02238639; product monograph date 2023-03-24; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-nabumetone-1 -->

## Safety Considerations

- **Contraindications flagged in the knowledge graph** (these come from graph edges, not label text): hypertension and hypertensive disorder, kidney disease, liver disease, gallbladder disease, peptic ulcer disease (including active), blood coagulation disease, myocardial infarction, coronary thrombosis, cardiovascular and heart disease, hemoglobinopathy, pyoureter, and substance abuse/dependence.
- **Drug Interactions**: 100 interactions were found in the DDI query; the 20 retrieved are summarised here.
  - **Moderate**: acetylsalicylic acid, corticosteroids (hydrocortisone, dexamethasone, betamethasone, triamcinolone, budesonide), metformin, sulfonylureas (glimepiride, chlorpropamide), mesalazine, balsalazide, vancomycin, potassium citrate, potassium bicarbonate, picosulfuric acid, sodium sulfate, and polyethylene glycol with electrolytes.
  - **Minor**: ranitidine, cimetidine, linaclotide.

Package insert warnings and contraindications were not available. Please refer to the package insert for the full safety profile.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no clinical or literature support and no plausible mechanism. Nabumetone's COX inhibition is unrelated to the GDF5/BMP signalling defect underlying this disease. The high TxGNN score alone is not sufficient to justify further investment.

**To proceed, the following is needed:**
- Mechanism of action data (MOA) for nabumetone
- Package insert warnings and contraindications from Health Canada
- Approved indication text and dosage form for the Canadian licence (DIN 02238639)
- A targeted literature search on nabumetone in spondyloarthropathy, the only prediction with class-level plausibility, which could be evaluated as a research question
- Any preclinical evidence that would link NSAID pharmacology to GDF5/BMP pathway biology, if this specific prediction is to be pursued

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1070 (nabumetone): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1070) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for NABUMETONE added as a quotation | Added a sourced section | [NABUMETONE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00070052.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for NABUMETONE added as a quotation | Added a sourced section | [NABUMETONE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00070053.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

