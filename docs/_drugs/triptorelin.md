---
layout: default
title: Triptorelin
parent: Model Prediction Only (L5)
nav_order: 951
drugbank_id: DB06825
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "TRIPTORELIN"
predicted_indications: ["hypertrichosis (disease)", "Ambras type hypertrichosis universalis congenita", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "isolated genetic hair shaft abnormality", "allergic urticaria", "familial male-limited precocious puberty", "familial isolated trichomegaly", "aromatase excess syndrome"]
description: "Triptorelin: predicted new indication Hypertrichosis (disease) (evidence level L5). In Canada: 4 DINs (4 marketed)"
---

# Triptorelin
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

## Triptorelin: Hypertrichosis (disease)
{: .text-alpha }

## One-Sentence Summary

Triptorelin is a gonadotropin-releasing hormone (GnRH) agonist that is marketed in Canada.
The TxGNN model predicts it may be useful for **hypertrichosis**, but **0 clinical trials** and only **1 publication** (a case report, which does not show a treatment benefit) were found.
The prediction therefore rests on the model score alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Hypertrichosis (disease) |
| TxGNN Prediction Score | 1.0000 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 4 of 4) |
| Number of DINs | 4 (marketed: 4) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for triptorelin: "Triptorelin is a synthetic decapeptide agonist analog of gonadotropin releasing hormone (GnRH). Comparative in vitro studies showed that triptorelin was 100-fold more active than native GnRH in stimulating luteinizing hormone release from monolayers of dispersed rat pituitary cells in culture and 20-fold more active than native GnRH in displacing 125 I-GnRH from pituitary receptor sites." ([DailyMed: Trelstar (triptorelin pamoate) prescribing information, Verity Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b1b84d62-a369-a4b7-5c41-dd1f553a18f3), label version 2026-06-30; accessed 2026-11-19.) Triptorelin is known as a GnRH agonist that suppresses gonadal sex steroids. Hypertrichosis, however, is excessive hair growth that is not tied to a clear hormonal-axis target of triptorelin.

No credible mechanistic link could be established. The only publication retrieved describes hypertrichosis caused by ciclosporin in a transgender woman who was also taking estradiol and triptorelin. In that report hypertrichosis is an adverse effect of a different drug, and it appeared despite androgen suppression. It does not suggest that triptorelin treats the condition.

The high model score is most likely an artifact of the model's inference and should not be read as clinical support.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [41822646](https://pubmed.ncbi.nlm.nih.gov/41822646/) | 2026 | Case report | Cureus | Generalised hypertrichosis developed after ciclosporin was started for severe plaque psoriasis in a 25-year-old transgender woman. She was also taking estradiol and triptorelin. Hypertrichosis was an adverse effect of ciclosporin, and the paper gives no evidence that triptorelin treats it. |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02240000 | TRELSTAR | TRIPTORELIN (TRIPTORELIN PAMOATE) | Marketed |
| 02243856 | TRELSTAR | TRIPTORELIN (TRIPTORELIN PAMOATE) | Marketed |
| 02389282 | DECAPEPTYL | TRIPTORELIN ACETATE | Marketed |
| 02412322 | TRELSTAR | TRIPTORELIN (TRIPTORELIN PAMOATE) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-triptorelin-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for TRELSTAR (DIN 02240000), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> TRELSTAR (triptorelin for injectable suspension) is indicated for:
> • The management and relief of chronic pain associated with endometriosis.
> • The palliative treatment of hormone dependent advanced carcinoma of the prostate gland (stage D2).

Source: [TRELSTAR — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085331.PDF), section 1 INDICATIONS; DIN 02240000; product monograph date 2026-07-14; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-triptorelin-1 -->

<!-- review:begin ca-lsmpcfr-20261225-triptorelin-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for TRELSTAR (DIN 02240000), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> TRELSTAR (triptoréline pour suspension injectable) est indiqué pour :
> • La prise en charge et le soulagement de la douleur chronique associée à l’endométriose.
> • Le traitement palliatif du cancer de la prostate hormono-dépendant à un stade avancé (stade D2).

Source: [TRELSTAR — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085547.PDF), section 1 INDICATIONS (French product monograph); DIN 02240000; product monograph date 2026-07-14; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-triptorelin-1 -->

## Safety Considerations

- **Drug Interactions**: 100 interactions were recorded. The most notable is **Dolasetron** (Major). Moderate interactions include several antidiabetic drugs (e.g. metformin, pioglitazone, glimepiride, chlorpropamide, acarbose, alogliptin, saxagliptin, canagliflozin, dapagliflozin, empagliflozin, dulaglutide, albiglutide). Others are clarithromycin, famotidine, loperamide, palonosetron, and the bowel-preparation agents bisacodyl, picosulfuric acid and polyethylene glycol.

Please refer to the package insert for warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The only evidence for this prediction is the model score. The single publication reports hypertrichosis as a side effect of another drug and gives no sign that triptorelin helps, and no clinical trials exist. With no study of triptorelin in this disease, the evidence level is L5.

**To proceed, the following is needed:**
- Mechanism of action data to assess whether any plausible link to hypertrichosis exists
- Package insert warnings and contraindications from Health Canada
- Any direct clinical or preclinical study of triptorelin in hypertrichosis, before further consideration

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available for this drug" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Trelstar (triptorelin pamoate) prescribing information, Verity Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b1b84d62-a369-a4b7-5c41-dd1f553a18f3) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for TRELSTAR added as a quotation | Added a sourced section | [TRELSTAR — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085331.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for TRELSTAR added as a quotation | Added a sourced section | [TRELSTAR — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085547.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

