---
layout: default
title: Brolucizumab
parent: Model Prediction Only (L5)
nav_order: 127
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
description: "Brolucizumab: predicted new indication mitochondrial oxidative phosphorylation disorder due to nuclear DNA anomalies (evidence level L5). Approved use: Macular degeneration"
monitor_inn: "BROLUCIZUMAB"
predicted_indications: ["mitochondrial oxidative phosphorylation disorder due to nuclear DNA anomalies", "esophageal varices without bleeding", "esophageal varices with bleeding", "exocrine pancreatic insufficiency"]
---

# Brolucizumab
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **4** 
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

## Brolucizumab: From Macular Degeneration to Mitochondrial Oxidative Phosphorylation Disorder Due to Nuclear DNA Anomalies
{: .text-alpha }

## One-Sentence Summary

Brolucizumab is an anti-VEGF-A antibody fragment given by intravitreal injection, originally used to treat macular degeneration.
The TxGNN model predicts it may be effective for **mitochondrial oxidative phosphorylation disorder due to nuclear DNA anomalies**,
but there are currently **0 clinical trials** and **0 publications** supporting this direction, so the prediction rests on the model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Macular degeneration |
| Predicted New Indication | Mitochondrial oxidative phosphorylation disorder due to nuclear DNA anomalies |
| TxGNN Prediction Score | 0.9967 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for brolucizumab: "Brolucizumab is a human VEGF inhibitor. Brolucizumab binds to the three major isoforms of VEGF-A (e.g., VEGF 110, VEGF 121, and VEGF 165 ), thereby preventing interaction with receptors VEGFR-1 and VEGFR-2. By inhibiting VEGF-A, brolucizumab suppresses endothelial cell proliferation, neovascularization, and vascular permeability." ([DailyMed: Beovu (brolucizumab) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5d1dc1fa-a2d3-46ed-9e9a-c1a036590d3d), label version 2026-10-26; accessed 2026-11-19.) Based on general knowledge, brolucizumab is a single-chain antibody fragment (scFv) that inhibits VEGF-A. It is given by intravitreal injection, and its efficacy in macular degeneration comes from reducing abnormal blood vessel growth and leakage in the retina.

For the predicted indication, no mechanistic link is established. Primary mitochondrial oxidative phosphorylation disorders arise from nuclear DNA defects in respiratory chain subunits or assembly factors. VEGF-A inhibition does not address this pathology. The high score (0.9967) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence, and because the annotated mechanism is missing, it cannot be cross-checked.

Practical concerns also apply. Systemic VEGF blockade in a multisystem metabolic disease would raise safety questions, and intravitreal dosing is unlikely to reach relevant tissues beyond the eye.

**Other predicted indications (all L5, all Hold):**

| Predicted Indication | TxGNN Score | Assessment |
|------|------|------|
| Esophageal varices without bleeding | 0.9912 | Only an indirect theoretical link (VEGF-driven angiogenesis in portal hypertension). Systemic exposure from an intravitreal agent is doubtful, and anti-VEGF class bleeding and GI perforation risks are a concern. |
| Esophageal varices with bleeding | 0.9912 | Same theoretical rationale, but anti-VEGF agents carry hemorrhagic risk. Established standard care exists, and there is no rationale for use in the acute setting. |
| Exocrine pancreatic insufficiency | 0.9907 | No credible mechanistic link. The condition results from loss of pancreatic enzyme secretion, which VEGF-A inhibition does not restore. |

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02496976 | BEOVU | BROLUCIZUMAB | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-brolucizumab-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for BEOVU (DIN 02496976), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> BEOVU® (brolucizumab injection) is indicated for:
> • The treatment of neovascular (wet) age-related macular degeneration (AMD).
> • The treatment of diabetic macular edema (DME).

Source: [BEOVU — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00077080.PDF), section 1 INDICATIONS; DIN 02496976; product monograph date 2024-09-13; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-brolucizumab-1 -->

<!-- review:begin ca-lsmpcfr-20261225-brolucizumab-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for BEOVU (DIN 02496976), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> BEOVUMD (injection de brolucizumab) est indiqué pour :
> • le traitement de la forme néovasculaire (humide) de la dégénérescence maculaire liée à l’âge (DMLA);
> • le traitement de l’œdème maculaire diabétique (OMD).

Source: [BEOVU — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00077302.PDF), section 1 INDICATIONS (French product monograph); DIN 02496976; product monograph date 2024-09-13; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-brolucizumab-1 -->

## Safety Considerations

- **Contraindications suggested by the knowledge graph (not label text):** uveitis, iris disease, ciliary body disease, panuveitis, eye infectious disease, conjunctivitis. These come from drug-disease contraindication edges and should be verified against the official product monograph.
- **Class-level concerns for the predicted indications:** anti-VEGF therapy is associated with bleeding, thromboembolic events and GI perforation risk. These are especially relevant for esophageal varices.

No drug interaction records were found. For full warnings and contraindications, please refer to the package insert.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
All four predictions are supported only by the TxGNN model (deep learning) score, which may reflect similarities the model learned between related diseases, not biological evidence, with no clinical trials or publications. No credible mechanistic link exists for any of them, and the intravitreal route and class bleeding risks argue against repurposing.

**To proceed, the following is needed:**
- Health Canada product monograph warnings and contraindications (currently a blocking gap for safety screening)
- Mechanism of action data from DrugBank, to enable a proper mechanistic-link analysis
- Any preclinical or clinical evidence linking VEGF-A inhibition to the predicted conditions
- Route compatibility assessment, since systemic delivery would be needed for most predicted indications

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Beovu (brolucizumab) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5d1dc1fa-a2d3-46ed-9e9a-c1a036590d3d) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for BEOVU added as a quotation | Added a sourced section | [BEOVU — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00077080.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for BEOVU added as a quotation | Added a sourced section | [BEOVU — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00077302.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

