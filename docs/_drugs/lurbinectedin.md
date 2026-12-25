---
layout: default
title: Lurbinectedin
parent: Model Prediction Only (L5)
nav_order: 567
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Lurbinectedin: predicted new indication Multiple endocrine neoplasia (evidence level L5). Approved use: Not available in the data compiled for this report"
monitor_inn: "Lurbinectedin"
predicted_indications: ["multiple endocrine neoplasia", "HIV infectious disease", "rheumatoid arthritis", "amyotrophic lateral sclerosis", "cytomegalovirus infection", "feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "malignant catarrh", "infectious bovine rhinotracheitis", "Mills syndrome"]
---

# Lurbinectedin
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

## Lurbinectedin: From an Oncology Product to Multiple Endocrine Neoplasia
{: .text-alpha }

## One-Sentence Summary

The TxGNN model predicts it may be effective for **multiple endocrine neoplasia**, but **no clinical trials and no publications** currently support this prediction, so it is a model-only hypothesis.

<!-- review:begin ca-lic-20261105-lurbinectedin-1 -->

> **Review correction (2026-11-05)**: Originally stated: "Lurbinectedin is marketed in Canada as ZEPZELCA, but the data compiled for this report do not include an approved indication text. The TxGNN model predicts it may be effective for **multiple endocrine neoplasia**, but **no clinical trials and no publications** currently support this prediction, so it is a model-only hypothesis." Removed: its description of the Canadian products did not match the Health Canada DPD data (the Health Canada Drug Product Database as of 2026-11-05). The Quick Overview and the table under Canada Market Information show the current number and status of DINs. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261105-lurbinectedin-1 -->

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not available in the data compiled for this report |
| Predicted New Indication | Multiple endocrine neoplasia |
| TxGNN Prediction Score | 0.9944 |
| Evidence Level | L5 |
| Canada Market Status | Approved but not marketed (approvals on record: 1) |
| Number of DINs | 1 (marketed: 0) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for lurbinectedin: "Lurbinectedin is an alkylating drug that binds guanine residues in the minor groove of DNA, forming adducts and resulting in a bending of the DNA helix towards the major groove. Adduct formation triggers a cascade of events that can affect the subsequent activity of DNA binding proteins, including some transcription factors, and DNA repair pathways, resulting in perturbation of the cell cycle and eventual cell death." ([DailyMed: Zepzelca (lurbinectedin) prescribing information, Jazz Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=632bb50c-3bcb-4c85-9056-fc33410550ae), label version 2026-09-30; accessed 2026-11-19.) Lurbinectedin is generally described as an alkylating-type agent that binds DNA and inhibits oncogenic transcription. This could plausibly be relevant to neuroendocrine tumours, which is the closest link to the predicted indication.

That link is speculative. Multiple endocrine neoplasia is a hereditary tumour syndrome (for example, MEN1 and RET-related forms), and no direct connection to this drug has been shown. The original indication is also not recorded in the Canadian licence data, so the relationship between the original and new indication cannot be assessed.

The other top-ranked predictions are also supported by the model only, with no trials or publications. They include HIV infection, rheumatoid arthritis, amyotrophic lateral sclerosis and cytomegalovirus infection. Several are veterinary or animal-model diseases (feline immunodeficiency, simian immunodeficiency virus, malignant catarrh, infectious bovine rhinotracheitis). Their scores come from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02520834 | ZEPZELCA | LURBINECTEDIN | Dormant |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-lurbinectedin-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for ZEPZELCA (DIN 02520834), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> ZEPZELCA (lurbinectedin) is indicated:
> o in combination with atezolizumab for the maintenance treatment of adult patients with extensive-stage small cell lung cancer (ES-SCLC), whose disease has not progressed following first-line induction therapy with atezolizumab, carboplatin and etoposide.

Source: [ZEPZELCA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085271.PDF), section 1 INDICATIONS; DIN 02520834; product monograph date 2026-06-29; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-lurbinectedin-1 -->

<!-- review:begin ca-lsmpcfr-20261225-lurbinectedin-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for ZEPZELCA (DIN 02520834), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> ZEPZELCA (lurbinectédine) est indiqué :
> o en association avec l’atézolizumab pour le traitement d’entretien des patients adultes dont le cancer pulmonaire à petites cellules de stade étendu (CPPC SE) n’a pas progressé après un traitement d’induction de première ligne avec l’atézolizumab, le carboplatine et l’étoposide.

Source: [ZEPZELCA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085399.PDF), section 1 INDICATIONS (French product monograph); DIN 02520834; product monograph date 2026-06-29; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-lurbinectedin-1 -->

## Cytotoxicity

Lurbinectedin is an antineoplastic agent that acts on DNA and transcription. Product-specific toxicity data were not available in the compiled data.

| Item | Content |
|------|------|
| Cytotoxicity Classification | Conventional cytotoxic (DNA-binding, transcription-inhibiting agent) |
| Myelosuppression Risk | Expected to be significant for a cytotoxic agent of this type. Please refer to the package insert warnings and precautions |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Complete blood count, liver and renal function |
| Handling Protection | Follow cytotoxic drug handling regulations |

---

## Safety Considerations

**Drug Interactions**: The interaction screening returned 100 interacting drugs. The Major-level interactions among those listed include:
- Aprepitant
- Dexamethasone
- Clarithromycin
- Cobicistat
- Deferiprone
- Samarium (153Sm) lexidronam
- Lumacaftor

Moderate-level interactions include cimetidine, naltrexone, clotrimazole, ticagrelor, ivacaftor, mercaptopurine and others. Levofloxacin is Minor. Several Major interactions involve drugs that commonly accompany chemotherapy, such as antiemetics and corticosteroids, so co-medication needs careful review.

For warnings and contraindications, please refer to the package insert for safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a model score alone (Evidence Level L5), with no clinical trials or publications. The mechanism is speculative, and the toxicity profile of a cytotoxic agent adds to the uncertainty of the benefit-risk balance.

**To proceed, the following is needed:**
- The Health Canada package insert, including approved indication, warnings and contraindications, which blocks safety screening
- Detailed mechanism of action data
- Preclinical or clinical evidence in multiple endocrine neoplasia or related neuroendocrine tumours
- A review of the Major drug interactions against likely co-medications

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "Lurbinectedin is marketed in Canada as ZEPZELCA, but the data compiled for this report do not include an approved indication text" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Zepzelca (lurbinectedin) prescribing information, Jazz Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=632bb50c-3bcb-4c85-9056-fc33410550ae) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for ZEPZELCA added as a quotation | Added a sourced section | [ZEPZELCA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085271.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for ZEPZELCA added as a quotation | Added a sourced section | [ZEPZELCA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085399.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

