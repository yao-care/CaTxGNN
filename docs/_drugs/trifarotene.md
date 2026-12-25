---
layout: default
title: Trifarotene
parent: Model Prediction Only (L5)
nav_order: 945
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Trifarotene: predicted new indication Zinc, elevated plasma (evidence level L5). Approved use: Acne (acne vulgaris)"
monitor_inn: "Trifarotene"
predicted_indications: ["zinc, elevated plasma", "pyogenic arthritis-pyoderma gangrenosum-acne syndrome"]
---

# Trifarotene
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

## Trifarotene: From Acne to zinc, elevated plasma
{: .text-alpha }

## One-Sentence Summary

Trifarotene is a topical retinoid originally used to treat acne.
The TxGNN model (deep learning) predicts it may be effective for **zinc, elevated plasma**, but this is a model prediction only, with **0 clinical trials** and **0 publications** supporting it.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Acne (acne vulgaris) |
| Predicted New Indication | Zinc, elevated plasma |
| TxGNN Prediction Score | 0.9940 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

Trifarotene is a selective retinoic acid receptor gamma (RARγ) agonist. The data compiled for this report also list activity at RARα and RARβ. It is applied to the skin as a 0.005% cream. Its high metabolic instability suggests limited systemic exposure. According to the Mechanism of Action section of the US FDA-approved prescribing information for trifarotene: "Trifarotene is an agonist of retinoic acid receptors (RAR), with particular activity at the gamma subtype of RAR. Stimulation of RAR results in modulation of target genes which are associated with various processes, including cell differentiation and mediation of inflammation." ([DailyMed: Aklief (trifarotene) prescribing information, Galderma Laboratories, L.P.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=62d910db-85a6-4696-b69b-4bd2f3080cfc), label version 2024-09-16; accessed 2026-11-20.)

Its acne use makes mechanistic sense: retinoids normalise keratinocyte differentiation in the hair follicle. No plausible mechanistic link to elevated plasma zinc was identified, and a topical agent with minimal systemic exposure is an unlikely way to change a blood mineral level. The prediction should be regarded as a statistical output of the TxGNN model (deep learning), which may reflect similarities the model learned between related diseases, not biological evidence, and not a mechanistically supported hypothesis.

Other predicted indications were also reviewed. All have only model-prediction support (L5) and no clinical trials or publications. The most biologically coherent one is **pyogenic arthritis-pyoderma gangrenosum-acne (PAPA) syndrome** (score 0.9932), because it includes severe acne. However, its autoinflammatory drivers (PSTPIP1 mutations, IL-1 pathway) are not targeted by RARγ agonism.

---

## Clinical Trial Evidence

Currently no related clinical trials registered for the predicted indication.

(Trifarotene itself completed Phase 3 trials in acne vulgaris, including the long-term safety study [NCT02189629](https://clinicaltrials.gov/study/NCT02189629). These relate to the original indication, not the predicted one.)

---

## Literature Evidence

Currently no related literature available.

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02494175 | AKLIEF | TRIFAROTENE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-trifarotene-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for AKLIEF (DIN 02494175), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> AKLIEF (Trifarotene 50 mcg/g) topical cream is indicated for the topical treatment of acne vulgaris of the face and/or trunk in patients 12 years of age and older.

Source: [AKLIEF — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00054047.PDF), section 1 INDICATIONS; DIN 02494175; product monograph date 2019-11-25; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-trifarotene-1 -->

<!-- review:begin ca-lsmpcfr-20261225-trifarotene-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for AKLIEF (DIN 02494175), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> AKLIEF (crème topique de trifarotène 50 mcg/g) est indiqué pour le traitement topique de l'acné vulgaire sur le visage et/ou le tronc chez les patients de 12 ans et plus.

Source: [AKLIEF — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00054310.PDF), section 1 INDICATIONS (French product monograph); DIN 02494175; product monograph date 2019-11-25; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-trifarotene-1 -->

## Safety Considerations

- **Drug Interactions**: No drug-drug interactions are listed in the compiled data. The three entries returned are pharmacological target bindings, not interactions: trifarotene binds retinoic acid receptors α, β and γ (RARA, RARB, RARG).
- **Systemic exposure**: Trifarotene is highly metabolically unstable, so systemic exposure is expected to be limited when used topically.

Please refer to the package insert for warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a TxGNN model (deep learning) score alone, which may reflect similarities the model learned between related diseases, not biological evidence. There are no clinical trials, no literature and no plausible mechanistic link. A topical, minimally absorbed agent is poorly suited to altering plasma zinc levels.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Detailed mechanism-of-action data
- A biological rationale connecting RAR agonism to zinc homeostasis, plus preclinical or observational evidence
- Consideration of alternative candidates closer to the original indication (e.g., the acne component of PAPA syndrome), which would still require clinical evidence

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-20 | "Detailed mechanism-of-action data are not otherwise available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Aklief (trifarotene) prescribing information, Galderma Laboratories, L.P.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=62d910db-85a6-4696-b69b-4bd2f3080cfc) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for AKLIEF added as a quotation | Added a sourced section | [AKLIEF — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00054047.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for AKLIEF added as a quotation | Added a sourced section | [AKLIEF — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00054310.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

