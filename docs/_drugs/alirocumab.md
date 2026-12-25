---
layout: default
title: Alirocumab
parent: Model Prediction Only (L5)
nav_order: 35
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Alirocumab: predicted new indication Ichthyosis, X-linked, without steroid sulfatase deficiency (evidence level L5). Approved use: Dyslipidemia and atherosclerotic disease (syndromic dyslipidemia…"
monitor_inn: "Alirocumab"
predicted_indications: ["ichthyosis, X-linked, without steroid sulfatase deficiency", "disorder of other vitamins and cofactors metabolism and transport", "xanthomatosis (disease)", "46,XY disorder of sexual development due to dihydrotestosterone backdoor pathway biosynthesis defect", "cholesterol catabolic process disease", "46,XY disorder of sex development due to a cholesterol synthesis defect", "dappled diaphyseal dysplasia", "neutral lipid storage disease", "3-hydroxyacyl-CoA dehydrogenase deficiency", "spastic paraplegia-optic atrophy-neuropathy and spastic paraplegia-optic atrophy-neuropathy-related disorder"]
---

# Alirocumab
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

## Alirocumab: From Dyslipidemia and Atherosclerosis to Ichthyosis, X-linked, without Steroid Sulfatase Deficiency
{: .text-alpha }

## One-Sentence Summary

Alirocumab is a PCSK9-inhibiting monoclonal antibody, originally used to lower cholesterol in dyslipidemia and atherosclerotic disease.
The TxGNN model predicts it may be effective for **X-linked ichthyosis (without steroid sulfatase deficiency)**,
but **no clinical trials and no publications** currently support this prediction, so it is a model-only signal.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Dyslipidemia and atherosclerotic disease (syndromic dyslipidemia, arteriosclerosis disorder, atherosclerosis, arteriolosclerosis); the Canadian licence records contain no indication text |
| Predicted New Indication | Ichthyosis, X-linked, without steroid sulfatase deficiency |
| TxGNN Prediction Score | 0.9943 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 3 of 3) |
| Number of DINs | 3 (marketed: 3) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for alirocumab: "Alirocumab is a human monoclonal antibody that binds to proprotein convertase subtilisin kexin type 9 (PCSK9). PCSK9 binds to the low-density lipoprotein (LDL) receptors (LDLR) on the surface of hepatocytes to promote LDLR degradation within the liver." ([DailyMed: Praluent (alirocumab) prescribing information, Regeneron Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7bcfbac2-e8ac-4569-8edc-bcde3b1fd172), label version 2026-07-16; accessed 2026-11-19.) Based on known information, alirocumab is a fully human antibody that binds PCSK9 (proprotein convertase subtilisin/kexin type 9). Blocking PCSK9 increases the number of LDL receptors available on liver cells and lowers circulating LDL cholesterol. Its efficacy in lipid lowering is established.

The link to the predicted indication is weak. X-linked ichthyosis is a skin disorder associated with cholesterol sulfate accumulation. No supported pathway connecting PCSK9 inhibition to this condition is evident from the available data. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence; it should not be read as evidence of benefit.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02453819 | PRALUENT | ALIROCUMAB | Marketed |
| 02453835 | PRALUENT | ALIROCUMAB | Marketed |
| 02547732 | PRALUENT | ALIROCUMAB | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-alirocumab-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for PRALUENT (DIN 02453819), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> 4. Dosage and Administration
> 7. Warnings and Precautions, 7.1.3 Pediatrics

Source: [PRALUENT — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086777.PDF), section 1 INDICATIONS; DIN 02453819; product monograph date 2026-11-20; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-alirocumab-1 -->

## Safety Considerations

- **Drug Interactions**: The interaction query completed and returned one entry, which is a pharmacological target relationship rather than a drug-drug interaction. Alirocumab binds its target, PCSK9 (human). No interacting drugs with a defined severity level were identified.

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a model score alone. There are no trials or publications for this disease, and the mechanistic link between PCSK9 inhibition and X-linked ichthyosis is speculative.

**To proceed, the following is needed:**
- Any preclinical or clinical evidence linking PCSK9 inhibition to the pathophysiology of X-linked ichthyosis
- Mechanism of action data and Health Canada package insert warnings and contraindications, to support safety screening
- Route compatibility assessment, since this is a skin disease and alirocumab is a systemic injectable
- Comparison with other predicted indications. For example, xanthomatosis has indirect, case-level literature and a plausible LDL-lowering rationale, and "cholesterol catabolic process disease" has review-level literature, though that largely overlaps with alirocumab's existing lipid-lowering use.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Praluent (alirocumab) prescribing information, Regeneron Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7bcfbac2-e8ac-4569-8edc-bcde3b1fd172) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for PRALUENT added as a quotation | Added a sourced section | [PRALUENT — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086777.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

