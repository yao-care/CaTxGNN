---
layout: default
title: Cladribine
parent: Model Prediction Only (L5)
nav_order: 201
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-25
description: "Cladribine: predicted new indication Parameningeal embryonal rhabdomyosarcoma (evidence level L5). Approved use: Hairy cell leukemia"
monitor_inn: "CLADRIBINE"
predicted_indications: ["parameningeal embryonal rhabdomyosarcoma", "botryoid-type embryonal rhabdomyosarcoma of the vagina", "embryonal extrahepatic bile duct rhabdomyosarcoma", "prostate embryonal rhabdomyosarcoma", "extrahepatic bile duct rhabdomyosarcoma", "rhabdomyosarcoma (disease)", "liver sarcoma"]
---

# Cladribine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **7** 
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

## Cladribine: From Hairy Cell Leukemia to Parameningeal Embryonal Rhabdomyosarcoma
{: .text-alpha }

## One-Sentence Summary

Cladribine is a purine nucleoside analog originally used for hairy cell leukemia, hairy cell leukemia variant, and relapsing-remitting multiple sclerosis.
The TxGNN model predicts it may be effective for **parameningeal embryonal rhabdomyosarcoma**,
but **no clinical trials and no directly relevant publications** currently support this prediction, so it rests on the model score alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Hairy cell leukemia; hairy cell leukemia variant; relapsing-remitting multiple sclerosis (the Canadian license records provide no indication text) |
| Predicted New Indication | Parameningeal embryonal rhabdomyosarcoma |
| TxGNN Prediction Score | 0.9977 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 5 of 5) |
| Number of DINs | 5 (marketed: 5) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for cladribine: "The mechanism by which cladribine exerts its therapeutic effects in patients with multiple sclerosis has not been fully elucidated but is thought to involve cytotoxic effects on B and T lymphocytes through impairment of DNA synthesis, resulting in depletion of lymphocytes." ([DailyMed: Mavenclad (cladribine) prescribing information, EMD Serono, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9c75e30a-a410-40f1-b653-04d532bd9144), label version 2026-05-27; accessed 2026-11-19.) Based on general knowledge, cladribine is a purine nucleoside analog. It is activated by deoxycytidine kinase (dCK), causing DNA strand breaks and apoptosis, mainly in lymphocytes and monocytes. This explains its established use in lymphoid malignancies and its role in multiple sclerosis.

The link to the predicted indication is weak. Rhabdomyosarcoma is a solid mesenchymal tumor, not a lymphoid cancer, and no cladribine-specific mechanism has been established for it. The six highest-ranked predictions are all rhabdomyosarcoma-related (embryonal subtypes at the vagina, bile duct, and prostate, plus the parent disease). Their TxGNN model (deep learning) scores (0.9974–0.9977) may reflect similarities the model learned between related diseases, not biological evidence, so they should not be read as independent confirmations. Before any clinical consideration, preclinical validation would be needed, such as in vitro sensitivity and dCK expression in rhabdomyosarcoma cells.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

No literature directly supports the lead prediction. The only publication retrieved was for a lower-ranked prediction (liver sarcoma) and is not direct evidence for it:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [15241520](https://pubmed.ncbi.nlm.nih.gov/15241520/) | 2004 | Case report | Der Hautarzt | Successful cladribine therapy in smoldering systemic mastocytosis, a haematologic neoplasm rather than liver sarcoma |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02319918 | CLADRIBINE INJECTION | CLADRIBINE | Marketed |
| 02470179 | MAVENCLAD | CLADRIBINE | Marketed |
| 02494574 | CLADRIBINE INJECTION | CLADRIBINE | Marketed |
| 02553295 | APO-CLADRIBINE | CLADRIBINE | Marketed |
| 02566443 | AURO-CLADRIBINE | CLADRIBINE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-cladribine-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for CLADRIBINE INJECTION (DIN 02319918), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Cladribine Injection is indicated for:
>  Treatment of patients with Hairy Cell Leukemia.

Source: [CLADRIBINE INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00030832.PDF), section 1 INDICATIONS; DIN 02319918; product monograph date 2015-06-09; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-cladribine-1 -->

<!-- review:begin ca-lsmpcfr-20261225-cladribine-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for CLADRIBINE INJECTION (DIN 02319918), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> La Cladribine injectable est indiquée dans :
> • le traitement de la leucémie à tricholeucocytes.

Source: [CLADRIBINE INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00034126.PDF), section 1 INDICATIONS (French product monograph); DIN 02319918; product monograph date 2015-06-09; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-cladribine-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Conventional cytotoxic (purine nucleoside analog) |
| Myelosuppression Risk | High. The contraindication data list neutropenia, thrombocytopenia, anemia, and agranulocytosis |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Complete blood count with differential, renal function, and neurological assessment (peripheral neuropathy appears among the listed contraindications) |
| Handling Protection | Follow cytotoxic drug handling regulations |

---

## Safety Considerations

- **Contraindications (TxGNN model (deep learning) output, not label text; may reflect similarities the model learned between related diseases, not biological evidence)**: kidney disease, pyoureter, thrombocytopenia, hyperuricemia, neutropenia, agranulocytosis, peripheral nervous system disease, peripheral neuropathy, anemia, and macrocytic anemia.
- **Drug Interactions**: 100 interactions were identified. The main ones include:
  - **Major**: corticosteroids (hydrocortisone, triamcinolone, dexamethasone, betamethasone, budesonide, prednisolone, prednisone), deferiprone, and radiopharmaceuticals and radioimmunotherapy agents (ibritumomab tiuxetan, iobenguane I-131, tositumomab, samarium-153 lexidronam, strontium-89 chloride).
  - **Moderate**: palifermin, dipyridamole, cilostazol, and eltrombopag.

Official label warnings were not available, so please refer to the Health Canada package insert for complete safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by a model score, with 0 clinical trials and no directly relevant literature. There is also no plausible mechanistic basis for a lymphoid-selective nucleoside analog in a solid tumour. The cluster of correlated rhabdomyosarcoma predictions adds no independent support, and the known myelosuppression risk raises the bar for further investigation.

**To proceed, the following is needed:**
- Preclinical validation, such as cladribine sensitivity and dCK expression in rhabdomyosarcoma cell lines or models
- Detailed mechanism of action data
- Health Canada package insert warnings and contraindications, and the approved indication text for each DIN
- A literature search focused on cladribine in paediatric solid tumours and rhabdomyosarcoma
- A benefit-risk assessment that accounts for myelosuppression and the major drug interactions

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Mavenclad (cladribine) prescribing information, EMD Serono, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9c75e30a-a410-40f1-b653-04d532bd9144) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for CLADRIBINE INJECTION added as a quotation | Added a sourced section | [CLADRIBINE INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00030832.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for CLADRIBINE INJECTION added as a quotation | Added a sourced section | [CLADRIBINE INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00034126.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

