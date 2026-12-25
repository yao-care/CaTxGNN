---
layout: default
title: Calaspargase Pegol
parent: Model Prediction Only (L5)
nav_order: 146
evidence_level: L5
indication_count: 4
monitor_inn: "Calaspargase pegol"
predicted_indications: ["insomnia (disease)", "factor 5 excess with spontaneous thrombosis", "heparin cofactor 2 deficiency", "antithrombin deficiency type 2"]
last_modified_at: 2026-11-24
description: "Calaspargase Pegol: predicted new indication insomnia (evidence level L5). In Canada: 1 DIN (1 marketed)"
---

# Calaspargase Pegol
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **4** 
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

## Calaspargase pegol: PEGylated asparaginase (asparagine-depleting enzyme) → insomnia
{: .text-alpha }

## One-Sentence Summary

Calaspargase pegol is a PEGylated asparaginase that depletes circulating asparagine.
The TxGNN model predicts it may be effective for **insomnia**, but there are currently **0 clinical trials** and **0 publications** supporting this direction.
The prediction is a model output only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | insomnia |
| TxGNN Prediction Score | 0.9980 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for calaspargase pegol: "L-asparaginase is an enzyme that catalyzes the conversion of the amino acid L-asparagine into aspartic acid and ammonia. The pharmacological effect of ASPARLAS is thought to be based on the killing of leukemic cells due to depletion of plasma asparagine." ([DailyMed: Asparlas (calaspargase pegol) prescribing information, Servier Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6585bd0d-bd78-4341-9e87-0f7664821f05), label version 2024-10-08; accessed 2026-11-19.) Calaspargase pegol is a PEGylated form of asparaginase. Asparaginase products break down circulating asparagine, which starves cells that depend on it.

No plausible mechanistic link to insomnia was identified. Insomnia is better understood as a non-specific central nervous system effect seen in the context of chemotherapy regimens, not as a therapeutic target for this drug. The high score of 0.9980 is a model-based output and is not supported by any trial or publication, so it should not be read as evidence of benefit.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02542943 | ASPARLAS | CALASPARGASE PEGOL | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-calaspargase_pegol-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for ASPARLAS (DIN 02542943), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> ASPARLAS ® (calaspargase pegol for injection) is indicated as:
> • A component of a multi-agent chemotherapeutic regimen for the treatment of acute lymphoblastic leukaemia (ALL) in pediatric and young adult patients age 1 to 21 years.

Source: [ASPARLAS — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00075980.PDF), section 1 INDICATIONS; DIN 02542943; product monograph date 2024-03-08; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-calaspargase_pegol-1 -->

<!-- review:begin ca-lsmpcfr-20261225-calaspargase_pegol-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for ASPARLAS (DIN 02542943), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> ASPARLAS® (calaspargase pégol pour injection) est indiqué :
> • comme élément d’un schéma de polychimiothérapie pour le traitement de la leucémie aiguë lymphoblastique (LAL) chez les enfants et les jeunes adultes âgés de 1 à 21 ans.

Source: [ASPARLAS — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00073542.PDF), section 1 INDICATIONS (French product monograph); DIN 02542943; product monograph date 2024-03-08; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-calaspargase_pegol-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Enzyme-based antineoplastic (asparagine-depleting agent), not a conventional DNA-damaging cytotoxic |
| Myelosuppression Risk | Please refer to the package insert warnings and precautions |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Please refer to the package insert warnings and precautions. Asparaginase products are associated with lower synthesis of antithrombin, fibrinogen and other coagulation proteins, so coagulation parameters and liver function are relevant to monitor. |
| Handling Protection | Please refer to the package insert warnings and precautions |

## Safety Considerations

- **Drug Interactions**: 100 interactions were recorded. The ones listed here are all rated Moderate: acarbose, doxycycline, hydrocortisone, albiglutide, alogliptin, metformin, pioglitazone, bupropion, triamcinolone, acetylsalicylic acid, dexamethasone, betamethasone, budesonide, acetohexamide, canagliflozin, chenodeoxycholic acid, chlorpropamide, clarithromycin, clotrimazole and dapagliflozin.
- **Coagulation concern**: Asparaginase products are associated with a higher thrombosis risk because of reduced synthesis of coagulation proteins. This is relevant to the other lower-ranked predictions, which involve coagulation disorders.

Please also refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The insomnia prediction rests only on a model score, with no clinical trials, no literature and no plausible mechanistic link. Evidence level is L5.

**To proceed, the following is needed:**
- Any study that directly examines calaspargase pegol in insomnia
- Detailed mechanism of action data
- Package insert warnings and contraindications from Health Canada
- A clear rationale for why a drug for leukemia would treat a sleep disorder, since none is currently apparent

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Asparlas (calaspargase pegol) prescribing information, Servier Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6585bd0d-bd78-4341-9e87-0f7664821f05) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for ASPARLAS added as a quotation | Added a sourced section | [ASPARLAS — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00075980.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for ASPARLAS added as a quotation | Added a sourced section | [ASPARLAS — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00073542.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

