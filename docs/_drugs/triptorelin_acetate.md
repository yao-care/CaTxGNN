---
layout: default
title: Triptorelin Acetate
parent: Model Prediction Only (L5)
nav_order: 1132
evidence_level: L5
indication_count: 9
drugbank_id: DB06825
monitor_inn: "Triptorelin"
predicted_indications: ["hypertrichosis (disease)", "Ambras type hypertrichosis universalis congenita", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "isolated genetic hair shaft abnormality", "allergic urticaria", "familial male-limited precocious puberty", "familial isolated trichomegaly", "aromatase excess syndrome"]
last_modified_at: 2026-12-22
description: "Triptorelin Acetate: predicted new indication Hypertrichosis (disease) (evidence level L5). In Canada: 4 DINs (4 marketed)"
---

# Triptorelin Acetate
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

## Triptorelin Acetate: Hypertrichosis (disease)
{: .text-alpha }

## One-Sentence Summary

Triptorelin acetate is a gonadotropin-releasing hormone (GnRH) agonist that suppresses gonadal sex hormone production. The TxGNN model predicts it may be relevant for **hypertrichosis (disease)**, but the only supporting publication is **1 case report** that does not show a benefit from triptorelin, and **no clinical trials** are registered. The evidence is very weak.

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

According to the Mechanism of Action section of the US FDA-approved prescribing information for triptorelin acetate: "Triptorelin is a synthetic decapeptide agonist analog of gonadotropin releasing hormone (GnRH). Comparative in vitro studies showed that triptorelin was 100-fold more active than native GnRH in stimulating luteinizing hormone release from monolayers of dispersed rat pituitary cells in culture and 20-fold more active than native GnRH in displacing 125 I-GnRH from pituitary receptor sites." ([DailyMed: Trelstar (triptorelin pamoate) prescribing information, Verity Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b1b84d62-a369-a4b7-5c41-dd1f553a18f3), label version 2026-06-30; accessed 2026-12-21.) Triptorelin is known as a GnRH agonist: continuous exposure desensitizes pituitary GnRH receptors, lowering gonadotropins and therefore gonadal androgen and estrogen production.

The mechanistic rationale for hypertrichosis is weak. Hypertrichosis is excess hair growth that is not androgen-dependent (unlike hirsutism), so suppressing gonadal hormones would not be expected to correct it. The only literature item is a case report of ciclosporin-induced generalised hypertrichosis in a transgender woman who was already receiving estradiol and triptorelin. The hypertrichosis appeared despite androgen suppression, so this report is indirect and does not support a therapeutic benefit. The high score most likely reflects proximity in the underlying network rather than a true therapeutic signal.

Because no cited study evaluates triptorelin as a treatment for hypertrichosis, the evidence level is set at L5 (model prediction only).

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [41822646](https://pubmed.ncbi.nlm.nih.gov/41822646/) | 2026 | Case report | Cureus | A 25-year-old transgender woman with severe plaque psoriasis developed generalised hypertrichosis after starting ciclosporin, while taking estradiol and triptorelin. Ciclosporin can cause hypertrichosis even under androgen suppression; triptorelin did not prevent or treat it. |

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

## Safety Considerations

Please refer to the package insert for safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a computational score alone. The single cited publication is an indirect case report in which hypertrichosis was caused by another drug, and the mechanism (gonadal hormone suppression) does not match a condition that is not androgen-dependent.

**To proceed, the following is needed:**
- Mechanism of action data for triptorelin
- Package insert warnings and contraindications from Health Canada
- Any direct clinical or preclinical study of triptorelin in hypertrichosis
- A clear mechanistic rationale explaining why GnRH suppression would affect non-androgen-driven hair growth

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism of action data is not available for this drug in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Trelstar (triptorelin pamoate) prescribing information, Verity Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b1b84d62-a369-a4b7-5c41-dd1f553a18f3) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

