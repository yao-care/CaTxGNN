---
layout: default
title: Nimodipine
parent: Model Prediction Only (L5)
nav_order: 652
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Nimodipine: predicted new indication Homozygous familial hypercholesterolemia (evidence level L5). Approved use: Subarachnoid hemorrhage (including acquired aneurysmal subarachnoid h…"
monitor_inn: "NIMODIPINE"
predicted_indications: ["homozygous familial hypercholesterolemia", "nephrogenic syndrome of inappropriate antidiuresis"]
---

# Nimodipine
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

## Nimodipine: From Subarachnoid Hemorrhage to Homozygous Familial Hypercholesterolemia
{: .text-alpha }

## One-Sentence Summary

Nimodipine is a calcium channel blocker originally used to treat **subarachnoid hemorrhage**, including aneurysmal subarachnoid hemorrhage.
The TxGNN model predicts it may be effective for **homozygous familial hypercholesterolemia**,
but **no clinical trials and no publications** currently support this direction. The prediction rests on the model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Subarachnoid hemorrhage (including acquired aneurysmal subarachnoid hemorrhage) |
| Predicted New Indication | Homozygous familial hypercholesterolemia |
| TxGNN Prediction Score | 0.9929 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for nimodipine: "Nimodipine is a dihydropyridine calcium channel blocker. The contractile processes of smooth muscle cells are dependent upon calcium ions, which enter these cells during depolarization as slow ionic transmembrane currents." ([DailyMed: Nymalize (nimodipine) prescribing information, Azurity Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e660fa26-b5c4-4d6d-8887-9e22b6666a10), label version 2024-08-30; accessed 2026-11-19.) Based on general pharmacology, nimodipine is a dihydropyridine L-type calcium channel blocker with preferential activity on cerebral blood vessels. Its benefit in subarachnoid hemorrhage is established.

The link to the predicted indication is weak. Homozygous familial hypercholesterolemia is caused by defects in the LDL receptor pathway (LDLR, APOB, PCSK9, LDLRAP1). Nimodipine does not act on this pathway. Some calcium channel blockers have shown modest anti-atherosclerotic effects in preclinical models, but these do not correct the underlying LDL-receptor deficiency.

The high score (0.9929) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. It does not reflect a validated biological mechanism.

A second prediction, **nephrogenic syndrome of inappropriate antidiuresis** (score 0.9905), has the same problem. That condition is driven by gain-of-function variants in the vasopressin V2 receptor. No known pathway lets nimodipine counteract this signaling. Nimodipine's blood-pressure-lowering effect and the risk of low sodium in neurocritical care settings would call for caution. This prediction also has no clinical or literature support and is also rated L5 / Hold.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02325926 | NIMOTOP | NIMODIPINE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-nimodipine-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for NIMOTOP (DIN 02325926), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Adults
> NIMOTOP (Nimodipine Tablets) may be useful as an adjunct to improve the neurologic outcome following subarachnoid hemorrhage (SAH) from ruptured intracranial aneurysm.

Source: [NIMOTOP — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00081429.PDF), section 1 INDICATIONS; DIN 02325926; product monograph date 2025-08-18; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-nimodipine-1 -->

<!-- review:begin ca-lsmpcfr-20261225-nimodipine-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for NIMOTOP (DIN 02325926), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Adultes
> NIMOTOP (Comprimés de Nimodipine) peuvent constituer un traitement d’appoint utile pour améliorer l’issue neurologique chez les patients ayant subi une hémorragie sous-arachnoïdienne (HSA) par rupture d’un anévrisme intracrânien.

Source: [NIMOTOP — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00081430.PDF), section 1 INDICATIONS (French product monograph); DIN 02325926; product monograph date 2025-08-18; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-nimodipine-1 -->

## Safety Considerations

- **Contraindication-related conditions (from the knowledge graph, not label text)**: liver disease, gallbladder disease, hypotensive disorder. These come from drug-disease relationships in the TxGNN knowledge graph and must be confirmed against the official product label.
- **Drug Interactions**: 100 interactions were identified in total. Representative examples are listed below.
  - **Major**: clarithromycin, dolasetron
  - **Moderate**: bupropion, aprepitant, morphine, acetylsalicylic acid, cimetidine, miconazole, canagliflozin, dapagliflozin, empagliflozin, magnesium sulfate, kanamycin, neomycin, dronabinol, nabilone, and several calcium salts (calcium carbonate, calcium chloride, calcium acetate, calcium phosphate)

Official warnings and contraindications from the Health Canada product monograph were not available. Please refer to the package insert for complete safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no clinical trial or literature support (evidence level L5). Its mechanistic basis is also weak: nimodipine does not act on the LDL-receptor pathway that causes homozygous familial hypercholesterolemia. The high model score alone is not enough to justify moving forward.

**To proceed, the following is needed:**
- Mechanism of action data for nimodipine, to allow a proper mechanistic assessment
- Preclinical or mechanistic evidence that nimodipine affects LDL metabolism or the LDL-receptor pathway
- A literature and trial search specific to calcium channel blockers in familial hypercholesterolemia
- The Health Canada product monograph (warnings, contraindications, approved indication, dosage form), which is required for any safety screening
- A review of the hypotension and drug-interaction profile (especially CYP3A4 inhibitors such as clarithromycin) for the target patient population

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Nymalize (nimodipine) prescribing information, Azurity Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e660fa26-b5c4-4d6d-8887-9e22b6666a10) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for NIMOTOP added as a quotation | Added a sourced section | [NIMOTOP — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00081429.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for NIMOTOP added as a quotation | Added a sourced section | [NIMOTOP — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00081430.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

