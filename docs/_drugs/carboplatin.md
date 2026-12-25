---
layout: default
title: Carboplatin
parent: Model Prediction Only (L5)
nav_order: 159
evidence_level: L5
indication_count: 9
monitor_inn: "CARBOPLATIN"
predicted_indications: ["rectum mucinous adenocarcinoma", "colon mucinous adenocarcinoma", "adult germ cell tumor", "cervical mucinous adenocarcinoma", "gallbladder mucinous adenocarcinoma", "endometrial mucinous adenocarcinoma", "endometrial mixed adenocarcinoma", "villoglandular endometrial endometrioid adenocarcinoma", "extrahepatic bile duct mucinous adenocarcinoma"]
last_modified_at: 2026-11-24
description: "Carboplatin: predicted new indication rectum mucinous adenocarcinoma (evidence level L5). In Canada: 3 DINs (3 marketed)"
---

# Carboplatin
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

## Carboplatin: platinum-based cytotoxic chemotherapy → rectum mucinous adenocarcinoma
{: .text-alpha }

## One-Sentence Summary

Carboplatin is a platinum-based chemotherapy that is currently marketed in Canada.
The TxGNN model predicts it may be useful for **rectum mucinous adenocarcinoma**.
At present there are **no clinical trials** and **no publications** that directly study this disease with carboplatin, so the prediction is supported by the model score alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | rectum mucinous adenocarcinoma |
| TxGNN Prediction Score | 0.9928 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 3 of 3) |
| Number of DINs | 3 (marketed: 3) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for carboplatin: "Carboplatin is a platinum-based drug that binds to DNA and forms DNA cross-links. These crosslinks inhibit DNA replication and transcription and trigger cytotoxic processes that lead to cell death." ([DailyMed: Kyxata (carboplatin) prescribing information, AVYXA Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f91c48da-68d1-4aa7-89b8-d84a3e8b629b), label version 2026-11-09; accessed 2026-11-19.) Carboplatin belongs to the platinum class of cytotoxic drugs, which damage tumour cell DNA and block cell division. This is a general class property and has not been verified for this disease.

The prediction most likely reflects a shared mucinous adenocarcinoma histology with a tumour type where the drug is already used. This is a pattern-based inference by the model, not clinical evidence. No study has tested whether carboplatin works in rectal mucinous adenocarcinoma, a subtype often considered less chemosensitive. The prediction should therefore be treated as a hypothesis only.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

<!-- review:begin ca-lsmpc-20261225-carboplatin-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for CARBOPLATIN INJECTION (DIN 02125439), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> CARBOPLATIN INJECTION is indicated for the treatment of advanced ovarian carcinoma of epithelial origin in:
> a) first line therapy
> b) second line therapy, after other treatments have failed.

Source: [CARBOPLATIN INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00022596.PDF), section 1 INDICATIONS; DIN 02125439; product monograph date 2013-11-05; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-carboplatin-1 -->

<!-- review:begin ca-lsmpcfr-20261225-carboplatin-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for CARBOPLATIN INJECTION BP (DIN 02126680), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Carboplatine injectable BP est indiqué pour le traitement du cancer ovarien d’origine épithéliale, en première intention, et en seconde intention après l’échec d’autres traitements.

Source: [CARBOPLATIN INJECTION BP — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00072374.PDF), section 1 INDICATIONS (French product monograph); DIN 02126680; product monograph date 2023-08-23; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-carboplatin-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Conventional cytotoxic (platinum class) |
| Myelosuppression Risk | High (thrombocytopenia, neutropenia and anaemia are dose-limiting) |
| Emetogenicity Classification | Moderate, rising with higher doses |
| Monitoring Items | CBC with differential and platelets, renal and liver function, electrolytes, hearing and neurological status |
| Handling Protection | Must follow cytotoxic drug handling regulations |

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02125439 | CARBOPLATIN INJECTION | CARBOPLATIN | Marketed |
| 02126680 | CARBOPLATIN INJECTION BP | CARBOPLATIN | Marketed |
| 02320371 | CARBOPLATIN INJECTION BP | CARBOPLATIN | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

## Safety Considerations

- **Drug Interactions**: Most of the interactions listed in the compiled data are rated Moderate. Examples:
  - Aminoglycoside antibiotics (kanamycin, neomycin, streptomycin) and vancomycin
  - Proton pump inhibitors (omeprazole, esomeprazole, lansoprazole, pantoprazole, rabeprazole, dexlansoprazole)
  - Metronidazole and tinidazole
  - Statins (rosuvastatin, simvastatin)
  - Levofloxacin is rated Minor.

  The query returned 100 interactions in total. Only part of the list is shown here.

For warnings and contraindications, please refer to the package insert.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a model score of 0.9928. There are no clinical trials or publications for this disease, so the evidence level is L5. There is also no basis yet to judge benefit against the known toxicity of carboplatin.

**To proceed, the following is needed:**
- Published or registered clinical evidence of carboplatin activity in rectal mucinous adenocarcinoma
- Package insert warnings and contraindications from Health Canada
- Mechanism-of-action data from DrugBank
- A comparison with the current standard of care for this disease

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data for carboplatin are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Kyxata (carboplatin) prescribing information, AVYXA Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f91c48da-68d1-4aa7-89b8-d84a3e8b629b) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for CARBOPLATIN INJECTION added as a quotation | Added a sourced section | [CARBOPLATIN INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00022596.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for CARBOPLATIN INJECTION BP added as a quotation | Added a sourced section | [CARBOPLATIN INJECTION BP — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00072374.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

