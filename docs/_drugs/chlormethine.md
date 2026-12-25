---
layout: default
title: Chlormethine
parent: Model Prediction Only (L5)
nav_order: 201
evidence_level: L5
indication_count: 2
drugbank_id: DB00888
monitor_inn: "Mechlorethamine"
predicted_indications: ["relapsing-remitting multiple sclerosis", "follicular lymphoma"]
last_modified_at: 2026-12-23
description: "Chlormethine: predicted new indication Relapsing-remitting multiple sclerosis (evidence level L5). In Canada: 1 DIN (1 marketed)"
---

# Chlormethine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **2** 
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

## Chlormethine: Relapsing-remitting multiple sclerosis
{: .text-alpha }

## One-Sentence Summary

Chlormethine is a nitrogen mustard alkylating agent that is currently marketed in Canada.
The TxGNN model predicts it may be effective for **relapsing-remitting multiple sclerosis**, with a score of 0.9913.
However, there are **no registered clinical trials** and **no publications** on chlormethine in this disease, so the prediction rests on the model alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Relapsing-remitting multiple sclerosis |
| TxGNN Prediction Score | 0.9913 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for chlormethine: "Mechlorethamine, also known as nitrogen mustard, is an alkylating agent which inhibits rapidly proliferating cells." ([DailyMed: Valchlor (mechlorethamine hydrochloride) prescribing information, Helsinn Therapeutics (U.S.), Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6a52e4c2-6a9f-4ebb-bc77-046b4f8bcd57), label version 2024-11-20; accessed 2026-12-22.) Chlormethine belongs to the nitrogen mustard class of DNA-alkylating agents. These agents damage DNA and deplete rapidly dividing cells, including lymphocytes. Because relapsing-remitting multiple sclerosis is driven by immune cells, a lymphocyte-depleting agent is a plausible fit for the disease.

Related cytotoxic agents such as cyclophosphamide and mitoxantrone have been used in aggressive forms of multiple sclerosis. This is an inference from drug class only. It is not evidence for chlormethine itself, and no study in the data compiled for this report tests chlormethine in this disease.

There are also major concerns about fit. Systemic exposure to chlormethine is associated with myelosuppression, tissue-damaging (vesicant) effects, secondary malignancy and infertility. These risks are poorly suited to a chronic, non-malignant disease that already has many approved disease-modifying therapies. The score is a computational prediction and needs independent validation before any further consideration.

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
| 02516764 | LEDAGA | CHLORMETHINE (CHLORMETHINE HYDROCHLORIDE) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-chlormethine-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for LEDAGA (DIN 02516764), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> LEDAGATM (chlormethine gel) is indicated for:
> • The topical treatment of stage IA and IB mycosis fungoides‐type cutaneous T‐cell Lymphoma (MF-CTCL) in adult patients who have received prior skin‐directed therapy.

Source: [LEDAGA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00069541.PDF), section 1 INDICATIONS; DIN 02516764; product monograph date 2023-02-10; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-chlormethine-1 -->

<!-- review:begin ca-lsmpcfr-20261225-chlormethine-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for LEDAGA (DIN 02516764), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> LEDAGAMC (gel de chlorméthine) est indiqué dans :
> • Le traitement par voie topique des lymphomes T cutanés de type mycosis fongoïde aux stades IA et IB (LTC-MF) chez les patients adultes ayant déjà reçu un traitement cutané.

Source: [LEDAGA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00069840.PDF), section 1 INDICATIONS (French product monograph); DIN 02516764; product monograph date 2023-02-10; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-chlormethine-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Conventional cytotoxic (nitrogen mustard alkylating agent) |
| Myelosuppression Risk | Please refer to the package insert warnings and precautions |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Haematological parameters (CBC with differential), liver and renal function; please confirm against the package insert |
| Handling Protection | Follow cytotoxic drug handling regulations |

---

## Safety Considerations

Please refer to the package insert for safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The high TxGNN score (0.9913) is not backed by any clinical trial or publication on chlormethine in relapsing-remitting multiple sclerosis, so the evidence level is L5. The toxicity profile of a cytotoxic alkylating agent is also a poor match for a chronic, non-malignant disease with many approved therapies.

**To proceed, the following is needed:**
- Independent validation of the prediction, such as preclinical or mechanistic studies in multiple sclerosis models
- Detailed mechanism of action data for chlormethine
- Health Canada package insert warnings and contraindications, to complete safety screening
- A risk-benefit assessment against approved disease-modifying therapies, including a plan for managing cytotoxic toxicity

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-22 | "Detailed mechanism of action data is not currently available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Valchlor (mechlorethamine hydrochloride) prescribing information, Helsinn Therapeutics (U.S.), Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6a52e4c2-6a9f-4ebb-bc77-046b4f8bcd57) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for LEDAGA added as a quotation | Added a sourced section | [LEDAGA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00069541.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for LEDAGA added as a quotation | Added a sourced section | [LEDAGA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00069840.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

