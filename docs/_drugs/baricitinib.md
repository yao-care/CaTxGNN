---
layout: default
title: Baricitinib
parent: Model Prediction Only (L5)
nav_order: 94
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Baricitinib: predicted new indication Colobomatous microphthalmia-rhizomelic dysplasia syndrome (evidence level L5). Approved use: Rheumatoid arthritis"
monitor_inn: "BARICITINIB"
predicted_indications: ["colobomatous microphthalmia-rhizomelic dysplasia syndrome", "brachydactyly-syndactyly syndrome"]
---

# Baricitinib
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

## Baricitinib: From Rheumatoid Arthritis to Colobomatous Microphthalmia-Rhizomelic Dysplasia Syndrome
{: .text-alpha }

## One-Sentence Summary

Baricitinib was originally used to treat rheumatoid arthritis.
The TxGNN model predicts it may be effective for **colobomatous microphthalmia-rhizomelic dysplasia syndrome**,
but **0 clinical trials** and **0 publications** currently support this prediction, so it rests on the model alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Rheumatoid arthritis |
| Predicted New Indication | Colobomatous microphthalmia-rhizomelic dysplasia syndrome |
| TxGNN Prediction Score | 0.9994 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for baricitinib: "Baricitinib is a Janus kinase (JAK) inhibitor. JAKs are intracellular enzymes which transmit signals arising from cytokine or growth factor-receptor interactions on the cellular membrane to influence cellular processes of hematopoiesis and immune cell function." ([DailyMed: Olumiant (baricitinib) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=866e9f35-9035-4581-a4b1-75a621ab55cf), label version 2026-10-09; accessed 2026-11-19.) Baricitinib is generally known as a JAK1/JAK2 inhibitor, and its efficacy in rheumatoid arthritis, an immune-mediated inflammatory disease, is established.

The predicted condition is a rare congenital malformation syndrome involving eye defects (coloboma and microphthalmia) and skeletal shortening (rhizomelic dysplasia). Nothing in the compiled data connects JAK-STAT inhibition to the biology of this condition. Because it is a developmental disorder, an anti-inflammatory mechanism seems biologically implausible without further evidence.

The very high TxGNN score (0.9994) is a computational prediction only. It is not backed by trials or literature, so it should be treated as a likely false positive until a plausible biological pathway is shown.

**Second predicted indication:** The model also ranks *brachydactyly-syndactyly syndrome* (score 0.9994, also Evidence Level L5, Hold). It likewise has no trials or literature, and it is a structural limb malformation with no demonstrated link to JAK inhibition.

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
| 02480018 | OLUMIANT | BARICITINIB | Marketed |
| 02544768 | OLUMIANT | BARICITINIB | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-baricitinib-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for OLUMIANT (DIN 02480018), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> OLUMIANT (baricitinib tablets) is indicated for:
> Rheumatoid Arthritis (RA)
> • In combination with methotrexate (MTX), for reducing the signs and symptoms of moderate to severe rheumatoid arthritis (RA) in adult patients who have responded inadequately to one or more disease-modifying anti-rheumatic drugs (DMARDs).

Source: [OLUMIANT — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00074394.PDF), section 1 INDICATIONS; DIN 02480018; product monograph date 2024-01-26; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-baricitinib-1 -->

<!-- review:begin ca-lsmpcfr-20261225-baricitinib-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for OLUMIANT (DIN 02480018), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> OLUMIANT (comprimés de baricitinib) est indiqué dans les cas suivants :
> Polyarthrite rhumatoïde (PR)
> • En association avec le méthotrexate (MTX), OLUMIANT est indiqué pour atténuer les signes et les symptômes de la polyarthrite rhumatoïde (PR) modérée ou sévère chez les patients adultes qui ont obtenu une réponse insatisfaisante à un ou plusieurs antirhumatismaux modificateurs de la maladie (ARMM).

Source: [OLUMIANT — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00074520.PDF), section 1 INDICATIONS (French product monograph); DIN 02480018; product monograph date 2024-01-26; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-baricitinib-1 -->

## Safety Considerations

**Drug Interactions:** The data compiled for this report lists 100 interacting drugs (from DDInter). The entries shown include:

- **Major:** corticosteroids (hydrocortisone, prednisone, prednisolone, dexamethasone, betamethasone, budesonide, triamcinolone including the ophthalmic form), deferiprone, and radiopharmaceuticals/radioimmunotherapy agents (ibritumomab tiuxetan, iobenguane I-131, tositumomab I-131)
- **Moderate:** morphine (including liposomal), opium, acetylsalicylic acid, nitisinone
- **Minor:** zinc salts (acetate, gluconate, sulfate)

Please refer to the package insert for warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by a model score, with no clinical trials or literature. There is no plausible mechanistic link between JAK1/JAK2 inhibition and a congenital developmental malformation syndrome. It is most likely a false positive.

**To proceed, the following is needed:**
- Mechanism of action data and a credible biological pathway linking JAK-STAT signalling to this syndrome
- Preclinical or case-level evidence in the predicted condition
- Health Canada package insert warnings and contraindications, which are needed before any safety screening
- Approved indication and dosage form details for the two OLUMIANT DINs

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Olumiant (baricitinib) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=866e9f35-9035-4581-a4b1-75a621ab55cf) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for OLUMIANT added as a quotation | Added a sourced section | [OLUMIANT — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00074394.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for OLUMIANT added as a quotation | Added a sourced section | [OLUMIANT — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00074520.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

