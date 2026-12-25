---
layout: default
title: Sotalol
parent: Model Prediction Only (L5)
nav_order: 865
drugbank_id: DB00489
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-25
monitor_inn: "Sotalol"
predicted_indications: ["sick sinus syndrome 2, autosomal dominant", "Wildervanck syndrome", "sarcoglycanopathy", "stroke disorder", "manic bipolar affective disorder", "macrocephaly, dysmorphic facies, and psychomotor retardation"]
description: "Sotalol: predicted new indication Sick sinus syndrome 2, autosomal dominant (evidence level L5). In Canada: 6 DINs (5 marketed, 1 dormant)"
---

# Sotalol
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

## Sotalol: Sick sinus syndrome 2, autosomal dominant
{: .text-alpha }

## One-Sentence Summary

Sotalol is an antiarrhythmic drug, originally used to maintain normal heart rhythm in atrial fibrillation.
The TxGNN model predicts it may be effective for **sick sinus syndrome 2, autosomal dominant**, with a very high score, but **no clinical trials and no publications** currently support this prediction.
Mechanistically, the prediction appears implausible and potentially harmful, so this is a model-only signal.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Sick sinus syndrome 2, autosomal dominant |
| TxGNN Prediction Score | 0.9976 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 5 of 6; dormant: 1) |
| Number of DINs | 6 (marketed: 5) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for sotalol: "Sotalol has both beta-adrenoreceptor blocking (Vaughan Williams Class II) and cardiac action potential duration prolongation (Vaughan Williams Class III) antiarrhythmic properties. The two isomers of sotalol have similar Class III antiarrhythmic effects, while the l-isomer is responsible for virtually all of the beta-blocking activity." ([DailyMed: Betapace (sotalol hydrochloride) prescribing information, Legacy Pharma USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a6a7702f-36c9-45db-b640-453dc324baee), label version 2024-12-16; accessed 2026-11-19.) Based on known pharmacology, sotalol combines beta-adrenergic blockade with class III antiarrhythmic action (potassium-channel inhibition that prolongs repolarization). Its efficacy in atrial fibrillation is established.

The predicted condition, sick sinus syndrome 2, is linked to HCN4 variants that cause sinus node dysfunction. Sotalol's beta-blockade and prolonged repolarization are expected to slow the heart rate and **worsen** bradycardia and sinus node dysfunction. The knowledge graph itself lists sick sinus syndrome (including the familial form) as a contraindication for sotalol.

The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

Other predictions reviewed also lack support:
- **Wildervanck syndrome, sarcoglycanopathy, and macrocephaly with dysmorphic facies and psychomotor retardation**: no plausible mechanistic link and no studies.
- **Stroke disorder** (score 0.9944): the only indirect connection is through atrial fibrillation as a stroke risk factor. One Phase 3 trial (NCT00007605) tested rhythm maintenance, not stroke prevention.
- **Manic bipolar affective disorder**: the two papers found address drug-interaction safety (QT-related risk with antipsychotics), not efficacy.

## Clinical Trial Evidence

Currently no related clinical trials are registered for the top predicted indication (sick sinus syndrome 2, autosomal dominant).

For reference, one trial was found for a lower-ranked prediction (stroke disorder). It reflects the original atrial fibrillation indication, not a new use:

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00007605](https://clinicaltrials.gov/study/NCT00007605) | Phase 3 | Completed | 706 | CSP #399: amiodarone and sotalol compared for maintaining sinus rhythm in atrial fibrillation. The endpoint was rhythm stability, not stroke prevention. |

## Literature Evidence

Currently no related literature is available for the top predicted indication.

For reference, literature retrieved for the lower-ranked stroke prediction (all concerning atrial fibrillation management, not sick sinus syndrome):

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [37485722](https://pubmed.ncbi.nlm.nih.gov/37485722/) | 2023 | Cohort | Circ Arrhythm Electrophysiol | Dronedarone vs sotalol in antiarrhythmic-drug-naive veterans with atrial fibrillation; sotalol requires initial QT and proarrhythmia monitoring |
| [38782070](https://pubmed.ncbi.nlm.nih.gov/38782070/) | 2024 | Cohort | Int J Cardiol | Antiarrhythmic drugs and cardiovascular outcomes in patients with atrial fibrillation and coronary artery disease |
| [37777295](https://pubmed.ncbi.nlm.nih.gov/37777295/) | 2023 | Guideline review | Am J Cardiol | Guideline recommendations on antiarrhythmic drug selection in atrial fibrillation |
| [38011245](https://pubmed.ncbi.nlm.nih.gov/38011245/) | 2023 | Review | Circulation | Management of atrial fibrillation in hypertrophic cardiomyopathy |
| [25430048](https://pubmed.ncbi.nlm.nih.gov/25430048/) | 2014 | Review | BMJ Clin Evid | Acute-onset atrial fibrillation; increased risk of stroke and heart failure |
| [29954667](https://pubmed.ncbi.nlm.nih.gov/29954667/) | 2019 | Observational | Int J Cardiol | Efficacy and adverse effects of sotalol in adults with congenital heart disease |

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02167794 | APO-SOTALOL | SOTALOL HYDROCHLORIDE | Marketed |
| 02210428 | APO-SOTALOL | SOTALOL HYDROCHLORIDE | Marketed |
| 02238326 | PMS-SOTALOL - 80 MG | SOTALOL HYDROCHLORIDE | Marketed |
| 02565404 | AMB-SOTALOL | SOTALOL HYDROCHLORIDE | Marketed |
| 02565412 | AMB-SOTALOL | SOTALOL HYDROCHLORIDE | Marketed |
| 02238327 | PMS-SOTALOL - 160 MG | SOTALOL HYDROCHLORIDE | Dormant |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The DINs in the table above are single-ingredient products; the table shows the current status of each in the DPD.

<!-- review:begin ca-lic-20261201s-sotalol-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All six authorizations are valid single-ingredient products." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-sotalol-1 -->

<!-- review:begin ca-lsmpc-20261225-sotalol-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for APO-SOTALOL (DIN 02167794), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> No antiarrhythmic drug has been shown to reduce the incidence of sudden death in patients with asymptomatic ventricular arrhythmias. Most antiarrhythmic drugs have the potential to cause dangerous arrhythmias; some have been shown to be associated with an increased incidence of sudden death. In light of the above, physicians should carefully consider the risks and benefits of antiarrhythmic therapy for all patients with ventricular arrhythmias.

Source: [APO-SOTALOL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00066796.PDF), section 1 INDICATIONS; DIN 02167794; product monograph date 2022-07-22; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-sotalol-1 -->

<!-- review:begin ca-lsmpcfr-20261225-sotalol-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for APO-SOTALOL (DIN 02167794), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Aucun médicament antiarythmique ne s’est avéré réduire l’incidence de mort subite chez les patients présentant des arythmies ventriculaires asymptomatiques. La plupart des antiarythmiques ont la capacité de provoquer de dangereuses arythmies; on a effectivement démontré que certains d’entre eux sont associés à une incidence accrue de mort subite. En conséquence, les médecins doivent sérieusement étudier les risques et les bienfaits d’un traitement antiarythmique chez tout patient souffrant d’arythmies ventriculaires.

Source: [APO-SOTALOL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00066979.PDF), section 1 INDICATIONS (French product monograph); DIN 02167794; product monograph date 2022-07-22; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-sotalol-1 -->

## Safety Considerations

- **Disease-level contraindications (knowledge graph, not label text)**: long QT syndrome (including familial), torsades de pointes, asthma (intrinsic and allergic), bronchial disease, potassium deficiency, diabetes mellitus, diabetic ketoacidosis, hypotension, impaired renal function, atrioventricular block, sick sinus syndrome (including familial), and anaphylaxis.
- **Drug interactions**: 100 interactions were identified. Examples of **major** interactions include epinephrine, clarithromycin, picosulfuric acid, and polyethylene glycol (3350 with electrolytes). Moderate interactions include famotidine, cimetidine, morphine, bupropion, loperamide, atropine, and canagliflozin and dapagliflozin.
- **QT-related risk**: published work shows beta-blockade can augment torsadogenic risk when combined with QT-prolonging agents such as risperidone.

Please refer to the package insert for official warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The TxGNN score is very high, but there are no trials or publications for sick sinus syndrome 2. Sotalol's pharmacology would be expected to worsen sinus node dysfunction, and the knowledge graph lists sick sinus syndrome as a contraindication. None of the other predicted indications show a credible therapeutic signal either.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Mechanism of action data (for example from DrugBank) to support mechanistic analysis
- Reconciliation of the prediction with the sick sinus syndrome contraindication, and expert review of whether it is a graph artifact
- Exclusion or merging of the obsolete stroke susceptibility entry with the stroke disorder entry
- Dosage form and approved-indication details for the Canadian authorizations

<!-- review:begin ca-lic-20261125b-sotalol-1 -->

> **Review correction (2026-11-25)**: Originally stated: "details for the four Canadian authorizations" Corrected: DINs marketed after the March 2026 DPD extract were added to the evidence for this page (same matching rule as the original collector), so the earlier count no longer applies. The current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261125b-sotalol-1 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Betapace (sotalol hydrochloride) prescribing information, Legacy Pharma USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a6a7702f-36c9-45db-b640-453dc324baee) |
| 2026-11-25 | Corrected: "details for the four Canadian authorizations" | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-01 | „All six authorizations are valid single-ingredient products.“ → „The DINs in the table above are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for APO-SOTALOL added as a quotation | Added a sourced section | [APO-SOTALOL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00066796.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for APO-SOTALOL added as a quotation | Added a sourced section | [APO-SOTALOL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00066979.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

