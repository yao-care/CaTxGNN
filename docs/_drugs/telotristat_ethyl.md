---
layout: default
title: Telotristat Ethyl
parent: Model Prediction Only (L5)
nav_order: 886
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Telotristat Ethyl: predicted new indication Cauda equina syndrome (evidence level L5). Approved use: Diarrheal disease"
monitor_inn: "Telotristat ethyl"
predicted_indications: ["cauda equina syndrome", "obsolete neurogenic bladder (disease)"]
---

# Telotristat Ethyl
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

## Telotristat ethyl: From Diarrheal Disease to Cauda Equina Syndrome
{: .text-alpha }

## One-Sentence Summary

Telotristat ethyl was originally used to treat diarrheal disease. The TxGNN model predicts it may be effective for **cauda equina syndrome**, but **no clinical trials and no publications** currently support this direction. The prediction is a computational signal only.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Diarrheal disease (the Canadian licence has no indication text on file) |
| Predicted New Indication | Cauda equina syndrome |
| TxGNN Prediction Score | 0.9938 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for telotristat ethyl: "Telotristat, the active metabolite of telotristat ethyl, is an inhibitor of tryptophan hydroxylase, which mediates the rate limiting step in serotonin biosynthesis. The in vitro inhibitory potency of telotristat towards tryptophan hydroxylase is 29 times higher than that of telotristat ethyl." ([DailyMed: Xermelo (telotristat ethyl) prescribing information, TerSera Therapeutics LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a4ac9d62-887c-4c8f-b04d-a5f31cec7c86), label version 2026-08-06; accessed 2026-11-19.) Based on general pharmacological knowledge, telotristat ethyl inhibits tryptophan hydroxylase (TPH), the enzyme that makes serotonin, and so lowers serotonin produced outside the brain. This is the likely basis for its effect on diarrhoea caused by excess serotonin.

Cauda equina syndrome is a compressive neurological condition, in which the bundle of nerve roots at the base of the spinal cord is squeezed. No established link exists between lowering peripheral serotonin and this condition. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

The other top predictions are equally weakly supported (all L5, all Hold). The second-ranked term, "obsolete neurogenic bladder", is flagged as obsolete, which points to a mapping problem and lowers confidence further.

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
| 02481553 | XERMELO | TELOTRISTAT ETHYL (TELOTRISTAT ETIPRATE) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-telotristat_ethyl-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for XERMELO (DIN 02481553), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> XERMELO (telotristat ethyl) is indicated for the treatment of refractory carcinoid syndrome diarrhea, in combination with somatostatin analogue (SSA) therapy, in patients inadequately controlled by SSA therapy alone.

Source: [XERMELO — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00069126.PDF), section 1 INDICATIONS; DIN 02481553; product monograph date 2023-01-11; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-telotristat_ethyl-1 -->

<!-- review:begin ca-lsmpcfr-20261225-telotristat_ethyl-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for XERMELO (DIN 02481553), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> XERMELO (télotristat éthyl) est indiqué pour le traitement de la diarrhée réfractaire associée au syndrome carcinoïde, en association avec un analogue de la somatostatine, chez les patients qui n’obtiennent pas une maîtrise adéquate avec un analogue de la somatostatine utilisé seul.

Source: [XERMELO — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00069127.PDF), section 1 INDICATIONS (French product monograph); DIN 02481553; product monograph date 2023-01-11; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-telotristat_ethyl-1 -->

## Cytotoxicity

Telotristat ethyl is not an antineoplastic drug. It is a serotonin synthesis inhibitor, so this section does not apply.

---

## Safety Considerations

- **Drug Interactions**: 100 interactions were found in the interaction database. The 20 shown in the data are all rated Moderate. They include:
  - Corticosteroids: hydrocortisone, prednisone, dexamethasone, betamethasone, triamcinolone
  - Antiemetics: aprepitant, rolapitant, ondansetron, granisetron
  - Antibiotics: clarithromycin
  - Antidiabetics: saxagliptin, linagliptin, repaglinide
  - Others: bupropion, simvastatin, cisapride, eliglustat, naldemedine, naloxegol, nitisinone

Warnings and contraindications from the Canadian product label were not available. Please refer to the package insert for these.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a model score, with no trials, no publications and no mechanistic link to cauda equina syndrome. The label safety data needed for screening is also missing.

**To proceed, the following is needed:**
- The Health Canada package insert (warnings and contraindications), which blocks safety screening
- Confirmed mechanism of action data from DrugBank
- A literature and trial search that shows a plausible biological link to cauda equina syndrome
- Review of whether other predictions with better-grounded mechanisms (for example, those involving autonomic regulation) merit evaluation instead

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Xermelo (telotristat ethyl) prescribing information, TerSera Therapeutics LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a4ac9d62-887c-4c8f-b04d-a5f31cec7c86) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for XERMELO added as a quotation | Added a sourced section | [XERMELO — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00069126.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for XERMELO added as a quotation | Added a sourced section | [XERMELO — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00069127.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

