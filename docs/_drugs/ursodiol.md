---
layout: default
title: Ursodiol
parent: Model Prediction Only (L5)
nav_order: 1140
evidence_level: L5
indication_count: 1
drugbank_id: DB01586
monitor_inn: "Ursodeoxycholic acid"
predicted_indications: ["homozygous familial hypercholesterolemia"]
last_modified_at: 2026-12-23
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

Ursodiol is a hydrophilic bile acid (ursodeoxycholic acid) that is currently marketed in Canada.
The TxGNN model predicts it may be useful for **homozygous familial hypercholesterolemia**, with a score of **0.9986**.
The data compiled for this report contain **no clinical trials and no publications** on this disease, so the prediction rests on model output alone.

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

According to the Mechanism of Action section of the US FDA-approved prescribing information for ursodiol: "Ursodiol, a naturally occurring hydrophilic bile acid, derived from cholesterol, is present as a minor fraction of the total human bile acid pool. Oral administration of ursodiol increases this fraction in a dose related manner, to become the major biliary acid, replacing/displacing toxic concentrations of endogenous hydrophobic bile acids that tend to accumulate in cholestatic liver disease." ([DailyMed: ursodiol prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=61dcaec8-3acb-4ef0-afde-65a66e99afa7), label version 2026-10-30; accessed 2026-12-22.) The assessment below therefore rests on general pharmacological knowledge and should be read as speculative.

Ursodiol is a hydrophilic bile acid. It is known to reduce intestinal cholesterol absorption and biliary cholesterol secretion, which gives a plausible route to lower circulating cholesterol. LDL cholesterol reductions have mainly been reported in cholestatic liver disease, and those findings do not show an effect in familial hypercholesterolemia.

Homozygous familial hypercholesterolemia is driven by severely deficient or absent LDL receptor function. Any benefit that depends on upregulating hepatic LDL receptors is therefore expected to be limited, and no direct mechanism addressing the underlying defect is apparent. The very high model score should not be read as mechanistic support. The mechanistic link is weak.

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

Ursodiol is marketed in Canada, and the local records list valid single-ingredient licences only (no combination products). The records do not include dosage form or approved indication text, so no product-level table is shown here.

---

<!-- review:begin ca-lsmpc-20261225-ursodiol-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for PMS-URSODIOL C (DIN 02273497), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> pms-URSODIOL C (ursodiol tablets, USP), also known as ursodeoxycholic acid (UDCA) is indicated for:
> • the management of cholestatic liver diseases, such as primary biliary cirrhosis (PBC).

Source: [PMS-URSODIOL C — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00072506.PDF), section 1 INDICATIONS; DIN 02273497; product monograph date 2023-09-11; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-ursodiol-1 -->

<!-- review:begin ca-lsmpcfr-20261225-ursodiol-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for PMS-URSODIOL C (DIN 02273497), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> pms—URSODIOL C (comprimés d’ursodiol), également connu sous le nom d’acide ursodéoxycholique (AUDC), sont indiqués pour :
> • le traitement des cholestases hépatiques, comme la cirrhose biliaire primitive (CBP).

Source: [PMS-URSODIOL C — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00072703.PDF), section 1 INDICATIONS (French product monograph); DIN 02273497; product monograph date 2023-09-11; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-ursodiol-1 -->

## Safety Considerations

Please refer to the package insert for safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
- The prediction has a high model score (0.9986), but no clinical trial or publication in the compiled data studies this disease, so the evidence level is L5.
- The mechanistic link is weak, because the disease is driven by absent or severely deficient LDL receptor function.

**To proceed, the following is needed:**
- Retrieval and review of the Health Canada package insert warnings and contraindications.
- Detailed mechanism of action data.
- A targeted literature and trial search on ursodiol's effects on LDL cholesterol in homozygous familial hypercholesterolemia, including preclinical or mechanistic studies.
- Assessment of whether any plausible mechanism works independently of LDL receptor function.
- Review of the existing dosage forms against the route and dose that would be needed.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-22 | "Detailed mechanism-of-action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: ursodiol prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=61dcaec8-3acb-4ef0-afde-65a66e99afa7) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for PMS-URSODIOL C added as a quotation | Added a sourced section | [PMS-URSODIOL C — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00072506.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for PMS-URSODIOL C added as a quotation | Added a sourced section | [PMS-URSODIOL C — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00072703.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

