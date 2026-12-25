---
layout: default
title: Difluprednate
parent: Model Prediction Only (L5)
nav_order: 282
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Difluprednate: predicted new indication Familial adrenal hypoplasia with absent pituitary luteinizing hormone (evidence level L5). Approved use: Eye pain and inflammation after ophthalmic surgery"
monitor_inn: "DIFLUPREDNATE"
predicted_indications: ["familial adrenal hypoplasia with absent pituitary luteinizing hormone", "seborrheic keratosis", "PAGOD syndrome", "vulvar inverted follicular keratosis", "adrenocortical insufficiency", "seborrheic dermatitis", "46,XY disorder of sex development", "necrobiosis lipoidica", "nephrotic syndrome", "iris disease"]
---

# Difluprednate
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

## Difluprednate: From Ocular Inflammation to Familial Adrenal Hypoplasia with Absent Pituitary Luteinizing Hormone
{: .text-alpha }

## One-Sentence Summary

Difluprednate is a potent topical corticosteroid (a glucocorticoid receptor agonist) used for eye pain and inflammation after eye surgery and for anterior uveitis.
The TxGNN model's top-ranked prediction is **familial adrenal hypoplasia with absent pituitary luteinizing hormone**, but **no clinical trials and no publications** support it. Only the tenth-ranked prediction, **iris disease**, has any literature (one animal study), and the highest-scoring candidates are model predictions only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Eye pain and inflammation after ophthalmic surgery; anterior uveitis (from pharmacology data; the Canadian licence record has no indication text) |
| Predicted New Indication | Familial adrenal hypoplasia with absent pituitary luteinizing hormone |
| TxGNN Prediction Score | 0.9996 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Difluprednate is a corticosteroid prodrug. Its active metabolite, difluoroprednisolone butyrate, binds the glucocorticoid receptor (NR3C1) with high affinity (reported Ki 0.78 nM). According to the Mechanism of Action section of the US FDA-approved prescribing information for difluprednate: "Corticosteroids inhibit the inflammatory response to a variety of inciting agents and may delay or slow healing. They inhibit edema, fibrin deposition, capillary dilation, leukocyte migration, capillary proliferation, fibroblast proliferation, deposition of collagen, and scar formation associated with inflammation. […] Difluprednate is structurally similar to other corticosteroids." ([DailyMed: Durezol (difluprednate) prescribing information, Sandoz Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ea520a27-f569-4b31-8bad-a25ad54b2caa), label version 2026-08-18; accessed 2026-11-19.) The receptor target is clear from its structure and pharmacology.

The predicted disease is a congenital condition involving adrenal and gonadotropin deficiency. The only plausible link is glucocorticoid-pathway similarity. Difluprednate is a topical ophthalmic emulsion with limited systemic exposure, so it is not a suitable replacement therapy for adrenal hypoplasia. The high score (0.9996) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

**Other predictions in the top 10 (all model-only, no trials or literature unless noted):**

| Rank | Predicted Indication | Score | Assessment |
|------|------|------|------|
| 2 | Seborrheic keratosis | 0.9996 | Weak rationale; benign proliferation, not typically steroid-responsive |
| 3 | PAGOD syndrome | 0.9993 | No plausible glucocorticoid mechanism; structural developmental syndrome |
| 4 | Vulvar inverted follicular keratosis | 0.9992 | Speculative benefit |
| 5 | Adrenocortical insufficiency | 0.9967 | Biologically coherent, but topical formulation and existing systemic steroids make it impractical |
| 6 | Seborrheic dermatitis | 0.9953 | Most biologically credible; topical steroids are an established class. Flagged as a research question |
| 7 | 46,XY disorder of sex development | 0.9947 | No direct rationale |
| 8 | Necrobiosis lipoidica | 0.9924 | Class-level rationale only; steroid benefit inconsistent |
| 9 | Nephrotic syndrome | 0.9921 | Requires systemic dosing; unsuited to a topical ophthalmic product |
| 10 | Iris disease | 0.9916 | One preclinical study; may overlap with the existing anterior uveitis indication. Research question |

## Literature Evidence

No literature was found for the top-ranked prediction. The only publication in the compiled data relates to the tenth-ranked prediction, iris disease:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [21182429](https://pubmed.ncbi.nlm.nih.gov/21182429/) | 2011 | Preclinical (animal PK) | J Ocul Pharmacol Ther | Pharmacokinetics and glucocorticoid receptor-binding activity of difluprednate ophthalmic emulsion in rabbits, compared with other ophthalmic agents. Indirect, non-clinical support only. |

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02415534 | DUREZOL | DIFLUPREDNATE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-difluprednate-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for DUREZOL (DIN 02415534), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> DUREZOL® (difluprednate) ophthalmic emulsion is indicated for the:
>  treatment of inflammation and pain associated with post-operative inflammation following cataract surgery

Source: [DUREZOL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00046451.PDF), section 1 INDICATIONS; DIN 02415534; product monograph date 2018-07-19; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-difluprednate-1 -->

<!-- review:begin ca-lsmpcfr-20261225-difluprednate-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for DUREZOL (DIN 02415534), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> L’émulsion ophtalmique DUREZOLMD (difluprédnate) est indiquée pour :
>  le traitement de l’inflammation et de la douleur associée à l’inflammation postopératoire après une opération de cataracte

Source: [DUREZOL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00046487.PDF), section 1 INDICATIONS (French product monograph); DIN 02415534; product monograph date 2018-07-19; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-difluprednate-1 -->

## Safety Considerations

- **Disease contraindications (knowledge-graph edges, not label text):** ocular hypertension, herpes simplex virus keratitis, ocular tuberculosis, and mycotic (fungal) corneal ulcer.
- **Drug interactions:** No drug-drug interactions were identified. The only pharmacology entry is its primary target, the glucocorticoid receptor (agonist).

Please refer to the package insert for the full warnings and contraindications, as label-based safety text was not available.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The top-ranked prediction rests on model score alone, with no trials or publications, and the mechanism is not practically applicable to a topical ophthalmic steroid. The most credible directions are seborrheic dermatitis (class-level rationale) and iris disease (which likely overlaps with the existing anterior uveitis use rather than being true repurposing); both remain research questions.

**To proceed, the following is needed:**
- Health Canada package insert warnings, contraindications and approved indication text (a blocking gap for safety screening)
- Detailed mechanism-of-action data
- For seborrheic dermatitis: a comparison against existing topical steroids and a route/formulation compatibility assessment
- For iris disease: clarification of whether it differs from the current labelled use, plus clinical (not only rabbit) data
- Route compatibility assessment for any candidate, since the available formulation is ophthalmic

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action text is not available in the data compiled for this report, but t" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Durezol (difluprednate) prescribing information, Sandoz Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ea520a27-f569-4b31-8bad-a25ad54b2caa) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for DUREZOL added as a quotation | Added a sourced section | [DUREZOL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00046451.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for DUREZOL added as a quotation | Added a sourced section | [DUREZOL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00046487.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

