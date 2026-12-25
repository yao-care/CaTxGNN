---
layout: default
title: Plerixafor
parent: Model Prediction Only (L5)
nav_order: 746
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
monitor_inn: "PLERIXAFOR"
predicted_indications: ["CMM7", "pediatric leptomeningeal melanoma", "epithelioid cell uveal melanoma", "bronchitis", "vulvar melanoma (disease)", "myeloid leukemia"]
description: "Plerixafor: predicted new indication CMM7 (evidence level L5). In Canada: 2 DINs (2 marketed)"
---

# Plerixafor
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **6** 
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

## Plerixafor: CMM7
{: .text-alpha }

## One-Sentence Summary

Plerixafor is a CXCR4 antagonist, used in Canada to mobilise stem cells in patients with plasma cell myeloma (multiple myeloma) and non-Hodgkin lymphoma.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | CMM7 |
| TxGNN Prediction Score | 0.9934 |
| Evidence Level | L5 (model prediction only) |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

Plerixafor blocks the CXCR4 receptor (it also interacts with ACKR3). Normally, CXCR4 binds the chemokine CXCL12 and keeps blood stem cells anchored in the bone marrow. By disrupting this bond, plerixafor releases stem cells into the bloodstream. This is why it is used to collect stem cells for autologous transplantation in myeloma and lymphoma.

Indolent plasma cell myeloma is a slowly progressing form of the same disease as the original indication. The high TxGNN score most likely reflects this close disease relationship rather than any subtype-specific finding. A plausible biological link is that the CXCR4/CXCL12 axis helps myeloma cells stay in the protective bone marrow niche. However, this has not been demonstrated in the data compiled for this report. Plerixafor's approved role is also stem cell mobilisation, not treating the myeloma itself, so the prediction should not be read as evidence of an anti-myeloma effect.

**Related signal in another disease:** The strongest evidence for plerixafor in the predictions is in myeloid leukaemia (a lower-ranked prediction). There, 27 trials and 20 publications examine plerixafor as a chemosensitiser. It is used to release leukaemia cells from bone marrow niches so that chemotherapy works better. This evidence is early-phase and does not carry over to myeloma.

---

## Clinical Trial Evidence

Currently no related clinical trials registered for indolent plasma cell myeloma.

---

## Literature Evidence

Currently no related literature available for indolent plasma cell myeloma.

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02529815 | PLERIXAFOR INJECTION | PLERIXAFOR | Marketed |
| 02539454 | PLERIXAFOR INJECTION | PLERIXAFOR | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The DINs in the table above are single-ingredient products; the table shows the current status of each in the DPD. Dosage form, manufacturer and approved indication text were not available in the licence records.

<!-- review:begin ca-lic-20261201s-plerixafor-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Both authorisations are valid single-ingredient products." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-plerixafor-1 -->

---

<!-- review:begin ca-lsmpc-20261225-plerixafor-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for PLERIXAFOR INJECTION (DIN 02529815), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Adult
> Plerixafor Injection (plerixafor) is indicated in combination with granulocyte-colony stimulating factor (G-CSF) to:
> • mobilize hematopoietic stem cells (HSCs) to the peripheral blood for collection and subsequent autologous transplantation in patients with non-Hodgkin’s lymphoma (NHL) and multiple myeloma (MM). Some patients with NHL and MM are able to meet minimal and target HSC collection criteria with G-CSF alone (see 14 CLINICAL TRIALS).

Source: [PLERIXAFOR INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00077310.PDF), section 1 INDICATIONS; DIN 02529815; product monograph date 2024-10-08; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-plerixafor-1 -->

<!-- review:begin ca-lsmpcfr-20261225-plerixafor-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for PLERIXAFOR INJECTION (DIN 02529815), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Adultes
> Plérixafor injectable (plérixafor) est indiqué en association avec le facteur de stimulation des colonies de granulocytes (G-CSF) pour :
> • mobiliser les cellules souches hématopoïétiques (CSH) dans le sang périphérique en vue de la collecte et de l’autogreffe subséquente chez les patients atteints de lymphome non hodgkinien (LNH) et de myélome multiple (MM). Certains patients atteints de LNH et de MM sont capables d’atteindre les critères minimaux et cibles de collecte de CSH avec le G-CSF en monothérapie (voir la section 14 ESSAIS CLINIQUES).

Source: [PLERIXAFOR INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00077641.PDF), section 1 INDICATIONS (French product monograph); DIN 02529815; product monograph date 2024-10-08; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-plerixafor-1 -->

## Safety Considerations

- **Conditions flagged in the knowledge graph (not label text):** The TxGNN knowledge graph links plerixafor to caution in thrombocytopenia, impaired renal function and leukaemia. Treat these as signals to verify against the official label, not as confirmed contraindications.
- **Drug interactions:** No drug–drug interactions were identified. The only interaction data are pharmacological targets (CXCR4 and ACKR3).

Please refer to the package insert for full warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
No trials or publications address this subtype, and plerixafor is established as a stem cell mobiliser, not as a treatment for the myeloma itself. The higher-ranked score reflects disease proximity rather than clinical evidence.

**To proceed, the following is needed:**
- Subtype-specific preclinical or clinical evidence that CXCR4 blockade affects indolent myeloma biology or outcomes
- Clear definition of the intended clinical role (disease control versus mobilisation)
- Review of the Health Canada package insert for warnings, contraindications and dosing, with attention to renal impairment and thrombocytopenia
- If the project is redirected, a separate evaluation of the myeloid leukaemia signal, which has early-phase evidence but no Phase 3 randomised data

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | „Both authorisations are valid single-ingredient products.“ → „The DINs in the table above are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for PLERIXAFOR INJECTION added as a quotation | Added a sourced section | [PLERIXAFOR INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00077310.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for PLERIXAFOR INJECTION added as a quotation | Added a sourced section | [PLERIXAFOR INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00077641.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

