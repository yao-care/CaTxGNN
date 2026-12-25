---
layout: default
title: Gadodiamide
parent: Model Prediction Only (L5)
nav_order: 422
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Gadodiamide: predicted new indication Rheumatoid arthritis (evidence level L5). Approved use: Not specified in the available licence data (gadodiamide is a diagnos…"
monitor_inn: "Gadodiamide"
predicted_indications: ["rheumatoid arthritis"]
---

# Gadodiamide
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **1** 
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

## Gadodiamide: From a Diagnostic MRI Contrast Agent to Rheumatoid Arthritis
{: .text-alpha }

## One-Sentence Summary

Gadodiamide is a gadolinium-based contrast agent used in magnetic resonance imaging (MRI), listed in the Health Canada Drug Product Database (DPD) as OMNISCAN. The TxGNN model predicts it may be associated with **rheumatoid arthritis**, but there are **no registered clinical trials** and only **3 publications**, all of which used gadodiamide as an imaging tool rather than as a treatment.

<!-- review:begin ca-lic-20261201s-gadodiamide-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Gadodiamide is a gadolinium-based contrast agent used in magnetic resonance imaging (MRI), marketed in Canada as OMNISCAN." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-gadodiamide-1 -->

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not specified in the available licence data (gadodiamide is a diagnostic MRI contrast agent) |
| Predicted New Indication | Rheumatoid arthritis |
| TxGNN Prediction Score | 0.9916 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of gadodiamide as: Diagnostic agent ([ChEMBL CHEMBL1200346 (gadodiamide): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200346), CC BY-SA 3.0; accessed 2026-11-19.) Based on known information, gadodiamide is a gadolinium-based contrast agent. It enhances MRI images and has no recognised therapeutic anti-inflammatory activity.

The three publications found (2001–2002) used gadodiamide-enhanced MRI to visualize synovitis, bone marrow edema and bone erosions in patients with rheumatoid arthritis and other inflammatory joint diseases. This is a **diagnostic** use, not a therapeutic one. The high TxGNN score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. At present there is no sound mechanistic reason to consider gadodiamide a treatment for rheumatoid arthritis.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [11669155](https://pubmed.ncbi.nlm.nih.gov/11669155/) | 2001 | Cohort | The Journal of Rheumatology | MRI features of wrist and finger joints compared across early RA, established RA, other arthritis and arthralgia |
| [11976868](https://pubmed.ncbi.nlm.nih.gov/11976868/) | 2002 | Cohort | European Radiology | In 84 patients, MRI synovial volume and bone marrow oedema were assessed for predicting bone erosion progression at 1 year |
| [11419149](https://pubmed.ncbi.nlm.nih.gov/11419149/) | 2001 | Cohort | European Radiology | Compared low-field extremity MRI (0.2 T) with high-field MRI (1.5 T) in 103 patients with arthritic small joints |

All three studies concern diagnostic imaging, not treatment.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02172771 | OMNISCAN | GADODIAMIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-gadodiamide-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for OMNISCAN (DIN 02172771), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Omniscan (gadodiamide injection) is indicated for:
>  contrast enhancement of magnetic resonance imaging (MRI), in adults and the pediatric population, of lesions of the central nervous system with expected abnormal vascularity or those thought to cause abnormalities in the blood-brain barrier. Omniscan has been shown to facilitate visualization of central nervous system lesions including but not limited to tumors.

Source: [OMNISCAN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082173.PDF), section 1 INDICATIONS; DIN 02172771; product monograph date 2025-10-23; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-gadodiamide-1 -->

<!-- review:begin ca-lsmpcfr-20261225-gadodiamide-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for OMNISCAN (DIN 02172771), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Omniscan (gadodiamide pour injection) est indiqué pour :
> • les adultes et les enfants afin d'obtenir un rehaussement du contraste lors d'épreuves d'imagerie par résonance magnétique (IRM) en présence de lésions du système nerveux central accompagnées de vascularisation que l'on soupçonne d'être anormale ou de lésions possiblement responsables d'anomalies de la barrière hémato-encéphalique.

Source: [OMNISCAN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082494.PDF), section 1 INDICATIONS (French product monograph); DIN 02172771; product monograph date 2025-10-23; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-gadodiamide-1 -->

## Safety Considerations

- **Drug Interactions**: The data compiled for this report list 100 potential interacting drugs, almost all with an unclassified severity level. The only one with a graded severity is **acebutolol (Moderate)**. Others with unclassified severity include calcitriol, pantoprazole, omeprazole, lansoprazole, vancomycin, prednisone, simvastatin, potassium chloride, dexamethasone and acetylsalicylic acid.

Please refer to the package insert for other safety information, including warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. The supporting literature describes gadodiamide as an imaging agent, not a therapy, and there are no clinical trials. No therapeutic mechanism is known.

**To proceed, the following is needed:**
- Mechanism of action data showing a plausible therapeutic pathway
- Health Canada package insert warnings and contraindications, needed for any safety screening
- Approved indication and dosage form details for the Canadian licence
- Preclinical or clinical evidence of a therapeutic effect, not just diagnostic use

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1200346 (gadodiamide): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200346) |
| 2026-12-01 | „Gadodiamide is a gadolinium-based contrast agent used in magnetic resonance imaging (MRI)…“ → „Gadodiamide is a gadolinium-based contrast agent used in magnetic resonance imaging (MRI)…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for OMNISCAN added as a quotation | Added a sourced section | [OMNISCAN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082173.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for OMNISCAN added as a quotation | Added a sourced section | [OMNISCAN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082494.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

