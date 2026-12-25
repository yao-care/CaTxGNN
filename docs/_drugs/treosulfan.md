---
layout: default
title: Treosulfan
parent: Model Prediction Only (L5)
nav_order: 938
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "Treosulfan"
predicted_indications: ["diabetic cataract"]
description: "Treosulfan: predicted new indication Diabetic cataract (evidence level L5). In Canada: 2 DINs (2 marketed)"
---

# Treosulfan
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

## Treosulfan: Diabetic cataract
{: .text-alpha }

## One-Sentence Summary

Treosulfan is an alkylating agent used as a conditioning treatment before hematopoietic stem cell transplantation.
The TxGNN model predicts it may be effective for **diabetic cataract** (and several other cataract subtypes), but there are **0 clinical trials** and **0 publications** supporting this direction.
The prediction is model output only, and the available data do not support a plausible mechanism.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Diabetic cataract |
| TxGNN Prediction Score | 0.9901 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for treosulfan: "Treosulfan is an alkylating agent. DNA alkylation is thought to be responsible for the cytotoxic activities of treosulfan. Treosulfan showed hematopoietic stem cell depleting activity as well as immunosuppressive and antitumor activity in mouse models of leukemia." ([DailyMed: Grafapex (treosulfan) prescribing information, Medexus Pharma, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2d06b03c-17aa-0492-e063-6294a90abd8f), label version 2025-01-31; accessed 2026-11-19.) Treosulfan is generally understood to be a bifunctional alkylating agent. It is a prodrug that converts into epoxide species, which damage DNA and cause cytotoxicity, and it is used for conditioning before stem cell transplantation.

Based on the data provided, **no mechanistic link supports this prediction**. Diabetic cataract mainly involves polyol pathway activation and oxidative stress in the lens. DNA alkylation and cytotoxicity have no recognized benefit for lens opacity, and alkylating agents may themselves carry ocular toxicity or cataract risk. The high score (0.9901) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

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
| 02517388 | TRECONDYV | TREOSULFAN | Marketed |
| 02560585 | TREOSULFAN FOR INJECTION | TREOSULFAN | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-treosulfan-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for TRECONDYV (DIN 02517388), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Trecondyv® (treosulfan) is indicated in combination with fludarabine as part of conditioning treatment prior to allogeneic hematopoietic stem cell transplantation (alloHSCT)
>  in adult patients with AML or MDS at increased risk for standard conditioning therapies,

Source: [TRECONDYV — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00061950.PDF), section 1 INDICATIONS; DIN 02517388; product monograph date 2021-06-25; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-treosulfan-1 -->

<!-- review:begin ca-lsmpcfr-20261225-treosulfan-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for TRECONDYV (DIN 02517388), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Trecondyv® (tréosulfan) est indiqué en association avec la fludarabine dans le cadre du traitement de conditionnement précédant une allogreffe de cellules souches :
> • chez les patients adultes souffrant de leucémie myéloïde aiguë (AML) ou de syndrome myélodysplasique (MDS) qui sont plus à risque accru avec les traitements de conditionnement conventionnels,
> • chez les patients pédiatriques de plus d’un an atteints d’AML ou de MDS.

Source: [TRECONDYV — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00062272.PDF), section 1 INDICATIONS (French product monograph); DIN 02517388; product monograph date 2021-06-25; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-treosulfan-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Conventional cytotoxic (alkylating agent) |
| Myelosuppression Risk | High (myeloablative conditioning use) |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Complete blood count with differential, liver and renal function |
| Handling Protection | Must follow cytotoxic drug handling regulations |

---

## Safety Considerations

Please refer to the package insert for safety information.

No drug interaction records were found in the data compiled for this report. This is not evidence of absence of interactions.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a model score, with no clinical trials, literature, or supported mechanism. The drug's cytotoxic and myelosuppressive profile argues against use in chronic, non-lethal eye conditions such as cataract.

**To proceed, the following is needed:**
- Mechanism of action data, to test whether any biological link to lens disease exists
- Package insert warnings and contraindications from Health Canada, including ocular toxicity
- Preclinical or observational evidence of any effect on lens opacity
- Review of the Canadian license data (dosage forms and approved indications are missing)
- A route and formulation assessment for any ocular use, which has not yet been done

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Grafapex (treosulfan) prescribing information, Medexus Pharma, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2d06b03c-17aa-0492-e063-6294a90abd8f) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for TRECONDYV added as a quotation | Added a sourced section | [TRECONDYV — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00061950.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for TRECONDYV added as a quotation | Added a sourced section | [TRECONDYV — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00062272.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

