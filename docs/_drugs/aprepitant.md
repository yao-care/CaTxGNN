---
layout: default
title: Aprepitant
parent: Model Prediction Only (L5)
nav_order: 68
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Aprepitant: predicted new indication Nephrogenic syndrome of inappropriate antidiuresis (evidence level L5). Approved use: Not available in the data compiled for this report"
monitor_inn: "APREPITANT"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis", "hypertrichosis (disease)", "pulmonary hypertension", "leprosy", "Ambras type hypertrichosis universalis congenita", "malformation syndrome with odontal and/or periodontal component", "kyphoscoliotic heart disease", "syndrome with a Dandy-Walker malformation as major feature", "subarachnoid hemorrhage (disease)", "isolated genetic hair shaft abnormality"]
---

# Aprepitant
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

## Aprepitant: From an Approved Antiemetic Product to Nephrogenic Syndrome of Inappropriate Antidiuresis
{: .text-alpha }

## One-Sentence Summary

Aprepitant is marketed in Canada under the EMEND brand. The approved indication text was not available in the data compiled for this report.
The TxGNN model predicts it may be effective for **nephrogenic syndrome of inappropriate antidiuresis**.
No clinical trials and no relevant publications currently support this prediction, so it rests on the model score alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not available in the data compiled for this report |
| Predicted New Indication | Nephrogenic syndrome of inappropriate antidiuresis |
| TxGNN Prediction Score | 0.9997 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 3 of 3) |
| Number of DINs | 3 (marketed: 3) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for aprepitant: "Aprepitant is a selective high-affinity antagonist of human substance P/neurokinin 1 (NK 1 ) receptors. Aprepitant has little or no affinity for serotonin (5-HT 3 ), dopamine, and corticosteroid receptors. Aprepitant has been shown in animal models to inhibit emesis induced by cytotoxic chemotherapeutic agents, such as cisplatin, via central actions." ([DailyMed: Cinvanti (aprepitant) prescribing information, Heron Therapeutics, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4c218d3a-a508-4abc-9ed8-a6e8e191d1b4), label version 2026-04-01; accessed 2026-11-19.) Aprepitant is known to be a substance P/NK1 receptor antagonist. Its approved indication text could not be retrieved, so its established use cannot be compared directly with the predicted indication.

Nephrogenic syndrome of inappropriate antidiuresis is caused by gain-of-function of the vasopressin V2 receptor. No established link exists between NK1 blockade and this pathway. NK1 signaling may modulate central fluid and osmoregulation, but this is speculative.

The high TxGNN score is therefore not backed by mechanistic or clinical support at this time. The prediction should be treated as a computational hypothesis only.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02298791 | EMEND | APREPITANT | Marketed |
| 02298805 | EMEND | APREPITANT | Marketed |
| 02298813 | EMEND TRI-PACK | APREPITANT | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-aprepitant-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for EMEND (DIN 02298791), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> EMEND® (aprepitant), in combination with a 5-HT3 antagonist class of antiemetics and dexamethasone, is indicated for the:
> 1. prevention of acute and delayed nausea and vomiting due to highly emetogenic cancer chemotherapy
> 2. prevention of nausea and vomiting in women due to treatment with moderately emetogenic cancer chemotherapy.

Source: [EMEND — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00023565.PDF), section 1 INDICATIONS; DIN 02298791; product monograph date 2014-01-22; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-aprepitant-1 -->

<!-- review:begin ca-lsmpcfr-20261225-aprepitant-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for EMEND (DIN 02298791), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> EMEND® (aprépitant), en association avec un antiémétique de la classe des antagonistes des récepteurs 5-HT3 et la dexaméthasone, est indiqué :
> 1. pour la prévention des nausées et des vomissements immédiats et différés induits par l’administration d’une chimiothérapie anticancéreuse hautement émétisante;
> 2. pour la prévention des nausées et des vomissements chez les femmes induits par l’administration d’une chimiothérapie anticancéreuse modérément émétisante.

Source: [EMEND — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00023752.PDF), section 1 INDICATIONS (French product monograph); DIN 02298791; product monograph date 2014-01-22; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-aprepitant-1 -->

## Safety Considerations

- **Knowledge-graph contraindication signal**: The TxGNN knowledge graph links aprepitant to a contraindication with liver failure. This comes from graph data, not from product label text.
- **Drug Interactions**: 100 interactions were identified, and the first 20 returned are summarized here.
  - **Major**: fentanyl, alfentanil, acalabrutinib
  - **Moderate** (examples): paclitaxel, abemaciclib, rabeprazole, nifedipine, ibuprofen, levonorgestrel, hydrocortisone, albendazole, fluvoxamine, fosamprenavir, fosphenytoin, fostamatinib, gefitinib, lidocaine, dihydrocodeine, abametapir (topical)
  - **Minor**: dolutegravir

  Interaction levels come from the DDInter database. Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a high model score but no supporting clinical trials or relevant literature, and no plausible mechanistic link to the vasopressin V2 receptor pathway. The evidence level is L5. Package insert safety data and approved indication text are also missing.

**To proceed, the following is needed:**
- Package insert warnings, contraindications and approved indications from Health Canada
- Mechanism of action data from DrugBank, and an analysis of any link between NK1 signaling and renal water handling
- Preclinical or mechanistic studies testing NK1 antagonism in models of nephrogenic syndrome of inappropriate antidiuresis
- A review of the liver failure contraindication signal and the major drug interactions before any further evaluation

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Cinvanti (aprepitant) prescribing information, Heron Therapeutics, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4c218d3a-a508-4abc-9ed8-a6e8e191d1b4) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for EMEND added as a quotation | Added a sourced section | [EMEND — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00023565.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for EMEND added as a quotation | Added a sourced section | [EMEND — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00023752.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

