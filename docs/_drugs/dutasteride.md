---
layout: default
title: Dutasteride
parent: Model Prediction Only (L5)
nav_order: 311
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Dutasteride: predicted new indication Ambras type hypertrichosis universalis congenita (evidence level L5). Approved use: Benign prostatic hyperplasia"
monitor_inn: "DUTASTERIDE"
predicted_indications: ["Ambras type hypertrichosis universalis congenita", "hypertrichosis (disease)", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "isolated genetic hair shaft abnormality", "hypotrichosis simplex of the scalp", "congenital hypotrichosis milia", "diffuse alopecia areata", "migraine with brainstem aura", "familial isolated trichomegaly"]
---

# Dutasteride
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

## Dutasteride: From Benign Prostatic Hyperplasia to Ambras Type Hypertrichosis Universalis Congenita
{: .text-alpha }

## One-Sentence Summary

Dutasteride is a 5-alpha-reductase inhibitor originally used to treat benign prostatic hyperplasia (BPH).
The TxGNN model predicts it may be effective for **Ambras type hypertrichosis universalis congenita**,
but **no clinical trials and no publications** currently support this prediction, so it rests on the model score alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Benign prostatic hyperplasia |
| Predicted New Indication | Ambras type hypertrichosis universalis congenita |
| TxGNN Prediction Score | 1.0000 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 13 of 16; dormant: 3) |
| Number of DINs | 16 (marketed: 13) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Dutasteride inhibits type 1 and type 2 5-alpha-reductase, the enzymes that convert testosterone into dihydrotestosterone (DHT). Lowering DHT shrinks the prostate, which is why it is used for BPH. This description reflects the drug's generally known pharmacology. According to the Mechanism of Action section of the US FDA-approved prescribing information for dutasteride: "Dutasteride inhibits the conversion of testosterone to DHT. DHT is the androgen primarily responsible for the initial development and subsequent enlargement of the prostate gland. Testosterone is converted to DHT by the enzyme 5 alpha-reductase, which exists as 2 isoforms, type 1 and type 2." ([DailyMed: dutasteride prescribing information, Strides Pharma Science Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c78d18cf-05df-4154-b2f9-39cc374ca9e3), label version 2026-08-27; accessed 2026-11-19.)

The link to the predicted indication is weak. Ambras syndrome is a genetic disorder (a chromosome 8q rearrangement affecting TRPS1 expression) and is not primarily driven by androgens. Reducing DHT is unlikely to correct the underlying defect. The very high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

Other top-ranked predictions are also of limited plausibility:

| Rank | Predicted Indication | Score | Evidence Level | Assessment |
|---|---|---|---|---|
| 2 | Hypertrichosis | 1.0000 | L5 | Usually androgen-independent; weak fit |
| 3 | Malformation syndrome with dental/periodontal component | 1.0000 | L5 | No plausible link; the TxGNN model (deep learning) score may reflect similarities learned between related diseases, not biological evidence |
| 4 | Syndrome with Dandy-Walker malformation | 1.0000 | L5 | No mechanistic rationale |
| 5 | Isolated genetic hair shaft abnormality | 1.0000 | L5 | Structural defect; indirect link |
| 8 | Diffuse alopecia areata | 0.9968 | L5 | Autoimmune; DHT suppression does not address it |

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

For the top prediction, currently no related literature available. The only publication retrieved across the top 10 predictions relates to diffuse alopecia areata (rank 8), and it addresses a different disease:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [41714473](https://pubmed.ncbi.nlm.nih.gov/41714473/) | 2026 | Review | American Journal of Clinical Dermatology | Narrative review of the pathophysiology, evaluation and treatment of androgenetic alopecia in women. It covers a different condition from alopecia areata, so it is only indirect evidence. |

## Canada Market Information

The table below lists each DIN with its current status in the DPD. Dosage form and approved indication text were not available in the data compiled for this report.

<!-- review:begin ca-lic-20261106-dutasteride-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Dutasteride has 16 valid single-ingredient authorizations in Canada." Removed: it described the products as single-ingredient or combination products in a way that did not match the Health Canada DPD data (the Health Canada Drug Product Database as of 2026-11-06). Revised 2026-11-24: the number of DINs and any reference to the earlier licence table, which showed only some of the DINs, were removed from the corrected sentence; the Quick Overview and the table under Canada Market Information show the current number and status of DINs. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261106-dutasteride-1 -->

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02247813 | AVODART | DUTASTERIDE | Marketed |
| 02372010 | JALYN | DUTASTERIDE; TAMSULOSIN HYDROCHLORIDE | Marketed |
| 02404206 | APO-DUTASTERIDE | DUTASTERIDE | Marketed |
| 02408287 | TEVA-DUTASTERIDE | DUTASTERIDE | Marketed |
| 02424444 | SANDOZ DUTASTERIDE | DUTASTERIDE | Marketed |
| 02428873 | MINT-DUTASTERIDE | DUTASTERIDE | Marketed |
| 02429012 | DUTASTERIDE | DUTASTERIDE | Marketed |
| 02443058 | DUTASTERIDE | DUTASTERIDE | Marketed |
| 02469308 | AURO-DUTASTERIDE | DUTASTERIDE | Marketed |
| 02485672 | AG-DUTASTERIDE | DUTASTERIDE | Marketed |
| 02490587 | NRA-DUTASTERIDE | DUTASTERIDE | Marketed |
| 02543990 | PRO-DUTASTERIDE | DUTASTERIDE | Marketed |
| 02546167 | JAMP DUTASTERIDE CAPSULES | DUTASTERIDE | Marketed |
| 02416298 | MED-DUTASTERIDE | DUTASTERIDE | Dormant |
| 02427753 | RIVA-DUTASTERIDE | DUTASTERIDE | Dormant |
| 02484870 | JAMP DUTASTERIDE | DUTASTERIDE | Dormant |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-dutasteride-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for AVODART (DIN 02247813), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Monotherapy: AVODART (dutasteride) is indicated for the treatment of symptomatic Benign Prostatic Hyperplasia (BPH) in men with enlarged prostates.
> Combination therapy: AVODART (dutasteride) in combination with the alpha blocker, tamsulosin, is indicated for the treatment of moderate to severe symptomatic BPH in men with enlarged prostates.

Source: [AVODART — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085747.PDF), section 1 INDICATIONS; DIN 02247813; product monograph date 2026-08-12; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-dutasteride-1 -->

<!-- review:begin ca-lsmpcfr-20261225-dutasteride-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for AVODART (DIN 02247813), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Monothérapie : AVODART (dutastéride) est indiqué pour le traitement de l’hyperplasie bénigne de la prostate (HBP) symptomatique chez les hommes qui présentent une augmentation du volume de la prostate.
> Traitement d’association : AVODART (dutastéride), en association avec la tamsulosine (un alphabloquant), est indiqué pour le traitement de l’HBP symptomatique modérée ou sévère chez les hommes qui présentent une augmentation du volume de la prostate.

Source: [AVODART — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086000.PDF), section 1 INDICATIONS (French product monograph); DIN 02247813; product monograph date 2026-08-12; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-dutasteride-1 -->

## Safety Considerations

- **Contraindications suggested by the knowledge graph** (model-derived, not label text): multiple system atrophy, postural orthostatic tachycardia syndrome, orthostatic hypotension, liver disease, gallbladder disease, priapism, intraoperative floppy iris syndrome.
- **Fetal risk**: 5-alpha-reductase inhibitors can disrupt male external genital development, which argues against use in developmental disorders.
- **Drug Interactions**: 100 interactions were identified. The ones rated Moderate are aprepitant, cimetidine, clarithromycin, clotrimazole and miconazole. Others have an unknown severity level, including calcitriol, pantoprazole, glimepiride, metformin, omeprazole, simvastatin, morphine and prednisone.

Please refer to the package insert for the full warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a very high model score but no clinical trials or literature. The mechanism is implausible for a genetic, largely androgen-independent condition, and the fetal developmental risk of 5-alpha-reductase inhibitors adds further concern. The evidence level is L5.

**To proceed, the following is needed:**
- A credible mechanistic rationale linking DHT suppression to TRPS1-related hypertrichosis
- Any preclinical or clinical evidence in Ambras syndrome or hypertrichosis
- Health Canada package insert warnings and contraindications, which are currently missing and block safety screening
- Detailed mechanism of action data
- A benefit-risk review for use in a congenital, possibly pediatric, population
- Consideration of better-supported candidates, since the only retrieved paper concerns androgenetic alopecia, a different disease from the predicted alopecia areata

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "single-ingredient"; revised 2026-11-24 to remove the DIN count and the reference to the earlier licence table | Corrected (revised 2026-11-24; earlier version kept in the record) | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-11-20 | "Detailed mechanism of action data was not available in the data compiled for this report, so this description reflects the drug's generally known pharmacology" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt (revised 2026-11-20; earlier version kept in the record) | [DailyMed: dutasteride prescribing information, Strides Pharma Science Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c78d18cf-05df-4154-b2f9-39cc374ca9e3) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for AVODART added as a quotation | Added a sourced section | [AVODART — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085747.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for AVODART added as a quotation | Added a sourced section | [AVODART — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086000.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

