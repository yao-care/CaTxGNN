---
layout: default
title: Pirfenidone
parent: Model Prediction Only (L5)
nav_order: 742
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "Pirfenidone"
predicted_indications: ["extracutaneous mastocytoma", "dermatofibrosarcoma protuberans", "aggressive systemic mastocytosis", "heart fibrosarcoma", "conventional fibrosarcoma", "autosomal recessive familial Mediterranean fever", "kidney fibrosarcoma", "hepatic infarction", "fibroblastic neoplasm", "low grade fibromyxoid sarcoma"]
description: "Pirfenidone: predicted new indication Extracutaneous mastocytoma (evidence level L5). In Canada: 14 DINs (12 marketed, 2 dormant)"
---

# Pirfenidone
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **10** 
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

## Pirfenidone: Extracutaneous mastocytoma
{: .text-alpha }

## One-Sentence Summary

Pirfenidone is an anti-fibrotic drug originally used to treat idiopathic pulmonary fibrosis and related interstitial pneumonias.
The TxGNN model predicts it may be effective for **extracutaneous mastocytoma**,
but **no clinical trials and no publications** currently support this specific prediction, so it rests on the model score alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Extracutaneous mastocytoma |
| TxGNN Prediction Score | 0.9971 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 12 of 14; dormant: 2) |
| Number of DINs | 14 (marketed: 12) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for pirfenidone: "The mechanism of action of pirfenidone in the treatment of IPF has not been established." ([DailyMed: Esbriet (pirfenidone) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2e8c3537-36d7-4de5-9b5c-7a624b9a9e6e), label version 2025-12-05; accessed 2026-11-19.) Based on known information, pirfenidone is a small-molecule anti-fibrotic agent whose efficacy in idiopathic pulmonary fibrosis has been established, and it may mechanistically be applicable to mast cell-related disease.

The proposed link is pirfenidone's anti-fibrotic and anti-inflammatory activity, namely modulation of TGF-beta and TNF-alpha, which might act on the stromal response around mast cell lesions. This link is plausible but unverified. No direct evidence supports it, and the relationship to the original lung-fibrosis indication has not yet been assessed.

The score should be read with caution. The ten top-ranked predictions are dominated by fibroblast-lineage tumours (fibrosarcomas, dermatofibrosarcoma protuberans), mastocytosis-type diseases and a few unrelated conditions. Many of these are driven by specific oncogenic mechanisms (for example KIT mutations or the COL1A1-PDGFB fusion) that pirfenidone is not known to target.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available for extracutaneous mastocytoma.

For context, the closest related prediction, **fibroblastic neoplasm** (rank 9, evidence level L4), has indirect literature:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [12907346](https://pubmed.ncbi.nlm.nih.gov/12907346/) | 2003 | Pilot clinical study | Am J Gastroenterol | Pilot project testing pirfenidone for desmoid tumours in familial adenomatous polyposis; details not available |
| [27835939](https://pubmed.ncbi.nlm.nih.gov/27835939/) | 2016 | In vitro | BMC Musculoskelet Disord | Pirfenidone inhibited TGF-β1-mediated activity in Dupuytren's disease-derived fibroblasts |
| [30927912](https://pubmed.ncbi.nlm.nih.gov/30927912/) | 2019 | In vitro | BMC Musculoskelet Disord | Pirfenidone affected TGF-β1-stimulated non-SMAD signalling in Dupuytren's fibroblasts |
| [35129055](https://pubmed.ncbi.nlm.nih.gov/35129055/) | 2022 | Preclinical/Review | Pharm Dev Technol | Pirfenidone proposed as a local injectable anti-fibrotic for Dupuytren's disease |
| [29702057](https://pubmed.ncbi.nlm.nih.gov/29702057/) | 2018 | Case report | Permanente J | Undifferentiated pleomorphic sarcoma after pirfenidone use (safety signal) |
| [32572469](https://pubmed.ncbi.nlm.nih.gov/32572469/) | 2020 | Case report | Rheumatology (Oxford) | Multiple eruptive dermatofibromas aggravated by mycophenolate mofetil and pirfenidone in systemic sclerosis (safety signal) |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02464489 | ESBRIET | PIRFENIDONE | Marketed |
| 02464500 | ESBRIET | PIRFENIDONE | Marketed |
| 02488507 | SANDOZ PIRFENIDONE TABLETS | PIRFENIDONE | Marketed |
| 02488515 | SANDOZ PIRFENIDONE TABLETS | PIRFENIDONE | Marketed |
| 02488833 | SANDOZ PIRFENIDONE CAPSULES | PIRFENIDONE | Marketed |
| 02509938 | JAMP PIRFENIDONE | PIRFENIDONE | Marketed |
| 02514702 | JAMP PIRFENIDONE | PIRFENIDONE | Marketed |
| 02514710 | JAMP PIRFENIDONE | PIRFENIDONE | Marketed |
| 02537753 | AURO-PIRFENIDONE | PIRFENIDONE | Marketed |
| 02537761 | AURO-PIRFENIDONE | PIRFENIDONE | Marketed |
| 02550644 | M-PIRFENIDONE | PIRFENIDONE | Marketed |
| 02550652 | M-PIRFENIDONE | PIRFENIDONE | Marketed |
| 02531526 | PMS-PIRFENIDONE | PIRFENIDONE | Dormant |
| 02531534 | PMS-PIRFENIDONE | PIRFENIDONE | Dormant |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

Holders include Sandoz (tablets and capsules), M-Pirfenidone, Auro-Pirfenidone and further JAMP and PMS products.

<!-- review:begin ca-lic-20261201s-pirfenidone-1 -->

> **Review correction (2026-12-01)**: Originally stated: "None are cancelled. Other holders include Sandoz" Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-pirfenidone-1 -->

---

<!-- review:begin ca-lsmpc-20261225-pirfenidone-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for ESBRIET (DIN 02464489), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> ESBRIET® (pirfenidone) is indicated for treatment of idiopathic pulmonary fibrosis (IPF) in adults.

Source: [ESBRIET — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00073373.PDF), section 1 INDICATIONS; DIN 02464489; product monograph date 2023-11-09; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-pirfenidone-1 -->

<!-- review:begin ca-lsmpcfr-20261225-pirfenidone-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for ESBRIET (DIN 02464489), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> ESBRIET® (pirfénidone) est indiqué dans le traitement de la fibrose pulmonaire idiopathique (FPI) chez l’adulte.

Source: [ESBRIET — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00073555.PDF), section 1 INDICATIONS (French product monograph); DIN 02464489; product monograph date 2023-11-09; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-pirfenidone-1 -->

## Safety Considerations

- **Drug Interactions**: The interaction screen returned 100 interacting drugs, and the 20 shown are all rated Moderate. They include bupropion, omeprazole, esomeprazole, lansoprazole, cimetidine, eliglustat, obeticholic acid, naltrexone, miconazole, nitisinone, deferasirox, ticlopidine, lumefantrine, disulfiram, primaquine, thiabendazole and ivacaftor.
- **Case reports in related tumour types**: A report of undifferentiated pleomorphic sarcoma after pirfenidone use, and one of dermatofibromas aggravated by pirfenidone, are a caution for fibroblast-lineage tumours.
- **Liver**: Hepatotoxicity is a recognised risk of pirfenidone, which is relevant for any use in a compromised liver.

Please refer to the package insert for full warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction for extracutaneous mastocytoma is supported only by the model score (0.9971). There are no clinical trials or publications, and the proposed mechanism is speculative. Related case reports raise a safety signal in fibroblast-lineage tumours.

**To proceed, the following is needed:**
- Mechanism of action data for pirfenidone
- Package insert warnings and contraindications from Health Canada, which is a blocking gap for safety screening
- A targeted literature search for pirfenidone in mast cell disease, plus preclinical data in mast cell models
- An assessment of how the predicted disease relates to the original lung-fibrosis indication
- Dosage form and route information, to check whether the available oral products suit the disease

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Esbriet (pirfenidone) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2e8c3537-36d7-4de5-9b5c-7a624b9a9e6e) |
| 2026-12-01 | „None are cancelled. Other holders include Sandoz“ → „Holders include Sandoz“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for ESBRIET added as a quotation | Added a sourced section | [ESBRIET — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00073373.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for ESBRIET added as a quotation | Added a sourced section | [ESBRIET — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00073555.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

