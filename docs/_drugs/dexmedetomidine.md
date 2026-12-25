---
layout: default
title: Dexmedetomidine
parent: Model Prediction Only (L5)
nav_order: 270
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
description: "Dexmedetomidine: predicted new indication Headache disorder (evidence level L5). Approved use: Not available in the data compiled for this report (injectable sedati…"
monitor_inn: "DEXMEDETOMIDINE"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis", "migraine disorder", "migraine with brainstem aura", "headache disorder", "trigeminal autonomic cephalalgia"]
---

# Dexmedetomidine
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

## Dexmedetomidine: From Sedation to Headache Disorder
{: .text-alpha }

## One-Sentence Summary

Dexmedetomidine is an alpha-2 adrenergic agonist marketed in Canada as an injectable sedative, although the licence records compiled for this report do not list indication text.
The TxGNN model predicts it may be effective for **headache disorder**, the highest-evidence prediction among its top five candidates. The evidence is **4 clinical trials** (3 of them directly about post-dural puncture headache) and **7 publications**, almost entirely limited to post-dural puncture headache (PDPH).

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not available in the data compiled for this report (injectable sedative use inferred from product type only) |
| Predicted New Indication | Headache disorder (the highest-evidence candidate; the top-scoring prediction by TxGNN rank is nephrogenic syndrome of inappropriate antidiuresis, which lacks any supporting evidence) |
| TxGNN Prediction Score | 0.9930 (headache disorder); for reference, the top-ranked prediction scored 0.9960 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 9 of 9) |
| Number of DINs | 9 (marketed: 9) |
| Recommended Decision | Proceed with Guardrails |

**Note on candidate selection:** The five predictions, in TxGNN rank order, are nephrogenic syndrome of inappropriate antidiuresis (0.9960), migraine disorder (0.9949), migraine with brainstem aura (0.9935), headache disorder (0.9930) and trigeminal autonomic cephalalgia (0.9909). This report focuses on headache disorder because it is the only candidate with completed trials and published literature. The others are covered briefly in the conclusion.

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for dexmedetomidine: "PRECEDEX is a relatively selective centrally acting alpha 2 -adrenergic agonist with sedative properties. Alpha 2 selectivity is observed in animals following slow intravenous infusion of low and medium doses (10-300 mcg/kg)." ([DailyMed: Precedex (dexmedetomidine hydrochloride) prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=92b7ddaa-e45a-4b64-a802-bb5df8771dd6), label version 2026-06-17; accessed 2026-11-19.) Dexmedetomidine is known as a highly selective alpha-2 adrenergic agonist. By acting on the central nervous system, it reduces sympathetic tone and produces sedation and analgesia.

For headache, the proposed rationale is that alpha-2 agonism dampens central pain transmission and neuronal hyperexcitability. It may also reduce cerebral blood flow through cerebrovascular vasoconstriction, which is relevant to PDPH, a condition linked to intracranial hypotension after cerebrospinal fluid leakage.

The existing studies mostly use **nebulized** dexmedetomidine in PDPH, particularly after cesarean section. This is a different route from the injectable products currently licensed in Canada, so route compatibility remains to be assessed. Extending the evidence from PDPH to primary headache disorders is not yet supported.

---

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT04910477](https://clinicaltrials.gov/study/NCT04910477) | Phase 3 | Completed | 90 | Nebulized dexmedetomidine vs neostigmine/atropine vs saline placebo for PDPH after cesarean section; double-blind randomized |
| [NCT04327726](https://clinicaltrials.gov/study/NCT04327726) | NA | Completed | 43 | Randomized study of nebulized dexmedetomidine added to conservative PDPH management in parturients under spinal anesthesia |
| [NCT06470854](https://clinicaltrials.gov/study/NCT06470854) | NA | Completed | 50 | Nebulized dexmedetomidine vs bilateral greater occipital nerve block for PDPH; non-randomized comparative study |
| [NCT03513757](https://clinicaltrials.gov/study/NCT03513757) | Phase 4 | Completed | 40 | Propofol vs propofol plus dexmedetomidine sedation for pediatric MRI; only tangentially related to headache |

For the related migraine prediction, one trial is registered: [NCT07769255](https://clinicaltrials.gov/study/NCT07769255) (phase NA, recruiting, N=146), a randomized trial of nebulized dexmedetomidine on central sensitization and chronification in migraine. It has no results yet.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [41120897](https://pubmed.ncbi.nlm.nih.gov/41120897/) | 2025 | Systematic review | BMC Anesthesiology | Meta-analysis of the efficacy and safety of nebulized dexmedetomidine for PDPH after cesarean delivery |
| [36651373](https://pubmed.ncbi.nlm.nih.gov/36651373/) | 2023 | RCT | Minerva Anestesiologica | Double-blind RCT comparing nebulized dexmedetomidine with neostigmine/atropine for PDPH after cesarean section |
| [33993346](https://pubmed.ncbi.nlm.nih.gov/33993346/) | 2021 | RCT | Journal of Anesthesia | Tested adding dexmedetomidine to conservative PDPH management and evaluated cerebral hemodynamic effects with transcranial Doppler |
| [31345663](https://pubmed.ncbi.nlm.nih.gov/31345663/) | 2019 | Editorial/Commentary | Int J Obstet Anesth | Commentary on dexmedetomidine nebulization as a possible answer to PDPH |
| [39799300](https://pubmed.ncbi.nlm.nih.gov/39799300/) | 2025 | Case report | BMC Anesthesiology | Two cases of obstetric PDPH treated with nebulized dexmedetomidine |

---

## Canada Market Information

The DINs in the table below are single-ingredient products; the table shows the current status of each in the DPD. The compiled data does not include dosage form or approved indication text for them.

<!-- review:begin ca-lic-20261201s-dexmedetomidine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Nine valid single-ingredient licences are on record." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-dexmedetomidine-1 -->

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02437147 | PRECEDEX | DEXMEDETOMIDINE (DEXMEDETOMIDINE HYDROCHLORIDE) | Marketed |
| 02464381 | DEXMEDETOMIDINE HYDROCHLORIDE FOR INJECTION | DEXMEDETOMIDINE (DEXMEDETOMIDINE HYDROCHLORIDE) | Marketed |
| 02467976 | DEXMEDETOMIDINE HYDROCHLORIDE FOR INJECTION, USP | DEXMEDETOMIDINE (DEXMEDETOMIDINE HYDROCHLORIDE) | Marketed |
| 02477327 | DEXMEDETOMIDINE HYDROCHLORIDE FOR INJECTION | DEXMEDETOMIDINE (DEXMEDETOMIDINE HYDROCHLORIDE) | Marketed |
| 02487365 | DEXMEDETOMIDINE HYDROCHLORIDE INJECTION | DEXMEDETOMIDINE (DEXMEDETOMIDINE HYDROCHLORIDE) | Marketed |
| 02487373 | DEXMEDETOMIDINE HYDROCHLORIDE INJECTION | DEXMEDETOMIDINE (DEXMEDETOMIDINE HYDROCHLORIDE) | Marketed |
| 02513978 | DEXMEDETOMIDINE HYDROCHLORIDE FOR INJECTION, USP | DEXMEDETOMIDINE (DEXMEDETOMIDINE HYDROCHLORIDE) | Marketed |
| 02528886 | DEXMEDETOMIDINE HYDROCHLORIDE FOR INJECTION | DEXMEDETOMIDINE (DEXMEDETOMIDINE HYDROCHLORIDE) | Marketed |
| 02537109 | DEXMEDETOMIDINE HYDROCHLORIDE INJECTION | DEXMEDETOMIDINE (DEXMEDETOMIDINE HYDROCHLORIDE) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-dexmedetomidine-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for PRECEDEX (DIN 02437147), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Precedex® (Dexmedetomidine Hydrochloride for Injection, Dexmedetomidine Hydrochloride Injection) is indicated for:
> • Intensive Care Unit Sedation

Source: [PRECEDEX — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00076885.PDF), section 1 INDICATIONS; DIN 02437147; product monograph date 2024-08-30; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-dexmedetomidine-1 -->

<!-- review:begin ca-lsmpcfr-20261225-dexmedetomidine-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for PRECEDEX (DIN 02437147), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> PrecedexMD (chlorhydrate de dexmédétomidine pour injection, chlorhydrate de dexmédétomidine injectable) est indiqué pour :
>  Sédation aux soins intensifs

Source: [PRECEDEX — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00077293.PDF), section 1 INDICATIONS (French product monograph); DIN 02437147; product monograph date 2024-08-30; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-dexmedetomidine-1 -->

## Safety Considerations

Package insert warnings and contraindications were not available in the data compiled for this report, so please refer to the package insert for safety information.

- **Knowledge-graph contraindication signals** (from drug-disease links in the TxGNN knowledge graph, not label text): hypertensive disorder, hypertension, kidney disease, pyoureter, liver disease, gallbladder disease, diabetes mellitus, diabetic ketoacidosis, hypotensive disorder, atrioventricular block.
- **Drug interactions:** 59 interactions were identified. Moderate-level interactions include morphine (including liposomal), dronabinol, nabilone, opium, papaverine, sibutramine, diphenoxylate, ethanol, amyl nitrite, diazoxide and phentolamine. Others, such as pantoprazole, lansoprazole, vancomycin, atropine, amphotericin B, potassium chloride, famotidine and ursodeoxycholic acid, have an unclassified level. Additive sedation and hemodynamic effects deserve particular attention.

---

## Conclusion and Next Steps

**Decision: Proceed with Guardrails** (headache disorder, limited to PDPH)

**Rationale:**
Several completed trials, including one Phase 3 trial, two RCT publications and a 2025 meta-analysis, support nebulized dexmedetomidine for PDPH. The trials are small, single-centre and mostly active-comparator, so the evidence is L2 rather than L1. The remaining predictions are weaker: migraine has one recruiting trial and no results (research question); migraine with brainstem aura and trigeminal autonomic cephalalgia have no evidence (Hold). The top-scoring prediction, nephrogenic syndrome of inappropriate antidiuresis, is mechanistically implausible because alpha-2 agonism tends to promote diuresis, and it should be treated as a likely network artifact (Hold).

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Mechanism-of-action data and approved indication text for the Canadian licences
- Assessment of route compatibility, since the trials used nebulized dosing while licensed products are injectables
- Larger, placebo-controlled, multicentre trials, and safety monitoring for hypotension and bradycardia in the target populations
- Results from NCT07769255 before any move on migraine

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Precedex (dexmedetomidine hydrochloride) prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=92b7ddaa-e45a-4b64-a802-bb5df8771dd6) |
| 2026-12-01 | „Nine valid single-ingredient licences are on record.“ → „The DINs in the table below are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for PRECEDEX added as a quotation | Added a sourced section | [PRECEDEX — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00076885.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for PRECEDEX added as a quotation | Added a sourced section | [PRECEDEX — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00077293.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

