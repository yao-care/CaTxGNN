---
layout: default
title: Imiglucerase
parent: Model Prediction Only (L5)
nav_order: 472
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
monitor_inn: "Imiglucerase"
predicted_indications: ["Hurler syndrome", "Scheie syndrome", "benign neoplasm of adrenal gland", "autosomal ichthyosis syndrome with fatal disease course", "cholesteryl ester storage disease"]
description: "Imiglucerase: predicted new indication Hurler syndrome (evidence level L5). In Canada: 1 DIN (1 marketed)"
---

# Imiglucerase
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **5** 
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

## Imiglucerase: Hurler syndrome
{: .text-alpha }

## One-Sentence Summary

Imiglucerase is a recombinant enzyme replacement therapy originally used to treat Gaucher disease.
The TxGNN model predicts it may be effective for **Hurler syndrome (MPS I)**, but there are **0 clinical trials** and only **1 general review article** supporting this direction.
The prediction appears to reflect similarity within the lysosomal storage disease family rather than a real enzymatic rationale.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Hurler syndrome |
| TxGNN Prediction Score | 0.9952 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for imiglucerase: "Gaucher disease is characterized by a deficiency of β-glucocerebrosidase activity, which results in accumulation of glucocerebroside in various tissues including liver, spleen, and bone marrow. The mannose sugars on imiglucerase mediate binding to and internalization by cells including macrophages." ([DailyMed: Cerezyme (imiglucerase) prescribing information, Genzyme Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=df60f030-866b-4374-a31f-8ae3f6b45c38), label version 2026-08-27; accessed 2026-11-19.) Based on known information, imiglucerase is a recombinant form of human glucocerebrosidase. It breaks down glucosylceramide, which builds up in Gaucher disease, and its efficacy in that condition is established.

Hurler syndrome (MPS I) and Gaucher disease are both lysosomal storage disorders treated with enzyme replacement therapy (ERT). However, Hurler syndrome is caused by a deficiency of alpha-L-iduronidase, which leads to accumulation of glycosaminoglycans (dermatan and heparan sulfate). Glucocerebrosidase does not act on these substrates, so there is no substrate overlap. The only link is the shared ERT class.

The high TxGNN score most likely reflects network proximity within the lysosomal storage disease family. The specific approved ERT for MPS I is laronidase. The same reasoning applies to Scheie syndrome (an attenuated form of MPS I), the second-ranked prediction.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [21211680](https://pubmed.ncbi.nlm.nih.gov/21211680/) | 2010 | Review | La Revue de médecine interne | General review of ERT in lysosomal storage diseases. It describes the development of imiglucerase for Gaucher disease and ERT for Fabry disease. It does not provide specific evidence for MPS I. |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02241751 | CEREZYME | IMIGLUCERASE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-imiglucerase-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for CEREZYME (DIN 02241751), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> CEREZYME® (imiglucerase for injection) is indicated for:
> • long-term enzyme replacement therapy in patients with a confirmed diagnosis of non- neuronopathic (Type 1) or chronic neuronopathic (Type 3) Gaucher disease who exhibit non- neurological manifestations of the disease.

Source: [CEREZYME — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080303.PDF), section 1 INDICATIONS; DIN 02241751; product monograph date 2025-04-17; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-imiglucerase-1 -->

<!-- review:begin ca-lsmpcfr-20261225-imiglucerase-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for CEREZYME (DIN 02241751), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> CEREZYME® (imiglucérase pour injection) est indiqué comme :
> • traitement enzymatique substitutif (TES) au long cours dans les cas diagnostiqués de maladie de Gaucher de type 1 (sans atteinte neurologique) ou de type 3 (avec atteinte neurologique chronique) chez les patients qui présentent des symptômes non neurologiques de la maladie.

Source: [CEREZYME — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080571.PDF), section 1 INDICATIONS (French product monograph); DIN 02241751; product monograph date 2025-04-17; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-imiglucerase-1 -->

## Safety Considerations

- **Drug Interactions**: One interaction was recorded: **Miglustat** (Moderate severity). Miglustat is a substrate reduction therapy used in Gaucher disease.

Please refer to the package insert for other warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The evidence is limited to a single general review, with no clinical trials. There is no enzymatic link between glucocerebrosidase and the substrates that accumulate in MPS I. The prediction is better explained by disease-class similarity than by a real mechanism, and a specific approved ERT (laronidase) already exists.

**To proceed, the following is needed:**
- Mechanism of action data (MOA) and any preclinical evidence of activity against MPS I substrates
- Package insert warnings and contraindications from Health Canada
- Approved indication text and dosage form for the Canadian product
- Evidence that imiglucerase offers any benefit over laronidase in MPS I

---

### Note on Other Predictions

The other top-10 predictions are also supported by weak or no evidence (mostly L5, with no trials and no literature):

- Scheie syndrome has the same limitations as Hurler syndrome.
- Cholesteryl ester storage disease and Wolman disease are caused by LIPA deficiency, for which sebelipase alfa is the appropriate ERT.
- This is not a new repurposing signal.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Cerezyme (imiglucerase) prescribing information, Genzyme Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=df60f030-866b-4374-a31f-8ae3f6b45c38) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for CEREZYME added as a quotation | Added a sourced section | [CEREZYME — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080303.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for CEREZYME added as a quotation | Added a sourced section | [CEREZYME — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080571.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

