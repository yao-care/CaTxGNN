---
layout: default
title: Colistin
parent: Model Prediction Only (L5)
nav_order: 224
evidence_level: L5
indication_count: 10
monitor_inn: "COLISTIN"
predicted_indications: ["postinfectious vasculitis", "post-bacterial disorder", "post-infectious syndrome", "Chagas cardiomyopathy", "infection-related hemolytic uremic syndrome", "infective urethral stricture", "paratyphoid fever", "sinusitis", "chronic rhinosinusitis", "chronic ethmoidal sinusitis"]
last_modified_at: 2026-11-24
description: "Colistin: predicted new indication postinfectious vasculitis (evidence level L5). In Canada: 3 DINs (3 marketed)"
---

# Colistin
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **10** 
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

## Colistin: polymyxin antibiotic (outer-membrane disruptor) → postinfectious vasculitis
{: .text-alpha }

## One-Sentence Summary

Colistin is a polymyxin antibiotic that acts against Gram-negative bacteria.
The TxGNN model predicts it may be useful for **postinfectious vasculitis**, but the data compiled for this report contain **no clinical trials and no publications** on this disease, so the prediction rests on the model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | postinfectious vasculitis |
| TxGNN Prediction Score | 0.9991 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 3 of 3) |
| Number of DINs | 3 (marketed: 3) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of colistin as: Cell outer membrane inhibitor ([ChEMBL CHEMBL6067482 (colistin sulfate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL6067482), CC BY-SA 3.0; accessed 2026-12-01.) Colistin is a polymyxin that disrupts the outer membrane of Gram-negative bacteria, which explains its antibacterial use.

Postinfectious vasculitis is an immune-mediated inflammatory condition of blood vessels that follows an infection. Colistin has no known immunomodulatory action relevant to vasculitis, and an antibacterial effect would not be expected to treat inflammation once the infection has resolved. It is also nephrotoxic and neurotoxic, which weighs against use in a condition that can involve the kidneys.

The high model score therefore appears to reflect a statistical association with infection-related diseases rather than a plausible biological rationale. No trials or literature were found to test it.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00476420 | COLY-MYCIN M | COLISTIN (COLISTIMETHATE SODIUM) | Marketed |
| 02244849 | COLISTIMETHATE FOR INJECTION U.S.P. | COLISTIN (COLISTIMETHATE SODIUM) | Marketed |
| 02403544 | COLISTIMETHATE FOR INJECTION, USP | COLISTIN (COLISTIMETHATE SODIUM) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

All three licences are single-ingredient products and currently valid.

<!-- review:begin ca-lsmpc-20261225-colistin-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for COLY-MYCIN M (DIN 00476420), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> COLY-MYCIN M (colistimethate sodium for injection U.S.P.) is indicated for:
> • the treatment of acute or chronic infections due to sensitive strains of certain gram-negative bacilli.

Source: [COLY-MYCIN M — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00077679.PDF), section 1 INDICATIONS; DIN 00476420; product monograph date 2024-10-07; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-colistin-1 -->

<!-- review:begin ca-lsmpcfr-20261225-colistin-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for COLY-MYCIN M (DIN 00476420), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> COLY-MYCIN M (colistiméthate de sodium pour injection U.S.P) est indiqué pour :
> • le traitement des infections aiguës et chroniques causées par les souches sensibles de certains bacilles gram-négatifs. Particulièrement indiqué lorsque l’infection est causée par des souches sensibles de P. aeruginosa.

Source: [COLY-MYCIN M — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00077680.PDF), section 1 INDICATIONS (French product monograph); DIN 00476420; product monograph date 2024-10-07; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-colistin-1 -->

## Safety Considerations

Package insert warnings and contraindications were not available in the data compiled for this report. Please refer to the package insert for safety information.

Colistin is generally known for kidney and nerve toxicity. Conditions recorded as contraindicated for colistin in the model's source data include kidney disease, myasthenia gravis and other neuromuscular junction diseases. These are not label text and should be verified against the product monograph. No drug interaction records were found.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no supporting trials or publications for postinfectious vasculitis, no plausible mechanistic link, and a notable kidney and nerve toxicity profile. The evidence level is L5 (model prediction only).

**To proceed, the following is needed:**
- Any direct preclinical or clinical evidence that colistin affects postinfectious vasculitis
- A mechanistic rationale for immune-mediated vascular inflammation
- Product monograph warnings and contraindications from Health Canada
- Mechanism-of-action data from DrugBank
- A benefit–risk assessment given nephrotoxicity and neurotoxicity

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | "Detailed mechanism-of-action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL6067482 (colistin sulfate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL6067482) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for COLY-MYCIN M added as a quotation | Added a sourced section | [COLY-MYCIN M — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00077679.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for COLY-MYCIN M added as a quotation | Added a sourced section | [COLY-MYCIN M — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00077680.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

