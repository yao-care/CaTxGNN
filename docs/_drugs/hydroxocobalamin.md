---
layout: default
title: Hydroxocobalamin
parent: Model Prediction Only (L5)
nav_order: 459
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Hydroxocobalamin: predicted new indication Esophageal varices without bleeding (a second prediction… (evidence level L5). Approved use: Vitamin B12 deficiency, cyanide poisoning, pernicious anemia"
monitor_inn: "HYDROXOCOBALAMIN"
predicted_indications: ["esophageal varices without bleeding", "esophageal varices with bleeding"]
---

# Hydroxocobalamin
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

## Hydroxocobalamin: From Vitamin B12 Deficiency and Cyanide Poisoning to Esophageal Varices Without Bleeding
{: .text-alpha }

## One-Sentence Summary

Hydroxocobalamin is a form of vitamin B12, originally used to treat vitamin B12 deficiency, pernicious anemia and cyanide poisoning.
The TxGNN model predicts it may be useful for **esophageal varices (with and without bleeding)**,
but **no clinical trials and no publications** currently support this direction, so it is a model prediction only.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Vitamin B12 deficiency, cyanide poisoning, pernicious anemia (the Canadian licence record contains no indication text) |
| Predicted New Indication | Esophageal varices without bleeding (a second prediction, esophageal varices with bleeding, has the same score) |
| TxGNN Prediction Score | 0.9923 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for hydroxocobalamin: "Cyanide is an extremely toxic poison. In the absence of rapid and adequate treatment, exposure to a high dose of cyanide can result in death within minutes due to the inhibition of cytochrome oxidase resulting in arrest of cellular respiration. […] Each hydroxocobalamin molecule can bind one cyanide ion by substituting it for the hydroxo ligand linked to the trivalent cobalt ion, to form cyanocobalamin, which is then excreted in the urine." ([DailyMed: Cyanokit (hydroxocobalamin) prescribing information, BTG INTERNATIONAL INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d56fcc8d-bd64-46ab-b0c0-2124bd745a6b), label version 2023-04-27; accessed 2026-11-19.) Based on known information, hydroxocobalamin is a vitamin B12 form. Its efficacy in B12 deficiency and cyanide poisoning (by binding cyanide) is established. However, no established mechanistic link to esophageal varices has been identified.

One speculative hypothesis is that hydroxocobalamin scavenges nitric oxide (NO), which could theoretically reduce splanchnic vasodilation and portal hypertension, the underlying driver of varices. **No evidence in the data compiled for this report supports this idea.** The same NO-scavenging effect could also raise systemic blood pressure, which would need a separate safety evaluation.

The two predictions share an identical score (0.9923). This suggests the model is scoring a disease cluster rather than a mechanism specific to bleeding. Acute variceal bleeding is life-threatening and already has well-established standard care (vasoactive agents such as terlipressin or octreotide, endoscopic band ligation, antibiotic prophylaxis). Any repurposed agent would need strong evidence to be considered.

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
| 02375370 | CYANOKIT | HYDROXOCOBALAMIN | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-hydroxocobalamin-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for CYANOKIT (DIN 02375370), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Cyanokit contains hydroxocobalamin, an antidote indicated for the treatment of known or suspected cyanide poisoning.
> Cyanokit is to be administered together with appropriate decontamination and supportive measures.

Source: [CYANOKIT — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00043786.PDF), section 1 INDICATIONS; DIN 02375370; product monograph date 2018-02-01; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-hydroxocobalamin-1 -->

<!-- review:begin ca-lsmpcfr-20261225-hydroxocobalamin-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for CYANOKIT (DIN 02375370), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Cyanokit contient de l’hydroxocobalamine, un antidote indiqué pour le traitement d’une intoxication connu ou soupçonné au cyanure.
> Cyanokit doit être administré en association aux mesures de décontamination et de soins appropriées.

Source: [CYANOKIT — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00044340.PDF), section 1 INDICATIONS (French product monograph); DIN 02375370; product monograph date 2018-02-01; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-hydroxocobalamin-1 -->

## Safety Considerations

- **Knowledge-graph contraindication signal**: The TxGNN knowledge graph links hydroxocobalamin to hypertensive disorder and hypertension as contraindications. This comes from graph edges, not label text. It is relevant because patients with portal hypertension are hemodynamically sensitive, and a blood pressure rise would be a concern.
- **Drug Interactions**: 32 potential interactions were identified. Most are of unknown severity. The following are rated **Moderate**:
  - Arsenic trioxide
  - Chloramphenicol
  - Iodide I-131
  - Iodide I-123

  Other listed drugs, all of unknown severity, include omeprazole, lansoprazole, simvastatin, loperamide, prednisolone, ranitidine, acetylsalicylic acid, budesonide, folic acid, valsartan, ramipril, lorazepam, citalopram, acetaminophen, mirtazapine and levothyroxine.

Please refer to the package insert for warnings and contraindications from the label.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a TxGNN model (deep learning) score alone (Evidence Level L5). There are no clinical trials, no publications, and no established mechanistic link. The possible blood pressure effect adds a safety concern in this patient population, and effective standard treatments already exist.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Mechanism of action data for hydroxocobalamin (for example, from DrugBank)
- Preclinical or mechanistic evidence for NO scavenging and portal pressure effects
- Literature and trial searches targeting portal hypertension and variceal disease
- Separate evaluation of blood pressure risk in patients with portal hypertension
- Review of the severity of the "Unknown" and Moderate interactions

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Cyanokit (hydroxocobalamin) prescribing information, BTG INTERNATIONAL INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d56fcc8d-bd64-46ab-b0c0-2124bd745a6b) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for CYANOKIT added as a quotation | Added a sourced section | [CYANOKIT — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00043786.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for CYANOKIT added as a quotation | Added a sourced section | [CYANOKIT — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00044340.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

