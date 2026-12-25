---
layout: default
title: Digoxin
parent: Model Prediction Only (L5)
nav_order: 283
evidence_level: L5
indication_count: 5
monitor_inn: "DIGOXIN"
predicted_indications: ["Prinzmetal angina", "duodenal obstruction", "duodenal ulcer (disease)", "duodenogastric reflux", "hypoalphalipoproteinemia"]
last_modified_at: 2026-11-24
description: "Digoxin: predicted new indication Prinzmetal angina (evidence level L5). In Canada: 8 DINs (8 marketed)"
---

# Digoxin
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

## Digoxin: Cardiac glycoside (Na⁺/K⁺-ATPase inhibitor) → Prinzmetal angina
{: .text-alpha }

## One-Sentence Summary

Digoxin is a cardiac glycoside that is marketed in Canada under several single-ingredient licences.
The TxGNN model predicts it may be effective for **Prinzmetal angina**, but there are currently **0 clinical trials** and **1 publication** (an unrelated review of antihypertensive chronopharmacology) on file, so the support is a model prediction only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Prinzmetal angina |
| TxGNN Prediction Score | 0.9981 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 8 of 8) |
| Number of DINs | 8 (marketed: 8) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for digoxin: "All of digoxin’s actions are mediated through its effects on Na-K ATPase. This enzyme, the “sodium pump,” is responsible for maintaining the intracellular milieu throughout the body by moving sodium ions out of and potassium ions into cells." ([DailyMed: Lanoxin (digoxin) prescribing information, Covis Pharma US, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9ec84cac-6ecc-43dc-8006-6ccc029e2707), label version 2025-10-17; accessed 2026-11-19.) From general pharmacology, digoxin inhibits the Na⁺/K⁺-ATPase pump, which raises intracellular calcium and increases cardiac contractility, and it also has vagotonic effects.

Prinzmetal angina is caused by coronary artery vasospasm and is treated mainly with calcium channel blockers and nitrates. Digoxin has no recognized antispasmodic action, and the extra intracellular calcium could in theory worsen vasospasm. No direct mechanistic link between digoxin and this condition has been established. The high score (0.9981) is a model output only and should not be read as proof of benefit.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [10736610](https://pubmed.ncbi.nlm.nih.gov/10736610/) | 1999 | Review | Acta Physiol Pharmacol Bulg | General review of chronopharmacology and antihypertensive treatment; it does not address digoxin in vasospastic angina |

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02048264 | DIGOXIN INJECTION C.S.D. | DIGOXIN | Marketed |
| 02242320 | PMS-DIGOXIN | DIGOXIN | Marketed |
| 02335700 | PMS-DIGOXIN | DIGOXIN | Marketed |
| 02335719 | PMS-DIGOXIN | DIGOXIN | Marketed |
| 02498502 | JAMP DIGOXIN | DIGOXIN | Marketed |
| 02498510 | JAMP DIGOXIN | DIGOXIN | Marketed |
| 02554399 | AURO-DIGOXIN | DIGOXIN | Marketed |
| 02554402 | AURO-DIGOXIN | DIGOXIN | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-digoxin-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for DIGOXIN INJECTION C.S.D. (DIN 02048264), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> DIGOXIN INJECTION C.S.D. (Digoxin Injection) is indicated for:
>  Congestive Heart Failure: Digoxin Injection is indicated for the treatment of mild to moderate heart failure. Digoxin Injection increases left ventricular ejection fraction and improves heart failure symptoms as evidenced by exercise capacity and heart failure- related hospitalizations and emergency care, while having no effect on mortality. Where possible, Digoxin Injection should be used with a diuretic and angiotensin-converting enzyme inhibitor, but an optimal order for starting these three drugs cannot be specified.

Source: [DIGOXIN INJECTION C.S.D. — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00067413.PDF), section 1 INDICATIONS; DIN 02048264; product monograph date 2022-09-14; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-digoxin-1 -->

<!-- review:begin ca-lsmpcfr-20261225-digoxin-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for DIGOXIN INJECTION C.S.D. (DIN 02048264), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> DIGOXIN INJECTION, D.N.C. (Digoxine Injection) est indiqué pour :
> • Insuffisance cardiaque congestive, pour le traitement d’une insuffisance cardiaque légère à modérée. Digoxine injection augmente la fraction d’éjection ventriculaire gauche et améliore les symptômes de l’insuffisance cardiaque, comme le montre la capacité de faire de l’exercice et les hospitalisations et soins d’urgence liés à une insuffisance cardiaque; elle n’a aucun effet sur la mortalité. Dans la mesure du possible, Digoxin injection doit être utilisée avec un diurétique et un inhibiteur de l’enzyme de conversion de l’angiotensine, mais on ne peut pas spécifier une séquence optimale où il faut commencer à administrer ces trois médicaments.

Source: [DIGOXIN INJECTION C.S.D. — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00067780.PDF), section 1 INDICATIONS (French product monograph); DIN 02048264; product monograph date 2022-09-14; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-digoxin-1 -->

## Safety Considerations

- **Drug Interactions**: 100 interactions were found in the interaction screen. Moderate-level examples include acarbose, rabeprazole, doxycycline, epinephrine, hydrocortisone, metformin, amphotericin B, bupropion, dexamethasone and acetylsalicylic acid. Minor-level examples include albiglutide, hyoscyamine, atropine and glycopyrronium.

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on the model score alone. No clinical trial or publication directly studies digoxin in Prinzmetal angina, and the known pharmacology gives no support (and a theoretical concern about vasospasm).

**To proceed, the following is needed:**
- Mechanism of action data and a plausible vasospasm-related rationale
- Direct preclinical or clinical studies of digoxin in Prinzmetal angina
- Package insert warnings and contraindications from Health Canada, to start safety screening

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Lanoxin (digoxin) prescribing information, Covis Pharma US, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9ec84cac-6ecc-43dc-8006-6ccc029e2707) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for DIGOXIN INJECTION C.S.D. added as a quotation | Added a sourced section | [DIGOXIN INJECTION C.S.D. — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00067413.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for DIGOXIN INJECTION C.S.D. added as a quotation | Added a sourced section | [DIGOXIN INJECTION C.S.D. — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00067780.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

