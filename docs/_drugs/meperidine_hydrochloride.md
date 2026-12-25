---
layout: default
title: Meperidine Hydrochloride
parent: Model Prediction Only (L5)
nav_order: 695
evidence_level: L5
indication_count: 2
drugbank_id: DB00454
monitor_inn: "Meperidine"
predicted_indications: ["Tourette syndrome", "trichotillomania"]
last_modified_at: 2026-12-23
description: "Meperidine Hydrochloride: predicted new indication Tourette syndrome (evidence level L5). In Canada: 1 DIN (1 marketed)"
---

# Meperidine Hydrochloride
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

## Meperidine Hydrochloride: Tourette syndrome
{: .text-alpha }

## One-Sentence Summary

Meperidine hydrochloride is an opioid analgesic that is currently marketed in Canada as an injectable product.
The TxGNN model predicts it may be effective for **Tourette syndrome**, with a score of 0.9946.
However, **no clinical trials and no publications** in the data compiled for this report support this prediction, so it remains a computational prediction only.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Tourette syndrome |
| TxGNN Prediction Score | 0.9946 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for meperidine hydrochloride: "Meperidine hydrochloride is an opioid agonist with multiple actions qualitatively similar to those of morphine; the most prominent of these involve the central nervous system and organs composed of smooth muscle. The principal actions of therapeutic value are analgesia and sedation." ([DailyMed: Demerol (meperidine hydrochloride) prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b31d1308-28c3-43f4-e0a6-2f3ed76b8975), label version 2026-07-20; accessed 2026-12-22.) Meperidine is generally described as a mu-opioid receptor agonist with weak serotonin reuptake inhibition and anticholinergic-like properties.

Tourette syndrome involves dysregulation of dopamine signalling in cortico-striato-thalamo-cortical circuits. Nothing in the data compiled for this report establishes a mechanistic link between meperidine's pharmacology and this pathway. The high TxGNN score is a computational output only and is not corroborated by any trial or publication.

There are also reasons for caution. Opioid agonism combined with serotonergic activity raises concerns in a neuropsychiatric population, including serotonin syndrome risk with common co-medications and dependence liability. A second prediction in the data, trichotillomania, likewise lacks supporting evidence and is not pursued here.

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
| 00725765 | MEPERIDINE HYDROCHLORIDE INJECTION USP | MEPERIDINE HYDROCHLORIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-meperidine_hydrochloride-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for MEPERIDINE HYDROCHLORIDE INJECTION USP (DIN 00725765), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Meperidine Hydrochloride Injection USP is indicated for the relief of acute episodes of moderate to severe pain in many medical, surgical, obstetrical and dental situations (see DOSAGE AND ADMINISTRATION).
> Meperidine Hydrochloride Injection USP is not indicated as an as-needed (prn) analgesic.

Source: [MEPERIDINE HYDROCHLORIDE INJECTION USP — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00070434.PDF), section 1 INDICATIONS; DIN 00725765; product monograph date 2023-05-02; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-meperidine_hydrochloride-1 -->

## Safety Considerations

Please refer to the package insert for safety information.

Note that opioid agonism with serotonergic activity carries a risk of serotonin syndrome with common neuropsychiatric co-medications, and opioids carry a risk of dependence. Drug interaction data were not found in the data compiled for this report.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a model score. There are no trials or publications on Tourette syndrome, no mechanism data, and a pharmacological profile with notable safety concerns for this population.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Mechanism of action data for meperidine
- Preclinical or clinical studies that directly address Tourette syndrome
- A safety assessment covering serotonergic interactions and dependence risk in the target population

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Currently, detailed mechanism of action data is not available in this Evidence Pack" replaced with a sourced mechanism-of-action statement | No longer present after the report was regenerated (2026-12-22: Report regenerated on 2026-12-22; the original sentence is no longer on the page.; was: Statement that mechanism-of-action data were not available replaced with a sourced excerpt) | [DailyMed: Demerol (meperidine hydrochloride) prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b31d1308-28c3-43f4-e0a6-2f3ed76b8975) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for MEPERIDINE HYDROCHLORIDE INJECTION USP added as a quotation | Added a sourced section | [MEPERIDINE HYDROCHLORIDE INJECTION USP — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00070434.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

