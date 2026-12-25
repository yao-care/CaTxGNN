---
layout: default
title: Amiodarone
parent: Model Prediction Only (L5)
nav_order: 52
drugbank_id: DB01118
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-15
monitor_inn: "Amiodarone"
predicted_indications: ["catecholaminergic polymorphic ventricular tachycardia", "incessant infant ventricular tachycardia", "obsolete bundle branch block", "rheumatoid arthritis", "brachydactyly-syndactyly syndrome", "heparin cofactor 2 deficiency", "trichotillomania", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "gout"]
description: "Amiodarone: predicted new indication Catecholaminergic polymorphic ventricular tachycardia (evidence level L5). In Canada: 13 DINs (13 marketed)"
---

# Amiodarone
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **9** 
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

## Amiodarone: Catecholaminergic polymorphic ventricular tachycardia
{: .text-alpha }

## One-Sentence Summary

Amiodarone is a multichannel-blocking antiarrhythmic drug that is marketed in Canada in oral and injectable forms.
The TxGNN model predicts it may be effective for **catecholaminergic polymorphic ventricular tachycardia**, but **no clinical trials** and **9 publications** were found, and none of them tests amiodarone in this disease, so the evidence level is **L5** (model prediction only).

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Catecholaminergic polymorphic ventricular tachycardia |
| TxGNN Prediction Score | 0.9978 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 13 of 13) |
| Number of DINs | 13 (marketed: 13) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for amiodarone: "Amiodarone is considered a class III antiarrhythmic drug, but it possesses electrophysiologic characteristics of all four Vaughan Williams classes. Like class I drugs, amiodarone blocks sodium channels at rapid pacing frequencies, and like class II drugs, amiodarone exerts a noncompetitive antisympathetic action." ([DailyMed: Pacerone (amiodarone hydrochloride) prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dcadce9c-d0a0-4235-8ff8-dd93c09e03b3), label version 2025-11-05; accessed 2026-11-19.) From general pharmacology, amiodarone blocks potassium, sodium and calcium channels and also has beta-adrenergic antagonism. These effects are plausibly relevant to ventricular arrhythmias triggered by adrenergic stimulation.

However, the mechanistic fit is weak. The core defect in catecholaminergic polymorphic ventricular tachycardia is calcium leak linked to RYR2 or CASQ2 gene variants. The therapies supported by guidelines are beta-blockers, flecainide and cardiac sympathetic denervation. Amiodarone is generally considered ineffective or inferior in this condition. The high model score should therefore be read as a hypothesis, not as evidence of benefit.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [26513538](https://pubmed.ncbi.nlm.nih.gov/26513538/) | 2015 | Review | Expert Opin Pharmacother | Overview of drug treatment of ventricular arrhythmias; not specific to this disease |
| [35892906](https://pubmed.ncbi.nlm.nih.gov/35892906/) | 2022 | Systematic review | Life (Basel) | Clinical features, genetics and arrhythmic outcomes of patients from China with this disease |
| [39076628](https://pubmed.ncbi.nlm.nih.gov/39076628/) | 2022 | Cohort | Rev Cardiovasc Med | Clinical features, genetics, healthcare use and costs in a Chinese city |
| [22553997](https://pubmed.ncbi.nlm.nih.gov/22553997/) | 2012 | Case report | Pacing Clin Electrophysiol | Flecainide suppressed defibrillator-induced storming in a boy with a CASQ2 variant |
| [39735866](https://pubmed.ncbi.nlm.nih.gov/39735866/) | 2024 | Case report | Front Cardiovasc Med | Right cardiac sympathetic denervation resolved arrhythmia after left denervation in a teenager |
| [30116135](https://pubmed.ncbi.nlm.nih.gov/30116135/) | 2018 | Case report | Turk Pediatri Ars | Sudden cardiac arrest in a 2-year-old with this disease |
| [29668588](https://pubmed.ncbi.nlm.nih.gov/29668588/) | 2018 | Case report | Medicine | Six-year delayed diagnosis in a child with an RYR2 variant |
| [37852665](https://pubmed.ncbi.nlm.nih.gov/37852665/) | 2023 | Case report | BMJ Case Rep | Young child with out-of-hospital cardiac arrest and diagnostic difficulty |
| [22218697](https://pubmed.ncbi.nlm.nih.gov/22218697/) | 2012 | Case report | Anesth Analg | Neonate with long QT syndrome and refractory arrhythmia treated with several drugs including amiodarone; not this disease |

None of these publications shows a benefit of amiodarone in catecholaminergic polymorphic ventricular tachycardia.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02239835 | TEVA-AMIODARONE | AMIODARONE HYDROCHLORIDE | Marketed |
| 02242325 | AMIODARONE HYDROCHLORIDE FOR INJECTION | AMIODARONE HYDROCHLORIDE | Marketed |
| 02242472 | PMS-AMIODARONE | AMIODARONE HYDROCHLORIDE | Marketed |
| 02243836 | SANDOZ AMIODARONE | AMIODARONE HYDROCHLORIDE | Marketed |
| 02245248 | AMIODARONE HYDROCHLORIDE FOR INJECTION, USP | AMIODARONE HYDROCHLORIDE | Marketed |
| 02246194 | APO-AMIODARONE TABLETS | AMIODARONE HYDROCHLORIDE | Marketed |
| 02247217 | RIVA-AMIODARONE | AMIODARONE HYDROCHLORIDE | Marketed |
| 02292173 | PMS-AMIODARONE | AMIODARONE HYDROCHLORIDE | Marketed |
| 02309661 | PRO-AMIODARONE - 200 | AMIODARONE HYDROCHLORIDE | Marketed |
| 02364336 | AMIODARONE | AMIODARONE HYDROCHLORIDE | Marketed |
| 02385465 | AMIODARONE | AMIODARONE HYDROCHLORIDE | Marketed |
| 02531844 | JAMP AMIODARONE | AMIODARONE HYDROCHLORIDE | Marketed |
| 02568667 | AMIODARONE | AMIODARONE HYDROCHLORIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The DINs in the table above are single-ingredient products; the table shows the current status of each in the DPD.

<!-- review:begin ca-lic-20261201s-amiodarone-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All 12 single-ingredient licences are valid." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-amiodarone-1 -->

<!-- review:begin ca-lsmpc-20261225-amiodarone-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for TEVA-AMIODARONE (DIN 02239835), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Considering its potential for life-threatening side effects and the substantial management difficulties associated with its oral use, TEVA-AMIODARONE (amiodarone hydrochloride) is indicated only for the treatment of patients with the following documented life-threatening, recurrent ventricular arrhythmias when these have not responded to documented adequate doses of other available antiarrhythmics, or when alternative agents could not be tolerated:
> • Hemodynamically unstable ventricular tachycardia (VT).
> • Recurrent ventricular fibrillation (VF).

Source: [TEVA-AMIODARONE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084740.PDF), section 1 INDICATIONS; DIN 02239835; product monograph date 2026-05-13; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-amiodarone-1 -->

<!-- review:begin ca-lsmpcfr-20261225-amiodarone-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for TEVA-AMIODARONE (DIN 02239835), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Compte tenu du risque d’effets indésirables mettant la vie en danger et les difficultés considérables inhérentes à l’administration orale de TEVA-AMIODARONE (chlorhydrate d’amiodarone), celui-ci est indiqué uniquement pour le traitement des arythmies ventriculaires suivantes confirmées, potentiellement mortelles et récurrentes, lorsqu’elles n’ont pas répondu à des doses adéquates documentées d’autres antiarythmiques disponibles, ou en cas d’intolérance à ces derniers :
> • Tachycardie ventriculaire (TV) avec instabilité hémodynamique.
> • Fibrillation ventriculaire (FV) récurrente.

Source: [TEVA-AMIODARONE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084974.PDF), section 1 INDICATIONS (French product monograph); DIN 02239835; product monograph date 2026-05-13; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-amiodarone-1 -->

## Cytotoxicity

Not applicable. Amiodarone is not an antineoplastic drug. (This section is omitted.)

## Safety Considerations

- **Drug Interactions**: Interaction screening returned 100 entries. Major-level interactions include clarithromycin, cisapride, dolasetron, eliglustat, clotrimazole, hydrocortisone, dexamethasone, amphotericin B (several formulations) and agalsidase beta. Moderate-level interactions include famotidine, cimetidine, aprepitant, bisacodyl, budesonide and castor oil. Many of these relate to QT prolongation or electrolyte disturbance.
- **Conditions of concern**: Conditions linked to amiodarone as contraindications or cautions include long QT syndrome, torsades de pointes, sick sinus syndrome, atrioventricular block, thyroid disease (hypothyroidism and hyperthyroidism), liver disease, interstitial lung disease, hypersensitivity pneumonitis, optic neuritis, peripheral neuropathy and potassium deficiency. These come from relation data, not from label text.

Please refer to the package insert for full warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
No study tests amiodarone in catecholaminergic polymorphic ventricular tachycardia, so support is a model prediction only (L5). The mechanism is not a good fit, and the established treatments in this disease are different drugs and procedures.

**To proceed, the following is needed:**
- Direct clinical or preclinical evidence of amiodarone in this disease, compared against beta-blockers and flecainide
- Mechanism of action data
- Package insert warnings and contraindications from Health Canada
- A safety plan covering QT prolongation, thyroid, lung and liver toxicity, and drug interactions

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Pacerone (amiodarone hydrochloride) prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dcadce9c-d0a0-4235-8ff8-dd93c09e03b3) |
| 2026-12-01 | „All 12 single-ingredient licences are valid.“ → „The DINs in the table above are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for TEVA-AMIODARONE added as a quotation | Added a sourced section | [TEVA-AMIODARONE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084740.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for TEVA-AMIODARONE added as a quotation | Added a sourced section | [TEVA-AMIODARONE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084974.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

