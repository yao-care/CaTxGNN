---
layout: default
title: Ganirelix
parent: Model Prediction Only (L5)
nav_order: 426
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "GANIRELIX"
predicted_indications: ["hypertrichosis (disease)", "Ambras type hypertrichosis universalis congenita", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "isolated genetic hair shaft abnormality", "familial male-limited precocious puberty", "persistent fetal circulation syndrome", "aromatase excess syndrome", "centra precocious puberty 1", "familial isolated trichomegaly"]
description: "Ganirelix: predicted new indication Hypertrichosis (disease) (evidence level L5). In Canada: 1 DIN (1 marketed)"
---

# Ganirelix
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

## Ganirelix: Hypertrichosis (disease)
{: .text-alpha }

## One-Sentence Summary

Ganirelix is a GnRH receptor antagonist used to prevent premature ovulation in women undergoing ovarian stimulation during fertility treatment.
The TxGNN model predicts it may be effective for **hypertrichosis**, but **no clinical trials and no publications** were found to support this direction.
This is a model-only prediction, and the mechanistic rationale is weak.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Hypertrichosis (disease) |
| TxGNN Prediction Score | 0.9998 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

Ganirelix blocks the GnRH receptor (GNRHR) in the pituitary. This suppresses the release of LH and FSH and, downstream, the production of gonadal sex steroids. Its established use is short-term suppression of premature LH surges during ovarian stimulation.

The link to hypertrichosis is weak. Hypertrichosis is excess hair growth that is not driven by sex steroids, unlike hirsutism, so blocking the pituitary-gonadal axis has no clear rationale here. The high score comes from the TxGNN model (deep learning) and most likely reflects similarities the model learned between related hair phenotypes, not biological evidence or a real pharmacological connection.

Other top-ranked predictions are similarly weak. These include Ambras-type hypertrichosis, structural malformation syndromes, genetic hair shaft abnormalities, and trichomegaly. The more biologically adjacent candidates are:

- **Central precocious puberty**: the most plausible, since it involves early activation of the same axis. However, GnRH agonists are the standard of care, and ganirelix is a short-acting product, so its suitability for chronic suppression is uncertain.
- **Familial male-limited precocious puberty**: it is driven by activating LHCGR mutations downstream of the pituitary, so a GnRH antagonist alone would not be expected to work.
- **Aromatase excess syndrome**: ganirelix would not address peripheral aromatase activity, and aromatase inhibitors are more direct.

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
| 02245641 | ORGALUTRAN | GANIRELIX (GANIRELIX ACETATE) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-ganirelix-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for ORGALUTRAN (DIN 02245641), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> ORGALUTRAN® (ganirelix injection) is indicated for the prevention of premature LH surges in women undergoing controlled ovarian hyperstimulation (COH).

Source: [ORGALUTRAN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00078297.PDF), section 1 INDICATIONS; DIN 02245641; product monograph date 2025-01-10; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-ganirelix-1 -->

<!-- review:begin ca-lsmpcfr-20261225-ganirelix-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for ORGALUTRAN (DIN 02245641), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> ORGALUTRAN® (injection de ganirelix) est indiqué pour prévenir la formation de pics prématurés de LH chez les femmes soumises à une hyperstimulation ovarienne contrôlée (HOC).

Source: [ORGALUTRAN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00078502.PDF), section 1 INDICATIONS (French product monograph); DIN 02245641; product monograph date 2025-01-10; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-ganirelix-1 -->

## Safety Considerations

- **Drug Interactions**: Seven interaction records were compiled. Six are rated Moderate and involve other agents acting on the reproductive hormone axis:
  - Gonadorelin
  - Chorionic gonadotropin (human)
  - Menotropins
  - Triptorelin
  - Follitropin
  - Urofollitropin

  The seventh is a pharmacology record confirming that ganirelix acts on the GnRH₁ receptor.

Please refer to the package insert for warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a score from the TxGNN model (deep learning), which may reflect similarities the model learned between related diseases, not biological evidence. There are no trials or publications, and the mechanism does not support a role in hypertrichosis. The condition is not sex-steroid-driven, so GnRH antagonism has no clear rationale.

**To proceed, the following is needed:**
- A package insert review from Health Canada covering warnings, contraindications, dosage form, and approved indication
- Detailed mechanism-of-action data from DrugBank
- A literature and trial search for the more plausible hormone-axis indications, with central precocious puberty as the priority, compared against the established standards of care
- A route and formulation assessment, since ganirelix is a short-acting product intended for assisted reproduction

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for ORGALUTRAN added as a quotation | Added a sourced section | [ORGALUTRAN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00078297.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for ORGALUTRAN added as a quotation | Added a sourced section | [ORGALUTRAN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00078502.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

