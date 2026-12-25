---
layout: default
title: Propafenone
parent: Model Prediction Only (L5)
nav_order: 776
drugbank_id: DB01182
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
description: "Propafenone: predicted new indication Manic bipolar affective disorder (evidence level L5). Approved use: Atrial fibrillation"
monitor_inn: "Propafenone"
predicted_indications: ["manic bipolar affective disorder", "periodic paralysis with transient compartment-like syndrome", "Prinzmetal angina", "arrhythmogenic right ventricular cardiomyopathy", "nephrogenic syndrome of inappropriate antidiuresis", "trichotillomania"]
---

# Propafenone
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **6** 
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

## Propafenone: From Atrial Fibrillation and Ventricular Tachycardia to Manic Bipolar Affective Disorder
{: .text-alpha }

## One-Sentence Summary

Propafenone is an antiarrhythmic originally used to treat atrial fibrillation and ventricular tachycardia. The TxGNN model predicts it may be effective for **manic bipolar affective disorder**, but **no clinical trials** and only **3 publications** were found. None of those publications shows a benefit, and they instead describe mania and psychiatric adverse events linked to propafenone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Atrial fibrillation; ventricular tachycardia (the Canadian licence records contain no indication text) |
| Predicted New Indication | Manic bipolar affective disorder |
| TxGNN Prediction Score | 0.9980 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 6 of 6) |
| Number of DINs | 6 (marketed: 6) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for propafenone: "Propafenone is a Class 1C antiarrhythmic drug with local anesthetic effects, and a direct stabilizing action on myocardial membranes. The electrophysiological effect of propafenone manifests itself in a reduction of upstroke velocity (Phase 0) of the monophasic action potential." ([DailyMed: propafenone hydrochloride prescribing information, Northstar Rx LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2ecd6452-ccc3-493f-9a4a-69f0fbf67a42), label version 2026-06-04; accessed 2026-11-19.) Propafenone is an established antiarrhythmic with proven use in atrial fibrillation and ventricular tachycardia. No data compiled for this report links that activity to a therapeutic effect in mania.

The retrieved literature points the other way. A 1985 case report describes **mania secondary to propafenone**. The authors speculated that its chemical relationship to bupropion might give it antidepressant-like activity that could trigger affective side effects. A 2001 case report describes an organic psychosis from a venlafaxine–propafenone interaction in a patient with bipolar disorder. A 2020 review covers harmful interactions between antipsychotics and cardiovascular drugs in patients with bipolar disorder or schizophrenia.

The high model score is therefore not corroborated by any clinical evidence of benefit. The available signal is a safety concern in the opposite direction of the predicted indication.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [2579063](https://pubmed.ncbi.nlm.nih.gov/2579063/) | 1985 | Case report | J Clin Psychiatry | Mania secondary to propafenone, described as a previously unrecognized complication. The authors suggest possible antidepressant-like activity. |
| [11949740](https://pubmed.ncbi.nlm.nih.gov/11949740/) | 2001 | Case report | Int J Psychiatry Med | Organic psychosis from a venlafaxine–propafenone interaction in a patient with bipolar affective disorder. |
| [32124390](https://pubmed.ncbi.nlm.nih.gov/32124390/) | 2020 | Review | Pharmacol Rep | Review of adverse interactions between antipsychotics and cardiovascular drugs in patients with bipolar disorder or schizophrenia. It does not show a therapeutic effect of propafenone. |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00603708 | RYTHMOL | PROPAFENONE HYDROCHLORIDE | Marketed |
| 00603716 | RYTHMOL | PROPAFENONE HYDROCHLORIDE | Marketed |
| 02243324 | APO-PROPAFENONE | PROPAFENONE HYDROCHLORIDE | Marketed |
| 02243325 | APO-PROPAFENONE | PROPAFENONE HYDROCHLORIDE | Marketed |
| 02457164 | MYLAN-PROPAFENONE | PROPAFENONE HYDROCHLORIDE | Marketed |
| 02457172 | MYLAN-PROPAFENONE | PROPAFENONE HYDROCHLORIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

All 6 authorizations are single-ingredient products. Dosage form and approved indication text were not available in the data compiled for this report.

---

<!-- review:begin ca-lsmpc-20261225-propafenone-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for RYTHMOL (DIN 00603708), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> RYTHMOL® (propafenone hydrochloride) is indicated for:
>  the treatment of documented life-threatening ventricular arrhythmias, such as sustained ventricular tachycardia prevention.

Source: [RYTHMOL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00062661.PDF), section 1 INDICATIONS; DIN 00603708; product monograph date 2021-08-26; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-propafenone-1 -->

<!-- review:begin ca-lsmpcfr-20261225-propafenone-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for RYTHMOL (DIN 00603708), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> RYTHMOLMD (chlorhydrate de propafénone) est indiqué pour :
>  le traitement des arythmies ventriculaires confirmées mettant la vie du patient en danger, comme la tachycardie ventriculaire soutenue.

Source: [RYTHMOL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00062943.PDF), section 1 INDICATIONS (French product monograph); DIN 00603708; product monograph date 2021-08-26; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-propafenone-1 -->

## Safety Considerations

- **Contraindications and cautions (from a knowledge graph, not label text):** The TxGNN knowledge graph links propafenone to the following conditions:
  - Cardiac rhythm and ischaemia: long QT syndrome (including familial), torsades de pointes, myocardial infarction, coronary artery disease and atherosclerosis.
  - Blood pressure and organ function: hypotension, kidney disease, liver disease, gallbladder disease.
  - Electrolytes, blood and nerve–muscle disorders: potassium deficiency, myasthenia gravis, neutropenia and agranulocytosis (including congenital forms), hemoglobinopathy.
- **Drug interactions:** 100 interactions were identified.
  - **Major:** dolasetron and eliglustat.
  - **Moderate (examples):** clarithromycin, levofloxacin, ondansetron, palonosetron, bupropion, cimetidine, famotidine, aprepitant, loperamide, alosetron and lorcaserin.
  - **Minor:** metronidazole.
- **Psychiatric safety signal:** The literature above reports mania and psychosis associated with propafenone or its interactions.

Official package insert warnings were not available in the data compiled for this report. Please refer to the package insert for the full safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
- The prediction has no supporting trials and no evidence of benefit. The only relevant literature reports mania and psychiatric adverse events with propafenone, which is the opposite of the predicted indication.

**To proceed, the following is needed:**
- A plausible mechanistic rationale for propafenone in mania, with MOA data.
- Any preclinical or clinical evidence showing a benefit rather than harm.
- Review of the Health Canada package insert warnings and contraindications.
- A comparison against other predicted indications for this drug. For example, catecholaminergic polymorphic ventricular tachycardia has mechanistic and case-level support and may be a more promising direction.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: propafenone hydrochloride prescribing information, Northstar Rx LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2ecd6452-ccc3-493f-9a4a-69f0fbf67a42) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for RYTHMOL added as a quotation | Added a sourced section | [RYTHMOL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00062661.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for RYTHMOL added as a quotation | Added a sourced section | [RYTHMOL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00062943.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

