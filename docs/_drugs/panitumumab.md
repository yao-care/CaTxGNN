---
layout: default
title: Panitumumab
parent: Model Prediction Only (L5)
nav_order: 703
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Panitumumab: predicted new indication Drug-induced osteoporosis (evidence level L5). Approved use: Metastatic malignant neoplasm of the colon"
monitor_inn: "PANITUMUMAB"
predicted_indications: ["drug-induced osteoporosis", "severe nonproliferative diabetic retinopathy"]
---

# Panitumumab
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **2** 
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

## Panitumumab: From Metastatic Colon Cancer to Drug-Induced Osteoporosis
{: .text-alpha }

## One-Sentence Summary

Panitumumab was originally used to treat metastatic malignant neoplasm of the colon.
The TxGNN model predicts it may be effective for **drug-induced osteoporosis**,
but currently there are **0 clinical trials** and **0 publications** supporting this direction, so the prediction rests on the computational model alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Metastatic malignant neoplasm of the colon |
| Predicted New Indication | Drug-induced osteoporosis |
| TxGNN Prediction Score | 0.9913 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for panitumumab: "The EGFR is a transmembrane glycoprotein that is a member of a subfamily of type I receptor tyrosine kinases, including EGFR, HER2, HER3, and HER4. EGFR is constitutively expressed in normal epithelial tissues, including the skin and hair follicle. […] Panitumumab binds specifically to EGFR on both normal and tumor cells, and competitively inhibits the binding of ligands for EGFR." ([DailyMed: Vectibix (panitumumab) prescribing information, Amgen, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e0fa4bca-f245-4d92-ae29-b0c630a315c2), label version 2026-06-23; accessed 2026-11-19.) Based on general knowledge, panitumumab is an anti-EGFR (epidermal growth factor receptor) monoclonal antibody. Its efficacy in metastatic colorectal cancer is established, and mechanistically it may influence bone biology.

EGFR signaling takes part in osteoblast differentiation and bone remodeling, so EGFR blockade could change bone turnover. The direction of the effect is unclear: blockade could impair osteoblast function, or it could reduce osteoclast-supporting signals. Panitumumab is also known to cause hypomagnesemia and hypocalcemia, which could harm bone health rather than help it.

The very high TxGNN score (0.9913) is a computational prediction only. No clinical trials or literature support or contradict it, and the predicted benefit is biologically unconvincing. The score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

**Second-ranked prediction:** Severe nonproliferative diabetic retinopathy (score 0.9905, Evidence Level L5, Hold). EGFR signaling has been linked to retinal angiogenesis, inflammation and vascular permeability, and crosstalk with the VEGF pathway gives a plausible but speculative link. However, panitumumab is a large systemic antibody with limited ocular penetration. It also carries ocular and skin toxicity (e.g., keratitis), so its safety profile in a chronic, non-oncologic diabetic population is unfavorable. No clinical evidence is available for this indication either.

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
| 02308487 | VECTIBIX | PANITUMUMAB | Marketed |
| 02308509 | VECTIBIX | PANITUMUMAB | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-panitumumab-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for VECTIBIX (DIN 02308487), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> VECTIBIX (panitumumab for injection) is indicated:
>  for the treatment of previously untreated patients with non-mutated (wild-type) RAS metastatic colorectal carcinoma (mCRC) in combination with FOLFOX (infusional 5- fluorouracil, leucovorin, and oxaliplatin).

Source: [VECTIBIX — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00063326.PDF), section 1 INDICATIONS; DIN 02308487; product monograph date 2021-10-25; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-panitumumab-1 -->

<!-- review:begin ca-lsmpcfr-20261225-panitumumab-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for VECTIBIX (DIN 02308487), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> VECTIBIX (panitumumab pour injection) est indiqué :
>  en association avec FOLFOX (5-fluorouracile, leucovorine et oxaliplatine en perfusion) pour le traitement des patients atteints d’un carcinome colorectal métastatique (CCRm) comportant le gène RAS non muté (type sauvage) qui n’ont reçu aucun traitement antérieur;

Source: [VECTIBIX — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00063678.PDF), section 1 INDICATIONS (French product monograph); DIN 02308487; product monograph date 2021-10-25; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-panitumumab-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (anti-EGFR monoclonal antibody) |
| Myelosuppression Risk | Please refer to the package insert warnings and precautions |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Electrolytes (especially magnesium and calcium) and skin and ocular toxicity; please also refer to the package insert |
| Handling Protection | Please refer to the package insert warnings and precautions |

---

## Safety Considerations

- **Drug Interactions**: 27 interactions were identified in total. Representative examples:
  - **Major**: Amiodarone, arsenic trioxide, bevacizumab, dofetilide, dronedarone, droperidol, aminolevulinic acid, irinotecan (including liposomal), levacetylmethadol
  - **Moderate**: Proton pump inhibitors (rabeprazole, omeprazole, dexlansoprazole, esomeprazole, lansoprazole, pantoprazole), methoxsalen, topical aminolevulinic acid, disopyramide, idelalisib
- **Other known concerns** (from the mechanistic assessment): hypomagnesemia, hypocalcemia, and ocular and skin toxicity.

Package insert warnings and contraindications for the Canadian products were not available. Please refer to the package insert for complete safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a computational score, with no supporting clinical trials or literature (Evidence Level L5). The biological direction of the effect is unclear, and known electrolyte disturbances (hypomagnesemia, hypocalcemia) may even worsen bone health. For the second prediction, diabetic retinopathy, limited ocular penetration and ocular and skin toxicity make the risk-benefit picture unfavorable.

**To proceed, the following is needed:**
- Canadian package insert warnings and contraindications (a blocking gap for safety screening)
- Detailed mechanism of action data (MOA)
- Preclinical or mechanistic studies of EGFR blockade on bone turnover
- A literature search for any clinical or observational data on anti-EGFR antibodies and bone density or fracture outcomes
- Review of the Canadian approved indication text for the two VECTIBIX DINs

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Vectibix (panitumumab) prescribing information, Amgen, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e0fa4bca-f245-4d92-ae29-b0c630a315c2) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for VECTIBIX added as a quotation | Added a sourced section | [VECTIBIX — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00063326.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for VECTIBIX added as a quotation | Added a sourced section | [VECTIBIX — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00063678.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

