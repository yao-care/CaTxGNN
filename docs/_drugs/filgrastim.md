---
layout: default
title: Filgrastim
parent: Model Prediction Only (L5)
nav_order: 386
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "FILGRASTIM"
predicted_indications: ["primary release disorder of platelets", "pseudo-von Willebrand disease", "Glanzmann thrombasthenia", "Scott syndrome", "hemorrhagic disorder due to a constitutional thrombocytopenia", "bleeding diathesis due to a collagen receptor defect", "C1 inhibitor deficiency", "serpinopathy with toxic serpin polymerization", "fetal and neonatal alloimmune thrombocytopenia", "platelet-type bleeding disorder"]
description: "Filgrastim: predicted new indication Primary release disorder of platelets (evidence level L5). In Canada: 13 DINs (13 marketed)"
---

# Filgrastim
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

## Filgrastim: Primary release disorder of platelets
{: .text-alpha }

## One-Sentence Summary

Filgrastim (a recombinant G-CSF) was originally used to treat chronic neutropenic conditions such as constitutional neutropenia, severe congenital neutropenia, cyclic hematopoiesis and chronic familial neutropenia.
The TxGNN model predicts it may be effective for **primary release disorder of platelets**, but this is a computational prediction only, with **0 clinical trials** and **0 publications** supporting it.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Primary release disorder of platelets |
| TxGNN Prediction Score | 1.0000 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 13 of 13) |
| Number of DINs | 13 (marketed: 13) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for filgrastim: "Colony-stimulating factors are glycoproteins which act on hematopoietic cells by binding to specific cell surface receptors and stimulating proliferation‚ differentiation commitment‚ and some end-cell functional activation. Endogenous G-CSF is a lineage-specific colony-stimulating factor that is produced by monocytes‚ fibroblasts, and endothelial cells." ([DailyMed: Releuko (filgrastim) prescribing information, Amneal Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=74e1ec6e-1630-4654-895c-2bd355f939e7), label version 2026-11-10; accessed 2026-11-19.) Based on general pharmacology, filgrastim is a G-CSF that acts on the G-CSF receptor to stimulate the production, maturation and release of neutrophils.

Primary release disorder of platelets is a qualitative platelet function defect, in which platelets fail to release their granule contents properly. G-CSF acts on the neutrophil lineage and would not be expected to correct this defect, so no direct mechanistic link is established. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

The other top-ranked predictions have the same problem. They include pseudo-von Willebrand disease, Glanzmann thrombasthenia, Scott syndrome, constitutional thrombocytopenia, collagen receptor defects, C1 inhibitor deficiency, serpinopathy and fetal/neonatal alloimmune thrombocytopenia. Each has a different underlying cause (platelet receptor defects, complement dysregulation, protein misfolding or maternal alloantibodies) that G-CSF does not address.

The only prediction with any related studies is **platelet-type bleeding disorder** (rank 10). The link is indirect: filgrastim is used for stem cell mobilization and engraftment support in allogeneic transplantation, which can be curative for severe inherited platelet disorders. The linked trials, however, enrolled patients with hematologic malignancies and did not test filgrastim as a treatment for the bleeding disorder itself.

---

## Clinical Trial Evidence

Currently no related clinical trials are registered for primary release disorder of platelets.

For reference, the seven trials linked to the rank-10 prediction (platelet-type bleeding disorder) are all transplant-related. All were graded as low relevance (C), because they mostly address hematologic malignancies and transplant conditioning.

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00296023](https://clinicaltrials.gov/study/NCT00296023) | NA | Completed | 25 | Low-dose allogeneic PBSC transplantation for high-risk low-grade hematologic malignancies |
| [NCT00004232](https://clinicaltrials.gov/study/NCT00004232) | Phase 1 | Completed | Not reported | CD34-enriched PBSC augmentation in allogeneic transplantation for hematologic malignancies |
| [NCT00054236](https://clinicaltrials.gov/study/NCT00054236) | Phase 1 | Completed | 55 | Multiple cord blood unit transplantation after non-myeloablative conditioning |
| [NCT00301912](https://clinicaltrials.gov/study/NCT00301912) | Phase 2 | Withdrawn | 0 | Busulfan/fludarabine preparative regimen; no participants enrolled |
| [NCT00295997](https://clinicaltrials.gov/study/NCT00295997) | NA | Unknown | 35 | Non-myeloablative matched unrelated donor transplantation |
| [NCT00080925](https://clinicaltrials.gov/study/NCT00080925) | Phase 1 | Completed | 20 | T-cell depleted reduced-intensity haploidentical transplantation |
| [NCT00004904](https://clinicaltrials.gov/study/NCT00004904) | Phase 1 | Completed | Not reported | T-cell depleted partially matched related donor transplantation |

---

## Canada Market Information

The DINs in the table below are single-ingredient products; the table shows the current status of each in the DPD. Dosage form and approved indication text were not available.

<!-- review:begin ca-lic-20261201s-filgrastim-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Thirteen valid single-ingredient authorizations are listed." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-filgrastim-1 -->

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 01968017 | NEUPOGEN | FILGRASTIM | Marketed |
| 02420104 | NEUPOGEN | FILGRASTIM | Marketed |
| 02420112 | NEUPOGEN | FILGRASTIM | Marketed |
| 02441489 | GRASTOFIL | FILGRASTIM | Marketed |
| 02454548 | GRASTOFIL | FILGRASTIM | Marketed |
| 02485575 | NIVESTYM | FILGRASTIM | Marketed |
| 02485583 | NIVESTYM | FILGRASTIM | Marketed |
| 02485591 | NIVESTYM | FILGRASTIM | Marketed |
| 02485656 | NIVESTYM | FILGRASTIM | Marketed |
| 02520990 | NYPOZI | FILGRASTIM | Marketed |
| 02521008 | NYPOZI | FILGRASTIM | Marketed |
| 02556537 | FILRA | FILGRASTIM | Marketed |
| 02556545 | FILRA | FILGRASTIM | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

Other authorizations cover the same brands (NEUPOGEN, NYPOZI, NIVESTYM, GRASTOFIL) as well as FILRA.

---

<!-- review:begin ca-lsmpc-20261225-filgrastim-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for NEUPOGEN (DIN 01968017), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> NEUPOGEN® (filgrastim injection) is indicated for:
> • Cancer Patients Receiving Myelosuppressive Chemotherapy

Source: [NEUPOGEN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085283.PDF), section 1 INDICATIONS; DIN 01968017; product monograph date 2026-07-03; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-filgrastim-1 -->

<!-- review:begin ca-lsmpcfr-20261225-filgrastim-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for NEUPOGEN (DIN 01968017), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> NEUPOGENMD (filgrastim injection) est indiqué dans les cas suivants :
>  Patients cancéreux recevant une chimiothérapie myélosuppressive

Source: [NEUPOGEN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085533.PDF), section 1 INDICATIONS (French product monograph); DIN 01968017; product monograph date 2026-07-03; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-filgrastim-1 -->

## Safety Considerations

- **Drug Interactions**: The interaction screen returned 100 records. The 20 reviewed are all rated **Moderate**. They include radiopharmaceuticals and radioimmunotherapies (iobenguane I-131, fludeoxyglucose F-18, ibritumomab tiuxetan, tositumomab) and cytotoxic or antineoplastic agents (paclitaxel, mercaptopurine, azacitidine, bendamustine, arsenic trioxide, trimetrexate, altretamine). Other agents on the list are abemaciclib, acalabrutinib, aldesleukin, alemtuzumab, asparaginase, avapritinib, belantamab mafodotin and levamisole.

Please refer to the package insert for warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a high model score. There are no trials or publications for primary release disorder of platelets, and no biological rationale links G-CSF to a platelet granule release defect. Even the best-supported neighbouring prediction (platelet-type bleeding disorder) has only indirect, transplant-related trial evidence.

**To proceed, the following is needed:**
- Mechanism of action data for filgrastim, to support any mechanistic-link analysis
- Canadian package insert warnings and contraindications, which are required before safety screening
- Evidence of a plausible biological pathway (preclinical or case-level) connecting G-CSF to platelet function
- A review of whether any value lies in transplant or stem cell mobilization settings, rather than direct treatment of the platelet disorder

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Releuko (filgrastim) prescribing information, Amneal Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=74e1ec6e-1630-4654-895c-2bd355f939e7) |
| 2026-12-01 | „Thirteen valid single-ingredient authorizations are listed.“ → „The DINs in the table below are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for NEUPOGEN added as a quotation | Added a sourced section | [NEUPOGEN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085283.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for NEUPOGEN added as a quotation | Added a sourced section | [NEUPOGEN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085533.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

