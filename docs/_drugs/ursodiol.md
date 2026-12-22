---
layout: default
title: Ursodiol
parent: Model Prediction Only (L5)
nav_order: 1141
evidence_level: L5
indication_count: 1
drugbank_id: DB01586
monitor_inn: "Ursodeoxycholic acid"
predicted_indications: ["homozygous familial hypercholesterolemia"]
last_modified_at: 2026-12-22
description: "Ursodiol: predicted new indication Homozygous familial hypercholesterolemia (evidence level L5). In Canada: 8 DINs (8 marketed)"
---

# Ursodiol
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

## Ursodiol: Homozygous familial hypercholesterolemia
{: .text-alpha }

## One-Sentence Summary

Ursodiol is a hydrophilic bile acid that is marketed in Canada as a single-ingredient product.
The TxGNN model predicts it may be relevant to **homozygous familial hypercholesterolemia** (prediction score 0.9986).
The data compiled for this report contain **no clinical trials and no publications** on this disease, so the prediction rests on the model alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Homozygous familial hypercholesterolemia |
| TxGNN Prediction Score | 0.9986 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 8 of 8) |
| Number of DINs | 8 (marketed: 8) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for ursodiol: "Ursodiol, a naturally occurring hydrophilic bile acid, derived from cholesterol, is present as a minor fraction of the total human bile acid pool. Oral administration of ursodiol increases this fraction in a dose related manner, to become the major biliary acid, replacing/displacing toxic concentrations of endogenous hydrophobic bile acids that tend to accumulate in cholestatic liver disease." ([DailyMed: ursodiol prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=61dcaec8-3acb-4ef0-afde-65a66e99afa7), label version 2026-10-30; accessed 2026-12-22.) The assessment below therefore relies on general pharmacology knowledge and should be read as weak and speculative.

Ursodiol (ursodeoxycholic acid) is a hydrophilic bile acid. It reduces intestinal cholesterol absorption and biliary cholesterol secretion. Modest LDL cholesterol lowering has been reported with bile acid therapy in cholestatic liver disease, mainly primary biliary cholangitis. This gives a loose biological reason to look at a cholesterol-related condition.

That finding cannot be extrapolated to homozygous familial hypercholesterolemia (HoFH). HoFH is driven by absent or severely impaired LDL receptor function. Any benefit that depends on upregulating hepatic LDL receptors is expected to be limited, particularly in receptor-negative patients. The TxGNN score is a model output and does not count as clinical evidence.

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
| 02273497 | PMS-URSODIOL C | URSODIOL | Marketed |
| 02273500 | PMS-URSODIOL C | URSODIOL | Marketed |
| 02426900 | GLN-URSODIOL | URSODIOL | Marketed |
| 02426919 | GLN-URSODIOL | URSODIOL | Marketed |
| 02472392 | JAMP-URSODIOL | URSODIOL | Marketed |
| 02472406 | JAMP-URSODIOL | URSODIOL | Marketed |
| 02544024 | NRA-URSODIOL | URSODIOL | Marketed |
| 02544032 | NRA-URSODIOL | URSODIOL | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

Health Canada records show ursodiol as marketed, with all of its licences valid and single-ingredient (no combination products). The licence table is generated separately by the site program. The local licence records carry no approved-indication text, dosage-form or manufacturer details, so these are not recorded in the local data.

---

## Safety Considerations

Please refer to the package insert for safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
No clinical trial or publication in the data compiled for this report studies ursodiol in homozygous familial hypercholesterolemia, so the evidence level is L5. The mechanistic link is weak, because HoFH depends on defective LDL receptor function, and the high model score alone does not justify moving forward.

**To proceed, the following is needed:**
- Mechanism-of-action data for ursodiol, to allow a proper mechanistic-link analysis
- Warnings and contraindications from the Health Canada package insert, which are needed for safety screening
- Any preclinical or clinical studies of ursodiol in HoFH or severe LDL receptor deficiency, including lipid-lowering data in receptor-negative models or patients
- Assessment of route and dosage-form compatibility for the proposed use

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-22 | "Detailed mechanism-of-action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: ursodiol prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=61dcaec8-3acb-4ef0-afde-65a66e99afa7) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

