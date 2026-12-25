---
layout: default
title: Fexofenadine
parent: Model Prediction Only (L5)
nav_order: 383
drugbank_id: DB00950
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Fexofenadine: predicted new indication Rosacea conjunctivitis (evidence level L5). Approved use: Allergic rhinitis, vasomotor rhinitis, atopic conjunctivitis…"
monitor_inn: "Fexofenadine"
predicted_indications: ["rosacea conjunctivitis"]
---

# Fexofenadine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **1** 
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

## Fexofenadine: From Allergic Rhinitis to Rosacea Conjunctivitis
{: .text-alpha }

## One-Sentence Summary

Fexofenadine is a peripheral histamine H1 antihistamine, originally used for allergic rhinitis, allergic conjunctivitis and idiopathic urticaria.
The TxGNN model predicts it may be effective for **rosacea conjunctivitis**,
but currently there are **0 clinical trials** and **0 publications** supporting this direction, so the prediction is computational only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Allergic rhinitis, vasomotor rhinitis, atopic conjunctivitis, papillary conjunctivitis, vernal conjunctivitis, idiopathic urticaria |
| Predicted New Indication | Rosacea conjunctivitis |
| TxGNN Prediction Score | 0.9985 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 4 of 4) |
| Number of DINs | 4 (marketed: 4) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of fexofenadine as: Histamine H1 receptor antagonist ([ChEMBL CHEMBL1200618 (fexofenadine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200618), CC BY-SA 3.0; accessed 2026-12-01.) Based on general knowledge of the drug class, fexofenadine is a selective peripheral histamine H1 receptor antagonist. Blocking this receptor can reduce histamine-mediated itching, vasodilation and surface inflammation of the eye.

Fexofenadine already has established use in allergic eye conditions (atopic, papillary and vernal conjunctivitis). This gives a plausible bridge to another inflammatory conjunctival condition such as rosacea conjunctivitis, which is the likely basis for the model's high score.

There are important limits to this link. Ocular rosacea is driven mainly by meibomian gland dysfunction, tear film instability, microbial and Demodex factors, and innate immune and neurovascular dysregulation, rather than mainly by histamine. An antihistamine would therefore likely give only partial symptom relief at best. The TxGNN score is a computational prediction and does not replace clinical evidence.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02231462 | ALLEGRA 12 HOUR | FEXOFENADINE HYDROCHLORIDE | Marketed |
| 02239853 | ALLEGRA-D | FEXOFENADINE HYDROCHLORIDE; PSEUDOEPHEDRINE HYDROCHLORIDE | Marketed |
| 02242819 | ALLEGRA 24 HOUR | FEXOFENADINE HYDROCHLORIDE | Marketed |
| 02521245 | ALLEGRA HIVES | FEXOFENADINE HYDROCHLORIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-fexofenadine-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for ALLEGRA 12 HOUR (DIN 02231462), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> ALLEGRA® (fexofenadine hydrochloride) is indicated for:
> Allergic rhinitis: ALLEGRA® (fexofenadine hydrochloride) is indicated for: the relief of symptoms associated with seasonal (ALLEGRA® 12 Hour, ALLEGRA® 24 Hour) and perennial (ALLEGRA® 12 Hour) allergic rhinitis, in adults and children 12 years of age and over.

Source: [ALLEGRA 12 HOUR — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086291.PDF), section 1 INDICATIONS; DIN 02231462; product monograph date 2026-10-02; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-fexofenadine-1 -->

<!-- review:begin ca-lsmpcfr-20261225-fexofenadine-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for ALLEGRA 12 HOUR (DIN 02231462), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> ALLEGRA® (chlorhydrate de fexofénadine) est indiqué pour :
> Rhinite allergique : L’emploi d’ALLEGRA® (chlorhydrate de fexofénadine) est indiqué pour le soulagement des symptômes liés à la rhinite allergique saisonnière (ALLEGRA® 12 heures et ALLEGRA® 24 heures) et à la rhinite allergique apériodique (ALLEGRA® 12 heures), chez les adultes et les enfants de 12 ans et plus.

Source: [ALLEGRA 12 HOUR — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086292.PDF), section 1 INDICATIONS (French product monograph); DIN 02231462; product monograph date 2026-10-02; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-fexofenadine-1 -->

## Safety Considerations

- **Disease associations flagged as contraindications in the knowledge graph** (these come from knowledge-graph relationships, not package insert text): hypertension/hypertensive disorder, kidney disease, pyoureter, diabetes mellitus, diabetic ketoacidosis, benign prostatic hyperplasia, coronary artery disease, coronary atherosclerosis, arteriosclerosis/atherosclerosis, angle-closure glaucoma, hyperthyroidism, Graves disease and thyrotoxicosis. Some of these may relate to combination products such as ALLEGRA-D, which contains a decongestant; this should be verified against the label.
- **Drug Interactions**: 100 interactions were found in total, and 20 are listed in the data compiled for this report.
  - Moderate: eliglustat, eluxadoline, rolapitant, and the antacids magnesium hydroxide, aluminum hydroxide, magaldrate and magnesium carbonate.
  - Minor: clarithromycin, miconazole, clotrimazole.
  - Unclassified: calcitriol, doxycycline, cimetidine, levocarnitine, epinephrine, dolasetron, dicyclomine, chlorhexidine, famotidine, acetylsalicylic acid.

Please refer to the package insert for warnings and label contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The TxGNN score is very high (0.9985), but there are no clinical trials or publications for this indication (Evidence Level L5). The disease mechanism of ocular rosacea is mostly not histamine-driven, so benefit is likely limited to symptom relief.

**To proceed, the following is needed:**
- A systematic search of clinical trials and literature on antihistamines in ocular rosacea or blepharoconjunctivitis
- Mechanism of action data for fexofenadine
- Health Canada package insert warnings and contraindications, plus dosage form and approved indication text for each DIN
- Assessment of whether an oral antihistamine is appropriate or a topical ocular route is needed, since route compatibility is still pending
- Comparison against current standard care for ocular rosacea (eyelid hygiene, tear supplements, topical or oral antibiotics)

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1200618 (fexofenadine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200618) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for ALLEGRA 12 HOUR added as a quotation | Added a sourced section | [ALLEGRA 12 HOUR — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086291.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for ALLEGRA 12 HOUR added as a quotation | Added a sourced section | [ALLEGRA 12 HOUR — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086292.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

