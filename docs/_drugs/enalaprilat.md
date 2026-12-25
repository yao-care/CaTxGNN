---
layout: default
title: Enalaprilat
parent: Model Prediction Only (L5)
nav_order: 328
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "ENALAPRILAT"
predicted_indications: ["primary hereditary glaucoma"]
description: "Enalaprilat: predicted new indication Primary hereditary glaucoma (evidence level L5). In Canada: 1 DIN (1 marketed)"
---

# Enalaprilat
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

## Enalaprilat: Primary hereditary glaucoma
{: .text-alpha }

## One-Sentence Summary

Enalaprilat is an injectable ACE inhibitor originally used for hypertensive disorders and heart failure.
The TxGNN model predicts it may be effective for **primary hereditary glaucoma**,
but currently there are **0 clinical trials** and **0 publications** supporting this direction, so the prediction rests on the model score alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Primary hereditary glaucoma |
| TxGNN Prediction Score | 0.9909 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for enalaprilat: "Intravenous enalaprilat, or oral enalapril, after hydrolysis to enalaprilat, inhibits ACE in human subjects and animals. ACE is a peptidyl dipeptidase that catalyzes the conversion of angiotensin I to the vasoconstrictor substance, angiotensin II." ([DailyMed: enalaprilat prescribing information, Dr. Reddys Laboratories Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5d398da1-020c-ccb1-a775-ce8e0b29d621), label version 2024-06-07; accessed 2026-11-19.) Based on general pharmacology, enalaprilat is the active diacid metabolite of enalapril and inhibits angiotensin-converting enzyme (ACE). This lowers angiotensin II production and is the basis for its blood-pressure-lowering effect in hypertension and heart failure.

A possible link to glaucoma is that ACE inhibition could reduce local ocular renin-angiotensin system activity. This might influence aqueous humor dynamics and intraocular pressure, or ocular blood flow and optic nerve perfusion. These ideas are hypotheses and have not been tested for this drug in primary hereditary glaucoma.

There are also significant reasons for caution. Primary hereditary glaucoma (for example, congenital or juvenile forms linked to genes such as MYOC or CYP1B1) is largely driven by developmental or structural defects in the outflow pathway. ACE inhibition is therefore unlikely to address the underlying cause. In addition, enalaprilat is given only intravenously, which makes chronic ocular use impractical without a new formulation or route. The connection is speculative and based only on the model score.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02388499 | ENALAPRILAT INJECTION USP | ENALAPRILAT | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-enalaprilat-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for ENALAPRILAT INJECTION USP (DIN 02388499), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Enalaprilat Injection USP is indicated for:
> • Treatment of hypertension when oral therapy is not practical.

Source: [ENALAPRILAT INJECTION USP — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00071618.PDF), section 1 INDICATIONS; DIN 02388499; product monograph date 2023-07-10; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-enalaprilat-1 -->

<!-- review:begin ca-lsmpcfr-20261225-enalaprilat-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for ENALAPRILAT INJECTION USP (DIN 02388499), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> L’emploi d’Énalaprilat pour injection USP est indiqué pour :
> • Le traitement de l’hypertension lorsqu’une thérapie orale ne s’avère pas pratique.

Source: [ENALAPRILAT INJECTION USP — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00071619.PDF), section 1 INDICATIONS (French product monograph); DIN 02388499; product monograph date 2023-07-10; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-enalaprilat-1 -->

## Safety Considerations

- **Contraindications (knowledge graph, not label text)**: The TxGNN knowledge graph lists contraindication links to angioedema and related conditions: acquired angioedema, renin-angiotensin-aldosterone system-blocker-induced angioedema, non-histaminic angioedema, hereditary angioedema, and hereditary angioedema with C1 inhibitor deficiency.
- **Drug Interactions**: The interaction query found no drug-drug interactions. The only entry is its pharmacological target, angiotensin-converting enzyme (ACE), which is the intended mechanism of the drug rather than a drug-drug interaction.

Please refer to the package insert for the full set of warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no supporting clinical trials or publications (evidence level L5), and the proposed mechanism is speculative. Glaucoma of this type is mainly structural and developmental, and enalaprilat is available only as an intravenous injection, which is not suited to chronic ocular use. The knowledge graph also flags angioedema-related contraindications.

**To proceed, the following is needed:**
- Mechanism of action data (MOA) and a clearer mechanistic link to primary hereditary glaucoma
- Preclinical or literature evidence that ACE inhibition affects intraocular pressure or optic nerve outcomes in this condition
- Package insert warnings and contraindications from Health Canada for safety screening
- A feasible route or formulation (for example, topical ocular) and a route compatibility assessment
- Assessment of safety in patients with a history of angioedema, including hereditary forms

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: enalaprilat prescribing information, Dr. Reddys Laboratories Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5d398da1-020c-ccb1-a775-ce8e0b29d621) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for ENALAPRILAT INJECTION USP added as a quotation | Added a sourced section | [ENALAPRILAT INJECTION USP — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00071618.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for ENALAPRILAT INJECTION USP added as a quotation | Added a sourced section | [ENALAPRILAT INJECTION USP — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00071619.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

