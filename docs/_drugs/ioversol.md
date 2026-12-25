---
layout: default
title: Ioversol
parent: Model Prediction Only (L5)
nav_order: 492
evidence_level: L5
indication_count: 9
monitor_inn: "Ioversol"
predicted_indications: ["osteoarthritis", "rheumatoid arthritis", "brachyolmia", "hemoglobinopathy", "brachyolmia-amelogenesis imperfecta syndrome", "acromesomelic dysplasia, Hunter-Thompson type", "myosclerosis", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "alopecia"]
last_modified_at: 2026-12-01
description: "Ioversol: predicted new indication Osteoarthritis (evidence level L5). Approved use: Not available"
---

# Ioversol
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

## Ioversol: From an Iodinated Contrast Agent (No Labelled Indication on File) to Osteoarthritis
{: .text-alpha }

## One-Sentence Summary

Ioversol is an iodinated contrast agent, but the data compiled for this report contain no approved-indication text for it.
The TxGNN model predicts it may be effective for **osteoarthritis**, but **no clinical trials** and **no publication that studies ioversol itself in this disease** support the prediction.
The one linked paper studies an embolization procedure with a different agent, so this is essentially a computational prediction.

<!-- review:begin ca-lic-20261105-ioversol-1 -->

> **Review correction (2026-11-05)**: Originally stated: "Ioversol is an iodinated contrast agent marketed in Canada under the brand name OPTIRAY, but the data compiled for this report contain no approved-indication text for it. The TxGNN model predicts it may be effective for **osteoarthritis**, but **no clinical trials** and **no publication that studies ioversol itself in this disease** support the prediction." Removed: its description of the Canadian products did not match the Health Canada DPD data (the Health Canada Drug Product Database as of 2026-11-05). The Quick Overview and the table under Canada Market Information show the current number and status of DINs. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261105-ioversol-1 -->

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not available (no indication text in the Canadian licence records) |
| Predicted New Indication | Osteoarthritis |
| TxGNN Prediction Score | 0.9963 |
| Evidence Level | L5 |
| Canada Market Status | Approved but not marketed (approvals on record: 2) |
| Number of DINs | 2 (marketed: 0) |
| Number of approvals | 2 (marketed: 0) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for ioversol: "Intravascular injection of ioversol opacifies those vessels in the path of the flow of the contrast medium, permitting radiographic visualization of the internal structures until significant hemodilution occurs. Ioversol may be visualized in the renal parenchyma within 30 to 60 seconds following rapid intravenous injection." ([DailyMed: Optiray 320 (ioversol) prescribing information, Liebel-Flarsheim Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6cb6ca5f-b249-49b0-a9eb-8aa583da7c74), label version 2025-12-29; accessed 2026-11-19.) Ioversol is an iodinated contrast agent, a class used to enhance imaging rather than to treat disease. It has no known pharmacological anti-osteoarthritis activity.

The only linked publication (PMID 38102013, the LipioJoint-1 trial) studied genicular artery embolization for knee osteoarthritis using an ethiodized oil emulsion (Lipiodol). That paper does not study ioversol as a treatment. Contrast agents such as ioversol may be used incidentally to guide angiography during such procedures, so the link is procedural and indirect.

The high TxGNN score is a computational prediction without a supporting mechanism. It should not be read as evidence of efficacy.

Because no cited study directly examines ioversol in osteoarthritis, the evidence level is L5. The earlier internal label of L4 is not supported.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [38102013](https://pubmed.ncbi.nlm.nih.gov/38102013/) | 2024 | Single-arm clinical trial | Diagnostic and Interventional Imaging | Evaluated safety and efficacy of transient genicular artery embolization using an ethiodized oil emulsion for knee osteoarthritis. Ioversol was not the studied agent. |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 01900854 | OPTIRAY 320 | IOVERSOL | Dormant |
| 02035626 | OPTIRAY 320 (ULTRAJECT) | IOVERSOL | Dormant |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The DINs in the table above are single-ingredient products; the table shows the current status of each in the DPD.

<!-- review:begin ca-lic-20261201s-ioversol-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Both records are single-ingredient products with valid status." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-ioversol-1 -->

---

<!-- review:begin ca-lsmpc-20261225-ioversol-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for OPTIRAY 320 (DIN 01900854), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Adults
> OPTIRAY 350 administered intravascularly is recommended in adults for coronary arteriography and ventriculography, peripheral and visceral arteriography, intravenous contrast enhancement in computed tomography of the head and body, excretory urography, intravenous digital subtraction angiography and venography.

Source: [OPTIRAY 320 — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00081521.PDF), section 1 INDICATIONS; DIN 01900854; product monograph date 2025-08-21; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-ioversol-1 -->

<!-- review:begin ca-lsmpcfr-20261225-ioversol-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for OPTIRAY 320 (DIN 01900854), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Adultes
> OPTIRAY 350 administré par voie intravasculaire est recommandé chez l’adulte pour l’artériographie coronarienne et la ventriculographie, l’artériographie périphérique et viscérale, comme produit de contraste intraveineux en tomodensitométrie de la tête et du corps, urographie excrétrice, angiographie par soustraction numérique intraveineuse et phlébographie.

Source: [OPTIRAY 320 — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00081764.PDF), section 1 INDICATIONS (French product monograph); DIN 01900854; product monograph date 2025-08-21; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-ioversol-1 -->

## Safety Considerations

- **Drug Interactions**: The interaction query returned 100 records; the main ones are listed below. Most are rated Major.
  - **Major**: metformin, amphotericin B (including lipid complex, cholesteryl sulfate and liposomal forms), mesalazine, balsalazide, olsalazine, sulfasalazine, vancomycin, kanamycin, neomycin, streptomycin and polymyxin B
  - **Moderate**: mannitol
  - **Unknown severity**: atropine, famotidine, acetylsalicylic acid, morphine, omeprazole

Please refer to the package insert for warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a model score alone. The only linked study used a different agent (ethiodized oil) in an embolization procedure, and ioversol has no known anti-osteoarthritis mechanism.

**To proceed, the following is needed:**
- Health Canada package insert warnings, contraindications and approved indication text, which are currently missing and block safety screening
- Mechanism of action data from DrugBank
- Any study that directly tests ioversol in osteoarthritis, or a plausible mechanistic rationale
- A review of the many Major-level drug interactions before any new use is considered

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "marketed in Canada under the brand name OPTIRAY" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Optiray 320 (ioversol) prescribing information, Liebel-Flarsheim Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6cb6ca5f-b249-49b0-a9eb-8aa583da7c74) |
| 2026-12-01 | „Both records are single-ingredient products with valid status.“ → „The DINs in the table above are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for OPTIRAY 320 added as a quotation | Added a sourced section | [OPTIRAY 320 — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00081521.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for OPTIRAY 320 added as a quotation | Added a sourced section | [OPTIRAY 320 — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00081764.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

