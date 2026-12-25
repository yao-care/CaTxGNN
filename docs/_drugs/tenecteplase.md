---
layout: default
title: Tenecteplase
parent: Model Prediction Only (L5)
nav_order: 891
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-25
monitor_inn: "TENECTEPLASE"
predicted_indications: ["congenital coronary artery anomaly", "coronary stenosis", "partial deletion of the short arm of chromosome 16", "beta-thalassemia with other manifestations", "hemolytic anemia due to glucophosphate isomerase deficiency", "pyropoikilocytosis, hereditary", "pyruvate kinase deficiency of red cells"]
description: "Tenecteplase: predicted new indication Congenital coronary artery anomaly (evidence level L5). In Canada: 2 DINs (2 marketed)"
---

# Tenecteplase
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **7** 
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

## Tenecteplase: Congenital coronary artery anomaly
{: .text-alpha }

## One-Sentence Summary

Tenecteplase is a fibrin-specific clot-dissolving drug (thrombolytic), originally used to treat acute myocardial infarction and coronary thrombosis.
This is an anatomical subtype of an already-approved indication, so it is not true repurposing, and the evidence is indirect.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Congenital coronary artery anomaly |
| TxGNN Prediction Score | 0.9961 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold (the other predicted indications are discussed below) |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for tenecteplase: "Tenecteplase is a modified form of human tissue plasminogen activator (tPA) that binds to fibrin and converts plasminogen to plasmin. In the presence of fibrin, in vitro studies demonstrate that tenecteplase-mediated conversion of plasminogen to plasmin is increased relative to its conversion in the absence of fibrin." ([DailyMed: Tnkase (tenecteplase) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e647640d-c395-4b4b-a0be-1162f9c21d84), label version 2025-12-15; accessed 2026-11-19.) Based on known pharmacology, tenecteplase is a fibrin-specific tissue plasminogen activator. It converts plasminogen to plasmin on the fibrin surface, which breaks down the fibrin mesh of a clot and can reopen a blocked coronary artery.

Posterolateral myocardial infarction is an anatomical subtype of acute myocardial infarction, which is already an established indication. The mechanism therefore applies directly. Posteroinferior and septal infarction follow the same logic: a coronary clot blocks the artery that supplies that region of the heart muscle.

Because no trials or publications were found for these specific subtypes, the support rests on the parent indication (ST-elevation myocardial infarction, STEMI). This is better read as a classification refinement than as a new use.

---

## Clinical Trial Evidence

Currently no related clinical trials registered for this predicted indication.

---

## Literature Evidence

Currently no related literature available for posterolateral myocardial infarction.

Other predicted indications do have some literature, summarized below.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [23975441](https://pubmed.ncbi.nlm.nih.gov/23975441/) | 2014 | Review | J Thromb Thrombolysis | Efficacy and safety of weight-adjusted tenecteplase in 30 patients with acute pulmonary embolism (not a heart-attack study) |
| [18183355](https://pubmed.ncbi.nlm.nih.gov/18183355/) | 2009 | Case report | J Thromb Thrombolysis | Massive pulmonary embolism that mimicked septal MI on ECG and was treated with tenecteplase |
| [42220791](https://pubmed.ncbi.nlm.nih.gov/42220791/) | 2026 | Case report | Cureus | Ventricular septal rupture after early pharmaco-invasive reperfusion with tenecteplase in anterior STEMI (a complication, not evidence of efficacy) |

**Coronary stenosis (rank 5, score 0.9953, L3)**: the most relevant papers are below.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [31870492](https://pubmed.ncbi.nlm.nih.gov/31870492/) | 2020 | Randomized feasibility study | Am J Cardiol | ICE-T-TIMI 49: low-dose intracoronary tenecteplase (4 mg) vs saline during primary PCI in 40 STEMI patients, assessing feasibility and safety |
| [16053952](https://pubmed.ncbi.nlm.nih.gov/16053952/) | 2005 | Clinical study | J Am Coll Cardiol | CAPITAL AMI: tenecteplase-facilitated angioplasty vs tenecteplase alone in high-risk STEMI |
| [16139127](https://pubmed.ncbi.nlm.nih.gov/16139127/) | 2005 | Cohort | J Am Coll Cardiol | Intracoronary fibrin-specific thrombolytic infusion before PCI for chronic total occlusion |
| [17102829](https://pubmed.ncbi.nlm.nih.gov/17102829/) | 2006 | Cohort/Pilot | Can J Cardiol | TRANSFER-AMI pilot: urgent PCI transfer after thrombolysis for STEMI |
| [25733729](https://pubmed.ncbi.nlm.nih.gov/25733729/) | 2016 | Case report | Hum Exp Toxicol | Thrombolysis for inferolateral MI after carbon monoxide poisoning |

Study designs were inferred from truncated titles and abstracts, so the classifications are provisional.

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02244826 | TNKASE | TENECTEPLASE | Marketed |
| 02562804 | TNKASE | TENECTEPLASE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-tenecteplase-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for TNKASE (DIN 02244826), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> TNKase (tenecteplase for injection) is indicated for:
> • intravenous use in adults for the treatment of acute ischemic stroke (AIS). Treatment is to be initiated within 4.5 hours from the onset of AIS symptoms and after exclusion of intracranial haemorrhage.
> • intravenous use in adults for the lysis of suspected occlusive coronary artery thrombi associated with evolving transmural and myocardial infarction to reduce the mortality associated with acute myocardial infarction (AMI). Treatment should be initiated as soon as possible after the onset of AMI symptoms.

Source: [TNKASE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082394.PDF), section 1 INDICATIONS; DIN 02244826; product monograph date 2025-11-13; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-tenecteplase-1 -->

<!-- review:begin ca-lsmpcfr-20261225-tenecteplase-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for TNKASE (DIN 02244826), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> TNKase (tenecteplase pour injection) est indiqué pour :
>  l’administration intraveineuse à des adultes pour le traitement de l’accident vasculaire cérébral (AVC) ischémique aigu. Le traitement doit être amorcé dans les 4,5 heures suivant le début des symptômes d’AVC ischémique aigu, et après que l’on a écarté la possibilité d’une hémorragie intracrânienne;

Source: [TNKASE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082731.PDF), section 1 INDICATIONS (French product monograph); DIN 02244826; product monograph date 2025-11-13; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-tenecteplase-1 -->

## Safety Considerations

**Drug Interactions**: The interaction screening returned 100 interacting drugs. The entries reviewed include the following.

- **Major**: deferasirox, ibritumomab tiuxetan, tositumomab (including I-131), abciximab, acalabrutinib, apixaban, avapritinib, betrixaban. Most of these raise bleeding risk when combined with a thrombolytic.
- **Moderate**: acetylsalicylic acid, ketorolac (including ophthalmic), ibuprofen, topical diclofenac, celecoxib, aminocaproic acid, omega-3 fatty acids, fenfluramine, dexfenfluramine, sibutramine.

Please refer to the package insert for warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
- Posteroinferior and septal infarction are in the same position (L4). Coronary stenosis has some supportive intracoronary literature (L3), but it supports clot burden rather than treatment of fixed narrowing.
- The remaining predictions are not credible. Congenital coronary anomaly, chromosome 16 partial deletion, beta-thalassemia, glucophosphate isomerase deficiency hemolytic anemia, hereditary pyropoikilocytosis and pyruvate kinase deficiency have no plausible thrombolytic mechanism, and the scores come from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. They should be held (L5).

**To proceed, the following is needed:**
- Health Canada package insert warnings, contraindications and approved indication text (currently missing and blocking safety screening)
- Mechanism of action data from DrugBank
- Confirmation of whether the existing STEMI label already covers MI by infarct location, which would make a separate indication unnecessary
- For coronary stenosis, review of the intracoronary tenecteplase studies as a possible off-label or procedural research question

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Tnkase (tenecteplase) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e647640d-c395-4b4b-a0be-1162f9c21d84) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for TNKASE added as a quotation | Added a sourced section | [TNKASE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082394.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for TNKASE added as a quotation | Added a sourced section | [TNKASE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082731.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

