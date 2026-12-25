---
layout: default
title: Pinaverium
parent: Model Prediction Only (L5)
nav_order: 738
drugbank_id: DB09090
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Pinaverium: predicted new indication Benign prostatic hyperplasia (evidence level L5). Approved use: Not stated in the Health Canada licence data compiled for this report…"
monitor_inn: "Pinaverium"
predicted_indications: ["benign prostatic hyperplasia (disease)"]
---

# Pinaverium
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **1** 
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

## Pinaverium: From Irritable Bowel Syndrome to Benign Prostatic Hyperplasia
{: .text-alpha }

## One-Sentence Summary

Pinaverium is a gut-selective calcium channel blocker, generally used for irritable bowel syndrome (IBS) and related gastrointestinal spasm. The TxGNN model predicts it may be effective for **Benign Prostatic Hyperplasia (BPH)**. At present there are **no registered clinical trials and no publications** supporting this direction, so it rests on a computational prediction alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the Health Canada licence data compiled for this report (general pharmacology: IBS / gastrointestinal spasm) |
| Predicted New Indication | Benign prostatic hyperplasia |
| TxGNN Prediction Score | 0.9922 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 4 of 4) |
| Number of DINs | 4 (marketed: 4) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

Currently, detailed mechanism of action data is not available in the data compiled for this report. Based on general pharmacology, pinaverium is a gastrointestinal-selective L-type calcium channel blocker with antimuscarinic-like effects in the gut. Its established use is in IBS.

Calcium channel blockade could plausibly reduce smooth muscle tone in the prostate, bladder neck and urethra, which is relevant to lower urinary tract symptoms in BPH. This is a hypothesis only, inferred from general pharmacology rather than from supplied evidence.

There is also an important caveat. Pinaverium is highly gut-selective and poorly absorbed systemically, so it is unclear whether it would reach adequate concentrations in genitourinary tissue. The high TxGNN score (0.9922) is a computational output and is not clinical evidence.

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
| 01950592 | DICETEL | PINAVERIUM BROMIDE | Marketed |
| 02230684 | DICETEL | PINAVERIUM BROMIDE | Marketed |
| 02469677 | PINAVERIUM | PINAVERIUM BROMIDE | Marketed |
| 02469685 | PINAVERIUM | PINAVERIUM BROMIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The DINs in the table above are single-ingredient products; the table shows the current status of each in the DPD.

<!-- review:begin ca-lic-20261201s-pinaverium-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All four licences are valid single-ingredient products." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-pinaverium-1 -->

---

<!-- review:begin ca-lsmpc-20261225-pinaverium-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for DICETEL (DIN 01950592), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> DICETEL® (pinaverium bromide) is indicated:
> - for the treatment and relief of symptoms associated with irritable bowel syndrome (IBS):
> abdominal pain, bowel disturbances and intestinal discomfort.
> - for the treatment of symptoms related to functional disorders of the biliary tract.

Source: [DICETEL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00028699.PDF), section 1 INDICATIONS; DIN 01950592; product monograph date 2014-12-18; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-pinaverium-1 -->

<!-- review:begin ca-lsmpcfr-20261225-pinaverium-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for DICETEL (DIN 01950592), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> DICETEL (bromure de pinavérium) est indiqué :
> ­ pour le traitement et le soulagement des symptômes associés au syndrome du côlon irritable (SCI), à savoir : douleurs abdominales, troubles du fonctionnement intestinal et sensation d'inconfort intestinal.

Source: [DICETEL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00030018.PDF), section 1 INDICATIONS (French product monograph); DIN 01950592; product monograph date 2014-12-18; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-pinaverium-1 -->

## Safety Considerations

Please refer to the package insert for safety information. No drug-interaction records were found in the data compiled for this report.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by a model score, with no clinical trials or publications. The mechanistic link is hypothetical, and pinaverium's poor systemic absorption raises doubt that it could act on prostatic tissue. Safety label data are also missing.

**To proceed, the following is needed:**
- Health Canada package insert (warnings, contraindications, approved indications, dosage forms), which is a blocking gap for safety screening
- Mechanism of action data from DrugBank
- Pharmacokinetic data on genitourinary tissue exposure
- Preclinical or early-phase studies on prostatic or urethral smooth muscle effects
- Comparison against established BPH therapies (alpha-blockers, 5-alpha-reductase inhibitors) to define any added value
- Assessment of route and formulation compatibility

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | „All four licences are valid single-ingredient products.“ → „The DINs in the table above are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for DICETEL added as a quotation | Added a sourced section | [DICETEL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00028699.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for DICETEL added as a quotation | Added a sourced section | [DICETEL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00030018.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

