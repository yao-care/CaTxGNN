---
layout: default
title: Esketamine
parent: Model Prediction Only (L5)
nav_order: 351
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
monitor_inn: "ESKETAMINE"
predicted_indications: ["agoraphobia", "benign paroxysmal torticollis of infancy"]
description: "Esketamine: predicted new indication Agoraphobia (evidence level L5). In Canada: 1 DIN (1 marketed)"
---

# Esketamine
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

## Esketamine: Agoraphobia
{: .text-alpha }

## One-Sentence Summary

Esketamine was originally associated with anxiety disorder, neurotic disorder and dysthymic disorder, and it is listed in the Health Canada Drug Product Database (DPD) as SPRAVATO.
The TxGNN model predicts it may be effective for **agoraphobia**, but there are currently **0 clinical trials** and **0 publications** supporting this direction, so the prediction rests on the model alone.

<!-- review:begin ca-lic-20261201s-esketamine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Esketamine was originally associated with anxiety disorder, neurotic disorder and dysthymic disorder, and it is marketed in Canada as SPRAVATO." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-esketamine-1 -->

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Agoraphobia |
| TxGNN Prediction Score | 0.9957 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for esketamine: "Esketamine, the S-enantiomer of racemic ketamine, is a non-selective, non-competitive antagonist of the N -methyl- D -aspartate (NMDA) receptor, an ionotropic glutamate receptor. The mechanism by which esketamine exerts its antidepressant effect is unknown." ([DailyMed: Spravato (esketamine hydrochloride) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d81a6a79-a74a-44b7-822c-0dfa3036eaed), label version 2026-09-22; accessed 2026-11-19.) Esketamine is generally known as an NMDA receptor antagonist, but this could not be verified from the supplied data.

Agoraphobia is classified as an anxiety disorder, and esketamine's original indications include anxiety disorder and neurotic disorder. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. This is an indirect, hypothesis-level link and not clinical evidence.

Esketamine is also marketed for treatment-resistant depression, which often co-occurs with anxiety. That context is not part of the supplied data and does not support an agoraphobia claim.

The second-ranked prediction, benign paroxysmal torticollis of infancy (score 0.9949), has no supporting evidence and no plausible mechanistic bridge from the original indications. It is a rare, self-limiting pediatric movement disorder, and esketamine's safety and use in infants have not been established. It should be treated as low-plausibility; the score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available.

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02499290 | SPRAVATO | ESKETAMINE (ESKETAMINE HYDROCHLORIDE) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-esketamine-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for SPRAVATO (DIN 02499290), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> SPRAVATO® (esketamine) is indicated:
> • in combination with a SSRI or SNRI, for the treatment of major depressive disorder in adults who have not responded adequately to at least two separate courses of treatment with different antidepressants, each of adequate dose and duration, in the current moderate to severe depressive episode.
> • in combination with oral antidepressant therapy, as short-term treatment, for the rapid reduction of depressive symptoms in adult patients with a moderate to severe episode of major depressive disorder, which according to clinical judgement requires urgent psychiatric care. See 14.1 Clinical Trials by Indication for a description of the population studied.

Source: [SPRAVATO — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080608.PDF), section 1 INDICATIONS; DIN 02499290; product monograph date 2025-05-23; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-esketamine-1 -->

<!-- review:begin ca-lsmpcfr-20261225-esketamine-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for SPRAVATO (DIN 02499290), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> SPRAVATO® (eskétamine) est indiqué :
>  en association avec un inhibiteur sélectif du recaptage de la sérotonine (ISRS) ou un inhibiteur du recaptage de la sérotonine et de la noradrénaline (IRSN), pour le traitement du trouble dépressif majeur chez les adultes qui n’ont pas répondu adéquatement à au moins deux traitements distincts par des antidépresseurs différents (chacun ayant été administré à une dose et pendant une durée adéquates) durant l’épisode dépressif modéré à sévère en cours.

Source: [SPRAVATO — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080862.PDF), section 1 INDICATIONS (French product monograph); DIN 02499290; product monograph date 2025-05-23; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-esketamine-1 -->

## Safety Considerations

- **Contraindications (knowledge graph, not label text)**: vascular disease; arteriovenous hemangioma/malformation.
- **Drug Interactions**: 70 interactions were identified. Major-level interactions in the listed results include:
  - Diethylpropion
  - Phentermine
  - Fenfluramine
  - Mazindol
  - Caffeine

  Moderate-level interactions include opioids and related agents (morphine, liposomal morphine, opium, loperamide, difenoxin, diphenoxylate), cannabinoids (dronabinol, nabilone), metoclopramide, scopolamine, and several nasal corticosteroids and decongestants (beclomethasone, budesonide, triamcinolone, dexamethasone, ephedrine).
- Esketamine has a psychotomimetic and dissociative profile, and its safety in infants has not been established.

Please refer to the package insert for full warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The TxGNN score is very high, but it is a model prediction only. No clinical trials or publications support agoraphobia, and the mechanism of action could not be verified. The evidence level is L5.

**To proceed, the following is needed:**
- Mechanism of action data (for example, from DrugBank) to assess the mechanistic link to agoraphobia
- Health Canada package insert warnings and contraindications, which are required before safety screening can proceed
- Literature and clinical trial searches specific to esketamine in agoraphobia and related anxiety disorders
- Approved indication and dosage form details for DIN 02499290
- Route-of-administration compatibility assessment for the new indication

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available from the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Spravato (esketamine hydrochloride) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d81a6a79-a74a-44b7-822c-0dfa3036eaed) |
| 2026-12-01 | „Esketamine was originally associated with anxiety disorder, neurotic disorder and dysthym…“ → „Esketamine was originally associated with anxiety disorder, neurotic disorder and dysthym…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for SPRAVATO added as a quotation | Added a sourced section | [SPRAVATO — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080608.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for SPRAVATO added as a quotation | Added a sourced section | [SPRAVATO — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080862.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

