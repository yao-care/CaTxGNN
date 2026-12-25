---
layout: default
title: Verapamil
parent: Model Prediction Only (L5)
nav_order: 971
drugbank_id: DB00661
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
monitor_inn: "Verapamil"
predicted_indications: ["obsolete bundle branch block", "malignant hypertensive renal disease", "pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "Braddock syndrome", "periodic paralysis with transient compartment-like syndrome"]
description: "Verapamil: predicted new indication Obsolete bundle branch block (evidence level L5). In Canada: 5 DINs (5 marketed)"
---

# Verapamil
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

## Verapamil: Obsolete bundle branch block
{: .text-alpha }

## One-Sentence Summary

Verapamil is a calcium channel blocker, originally used to treat hypertension, atrial fibrillation, angina and ventricular arrhythmias.
The TxGNN model predicts it may be effective for **obsolete bundle branch block**, but there are **no clinical trials and no publications** supporting this prediction.
This is a model-only prediction and should be treated with caution.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Obsolete bundle branch block |
| TxGNN Prediction Score | 0.9962 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 5 of 5) |
| Number of DINs | 5 (marketed: 5) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for verapamil: "Angina: The precise mechanism of action of verapamil hydrochloride as an antianginal agent remains to be fully determined, but includes the following two mechanisms: 1. Relaxation and prevention of coronary artery spasm: Verapamil hydrochloride dilates the main coronary arteries and coronary arterioles, both in normal and ischemic regions, and is a potent inhibitor of coronary artery spasm, whether spontaneous or ergonovine-induced." ([DailyMed: verapamil hydrochloride prescribing information, Preferred Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c7a54ee0-80c0-4c7e-a6a3-cb60142f860c), label version 2026-10-30; accessed 2026-11-19.) Based on known information, verapamil is an L-type calcium channel blocker. Its efficacy in hypertension and in supraventricular and ventricular arrhythmias is established, and it slows conduction through the atrioventricular (AV) node.

Mechanistically, however, the prediction is hard to justify. Bundle branch block is a conduction defect in the His-Purkinje system. Slowing conduction would not be expected to treat it and could make conduction disease worse. The high score (0.9962) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. The disease term is also flagged as obsolete, so the prediction has doubtful clinical meaning.

Other predictions in the list are shown below for context. All are also at the hypothesis stage:

| Rank | Predicted Indication | Score | Evidence Level | Comment |
|------|------|------|------|------|
| 2 | Malignant hypertensive renal disease | 0.9927 | L5 | Overlaps with the approved antihypertensive class effect; no supporting studies |
| 4 | Pulmonary hypertension with unclear multifactorial mechanism | 0.9926 | L5 | Not a standard agent; negative inotropy is a risk in right heart failure |
| 5 | Pulmonary hypertension owing to lung disease and/or hypoxia | 0.9926 | L5 | Preclinical and mechanistic support only; calcium channel blockers are generally not recommended here |
| 6 | Braddock syndrome | 0.9915 | L5 | No mechanistic rationale evident |
| 7 | Periodic paralysis with transient compartment-like syndrome | 0.9908 | L5 | Channelopathy, so biologically conceivable, but a hypothesis only |

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available for obsolete bundle branch block.

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00782483 | AA-VERAP | VERAPAMIL HYDROCHLORIDE | Marketed |
| 00782491 | AA-VERAP | VERAPAMIL HYDROCHLORIDE | Marketed |
| 01907123 | ISOPTIN SR | VERAPAMIL HYDROCHLORIDE | Marketed |
| 02166739 | VERAPAMIL HYDROCHLORIDE INJECTION USP | VERAPAMIL HYDROCHLORIDE | Marketed |
| 02210347 | MYLAN-VERAPAMIL SR | VERAPAMIL HYDROCHLORIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-verapamil-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for AA-VERAP (DIN 00782483), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> AA-VERAP (verapamil hydrochloride tablets) is indicated for:
> • Chronic stable angina of effort.
> • Angina resulting from coronary artery spasm.
> • Obstructive hypertrophic cardiomyopathy, where surgery is not otherwise indicated.
> • Atrial fibrillation or flutter with rapid ventricular response not otherwise controllable with digitalis preparations.
> • Follow-up treatment to the use of injectable verapamil hydrochloride in paroxysmal supraventricular tachycardia.
> • Treatment of mild to moderate essential hypertension.

Source: [AA-VERAP — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082059.PDF), section 1 INDICATIONS; DIN 00782483; product monograph date 2025-10-14; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-verapamil-1 -->

<!-- review:begin ca-lsmpcfr-20261225-verapamil-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for AA-VERAP (DIN 00782483), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> AA-VERAP(comprimés de chlorhydrate de vérapamil) est indiqué dans :
> • l’angine de poitrine chronique stable (angor d’effort);
> • l’angine découlant d’un spasme de l’artère coronaire;
> • une cardiomyopathie hypertrophique obstructive, si la chirurgie n’est pas indiquée;
> • une fibrillation auriculaire ou un flutter auriculaire avec réponse ventriculaire rapide qu’on ne peut autrement maîtriser avec des préparations digitaliques;
> • un traitement de suivi après l’utilisation de chlorhydrate de vérapamil injectable pour une tachycardie supraventriculaire paroxystique;
> • le traitement de l’hypertension essentielle légère à modérée.

Source: [AA-VERAP — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082507.PDF), section 1 INDICATIONS (French product monograph); DIN 00782483; product monograph date 2025-10-14; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-verapamil-1 -->

## Safety Considerations

- **Contraindications suggested by the knowledge graph** (model-derived relationships, not package insert text). The most clinically relevant for this prediction are:
  - Cardiac conduction and function: atrioventricular block, heart failure, hypotensive disorder, ventricular tachycardia (including catecholaminergic and incessant infant forms), hypertrophic cardiomyopathy, aortic stenosis and related aortic valve disease
  - Neuromuscular: myasthenia gravis and neuromuscular junction disease
  - Organ function: kidney disease, liver disease, gallbladder disease, renal artery obstruction
  - Haematological and other: neutropenia, agranulocytosis, angioedema (several types, including hereditary), connective tissue, bone and cartilage disease
- **Drug Interactions**: 100 interactions were found. The first 20 returned include:
  - **Major**: loperamide
  - **Moderate**: hydrocortisone, metformin, bupropion, aprepitant, triamcinolone, acetylsalicylic acid, dexamethasone, betamethasone, budesonide (including nasal), cimetidine, clarithromycin, canagliflozin, and several calcium salts (phosphate, acetate, carbonate, chloride, citrate)
  - **Minor**: morphine

Please refer to the package insert for the official warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
- The prediction is supported by a model score only, with no trials or literature. Verapamil's pharmacology (slowing conduction) runs against treating a conduction block, and atrioventricular block is among the knowledge-graph contraindications. The disease term is also obsolete.
- Among the other predictions, pulmonary hypertension owing to lung disease and/or hypoxia has the most mechanistic and preclinical support (L4), but it is not clinical evidence, and calcium channel blockers are generally not recommended there.

**To proceed, the following is needed:**
- Review of the Health Canada package insert for warnings, contraindications and approved indications. This is a blocking gap for safety screening.
- Mechanism of action data from DrugBank.
- Clarification of the obsolete disease term and mapping to a current diagnosis.
- Expert cardiology review of whether any clinical rationale exists.
- If pursuing another prediction, a targeted literature search and clinical evidence specific to verapamil.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: verapamil hydrochloride prescribing information, Preferred Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c7a54ee0-80c0-4c7e-a6a3-cb60142f860c) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for AA-VERAP added as a quotation | Added a sourced section | [AA-VERAP — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082059.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for AA-VERAP added as a quotation | Added a sourced section | [AA-VERAP — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082507.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

