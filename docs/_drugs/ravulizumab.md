---
layout: default
title: Ravulizumab
parent: Model Prediction Only (L5)
nav_order: 799
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "RAVULIZUMAB"
predicted_indications: ["autosomal recessive severe congenital neutropenia due to G6PC3 deficiency", "cyclic hematopoiesis", "primary hyperoxaluria", "severe congenital neutropenia", "autosomal recessive severe congenital neutropenia due to CXCR2 deficiency", "primary immunodeficiency syndrome due to p14 deficiency", "pseudo-von Willebrand disease", "X-linked severe congenital neutropenia", "primary release disorder of platelets", "megaloblastic anemia (disease)"]
description: "Ravulizumab: predicted new indication Autosomal recessive severe congenital neutropenia due to G6PC3 deficiency (evidence level L5). In Canada: 2 DINs (2 marketed)"
---

# Ravulizumab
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

## Ravulizumab: Autosomal recessive severe congenital neutropenia due to G6PC3 deficiency
{: .text-alpha }

## One-Sentence Summary

Ravulizumab is a long-acting complement C5 inhibitor, originally used to treat paroxysmal nocturnal hemoglobinuria (PNH).
The TxGNN model predicts it may be effective for **autosomal recessive severe congenital neutropenia due to G6PC3 deficiency**, but there are currently **0 clinical trials** and **0 publications** supporting this direction. The score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Autosomal recessive severe congenital neutropenia due to G6PC3 deficiency |
| TxGNN Prediction Score | 0.9996 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for ravulizumab: "Ravulizumab-cwvz is a terminal complement inhibitor that specifically binds to the complement protein C5 with high affinity, thereby inhibiting its cleavage to C5a (the proinflammatory anaphylatoxin) and C5b (the initiating subunit of the membrane attack complex [MAC or C5b-9]) thus preventing MAC formation. ULTOMIRIS inhibits terminal complement-mediated intravascular hemolysis in patients with PNH and complement-mediated thrombotic microangiopathy (TMA) in patients with aHUS." ([DailyMed: Ultomiris (ravulizumab) prescribing information, Alexion Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a9a590d9-0217-43c7-908d-e62a71279791), label version 2026-10-29; accessed 2026-11-19.) Based on known information, ravulizumab is a long-acting inhibitor of complement component C5. It blocks terminal complement activation, and its efficacy in PNH, a complement-mediated hemolytic disease, is established.

G6PC3 deficiency is a metabolic and neutrophil-function disorder with no established complement-driven pathology. The link to PNH is therefore weak. The score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence, with no supporting mechanistic or clinical data. In this case, the high score should be read as a model signal, not as biological evidence.

The other top-ranked predictions show the same pattern. They are mostly congenital neutropenias and platelet or bleeding disorders (cyclic hematopoiesis, severe congenital neutropenia, CXCR2 deficiency, pseudo-von Willebrand disease and others). Each has an evidence level of L5 and a recommendation of Hold. Primary hyperoxaluria has only a speculative secondary link through complement involvement in oxalate crystal-induced renal inflammation, and no clinical evidence supports it.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02533448 | ULTOMIRIS | RAVULIZUMAB | Marketed |
| 02533456 | ULTOMIRIS | RAVULIZUMAB | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The DINs in the table above are single-ingredient products; the table shows the current status of each in the DPD.

<!-- review:begin ca-lic-20261201s-ravulizumab-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Both authorizations are valid single-ingredient products." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-ravulizumab-1 -->

<!-- review:begin ca-lsmpc-20261225-ravulizumab-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for ULTOMIRIS (DIN 02533448), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Paroxysmal Nocturnal Hemoglobinuria (PNH)
> ULTOMIRIS® (ravulizumab for injection) is indicated for the treatment of adult and pediatric patients one month of age and older with paroxysmal nocturnal hemoglobinuria (PNH).

Source: [ULTOMIRIS — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085596.PDF), section 1 INDICATIONS; DIN 02533448; product monograph date 2026-08-05; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-ravulizumab-1 -->

## Safety Considerations

- **Contraindications (knowledge graph)**: The knowledge graph lists meningococcal infection as a contraindicated condition. This comes from graph edges, not from package insert text.
- **Drug Interactions**: Four minor interactions were identified, all with human immunoglobulin G products (intravenous, subcutaneous, intramuscular, and combined intravenous/subcutaneous).
- **Infection risk**: Complement C5 blockade increases susceptibility to meningococcal and other encapsulated bacterial infections. This is a particular concern in neutropenic patients, who are already at high infection risk.

Package insert warnings and contraindications were not available for this report. Please refer to the Health Canada package insert for full safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no clinical trials, no literature, and no plausible mechanistic link between C5 inhibition and G6PC3-related neutropenia. Complement blockade could also add infection risk in an already vulnerable population. Evidence is at level L5 (model prediction only).

**To proceed, the following is needed:**
- Mechanistic evidence that complement activation contributes to G6PC3 deficiency pathology
- Mechanism of action data for ravulizumab (DrugBank)
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Approved indication text and dosage form details for the two DINs
- Preclinical or clinical data in neutropenia models, plus a risk assessment for meningococcal infection and other infections

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Ultomiris (ravulizumab) prescribing information, Alexion Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a9a590d9-0217-43c7-908d-e62a71279791) |
| 2026-12-01 | „Both authorizations are valid single-ingredient products.“ → „The DINs in the table above are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for ULTOMIRIS added as a quotation | Added a sourced section | [ULTOMIRIS — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085596.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

