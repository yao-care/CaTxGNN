---
layout: default
title: Phentolamine
parent: Model Prediction Only (L5)
nav_order: 730
drugbank_id: DB00692
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "Phentolamine"
predicted_indications: ["visceral calciphylaxis", "venous thoracic outlet syndrome", "arterial thoracic outlet syndrome", "neurogenic thoracic outlet syndrome", "blue toe syndrome", "angiodysplasia of stomach", "hemangioendothelioma", "atheroembolism of kidney", "idiopathic spontaneous coronary artery dissection"]
description: "Phentolamine: predicted new indication Visceral calciphylaxis (evidence level L5). In Canada: 2 DINs (2 marketed)"
---

# Phentolamine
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

## Phentolamine: Visceral calciphylaxis
{: .text-alpha }

## One-Sentence Summary

Phentolamine is an alpha-adrenergic blocker originally used for pheochromocytoma-related hypertensive crises and peripheral vascular disease.
The TxGNN model predicts it may be effective for **visceral calciphylaxis**, but there are currently **no clinical trials** and **no publications** supporting this specific prediction.
The evidence is model prediction only.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Visceral calciphylaxis |
| TxGNN Prediction Score | 1.0000 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for phentolamine: "Phentolamine Mesylate for Injection, USP produces an alpha-adrenergic block of relatively short duration. It also has direct, but less marked, positive inotropic and chronotropic effects on cardiac muscle and vasodilator effects on vascular smooth muscle." ([DailyMed: phentolamine mesylate prescribing information, Precision Dose Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e146c7ee-d2fa-433c-8768-0945e4ff0990), label version 2024-08-19; accessed 2026-11-19.) Based on known pharmacology, phentolamine is a non-selective alpha-adrenergic antagonist that causes vasodilation. Its efficacy in pheochromocytoma-related hypertensive crises and in peripheral vascular disease is well established.

Visceral calciphylaxis (calcific uremic arteriolopathy) involves microvascular occlusion and ischaemia. This gives a theoretical link to a vasodilator. However, the disease is driven mainly by mineral metabolism disturbance, vascular calcification and thrombosis, so alpha-blockade is not a recognised mechanism for treating it. The high model score is not matched by any trial or publication, and the prediction should be treated as a hypothesis only.

---

## Clinical Trial Evidence

Currently no related clinical trials registered for visceral calciphylaxis.

The following trials were returned, none of which tests phentolamine as a treatment for the predicted calciphylaxis indication. They are shown only as background:

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT06286059](https://clinicaltrials.gov/study/NCT06286059) | Phase 2/3 | Unknown | 60 | Phentolamine to prevent contrast-associated acute kidney injury after complex PCI in high-risk patients |
| [NCT05997732](https://clinicaltrials.gov/study/NCT05997732) | Phase 4 | Recruiting | 30 | Sex differences in sympathetic neurovascular transduction and adrenergic receptor role |
| [NCT05219799](https://clinicaltrials.gov/study/NCT05219799) | Early Phase 1 | Recruiting | 72 | Sex differences in hypoxic vasodilation and the impact of obesity |
| [NCT05525416](https://clinicaltrials.gov/study/NCT05525416) | NA | Completed | 17 | Sex differences in sympathetic vascular reactivity at high altitude |

The large stroke blood-pressure trials matched to this term (NCT01422616, NCT00716079, NCT00226096) do not appear to test phentolamine and are not counted as evidence.

---

## Literature Evidence

Currently no related literature available for visceral calciphylaxis.

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02243737 | PHENTOLAMINE MESYLATE INJECTION SANDOZ STANDARD | PHENTOLAMINE MESYLATE | Marketed |
| 02421666 | ORAVERSE | PHENTOLAMINE MESYLATE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-phentolamine-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for ORAVERSE (DIN 02421666), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Adults: OraVerse (phentolamine mesylate) is indicated for reversal of soft-tissue anesthesia resulting from an intraoral submucosal injection of a local anesthetic containing a vasoconstrictor, following a non-invasive routine dental procedure.
> Pediatrics (6 to 18 years of age): OraVerse is indicated for reversal of soft-tissue anesthesia resulting from an intraoral submucosal injection of a local anesthetic containing a vasoconstrictor, following a non-invasive routine dental procedure.

Source: [ORAVERSE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00024114.PDF), section 1 INDICATIONS; DIN 02421666; product monograph date 2014-02-24; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-phentolamine-1 -->

## Safety Considerations

- **Disease contraindications (from the knowledge graph, not label text)**: liver disease, gallbladder disease, hypotensive disorders, coronary artery disease, myocardial infarction, coronary thrombosis, haemoglobinopathy, sudden cardiac arrest, heart conduction disease, glaucoma, atrioventricular block.
- **Drug Interactions**: 100 interactions were identified. Moderate-level interactions include bupropion, morphine, dronabinol and the SGLT2 inhibitors (canagliflozin, dapagliflozin, empagliflozin, ertugliflozin). Minor-level interactions include many insulin products (human, aspart, degludec, detemir, glargine, glulisine, lispro and others).

Please refer to the package insert for the official warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
- The prediction score is very high, but there are no trials or publications for visceral calciphylaxis, and the proposed mechanism (alpha-blockade) does not address the main drivers of the disease. The evidence is L5, model prediction only.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications, which are required for safety screening
- Detailed mechanism of action data
- Preclinical or case-level evidence of phentolamine in calcific uremic arteriolopathy
- An assessment of hypotension risk in patients with renal failure
- Confirmation of the approved indications and dosage forms for the two Canadian DINs

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: phentolamine mesylate prescribing information, Precision Dose Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e146c7ee-d2fa-433c-8768-0945e4ff0990) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for ORAVERSE added as a quotation | Added a sourced section | [ORAVERSE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00024114.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

