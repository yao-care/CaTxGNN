---
layout: default
title: Raltitrexed
parent: Model Prediction Only (L5)
nav_order: 791
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Raltitrexed: predicted new indication Sclerosing cholangitis (evidence level L5). Approved use: Colorectal cancer and malignant mesothelioma"
monitor_inn: "Raltitrexed"
predicted_indications: ["sclerosing cholangitis", "myelodysplastic syndrome", "sickle cell-hemoglobin E disease syndrome", "sickle cell-hemoglobin c disease syndrome", "sickle cell-hemoglobin d disease syndrome", "sickle cell-beta-thalassemia disease syndrome", "hereditary persistence of fetal hemoglobin-sickle cell disease syndrome", "unclassified myelodysplastic syndrome", "refractory cytopenia of childhood", "partial deletion of the long arm of chromosome 5"]
---

# Raltitrexed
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

## Raltitrexed: From Colorectal Cancer to Sclerosing Cholangitis
{: .text-alpha }

## One-Sentence Summary

Raltitrexed is a thymidylate synthase inhibitor (an antimetabolite chemotherapy) used to treat colorectal cancer and malignant mesothelioma.
The TxGNN model predicts it may be effective for **sclerosing cholangitis**,
but currently there are **0 clinical trials** and **0 publications** supporting this direction, so the prediction rests on the model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Colorectal cancer and malignant mesothelioma (from the pharmacology reference data; the Canadian licence record contains no indication text) |
| Predicted New Indication | Sclerosing cholangitis |
| TxGNN Prediction Score | 0.9997 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of raltitrexed as: Thymidylate synthase inhibitor ([ChEMBL CHEMBL225071 (raltitrexed): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL225071), CC BY-SA 3.0; accessed 2026-11-19.) Based on known information, raltitrexed is an antifolate that targets thymidylate synthase (TYMS), an enzyme required for DNA synthesis. Its efficacy in colorectal cancer and malignant mesothelioma is established, and it works by suppressing rapidly dividing cells.

The link to sclerosing cholangitis is weak. Sclerosing cholangitis is an immune-mediated, fibroinflammatory disease of the bile ducts, and there is no established rationale for cytotoxic antifolate therapy in it. The very high score from the TxGNN model (deep learning), 0.9997, may reflect similarities the model learned between related diseases, not biological evidence, and it does not indicate demonstrated benefit.

Other predictions from the TxGNN model (deep learning) for this drug include myelodysplastic syndrome and several sickle cell disease variants. The identical scores across the sickle cell variants may reflect similarities the model learned between related diseases rather than disease-specific evidence. For myelodysplastic syndrome, a plausible but unvalidated idea is that thymidylate synthase inhibition could suppress abnormal blood-forming cells. However, myelosuppression is a major antifolate toxicity and could worsen existing low blood counts.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02229566 | TOMUDEX | RALTITREXED (RALTITREXED) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-raltitrexed-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for TOMUDEX (DIN 02229566), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> TOMUDEX (raltitrexed) is indicated in the treatment of advanced colorectal cancer.

Source: [TOMUDEX — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00063865.PDF), section 1 INDICATIONS; DIN 02229566; product monograph date 2021-12-07; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-raltitrexed-1 -->

<!-- review:begin ca-lsmpcfr-20261225-raltitrexed-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for TOMUDEX (DIN 02229566), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> TOMUDEX (raltitrexed) est indiqué dans le traitement du cancer colorectal de stade avancé.

Source: [TOMUDEX — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00064216.PDF), section 1 INDICATIONS (French product monograph); DIN 02229566; product monograph date 2021-12-07; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-raltitrexed-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Conventional cytotoxic (antifolate / thymidylate synthase inhibitor) |
| Myelosuppression Risk | Medium to high (myelosuppression is a recognised major toxicity of antifolates) |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Complete blood count with differential, liver and renal function |
| Handling Protection | Must follow cytotoxic drug handling regulations |

## Safety Considerations

- **Drug Interactions**: The only interaction record is a pharmacological one, with the drug's own target, thymidylate synthase (TYMS). No drug-drug interactions with severity levels were identified.
- **Haematological concern**: Antifolate myelosuppression is a particular concern for the predicted blood-related indications (myelodysplastic syndrome, refractory cytopenia of childhood, sickle cell disease variants).

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by the TxGNN model score, with no clinical trials or publications (Evidence Level L5). There is no plausible mechanistic rationale for a cytotoxic antifolate in sclerosing cholangitis, and the safety profile is unfavourable.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Detailed mechanism of action data (MOA) from DrugBank
- Preclinical or mechanistic studies linking thymidylate synthase inhibition to biliary inflammation or fibrosis
- Approved indication text for the Canadian licence (DIN 02229566)
- A risk-benefit assessment for a non-malignant condition, given the myelosuppression risk

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL225071 (raltitrexed): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL225071) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for TOMUDEX added as a quotation | Added a sourced section | [TOMUDEX — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00063865.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for TOMUDEX added as a quotation | Added a sourced section | [TOMUDEX — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00064216.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

