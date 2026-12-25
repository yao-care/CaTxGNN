---
layout: default
title: Benralizumab
parent: Model Prediction Only (L5)
nav_order: 101
evidence_level: L5
indication_count: 5
monitor_inn: "Benralizumab"
predicted_indications: ["thrombocytopenia due to immune destruction", "dermatitis", "acne keloid", "neonatal dermatomyositis", "amyopathic dermatomyositis"]
last_modified_at: 2026-11-24
description: "Benralizumab: predicted new indication Thrombocytopenia due to immune destruction (evidence level L5). In Canada: 2 DINs (2 marketed)"
---

# Benralizumab
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **5** 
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

## Benralizumab: Anti-IL-5 receptor α monoclonal antibody → Thrombocytopenia due to immune destruction
{: .text-alpha }

## One-Sentence Summary

Benralizumab is an anti-IL-5 receptor alpha antibody that depletes eosinophils and basophils. The TxGNN model predicts it may be effective for **thrombocytopenia due to immune destruction**, but this is a computational prediction only: **0 clinical trials** and **0 publications** currently support it directly.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Thrombocytopenia due to immune destruction |
| TxGNN Prediction Score | 0.9934 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for benralizumab: "Benralizumab is a humanized afucosylated, monoclonal antibody (IgG1, kappa) that directly binds to the alpha subunit of the human interleukin-5 receptor (IL-5Rα) with a dissociation constant of 11 pM. The IL-5 receptor is expressed on the surface of eosinophils and basophils." ([DailyMed: Fasenra (benralizumab) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=da6aca1a-19ed-44a4-abb7-696c7d58b784), label version 2026-05-13; accessed 2026-11-19.) From what is known, benralizumab targets the IL-5 receptor alpha subunit (IL5RA) and depletes eosinophils and basophils through antibody-dependent cell-mediated cytotoxicity (ADCC).

The link to immune thrombocytopenia is speculative. Eosinophil-driven inflammation is not an established driver of platelet destruction, which is mainly mediated by autoantibodies and related immune mechanisms. The high score reflects a model-based association rather than a demonstrated biological or clinical rationale.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02473232 | FASENRA | BENRALIZUMAB | Marketed |
| 02496135 | FASENRA PEN | BENRALIZUMAB | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-benralizumab-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for FASENRA (DIN 02473232), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Asthma
> FASENRA (benralizumab) is indicated as an add-on maintenance treatment of adult patients with severe eosinophilic asthma.

Source: [FASENRA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085641.PDF), section 1 INDICATIONS; DIN 02473232; product monograph date 2026-08-05; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-benralizumab-1 -->

<!-- review:begin ca-lsmpcfr-20261225-benralizumab-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for FASENRA (DIN 02473232), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Asthme
> FASENRA (benralizumab) est indiqué en traitement d’entretien d’appoint chez les patients adultes atteints d’asthme éosinophilique sévère.

Source: [FASENRA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085883.PDF), section 1 INDICATIONS (French product monograph); DIN 02473232; product monograph date 2026-08-05; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-benralizumab-1 -->

## Safety Considerations

- **Drug Interactions**: The only interaction record is a pharmacology entry for the drug's own target, the interleukin-5 receptor alpha subunit. It is not a drug–drug interaction.

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a high model score but no supporting clinical trials or publications for this disease, and the mechanistic link is weak. The evidence level is L5.

**To proceed, the following is needed:**
- Mechanistic or preclinical evidence that IL-5Rα–directed eosinophil/basophil depletion affects platelet destruction
- Case series or observational data on benralizumab in immune thrombocytopenia
- Package insert warnings and contraindications from Health Canada
- Detailed mechanism-of-action data

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Fasenra (benralizumab) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=da6aca1a-19ed-44a4-abb7-696c7d58b784) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for FASENRA added as a quotation | Added a sourced section | [FASENRA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085641.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for FASENRA added as a quotation | Added a sourced section | [FASENRA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085883.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

