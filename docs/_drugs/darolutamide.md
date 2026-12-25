---
layout: default
title: Darolutamide
parent: Model Prediction Only (L5)
nav_order: 250
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
description: "Darolutamide: predicted new indication Homozygous familial hypercholesterolemia (evidence level L5). Approved use: Not listed in the Canadian license data compiled for this report"
monitor_inn: "Darolutamide"
predicted_indications: ["homozygous familial hypercholesterolemia", "multiple endocrine neoplasia", "HIV infectious disease"]
---

# Darolutamide
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **3** 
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

## Darolutamide: From Prostate Cancer to Homozygous Familial Hypercholesterolemia
{: .text-alpha }

## One-Sentence Summary

Darolutamide is a non-steroidal androgen receptor antagonist listed in the Health Canada Drug Product Database (DPD) as NUBEQA. The TxGNN model's top-ranked prediction is **homozygous familial hypercholesterolemia**, but **no clinical trials and no publications** support it. This is a model-only prediction with very weak evidence.

<!-- review:begin ca-lic-20261201s-darolutamide-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Darolutamide is a non-steroidal androgen receptor antagonist marketed in Canada as NUBEQA." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-darolutamide-1 -->

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not listed in the Canadian license data compiled for this report (darolutamide is an androgen receptor antagonist; its use in prostate cancer is general knowledge, not taken from the data) |
| Predicted New Indication | Homozygous familial hypercholesterolemia |
| TxGNN Prediction Score | 0.9911 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for darolutamide: "Darolutamide is an androgen receptor (AR) inhibitor. Darolutamide competitively inhibits androgen binding, AR nuclear translocation, and AR-mediated transcription. A major metabolite, ketodarolutamide, exhibited similar in vitro activity to darolutamide." ([DailyMed: Nubeqa (darolutamide) prescribing information, Bayer HealthCare Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1a7cb212-56e4-4b9d-a73d-bfee7fe4735e), label version 2026-09-28; accessed 2026-11-19.) Based on known information, darolutamide is a non-steroidal androgen receptor antagonist.

Homozygous familial hypercholesterolemia is caused by defects in the LDL receptor pathway. There is no clear mechanistic link between androgen receptor blockade and this pathway. The high TxGNN score (0.9911) reflects a network-based prediction only, with no supporting trials or literature, so it should not be read as evidence of efficacy.

Other top-ranked predictions show the same pattern. Most are low-plausibility or likely TxGNN model (deep learning) artifacts: HIV infection. Two have slightly more context:

- **Multiple endocrine neoplasia (rank 2, score 0.9906):** Two trials were found, both in androgen-driven (likely prostate) cancer settings, where darolutamide's mechanism is relevant. The match to MEN syndromes is probably a disease-classification artifact.

---

## Clinical Trial Evidence

Currently no related clinical trials registered for homozygous familial hypercholesterolemia.

For reference, the trials linked to the second-ranked prediction (multiple endocrine neoplasia) are:

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT07795177](https://clinicaltrials.gov/study/NCT07795177) | Phase 2 | Not yet recruiting | 40 | Spatial multi-omics study predicting response to androgen deprivation plus second-generation endocrine agents in metastatic hormone-sensitive prostate cancer. Not relevant to MEN. |
| [NCT03878524](https://clinicaltrials.gov/study/NCT03878524) | Phase 1 | Terminated | 2 | SMMART PRIME precision-oncology platform study. Terminated after only 2 participants, so no usable efficacy or safety signal. |

---

## Literature Evidence

Currently no related literature available for homozygous familial hypercholesterolemia.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [41669591](https://pubmed.ncbi.nlm.nih.gov/41669591/) | 2026 | Case report | Cureus | A 72-year-old man with BRCA2-mutated metastatic prostate cancer developed SIADH and thrombotic microangiopathy as paraneoplastic syndromes. Does not show that darolutamide treats thrombosis. |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02496348 | NUBEQA | DAROLUTAMIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-darolutamide-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for NUBEQA (DIN 02496348), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> NUBEQA (darolutamide) is indicated for:
> • the treatment of patients with non-metastatic castration resistant prostate cancer (nmCRPC).

Source: [NUBEQA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00081400.PDF), section 1 INDICATIONS; DIN 02496348; product monograph date 2025-08-18; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-darolutamide-1 -->

<!-- review:begin ca-lsmpcfr-20261225-darolutamide-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for NUBEQA (DIN 02496348), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> NUBEQA (darolutamide) est indiqué pour :
> • le traitement des patients atteints de cancer de la prostate résistant à la castration non métastatique (CPRCnm).

Source: [NUBEQA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00081731.PDF), section 1 INDICATIONS (French product monograph); DIN 02496348; product monograph date 2025-08-18; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-darolutamide-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted/hormonal therapy (androgen receptor antagonist), not a conventional cytotoxic |
| Myelosuppression Risk | Please refer to the package insert warnings and precautions |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Please refer to the package insert warnings and precautions |
| Handling Protection | Please refer to the package insert warnings and precautions |

---

## Safety Considerations

- **Drug Interactions:** The interaction screening completed with **100 interactions** recorded. The 20 listed in the data include several Major-level interactions:
  - **Major:** Dexamethasone, Eluxadoline, Rosuvastatin
  - **Moderate:** Clarithromycin, Empagliflozin, Glyburide, Glycerol phenylbutyrate, Metreleptin, Repaglinide, Rifaximin, Simvastatin, Sulfasalazine, Troglitazone, Cobicistat, Deferasirox, Eltrombopag, Lusutrombopag
  - **Minor:** Aprepitant, Cimetidine, Miconazole

  The Major interaction with rosuvastatin and the Moderate interaction with simvastatin are particularly relevant for a lipid-disorder indication, since patients would likely be on statins.

Package insert warnings and contraindications were not available for this report. Please refer to the package insert for these.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The top prediction has no trials or literature behind it and no plausible mechanistic link between androgen receptor antagonism and LDL receptor pathway defects. Evidence is L5 (model prediction only). The statin interactions add a further concern for this indication.

**To proceed, the following is needed:**
- Mechanism of action data (e.g., from DrugBank) to allow a mechanistic-link analysis
- Health Canada package insert warnings and contraindications, which are required before safety screening
- Approved indication text, dosage form, and manufacturer for the Canadian license
- Preclinical or mechanistic evidence linking androgen receptor signaling to LDL receptor or cholesterol metabolism, before any clinical study is considered
- An assessment of whether the lower-ranked predictions (such as multiple endocrine neoplasia) reflect true biology or classification artifacts

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Nubeqa (darolutamide) prescribing information, Bayer HealthCare Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1a7cb212-56e4-4b9d-a73d-bfee7fe4735e) |
| 2026-12-01 | „Darolutamide is a non-steroidal androgen receptor antagonist marketed in Canada as NUBEQA.“ → „Darolutamide is a non-steroidal androgen receptor antagonist listed in the Health Canada …“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for NUBEQA added as a quotation | Added a sourced section | [NUBEQA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00081400.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for NUBEQA added as a quotation | Added a sourced section | [NUBEQA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00081731.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

