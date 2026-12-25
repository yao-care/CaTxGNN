---
layout: default
title: Dimenhydrinate
parent: Model Prediction Only (L5)
nav_order: 286
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Dimenhydrinate: predicted new indication Allergic urticaria (evidence level L5). Approved use: Motion sickness"
monitor_inn: "DIMENHYDRINATE"
predicted_indications: ["allergic urticaria", "cold urticaria"]
---

# Dimenhydrinate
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

## Dimenhydrinate: From Motion Sickness and Vertigo to Allergic Urticaria
{: .text-alpha }

## One-Sentence Summary

Dimenhydrinate is an antiemetic and anti-vertigo drug, originally used for motion sickness and vertigo of central nervous system origin.
The TxGNN model predicts it may be effective for **allergic urticaria**, but there are currently **0 clinical trials** and only **1 publication** (a pharmacokinetic study in dogs) supporting this direction, so the evidence is indirect and the prediction rests mainly on computation.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Motion sickness; central nervous system origin vertigo |
| Predicted New Indication | Allergic urticaria |
| TxGNN Prediction Score | 0.9974 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 20 of 20) |
| Number of DINs | 20 (marketed: 20) |
| Recommended Decision | Hold |

The Canadian licence records compiled for this report contain no approved-indication text, so the original indications shown above could not be taken from those records. Any TxGNN model (deep learning) scores on this page come from the model itself and may reflect similarities the model learned between related diseases, not biological evidence.

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for dimenhydrinate: "While the precise mode of action of dimenhydrinate is not known, it has a depressant action on hyperstimulated labyrinthine function." ([DailyMed: dimenhydrinate prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bc71539e-1a33-4709-8a24-c2894e8dbc1c), label version 2025-01-15; accessed 2026-11-19.) Based on known information, dimenhydrinate is a salt of diphenhydramine and 8-chlorotheophylline. Diphenhydramine is a first-generation H1-antihistamine, and the antihistamine component is responsible for much of the drug's known pharmacology.

Urticaria is driven by mast cell degranulation and histamine release, and H1-antihistamines are standard therapy for it. This shared H1-antagonist pharmacology explains the very high TxGNN score (0.9974). The link between the original indications (motion sickness, vertigo) and urticaria is therefore the same active moiety acting on the H1 receptor, not a shared disease process.

There are practical limits. First-generation antihistamines cause sedation and anticholinergic effects. Guidelines generally prefer second-generation, non-sedating H1-antihistamines for chronic urticaria, which reduces the clinical value of repurposing dimenhydrinate.

A second prediction, **cold urticaria** (score 0.9924), rests on the same class-level logic. No trials or literature were found for it, so its evidence level is L5 (model prediction only).

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [30779257](https://pubmed.ncbi.nlm.nih.gov/30779257/) | 2019 | Pharmacokinetic pilot study (healthy dogs) | Veterinary Dermatology | Compared diphenhydramine exposure after oral and IV diphenhydramine and after oral dimenhydrinate, and its effect on histamine-induced wheal formation. It provides bridging data between the two compounds but no efficacy data in human urticaria. |

## Canada Market Information

Dosage form and approved-indication text are not available in the data compiled for this report.

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00013609 | GRAVOL SUPPOSITORIES | DIMENHYDRINATE | Marketed |
| 00013803 | GRAVOL TABLETS | DIMENHYDRINATE | Marketed |
| 00230197 | KIDS GRAVOL LIQUID | DIMENHYDRINATE | Marketed |
| 00392537 | DIMENHYDRINATE INJECTION USP | DIMENHYDRINATE | Marketed |
| 00392545 | CONFAB DIMENHYDRINATE 100 MG | DIMENHYDRINATE | Marketed |
| 00392553 | CONFAB DIMENHYDRINATE 50 MG | DIMENHYDRINATE | Marketed |
| 00392731 | DIMENHYDRINATE INJECTION USP | DIMENHYDRINATE | Marketed |
| 00605786 | TRAVEL TABS 50 MG | DIMENHYDRINATE | Marketed |
| 00783595 | KIDS GRAVOL SUPPOSITORIES | DIMENHYDRINATE | Marketed |
| 02241532 | ANTI-NAUSEANT | DIMENHYDRINATE | Marketed |
| 02245416 | JAMP-DIMENHYDRINATE | DIMENHYDRINATE | Marketed |
| 02245867 | GRAVOL LIQUID GELS | DIMENHYDRINATE | Marketed |
| 02254409 | GRAVOL IMMEDIATE RELEASE & LONG ACTING CAPLETS | DIMENHYDRINATE | Marketed |
| 02384116 | KIDS GRAVOL CHEWABLES | DIMENHYDRINATE | Marketed |
| 02384132 | GRAVOL CHEWABLES | DIMENHYDRINATE | Marketed |
| 02428954 | DIMENHYDRINATE INJECTION USP | DIMENHYDRINATE | Marketed |
| 02435241 | DIMENHYDRINATE INJECTION USP | DIMENHYDRINATE | Marketed |
| 02490528 | GAVISCON NAUSEA | DIMENHYDRINATE | Marketed |
| 02493004 | ANTI-NAUSEANT LIQUID GELS | DIMENHYDRINATE | Marketed |
| 02536536 | DIMENHYDRINATE INJECTION USP | DIMENHYDRINATE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lic-20261201s-dimenhydrinate-1 -->

> **Review correction (2026-12-01)**: Originally stated: "None has been cancelled." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-dimenhydrinate-1 -->

The licences also include injection, liquid gel, chewable, liquid, suppository and long-acting caplet products (for example Gravol, Kids Gravol, Jamp-Dimenhydrinate and Dimenhydrinate Injection USP).

<!-- review:begin ca-lic-20261124b-dimenhydrinate-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The remaining licences include injection," Reworded without the reference to the earlier licence table, which showed only some of the DINs (and without its counts); the products named are unchanged. The table under Canada Market Information is now generated from the Health Canada DPD data and lists every DIN in the data with its current status. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261124b-dimenhydrinate-1 -->

<!-- review:begin ca-lsmpc-20261225-dimenhydrinate-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for GRAVOL SUPPOSITORIES (DIN 00013609), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> GRAVOL (dimenhydrinate) is indicated for use in the prevention and relief of nausea, vomiting and/or vertigo. These symptoms may be associated with clinical situations such as motion sickness, radiation sickness, postoperative recovery, drug-induced nausea and vomiting, Menière’s disease and other labyrinthine disturbances. Parenteral therapy is available when oral or rectal therapy is inappropriate.

Source: [GRAVOL SUPPOSITORIES — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00033512.PDF), section 1 INDICATIONS; DIN 00013609; product monograph date 2016-01-25; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-dimenhydrinate-1 -->

<!-- review:begin ca-lsmpcfr-20261225-dimenhydrinate-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for DIMENHYDRINATE INJECTION USP (DIN 00392537), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Dimenhydrinate Injection USP et Sandoz Dimenhydrinate (dimenhydrinate) sont indiqués pour la prévention et le soulagement des nausées, des vomissements et/ou des vertiges. Ces symptômes peuvent être associés à des situations cliniques telles que le mal des transports, le mal des rayons, la récupération postopératoire, les nausées et vomissements induits par les médicaments, la maladie de Ménière et autres troubles labyrinthiques. Un traitement par voie parentérale est disponible si un traitement rectal est inapproprié.

Source: [DIMENHYDRINATE INJECTION USP — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082663.PDF), section 1 INDICATIONS (French product monograph); DIN 00392537; product monograph date 2025-11-25; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-dimenhydrinate-1 -->

## Safety Considerations

**Knowledge-graph contraindications.** These come from drug-disease contraindication edges in the knowledge graph, not from label text, and should be confirmed against the package insert. Listed conditions include:
- Cardiovascular: hypertension, hypotension, acute coronary syndrome, coronary artery disease, myocardial infarction
- Ocular and urinary: angle-closure glaucoma, ocular hypertension, benign prostatic hyperplasia, bladder neck obstruction
- Gastrointestinal and hepatic: peptic ulcer disease, pyloric stenosis, liver disease, gallbladder disease
- Metabolic and endocrine: diabetes mellitus, diabetic ketoacidosis, hyperglycemia, hyperthyroidism (including Graves disease and thyrotoxicosis), gout, hypophosphatemia
- Haematological: thrombocytopenia, blood coagulation disease, hemoglobinopathy
- Other: substance abuse/dependence

**Drug interactions.** The interaction query found 67 interacting drugs. Examples from the first 20 returned:
- **Major:** potassium citrate, potassium chloride
- **Moderate:** anticholinergics (atropine, hyoscyamine, scopolamine, glycopyrronium, dicyclomine, trospium and others), opioids (morphine, opium), loperamide, metoclopramide, nabilone, eluxadoline, prucalopride

Warnings and contraindications from the Canadian package insert were not available, so please refer to the package insert for label safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The mechanistic link through diphenhydramine is plausible, but no clinical trials exist, and the only publication is an animal pharmacokinetic study. Second-generation antihistamines are already preferred for urticaria and are better tolerated, so there is little reason to prioritize dimenhydrinate without direct data.

**To proceed, the following is needed:**
- Human efficacy data for dimenhydrinate or diphenhydramine in allergic urticaria, ideally from controlled trials
- A comparison against second-generation antihistamines, including sedation and anticholinergic burden
- Health Canada package insert warnings and contraindications, which are currently blocking safety screening
- Detailed mechanism of action data (MOA)

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: dimenhydrinate prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bc71539e-1a33-4709-8a24-c2894e8dbc1c) |
| 2026-11-24 | Reworded: "The remaining licences include injection," | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-01 | „None has been cancelled.“ → removed | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for GRAVOL SUPPOSITORIES added as a quotation | Added a sourced section | [GRAVOL SUPPOSITORIES — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00033512.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for DIMENHYDRINATE INJECTION USP added as a quotation | Added a sourced section | [DIMENHYDRINATE INJECTION USP — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082663.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

