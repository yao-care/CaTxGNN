---
layout: default
title: Prilocaine
parent: Model Prediction Only (L5)
nav_order: 769
drugbank_id: DB00750
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "PRILOCAINE"
predicted_indications: ["papillary conjunctivitis", "manic bipolar affective disorder", "bronchitis", "migraine disorder", "neuralgia", "migraine with brainstem aura", "atopic eczema", "allergic asthma", "rhinitis", "rosacea conjunctivitis"]
description: "Prilocaine: predicted new indication Papillary conjunctivitis (evidence level L5). In Canada: 6 DINs (6 marketed)"
---

# Prilocaine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **10** 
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

## Prilocaine: Papillary conjunctivitis
{: .text-alpha }

## One-Sentence Summary

Prilocaine is an amide-type local anesthetic, and it is marketed in Canada in dental, injectable and topical products.
The TxGNN model predicts it may be effective for **papillary conjunctivitis**, but **no clinical trials and no publications** currently support this prediction, so it rests on model output alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Papillary conjunctivitis |
| TxGNN Prediction Score | 0.9978 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 6 of 6) |
| Number of DINs | 6 (marketed: 6) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for prilocaine: "Prilocaine stabilizes the neuronal membrane by inhibiting the ionic fluxes required for the initiation and conduction of impulses, thereby effecting local anesthetic action." ([DailyMed: Citanest Plain (prilocaine hydrochloride) prescribing information, Dentsply Pharmaceutical Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=db23a56f-1e41-4843-9220-1b2e3059db41), label version 2021-11-10; accessed 2026-11-19.) Prilocaine belongs to the sodium channel-blocking local anesthetics, and its numbing effect on peripheral nerves is well established. A link to allergic or inflammatory ocular surface disease is speculative.

The original indications relate to genital sensitivity and pain, where a topical anesthetic effect is plausible. Papillary conjunctivitis is an inflammatory, often allergic, eye condition, and the data show no clear mechanistic bridge between the two. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. It is not supported by trials, literature or demonstrated biology.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available.

---

## Canada Market Information

Dosage form and approved-indication text are not recorded for these licences.

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00393746 | PRILOCAINE HCL 4% EPINEPH 1:200000INJ | EPINEPHRINE; PRILOCAINE HYDROCHLORIDE | Marketed |
| 00886858 | EMLA CREAM | LIDOCAINE; PRILOCAINE | Marketed |
| 02057794 | EMLA PATCH | LIDOCAINE; PRILOCAINE | Marketed |
| 02325993 | ORAQIX | LIDOCAINE; PRILOCAINE | Marketed |
| 02347695 | 4% CITANEST FORTE DENTAL WITH EPINEPHRINE 1:200,000 | EPINEPHRINE; PRILOCAINE HYDROCHLORIDE | Marketed |
| 02435276 | 4% CITANEST PLAIN DENTAL | PRILOCAINE HYDROCHLORIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lic-20261201s-prilocaine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "None has been cancelled." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-prilocaine-1 -->

The table above lists each DIN with its current status in the DPD.

<!-- review:begin ca-lic-20261106-prilocaine-1 -->

> **Review correction (2026-11-24)**: Originally stated: "All six are single-ingredient authorizations with valid status." Removed: it described the products as single-ingredient or combination products in a way that did not match the Health Canada DPD data (the Health Canada Drug Product Database as of 2026-11-06). Revised 2026-11-24: the number of DINs and any reference to the earlier licence table, which showed only some of the DINs, were removed from the corrected sentence; the Quick Overview and the table under Canada Market Information show the current number and status of DINs. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261106-prilocaine-1 -->

---

<!-- review:begin ca-lsmpc-20261225-prilocaine-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for 4% CITANEST PLAIN DENTAL (DIN 02435276), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> 4% Citanest® Plain Dental is indicated in dentistry for the production of local anesthesia by infiltration or nerve block.

Source: [4% CITANEST PLAIN DENTAL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00032564.PDF), section 1 INDICATIONS; DIN 02435276; product monograph date 2015-10-30; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-prilocaine-1 -->

<!-- review:begin ca-lsmpcfr-20261225-prilocaine-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for 4% CITANEST PLAIN DENTAL (DIN 02435276), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Le 4% Citanest ® Plain Dental, est indiqué en dentisterie pour la production d'une anesthésie locale par infiltration ou bloc nerveux.

Source: [4% CITANEST PLAIN DENTAL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00032584.PDF), section 1 INDICATIONS (French product monograph); DIN 02435276; product monograph date 2015-10-30; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-prilocaine-1 -->

## Safety Considerations

- **Contraindications flagged in the knowledge graph** (graph-derived associations, not package-insert text): hypertension, epilepsy, kidney disease, liver disease, gallbladder disease, diabetes mellitus and diabetic ketoacidosis, coronary artery disease, myocardial infarction, sudden cardiac arrest, heart conduction disease and atrioventricular block, cardiovascular and heart disease, respiratory failure, angle-closure glaucoma, myasthenia gravis and other neuromuscular junction disease, butyrylcholinesterase deficiency, hemoglobinopathy, and hyperthyroidism (including Graves disease and thyrotoxicosis).
- **Drug Interactions**: 22 interactions were identified. Of the 20 detailed in the data compiled, 18 are rated Major, 1 Moderate (liposomal morphine) and 1 Minor (hyaluronidase). The main Major interactions are:
  - Other local anesthetics: lidocaine (systemic and topical), benzocaine (topical), cinchocaine (topical)
  - Antimalarials: chloroquine, primaquine, quinine, tafenoquine
  - Dapsone (systemic and topical)
  - Nitrite and nitric oxide agents: amyl nitrite, nitrous acid, nitric oxide
  - Others: metoclopramide, sulfasalazine, rasburicase, silver nitrate (topical), silver sulfadiazine (topical)

Please refer to the package insert for authoritative warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The papillary conjunctivitis prediction has a very high model score but no trials, no publications and no plausible mechanism in the data. It remains at evidence level L5, so it cannot support a repurposing decision.

Among the other predictions for prilocaine, **neuralgia** (including postherpetic neuralgia) has the strongest support. It reaches L2, with a small Phase 2 open-label study of lidocaine/prilocaine cream (NCT00916942, n=20) and older EMLA studies. That evidence is small and dated, and the combination product makes it hard to attribute any effect to prilocaine alone, so it is better treated as a research question than a ready candidate.

**To proceed, the following is needed:**
- Mechanism of action data, to assess any biological link to ocular surface disease
- Package insert warnings and contraindications from Health Canada, which are required before any safety screening
- Any preclinical or clinical evidence in conjunctivitis, which does not currently exist
- Review of ocular exposure safety, because the Canadian products are dental, injectable and skin-applied and none is an ophthalmic route
- Consideration of whether to prioritize the neuralgia prediction instead

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "single-ingredient"; revised 2026-11-24 to remove the DIN count and the reference to the earlier licence table | Corrected (revised 2026-11-24; earlier version kept in the record) | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Citanest Plain (prilocaine hydrochloride) prescribing information, Dentsply Pharmaceutical Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=db23a56f-1e41-4843-9220-1b2e3059db41) |
| 2026-12-01 | „None has been cancelled.“ → removed | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for 4% CITANEST PLAIN DENTAL added as a quotation | Added a sourced section | [4% CITANEST PLAIN DENTAL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00032564.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for 4% CITANEST PLAIN DENTAL added as a quotation | Added a sourced section | [4% CITANEST PLAIN DENTAL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00032584.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

