---
layout: default
title: Cobimetinib
parent: Model Prediction Only (L5)
nav_order: 220
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Cobimetinib: predicted new indication Amyotrophic lateral sclerosis (evidence level L5). Approved use: Metastatic melanoma"
monitor_inn: "COBIMETINIB"
predicted_indications: ["amyotrophic lateral sclerosis", "bilateral parasagittal parieto-occipital polymicrogyria", "axial spondylometaphyseal dysplasia", "Mills syndrome", "lower motor neuron syndrome with late-adult onset", "trichomegaly-retina pigmentary degeneration-dwarfism syndrome", "lethal arthrogryposis-anterior horn cell disease syndrome", "amyotrohpic lateral sclerosis type 22", "monomelic amyotrophy"]
---

# Cobimetinib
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

## Cobimetinib: From Metastatic Melanoma to Amyotrophic Lateral Sclerosis
{: .text-alpha }

## One-Sentence Summary

Cobimetinib was originally used to treat metastatic melanoma.
The TxGNN model predicts it may be effective for **amyotrophic lateral sclerosis (ALS)**, but **no clinical trials and no publications** currently support this direction. The prediction is based on the computational model alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Metastatic melanoma |
| Predicted New Indication | Amyotrophic lateral sclerosis |
| TxGNN Prediction Score | 0.9973 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for cobimetinib: "Cobimetinib is a reversible inhibitor of mitogen-activated protein kinase (MAPK)/extracellular signal regulated kinase 1 (MEK1) and MEK2. MEK proteins are upstream regulators of the extracellular signal-related kinase (ERK) pathway, which promotes cellular proliferation." ([DailyMed: Cotellic (cobimetinib) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c387579e-cee0-4334-bd1e-73f93ac1bde6), label version 2026-07-29; accessed 2026-11-19.) Based on known information, cobimetinib is a MEK1/2 inhibitor. Its efficacy in metastatic melanoma is established, and it acts on the MAPK/ERK signalling pathway.

MAPK/ERK signalling has been implicated in neuroinflammation and motor neuron stress responses in ALS models, so a plausible but unvalidated link exists. The very high TxGNN score (0.9973) is a computational prediction only and does not replace experimental or clinical evidence.

There are important weaknesses in this rationale. Cobimetinib has limited central nervous system penetration (it is a P-gp substrate), which undermines the case for treating a brain and spinal cord disease. Most of the other top-ranked predictions are motor neuron conditions or very rare genetic syndromes. Their scores come from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence of a specific MEK-dependent mechanism. These include Mills syndrome, ALS type 22, lower motor neuron syndrome, monomelic amyotrophy, and lethal arthrogryposis-anterior horn cell disease syndrome. Several of them overlap with the ALS signal and are not independent evidence.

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
| 02452340 | COTELLIC | COBIMETINIB (COBIMETINIB FUMARATE) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-cobimetinib-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for COTELLIC (DIN 02452340), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> COTELLIC® (cobimetinib) is indicated for use in combination with vemurafenib for the treatment of patients with unresectable or metastatic melanoma with a BRAF V600 mutation.
> Prior to initiation of treatment with COTELLIC in combination with vemurafenib, patients must have BRAF V600 mutation-positive melanoma tumour status confirmed by a validated test.

Source: [COTELLIC — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00070061.PDF), section 1 INDICATIONS; DIN 02452340; product monograph date 2023-03-24; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-cobimetinib-1 -->

<!-- review:begin ca-lsmpcfr-20261225-cobimetinib-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for COTELLIC (DIN 02452340), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> COTELLIC® (cobimétinib) est indiqué, en association avec le vémurafénib, dans le traitement des patients atteints d’un mélanome métastatique ou non résécable, à mutation BRAF V600.
> Avant l’administration du traitement par COTELLIC en association avec le vémurafénib, la présence d’un mélanome à mutation BRAF V600 doit être confirmée par un test validé.

Source: [COTELLIC — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00070269.PDF), section 1 INDICATIONS (French product monograph); DIN 02452340; product monograph date 2023-03-24; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-cobimetinib-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (MEK inhibitor) |
| Myelosuppression Risk | Please refer to the package insert warnings and precautions |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Please refer to the package insert warnings and precautions |
| Handling Protection | Please refer to the package insert warnings and precautions |

---

## Safety Considerations

- **Drug Interactions**: 100 interactions were identified. The 20 listed in the compiled data include these:
  - **Major**: aprepitant, dexamethasone, clarithromycin, cobicistat, samarium (153Sm) lexidronam
  - **Moderate**: cimetidine, clotrimazole, eliglustat, metreleptin, miconazole, naltrexone, rolapitant, troglitazone, deferasirox, palifermin, strontium chloride Sr-89, fostamatinib, ticagrelor, quinine, ivacaftor
- **Retinal toxicity**: MEK inhibitors, including cobimetinib, are associated with retinal toxicity (serous retinopathy). This matters especially for predicted indications with retinal involvement, such as trichomegaly-retina pigmentary degeneration-dwarfism syndrome.

Please refer to the package insert for the full warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on the model score, with no clinical trials or publications (Evidence Level L5). The mechanistic link to ALS is plausible but unvalidated, and limited CNS penetration weakens it further. The safety information from the package insert is also incomplete.

**To proceed, the following is needed:**
- Preclinical evidence of MEK inhibition benefit in ALS models, including evidence of adequate CNS exposure
- Health Canada package insert warnings and contraindications, so that safety screening can proceed
- Detailed mechanism of action data
- A risk-benefit assessment for a chronic neurological indication, given the known toxicities of MEK inhibitors, including retinal toxicity
- Review of the interaction profile, especially the Major interactions, for patients with ALS who take multiple medications

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Cotellic (cobimetinib) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c387579e-cee0-4334-bd1e-73f93ac1bde6) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for COTELLIC added as a quotation | Added a sourced section | [COTELLIC — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00070061.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for COTELLIC added as a quotation | Added a sourced section | [COTELLIC — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00070269.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

