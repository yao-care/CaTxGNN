---
layout: default
title: Vernakalant
parent: Model Prediction Only (L5)
nav_order: 972
drugbank_id: DB06217
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
monitor_inn: "Vernakalant"
predicted_indications: ["stroke disorder", "sick sinus syndrome 2, autosomal dominant", "sarcoglycanopathy", "Wildervanck syndrome", "ABri amyloidosis"]
description: "Vernakalant: predicted new indication Stroke disorder (evidence level L5). In Canada: 1 DIN (1 marketed)"
---

# Vernakalant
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

## Vernakalant: Stroke disorder
{: .text-alpha }

## One-Sentence Summary

Vernakalant was originally used to treat atrial fibrillation (acute cardioversion of recent-onset AF).
The TxGNN model predicts it may be relevant for **stroke disorder**, but the support is weak: **0 clinical trials** and **7 publications** are currently available, all of which concern AF management rather than stroke outcomes with vernakalant.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Stroke disorder |
| TxGNN Prediction Score | 0.9983 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of vernakalant as: Kir3.1/Kir3.4 blocker; Voltage-gated potassium channel subunit Kv1.5 blocker; HERG blocker; Voltage-gated potassium channel subunit Kv4.3 blocker ([ChEMBL CHEMBL2107383 (vernakalant hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2107383), CC BY-SA 3.0; accessed 2026-12-01.) Based on known information, vernakalant is an atrial-selective antiarrhythmic that blocks several ion channels (IKur, Ito and early-activating INa). Its efficacy in converting recent-onset atrial fibrillation to sinus rhythm is established.

The link to stroke is indirect. Atrial fibrillation is a major risk factor for cardioembolic stroke, so restoring sinus rhythm could in theory lower stroke risk. However, the retrieved literature covers AF management and cardioversion, not stroke prevention or treatment. Cardioversion itself carries a peri-procedural risk of thromboembolism, and no stroke outcome data for vernakalant were available.

The high TxGNN score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. It does not show clinical benefit in stroke.

Other predictions (sick sinus syndrome 2, sarcoglycanopathy, Wildervanck syndrome, ABri amyloidosis) have scores of 0.9926–0.9955 but no trials or literature. Most have no plausible mechanistic basis. Sick sinus syndrome could even be worsened by a channel blocker. All are rated L5 and Hold.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [27292602](https://pubmed.ncbi.nlm.nih.gov/27292602/) | 2016 | Cohort | Am J Emerg Med | Single-centre study of pharmacological cardioversion of recent-onset AF in the emergency department; assessed safety, efficacy and 30-day thromboembolism or death |
| [17371199](https://pubmed.ncbi.nlm.nih.gov/17371199/) | 2007 | Review | Expert Opin Investig Drugs | Mechanism and development of vernakalant (RSD1235) for acute conversion of AF to sinus rhythm |
| [22166900](https://pubmed.ncbi.nlm.nih.gov/22166900/) | 2012 | Review | Lancet | AF management, including oral anticoagulants and stroke risk stratification |
| [22576674](https://pubmed.ncbi.nlm.nih.gov/22576674/) | 2012 | Review | Curr Hypertens Rep | Recent AF trials in hypertensive patients, including data on novel antiarrhythmics such as dronedarone and vernakalant |
| [23553811](https://pubmed.ncbi.nlm.nih.gov/23553811/) | 2013 | Review | Pharmacotherapy | Clinical update on AF management, including rate versus rhythm control |
| [19678722](https://pubmed.ncbi.nlm.nih.gov/19678722/) | 2009 | Review | J Manag Care Pharm | Established and emerging drug options for AF, with amiodarone as the most effective for maintaining sinus rhythm |
| [25024989](https://pubmed.ncbi.nlm.nih.gov/25024989/) | 2014 | Review | Heart Lung Vessels | 2013 progress in cardiothoracic and vascular anaesthesia, including a new antiarrhythmic and left atrial appendage occlusion for stroke reduction |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02462400 | BRINAVESS | VERNAKALANT HYDROCHLORIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-vernakalant-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for BRINAVESS (DIN 02462400), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> BRINAVESS (vernakalant hydrochloride) is indicated for rapid conversion of recent onset atrial fibrillation (AF) to sinus rhythm, for:
> • non-surgery patients, with duration of AF ≤ 7 days, and
> • post-cardiac surgery patients, with duration of AF ≤ 3 days.

Source: [BRINAVESS — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00046526.PDF), section 1 INDICATIONS; DIN 02462400; product monograph date 2018-07-24; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-vernakalant-1 -->

<!-- review:begin ca-lsmpcfr-20261225-vernakalant-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for BRINAVESS (DIN 02462400), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> BRINAVESS (chlorhydrate de vernakalant) est indiqué pour la conversion rapide de la fibrillation auriculaire d’installation récente en rythme sinusal:
> • En l’absence d’intervention chirurgicale : avec fibrillation auriculaire d’une durée ≤ 7 jours
> • Après une chirurgie cardiaque : avec fibrillation auriculaire d’une durée ≤ 3 jours.

Source: [BRINAVESS — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00046587.PDF), section 1 INDICATIONS (French product monograph); DIN 02462400; product monograph date 2018-07-24; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-vernakalant-1 -->

## Safety Considerations

Please refer to the package insert for safety information. No warnings, contraindications or drug interaction data were available in the data compiled for this report.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The only support for the stroke prediction is a high model score driven by the drug's link to atrial fibrillation. There are no registered trials, no stroke outcome data for vernakalant, and the literature is mostly general AF reviews. Safety data are also missing.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Mechanism of action data for vernakalant
- Evidence that vernakalant-based rhythm control reduces stroke or thromboembolic events, ideally from controlled studies
- Mapping of the obsolete "susceptibility to ischemic stroke" term to a current ontology entry
- Approved indication text and dosage form for the Canadian licence (DIN 02462400)

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL2107383 (vernakalant hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2107383) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for BRINAVESS added as a quotation | Added a sourced section | [BRINAVESS — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00046526.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for BRINAVESS added as a quotation | Added a sourced section | [BRINAVESS — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00046587.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

