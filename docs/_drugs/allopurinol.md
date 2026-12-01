---
layout: default
title: Allopurinol
parent: Model Prediction Only (L5)
nav_order: 37
evidence_level: L5
indication_count: 10
monitor_inn: "ALLOPURINOL"
predicted_indications: ["hepatic porphyria", "primitive portal vein thrombosis", "idiopathic copper-associated cirrhosis", "early-onset familial noncirrhotic portal hypertension", "hepatoportal sclerosis", "hepatopulmonary syndrome", "disorder of phenylalanine metabolism", "immune-mediated necrotizing myopathy", "antisynthetase syndrome", "inflammatory myopathy with abundant macrophages"]
last_modified_at: 2026-11-24
description: "Allopurinol: predicted new indication hepatic porphyria (evidence level L5). In Canada: 12 DINs (12 marketed)"
---

# Allopurinol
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

## Allopurinol: xanthine oxidase inhibitor → hepatic porphyria
{: .text-alpha }

## One-Sentence Summary

Allopurinol is a xanthine oxidase inhibitor listed in the Health Canada Drug Product Database (DPD) as single-ingredient products.
The TxGNN model predicts it may be effective for **hepatic porphyria**, but there are **no registered clinical trials** and only **2 publications** (a hypothesis paper and an animal study) that touch on the topic.
The evidence therefore rests on a model prediction.

<!-- review:begin ca-lic-20261201s-allopurinol-1 -->

> **Review correction (2026-12-01)**: Originally stated: "is a xanthine oxidase inhibitor that is marketed in Canada in 12 single-ingredient licences." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-allopurinol-1 -->

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | hepatic porphyria |
| TxGNN Prediction Score | 0.9995 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 12 of 12) |
| Number of DINs | 12 (marketed: 12) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for allopurinol: "Allopurinol is a structural analogue of the natural purine base, hypoxanthine. Allopurinol and its oxypurinol metabolite inhibitor xanthine oxidase, the enzyme responsible for the conversion of hypoxanthine to xanthine and of xanthine to uric acid, the end product of purine metabolism in humans." ([DailyMed: Aloprim (allopurinol) prescribing information, Mylan Institutional LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=10cc918f-aa44-415b-932d-2404695ac449), label version 2022-02-18; accessed 2026-11-19.) Allopurinol is generally known as a xanthine oxidase inhibitor that lowers uric acid production.

The link to hepatic porphyria is indirect and speculative. Older literature discusses effects of some drugs on hepatic haem metabolism and on 5-aminolevulinate synthase (ALAS), the rate-limiting enzyme of haem synthesis. A 2019 hypothesis paper proposes metabolic targeting of ALAS as a therapy for acute hepatic porphyrias. However, that paper does not test allopurinol in patients. Experimental reports also suggest allopurinol may modify porphyrin metabolism, so whether the effect would be beneficial or harmful is unresolved.

Because no cited study directly examines allopurinol in hepatic porphyria, the prediction should be treated as a hypothesis only.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [31443750](https://pubmed.ncbi.nlm.nih.gov/31443750/) | 2019 | Review (hypothesis) | Medical Hypotheses | Proposes targeting 5-ALAS via tryptophan or inhibition of haem use by tryptophan 2,3-dioxygenase as a therapy for acute hepatic porphyrias; allopurinol is not tested |
| [1567472](https://pubmed.ncbi.nlm.nih.gov/1567472/) | 1992 | Preclinical (animal) | Biochemical Pharmacology | Acute carbamazepine administration altered haem metabolism in rat liver, relevant to how drugs exacerbate hepatic porphyrias; not an allopurinol study |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00402796 | APO-ALLOPURINOL TABLETS | ALLOPURINOL | Marketed |
| 00402818 | APO-ALLOPURINOL TABLETS | ALLOPURINOL | Marketed |
| 00479799 | APO-ALLOPURINOL TABLETS | ALLOPURINOL | Marketed |
| 00555681 | ALLOPURINOL-100 | ALLOPURINOL | Marketed |
| 00555703 | ALLOPURINOL-300 | ALLOPURINOL | Marketed |
| 02130157 | ALLOPURINOL-200 | ALLOPURINOL | Marketed |
| 02396327 | MAR-ALLOPURINOL | ALLOPURINOL | Marketed |
| 02396335 | MAR-ALLOPURINOL | ALLOPURINOL | Marketed |
| 02396343 | MAR-ALLOPURINOL | ALLOPURINOL | Marketed |
| 02421593 | JAMP ALLOPURINOL | ALLOPURINOL | Marketed |
| 02421607 | JAMP ALLOPURINOL | ALLOPURINOL | Marketed |
| 02421615 | JAMP ALLOPURINOL | ALLOPURINOL | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The DINs in the table above are single-ingredient products; the table shows the current status of each in the DPD.

<!-- review:begin ca-lic-20261201s-allopurinol-2 -->

> **Review correction (2026-12-01)**: Originally stated: "All 12 licences are single-ingredient products and currently valid." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-allopurinol-2 -->

---

## Safety Considerations

- **Drug Interactions**: The interaction screening returned 100 records. Those graded Moderate include aluminum hydroxide, attapulgite, kaolin, magaldrate and sucralfate. Amoxicillin and chlorpropamide are graded Minor. Several others (for example metformin, omeprazole, pantoprazole, morphine, doxycycline) are of unknown severity.

Please refer to the package insert for warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is high, but no clinical trial or study directly tests allopurinol in hepatic porphyria. The mechanistic link is indirect, and the direction of effect (benefit or harm) is unresolved, so the evidence level is L5.

**To proceed, the following is needed:**
- Mechanism-of-action data for allopurinol
- Package insert warnings and contraindications from Health Canada
- Preclinical studies that directly test allopurinol on haem biosynthesis and porphyrin metabolism, with particular attention to the risk of exacerbating porphyria
- A review of whether any clinical reports exist on allopurinol use in patients with porphyria

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data for allopurinol is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Aloprim (allopurinol) prescribing information, Mylan Institutional LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=10cc918f-aa44-415b-932d-2404695ac449) |
| 2026-12-01 | „is a xanthine oxidase inhibitor that is marketed in Canada in 12 single-ingredient licenc…“ → „is a xanthine oxidase inhibitor listed in the Health Canada Drug Product Database (DPD) a…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-01 | „All 12 licences are single-ingredient products and currently valid.“ → „The DINs in the table above are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

