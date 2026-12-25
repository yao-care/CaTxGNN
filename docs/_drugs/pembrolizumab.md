---
layout: default
title: Pembrolizumab
parent: Model Prediction Only (L5)
nav_order: 717
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-25
description: "Pembrolizumab: predicted new indication Fibromatosis, gingival (evidence level L5). Approved use: Non-small cell lung cancer, lung cancer, metastatic melanoma"
monitor_inn: "Pembrolizumab"
predicted_indications: ["fibromatosis, gingival", "inclusion body myopathy with early-onset Paget disease with or without frontotemporal dementia", "hamartoma of lung", "fibroma of lung", "lung benign neoplasm", "ovarioleukodystrophy", "pulmonary sulcus neoplasm", "lung germ cell tumor", "Leukomelanoderma-infantilism-intellectual disability-hypodontia-hypotrichosis syndrome"]
---

# Pembrolizumab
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

## Pembrolizumab: From Non-Small Cell Lung Cancer and Metastatic Melanoma to Fibromatosis, Gingival
{: .text-alpha }

## One-Sentence Summary

Pembrolizumab is a PD-1 immune checkpoint inhibitor, originally used to treat non-small cell lung cancer, lung cancer and metastatic melanoma.
The TxGNN model predicts it may be effective for **gingival fibromatosis**, but **no clinical trials and no publications** were found for this indication, so the prediction rests on the model alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Non-small cell lung cancer, lung cancer, metastatic melanoma (the Canadian licence record contains no indication text) |
| Predicted New Indication | Fibromatosis, gingival |
| TxGNN Prediction Score | 0.9940 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for pembrolizumab: "Binding of the PD-1 ligands, PD-L1 and PD-L2, to the PD-1 receptor found on T cells, inhibits T cell proliferation and cytokine production. Upregulation of PD-1 ligands occurs in some tumors and signaling through this pathway can contribute to inhibition of active T-cell immune surveillance of tumors. […] Pembrolizumab is a monoclonal antibody that binds to the PD-1 receptor and blocks its interaction with PD-L1 and PD-L2, releasing PD-1 pathway-mediated inhibition of the immune response, including the anti-tumor immune response." ([DailyMed: Keytruda (pembrolizumab) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9333c79b-d487-4538-a9f0-71b91a02b287), label version 2026-10-16; accessed 2026-11-19.) Pembrolizumab is known to be a monoclonal antibody that targets programmed cell death protein 1 (PD-1, PDCD1). Blocking PD-1 releases the brake on T cells so that they can attack tumour cells. Its efficacy in melanoma and lung cancer is well established.

Gingival fibromatosis, however, is a benign, usually hereditary, overgrowth of gum tissue. It is not a cancer and has no known dependence on PD-1/PD-L1 biology. Immune activation is not an expected treatment strategy for it. The high score therefore looks like a statistical artefact of the model rather than a biologically grounded link, and no mechanistic rationale could be identified.

The other top-ranked predictions show the same pattern. Most are benign or rare genetic conditions (for example inclusion body myopathy, ovarioleukodystrophy, lung hamartoma and lung fibroma) with no plausible PD-1 rationale. A few are lung cancer subtypes (lung hilum carcinoma, pulmonary sulcus neoplasm) that are largely covered by the existing NSCLC indication, so they are not distinct repurposing opportunities.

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
| 02456869 | KEYTRUDA | PEMBROLIZUMAB | Marketed |
| 02565382 | KEYTRUDA SC | PEMBROLIZUMAB | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-pembrolizumab-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for KEYTRUDA (DIN 02456869), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> KEYTRUDA (pembrolizumab) is indicated for:
> Melanoma
> KEYTRUDA is indicated for the treatment of adult patients with unresectable or metastatic melanoma who have not received prior treatment with ipilimumab. Subjects with BRAF V600 mutant melanoma may have received prior BRAF inhibitor therapy.

Source: [KEYTRUDA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084957.PDF), section 1 INDICATIONS; DIN 02456869; product monograph date 2026-06-05; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-pembrolizumab-1 -->

<!-- review:begin ca-lsmpcfr-20261225-pembrolizumab-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for KEYTRUDA (DIN 02456869), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> KEYTRUDA (pembrolizumab) est indiqué pour :
> Mélanome
> KEYTRUDA est indiqué pour le traitement des adultes atteints d’un mélanome non résécable ou métastatique n’ayant jamais été traités avec l’ipilimumab. Les patients atteints d’un mélanome à mutation BRAF V600 peuvent avoir reçu un traitement au moyen d’un inhibiteur du gène BRAF.

Source: [KEYTRUDA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085173.PDF), section 1 INDICATIONS (French product monograph); DIN 02456869; product monograph date 2026-06-05; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-pembrolizumab-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Immunotherapy (anti-PD-1 monoclonal antibody), not a conventional cytotoxic agent |
| Myelosuppression Risk | Low. Direct myelosuppression is not a characteristic effect, but immune-related haematological adverse events can occur |
| Emetogenicity Classification | Low |
| Monitoring Items | Please refer to the package insert warnings and precautions. Immune-related adverse events are generally monitored through blood counts, liver, renal and thyroid function |
| Handling Protection | Please refer to the package insert warnings and precautions |

---

## Safety Considerations

**Drug Interactions** (13 records found; none is specific to the predicted indication):
- **Major:** lenalidomide, pomalidomide, thalidomide
- **Moderate:** corticosteroids, including hydrocortisone, triamcinolone, dexamethasone, betamethasone, budesonide, prednisolone, prednisone, methylprednisolone and deflazacort
- **Target pharmacology:** the antibody acts on PD-1 (PDCD1)

Package insert warnings and contraindications for Canada were not available in the data compiled for this report. Please refer to the package insert for these.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a high model score but no supporting clinical trials, literature or mechanistic rationale (Evidence Level L5). Gingival fibromatosis is a benign condition for which immune checkpoint blockade is not expected to help. It also carries a risk of serious immune-related adverse events, so the risk-benefit balance is unfavourable on current information.

**To proceed, the following is needed:**
- A biological rationale linking PD-1 signalling to gingival fibromatosis (for example preclinical or tissue-level data)
- Mechanism of action data
- Health Canada package insert warnings and contraindications
- Indication text for the Canadian licence (DIN 02456869)
- If any repurposing direction is pursued, consider the lung cancer subtypes (lung hilum carcinoma, pulmonary sulcus neoplasm) only after checking whether the existing NSCLC approval already covers them

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Keytruda (pembrolizumab) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9333c79b-d487-4538-a9f0-71b91a02b287) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for KEYTRUDA added as a quotation | Added a sourced section | [KEYTRUDA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084957.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for KEYTRUDA added as a quotation | Added a sourced section | [KEYTRUDA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085173.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

