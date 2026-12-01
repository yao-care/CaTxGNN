---
layout: default
title: Nitrous Oxide
parent: Model Prediction Only (L5)
nav_order: 662
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Nitrous Oxide: predicted new indication Benign prostatic hyperplasia (disease) (evidence level L5). Approved use: Not specified in the licence data (product names such as \"Analgesic G…"
monitor_inn: "NITROUS OXIDE"
predicted_indications: ["benign prostatic hyperplasia (disease)"]
---

# Nitrous Oxide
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

## Nitrous Oxide: From Analgesic/Anxiolytic Gas to Benign Prostatic Hyperplasia
{: .text-alpha }

## One-Sentence Summary

Nitrous oxide is an inhaled gas used for analgesia and anxiety relief, listed in the Health Canada Drug Product Database (DPD).
The TxGNN model predicts it may be effective for **benign prostatic hyperplasia (BPH)**, but the support is weak: **1 clinical trial** (indirect, procedural) and **1 publication** (a case report) are available, and neither tests BPH treatment.

<!-- review:begin ca-lic-20261201s-nitrous_oxide-1 -->

> **Review correction (2026-12-01)**: Originally stated: "marketed in Canada under 6 licences." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-nitrous_oxide-1 -->

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not specified in the licence data (product names such as "Analgesic Gas" suggest analgesic use) |
| Predicted New Indication | Benign prostatic hyperplasia (disease) |
| TxGNN Prediction Score | 0.9952 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 6 of 6) |
| Number of DINs | 6 (marketed: 6) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

Currently, detailed mechanism of action data is not available in the compiled data. Based on general pharmacology, nitrous oxide is an NMDA-receptor antagonist and an inhaled anxiolytic and analgesic.

A credible mechanistic link to BPH is lacking. Nitrous oxide has no known effect on prostate growth, androgen signalling, or the smooth muscle tone of the lower urinary tract. The high TxGNN score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence, and is not backed by pharmacological rationale.

The only real connection is procedural. Nitrous oxide is used to control anxiety and pain during prostate procedures such as transrectal biopsy. That is symptom or procedural support, not treatment of the underlying disease.

---

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT05803096](https://clinicaltrials.gov/study/NCT05803096) | Phase 4 | Completed | 143 | Self-administered nitrous oxide during transrectal prostate biopsy to reduce anxiety and pain. It addresses procedural comfort, not BPH outcomes (e.g. symptom score, prostate volume, urinary flow). Relevance: indirect only. |

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [9223887](https://pubmed.ncbi.nlm.nih.gov/9223887/) | 1997 | Case report | Masui (Japanese Journal of Anesthesiology) | Anaesthetic management of a patient with pure autonomic failure undergoing suprapubic prostatectomy. It describes anaesthesia care, not a therapeutic effect on BPH. |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00572845 | NITROUS OXIDE 100% | NITROUS OXIDE | Marketed |
| 00693596 | LIQUI-MED ANALGESIC GAS | NITROUS OXIDE; OXYGEN | Marketed |
| 02014467 | NITROUS OXIDE USP | NITROUS OXIDE | Marketed |
| 02071010 | ALNOX GAS | NITROUS OXIDE; OXYGEN | Marketed |
| 02154757 | MEOPA | NITROUS OXIDE; OXYGEN | Marketed |
| 02154811 | NITROUS OXIDE U.S.P. | NITROUS OXIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The table above lists each DIN with its current status in the DPD.

<!-- review:begin ca-lic-20261106-nitrous_oxide-1 -->

> **Review correction (2026-11-24)**: Originally stated: "A sixth licence, ALNOX GAS (DIN 02071010), is also valid. All 6 licences are single-ingredient products." Removed: the number or status of DINs stated here did not match the Health Canada DPD data (the Health Canada Drug Product Database as of 2026-11-06). The Quick Overview and the table under Canada Market Information show the current number and status of DINs. Revised 2026-11-24: the number of DINs and any reference to the earlier licence table, which showed only some of the DINs, were removed from the corrected sentence. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261106-nitrous_oxide-1 -->

---

## Safety Considerations

- **Drug Interactions** (5 recorded; one Major, four Moderate):
  - **Methotrexate**: Major
  - **Morphine**: Moderate
  - **Opium**: Moderate
  - **Codeine**: Moderate
  - **Hydrocodone**: Moderate

Package insert warnings and contraindications were not available in the compiled data. Please refer to the package insert for further safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The high TxGNN score is not supported by pharmacological rationale or direct clinical evidence. The single trial concerns anxiety and pain during prostate biopsy, and the single publication is an anaesthesia case report. Neither tests nitrous oxide as a treatment for BPH.

**To proceed, the following is needed:**
- A plausible mechanistic hypothesis linking nitrous oxide to BPH pathophysiology
- Preclinical or clinical studies with BPH-specific endpoints (e.g. IPSS, prostate volume, urinary flow)
- Health Canada package insert warnings and contraindications for safety screening
- Detailed mechanism of action data
- Clarification of the approved indications and dosage forms for the Canadian licences
- A decision on whether the procedural-support use (anxiety and pain control during prostate procedures) is the real opportunity, since it is a different question from treating BPH

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "All 6 licences are single-ingredient products"; revised 2026-11-24 to remove the DIN count and the reference to the earlier licence table | Corrected (revised 2026-11-24; earlier version kept in the record) | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-01 | „marketed in Canada under 6 licences.“ → „listed in the Health Canada Drug Product Database (DPD).“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

