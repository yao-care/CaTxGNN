---
layout: default
title: Finasteride
parent: Model Prediction Only (L5)
nav_order: 387
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
description: "Finasteride: predicted new indication Ambras type hypertrichosis universalis congenita (evidence level L5). Approved use: Benign prostatic hyperplasia"
monitor_inn: "FINASTERIDE"
predicted_indications: ["Ambras type hypertrichosis universalis congenita", "hypertrichosis (disease)", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "isolated genetic hair shaft abnormality", "familial isolated trichomegaly"]
---

# Finasteride
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **6** 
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

## Finasteride: From Benign Prostatic Hyperplasia to Ambras Type Hypertrichosis Universalis Congenita
{: .text-alpha }

## One-Sentence Summary

Finasteride was originally used to treat benign prostatic hyperplasia (BPH).
The TxGNN model predicts it may be effective for **Ambras type hypertrichosis universalis congenita**, but **no clinical trials and no publications** currently support this prediction.
The result is a model-based signal only, and it needs careful scrutiny before any further investment.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Benign prostatic hyperplasia |
| Predicted New Indication | Ambras type hypertrichosis universalis congenita |
| TxGNN Prediction Score | 0.9999 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs on record: at least 16; dormant: 3; cancelled: 1) |
| Number of DINs | at least 20 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for finasteride: "The development and enlargement of the prostate gland is dependent on the potent androgen, 5α-dihydrotestosterone (DHT). Type II 5α-reductase metabolizes testosterone to DHT in the prostate gland, liver and skin. […] Finasteride is a competitive and specific inhibitor of Type II 5α-reductase with which it slowly forms a stable enzyme complex." ([DailyMed: Proscar (finasteride) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6f988153-fc74-4ca4-b29a-111f750c4a4b), label version 2026-03-18; accessed 2026-11-19.) Based on known pharmacology, finasteride inhibits type II 5-alpha-reductase, which lowers dihydrotestosterone (DHT) in androgen-sensitive tissue. This is the basis of its use in BPH.

Ambras syndrome is a congenital hypertrichosis caused by genomic rearrangements affecting TRPS1 regulation, not by androgen excess. Lowering DHT would therefore not be expected to address the underlying cause. The mechanistic link is weak. The very high TxGNN score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

Other predictions in the same list show a similar pattern:

- **Hypertrichosis (rank 2):** Finasteride plausibly helps androgen-dependent hair conditions such as hirsutism and androgenetic alopecia. Non-androgen-dependent hypertrichosis does not follow this pathway, so the link is only partial.
- **Malformation syndromes with a dental component, Dandy-Walker malformation syndromes, isolated genetic hair shaft abnormality and familial isolated trichomegaly (ranks 3–6):** No plausible mechanism is evident, and no trials or literature were found.

---

## Clinical Trial Evidence

Currently no related clinical trials registered for Ambras type hypertrichosis universalis congenita.

---

## Literature Evidence

Currently no related literature available for the top predicted indication.

For context, the second-ranked prediction, hypertrichosis, has four publications. All are narrative reviews or methods papers, so they provide indirect background only and no controlled evidence of benefit:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [12942187](https://pubmed.ncbi.nlm.nih.gov/12942187/) | 2003 | Review | Der Hautarzt | Overview of hair disease therapy: finasteride for male pattern hair loss, laser hair removal for hypertrichosis and hirsutism |
| [12223963](https://pubmed.ncbi.nlm.nih.gov/12223963/) | 2002 | Review | Ann Dermatol Venereol | Work-up and treatment of adult hirsutism and hypertrichosis; hypertrichosis occurs in non-androgen-dependent areas and is often iatrogenic or metabolic |
| [10330884](https://pubmed.ncbi.nlm.nih.gov/10330884/) | 1999 | Review | Ther Umsch | Treatment advances in androgenetic alopecia and hirsutism |
| [12444520](https://pubmed.ncbi.nlm.nih.gov/12444520/) | 2002 | Methods paper | Der Hautarzt | TrichoScan digital hair analysis tool; not a clinical study of finasteride |

---

## Canada Market Information

Dosage form and indication text are not available in the data compiled for this report.

<!-- review:begin ca-lic-20261105-finasteride-1 -->

> **Review correction (2026-11-05)**: Originally stated: "Finasteride has 20 valid single-ingredient licenses in Canada, with no cancelled licenses. Dosage form and indication text are not available in the data compiled for this report." Removed: the number or status of DINs stated here did not match the Health Canada DPD data (the Health Canada Drug Product Database as of 2026-11-05). Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261105-finasteride-1 -->

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02238213 | PROPECIA | FINASTERIDE | Marketed |
| 02310112 | PMS-FINASTERIDE | FINASTERIDE | Marketed |
| 02320169 | PMS-FINASTERIDE | FINASTERIDE | Marketed |
| 02339471 | SANDOZ FINASTERIDE A | FINASTERIDE | Marketed |
| 02348500 | TEVA-FINASTERIDE | FINASTERIDE | Marketed |
| 02350270 | FINASTERIDE | FINASTERIDE | Marketed |
| 02355043 | ACH-FINASTERIDE | FINASTERIDE | Marketed |
| 02389878 | MINT-FINASTERIDE | FINASTERIDE | Marketed |
| 02405814 | AURO-FINASTERIDE | FINASTERIDE | Marketed |
| 02428148 | AURO-FINASTERIDE 1MG | FINASTERIDE | Marketed |
| 02445085 | FINASTERIDE | FINASTERIDE | Marketed |
| 02447541 | FINASTERIDE | FINASTERIDE | Marketed |
| 02447568 | FINASTERIDE | FINASTERIDE | Marketed |
| 02455013 | RIVA-FINASTERIDE | FINASTERIDE | Marketed |
| 02527847 | BIO-FINASTERIDE | FINASTERIDE | Marketed |
| 02537427 | MINT-FINASTERIDE | FINASTERIDE | Marketed |
| 02357224 | JAMP-FINASTERIDE | FINASTERIDE | Dormant |
| 02374404 | AG-FINASTERIDE | FINASTERIDE | Dormant |
| 02522489 | M-FINASTERIDE | FINASTERIDE | Dormant |
| 02322579 | SANDOZ FINASTERIDE | FINASTERIDE | Cancelled post market |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

The data contain only part of the DINs for this ingredient; the list may be incomplete.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-finasteride-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for PROPECIA (DIN 02238213), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> PROPECIA® (finasteride tablets) is a Type II 5α-reductase inhibitor, indicated for:
> • the treatment of male pattern hair loss (androgenetic alopecia) in men who have mild to moderate scalp hair loss of the vertex and anterior mid-scalp.

Source: [PROPECIA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00073610.PDF), section 1 INDICATIONS; DIN 02238213; product monograph date 2023-11-24; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-finasteride-1 -->

<!-- review:begin ca-lsmpcfr-20261225-finasteride-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for PROPECIA (DIN 02238213), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> PROPECIA® (comprimés de finastéride), un inhibiteur de la 5 α-réductase de type II, est indiqué pour :
> • le traitement de la calvitie commune (alopécie androgénogénétique) chez les hommes dont la perte des cheveux au vertex et dans la région antéro-médiane du crâne est légère ou modérée.

Source: [PROPECIA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00074052.PDF), section 1 INDICATIONS (French product monograph); DIN 02238213; product monograph date 2023-11-24; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-finasteride-1 -->

## Safety Considerations

- **Contraindications (from the TxGNN model (deep learning), not label text; may reflect similarities the model learned between related diseases, not biological evidence):** liver disease and gallbladder disease.
- **Pregnancy:** Finasteride carries a risk of feminizing male fetuses. Any use in developmental or congenital conditions is therefore inappropriate.
- **Drug Interactions:** A screening query returned 100 potential interacting drugs, but none has an assigned severity level. Examples include calcitriol, doxycycline, bupropion, metformin, omeprazole, morphine and acetylsalicylic acid. The list needs clinical review before drawing conclusions.

Please refer to the package insert for complete warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a high model score. There are no trials or publications, and the biology does not fit: Ambras syndrome is not driven by DHT. The mechanistic link is also weak for the other top predictions.

**To proceed, the following is needed:**
- Mechanism of action data and a documented biological rationale linking 5-alpha-reductase inhibition to TRPS1-related hypertrichosis
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Dosage form and approved indication details for the Canadian licenses
- Severity grading and clinical review of the drug interaction list
- A targeted literature search for finasteride in congenital hypertrichosis
- Consideration of hypertrichosis or other androgen-dependent hair conditions as better-supported alternatives, with the caveat that hirsutism evidence should not be extrapolated to hypertrichosis without a clear rationale

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "Finasteride has 20 valid single-ingredient licenses in Canada, with no cancelled licenses" | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Proscar (finasteride) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6f988153-fc74-4ca4-b29a-111f750c4a4b) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for PROPECIA added as a quotation | Added a sourced section | [PROPECIA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00073610.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for PROPECIA added as a quotation | Added a sourced section | [PROPECIA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00074052.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

