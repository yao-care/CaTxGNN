---
layout: default
title: Siltuximab
parent: Model Prediction Only (L5)
nav_order: 849
evidence_level: L5
indication_count: 8
last_modified_at: 2026-11-24
monitor_inn: "Siltuximab"
predicted_indications: ["extracutaneous mastocytoma", "hepatic infarction", "hepatic veno-occlusive disease", "peliosis hepatis", "Kaposi's sarcoma (disease)", "autosomal recessive familial Mediterranean fever", "aggressive systemic mastocytosis", "autosomal dominant familial periodic fever"]
description: "Siltuximab: predicted new indication Extracutaneous mastocytoma (evidence level L5). In Canada: 2 DINs (2 marketed)"
---

# Siltuximab
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **8** 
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

## Siltuximab: Extracutaneous mastocytoma
{: .text-alpha }

## One-Sentence Summary

Siltuximab is an anti-interleukin-6 (IL-6) antibody, originally used to treat Castleman disease.
The TxGNN model predicts it may be effective for **extracutaneous mastocytoma**,
but **no clinical trials and no publications** currently support this specific prediction, so it rests on model output alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Extracutaneous mastocytoma |
| TxGNN Prediction Score | 0.9964 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for siltuximab: "Siltuximab binds human IL-6 and prevents the binding of IL-6 to both soluble and membrane-bound IL-6 receptors. IL-6 has been shown to be involved in diverse normal physiologic processes such as induction of immunoglobulin secretion." ([DailyMed: Sylvant (siltuximab) prescribing information, Recordati Rare Diseases, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8d663642-f52e-49c0-a023-2da083fdfc0b), label version 2024-08-27; accessed 2026-11-19.) Siltuximab is described in the supplied literature as a chimeric monoclonal antibody that binds IL-6. Its efficacy in multicentric Castleman disease, a disorder driven by dysregulated IL-6 production, has been established.

The link to extracutaneous mastocytoma is weak. IL-6 signaling has been implicated in mast cell biology, and IL-6 is elevated in mast cell disorders such as mastocytosis. However, the data compiled for this report show no direct evidence connecting siltuximab to this disease. The TxGNN score is high, but it is a model-based association only and has not been tested clinically or in the literature.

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
| 02435128 | SYLVANT | SILTUXIMAB | Marketed |
| 02435136 | SYLVANT | SILTUXIMAB | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The DINs in the table above are single-ingredient products; the table shows the current status of each in the DPD. Dosage form and approved indication text were not available.

<!-- review:begin ca-lic-20261201s-siltuximab-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Both are valid single-ingredient authorizations." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-siltuximab-1 -->

---

<!-- review:begin ca-lsmpc-20261225-siltuximab-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for SYLVANT (DIN 02435128), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> SYLVANT® (siltuximab) is indicated for:
> • The treatment of patients with multicentric Castleman’s disease (MCD) who are human immunodeficiency virus (HIV)-negative and human herpes virus-8 (HHV-8)-negative.

Source: [SYLVANT — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00076491.PDF), section 1 INDICATIONS; DIN 02435128; product monograph date 2024-07-30; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-siltuximab-1 -->

<!-- review:begin ca-lsmpcfr-20261225-siltuximab-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for SYLVANT (DIN 02435128), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> SYLVANT® (siltuximab) est indiqué pour :
> • le traitement de la maladie de Castleman multicentrique (MCM) chez les patients non infectés par le virus de l’immunodéficience humaine (VIH) et l’herpès-virus humain 8 (HHV-8).

Source: [SYLVANT — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082569.PDF), section 1 INDICATIONS (French product monograph); DIN 02435128; product monograph date 2024-07-30; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-siltuximab-1 -->

## Safety Considerations

**Drug Interactions:** The interaction screen found 100 potential interactions. Examples from the 20 reviewed entries:
- **Major:** Deferiprone
- **Moderate:**
  - Anticoagulants: warfarin, apixaban, rivaroxaban, dicoumarol
  - Statin: simvastatin
  - Respiratory drugs: theophylline, aminophylline, oxtriphylline, roflumilast
  - Other medicines: tacrolimus, lidocaine, nifedipine
  - Opioids: fentanyl, hydrocodone
  - Vaccine: tetanus toxoid
- **Minor:** Zinc salts (sulfate, acetate, gluconate, chloride)

Many of these involve drugs with narrow therapeutic windows, so close monitoring would be needed if co-administered.

Please refer to the package insert for warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a very high model score but no supporting trials or publications, and the mechanistic link is only indirect. Evidence is at the lowest level (L5).

**To proceed, the following is needed:**
- Mechanistic and preclinical data on IL-6 involvement in extracutaneous mastocytoma
- A literature search for any case-level use of IL-6 blockade in mast cell neoplasms
- Package insert warnings and contraindications from Health Canada, and detailed mechanism of action data

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Sylvant (siltuximab) prescribing information, Recordati Rare Diseases, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8d663642-f52e-49c0-a023-2da083fdfc0b) |
| 2026-12-01 | „Both are valid single-ingredient authorizations.“ → „The DINs in the table above are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for SYLVANT added as a quotation | Added a sourced section | [SYLVANT — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00076491.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for SYLVANT added as a quotation | Added a sourced section | [SYLVANT — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082569.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

