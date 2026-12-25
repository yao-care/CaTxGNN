---
layout: default
title: Fostamatinib
parent: Model Prediction Only (L5)
nav_order: 416
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Fostamatinib: predicted new indication Autosomal thrombocytopenia with normal platelets (evidence level L5). Approved use: Thrombocytopenia due to immune destruction"
monitor_inn: "Fostamatinib"
predicted_indications: ["autosomal thrombocytopenia with normal platelets", "non-syndromic esophageal malformation"]
---

# Fostamatinib
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **2** 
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

## Fostamatinib: From Immune Thrombocytopenia to Autosomal Thrombocytopenia with Normal Platelets
{: .text-alpha }

## One-Sentence Summary

Fostamatinib is a SYK inhibitor originally used to treat thrombocytopenia caused by immune destruction of platelets.
The TxGNN model predicts it may be effective for **autosomal thrombocytopenia with normal platelets**, but there are currently **0 clinical trials** and **0 publications** supporting this direction. The prediction rests on computational similarity alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Thrombocytopenia due to immune destruction |
| Predicted New Indication | Autosomal thrombocytopenia with normal platelets |
| TxGNN Prediction Score | 0.9945 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for fostamatinib: "Fostamatinib is a tyrosine kinase inhibitor with demonstrated activity against spleen tyrosine kinase (SYK). The major metabolite of fostamatinib, R406, inhibits signal transduction of Fc-activating receptors and B-cell receptor." ([DailyMed: Tavalisse (fostamatinib) prescribing information, Rigel Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=21149cc3-049b-43e2-b141-c9499160556c), label version 2025-11-05; accessed 2026-11-19.) Based on known information, fostamatinib is a SYK (spleen tyrosine kinase) inhibitor, acting through its active metabolite R406. It is approved for chronic immune thrombocytopenia, where it reduces Fc receptor-mediated platelet destruction.

The predicted indication is an inherited thrombocytopenia, so the link to the approved indication is based on disease-category similarity (both are low platelet count conditions). However, most inherited thrombocytopenias are caused by defective platelet production rather than immune destruction. A SYK inhibitor is therefore not expected to address the underlying cause.

The high TxGNN score is a computational prediction. No trials or publications support it, so this should be treated as a research question rather than an actionable lead.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available for this predicted indication.

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02508052 | TAVALISSE | FOSTAMATINIB (FOSTAMATINIB DISODIUM) | Marketed |
| 02508060 | TAVALISSE | FOSTAMATINIB (FOSTAMATINIB DISODIUM) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-fostamatinib-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for TAVALISSE (DIN 02508052), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> TAVALISSE™ (fostamatinib disodium hexahydrate) is indicated for the treatment of thrombocytopenia in adult patients with chronic immune thrombocytopenia (ITP) who have had an insufficient response to other treatments.
> TAVALISSE treatment should be initiated and remain under the supervision of a physician who is experienced in the treatment of hematological diseases.

Source: [TAVALISSE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00062151.PDF), section 1 INDICATIONS; DIN 02508052; product monograph date 2021-07-12; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-fostamatinib-1 -->

<!-- review:begin ca-lsmpcfr-20261225-fostamatinib-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for TAVALISSE (DIN 02508052), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> TAVALISSEMD (fostamatinib disodique hexahydraté) est indiqué pour le traitement de la thrombocytopénie chez les patients adultes atteints de thrombopénie immunitaire (TPI) chronique qui ont présenté une réponse insuffisante à d’autres traitements.
> Le traitement TAVALISSE doit être administré sous la supervision d’un médecin ayant l’expérience du traitement de maladies hématologiques.

Source: [TAVALISSE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00063126.PDF), section 1 INDICATIONS (French product monograph); DIN 02508052; product monograph date 2021-07-12; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-fostamatinib-1 -->

## Safety Considerations

**Drug Interactions**: The interaction screening returned 100 potential interactions. The most notable are:
- **Major**: Clarithromycin
- **Moderate** (examples): proton pump inhibitors (omeprazole, rabeprazole, dexlansoprazole), cimetidine, corticosteroids (hydrocortisone, dexamethasone, betamethasone, budesonide, triamcinolone), aprepitant, morphine, loperamide, pioglitazone, empagliflozin, alosetron, alvimopan, dolasetron, dronabinol, eliglustat

Please refer to the package insert for warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no supporting clinical trials or literature (evidence level L5). Most inherited thrombocytopenias involve impaired platelet production, not immune destruction, so the SYK-inhibition rationale is weak.

**To proceed, the following is needed:**
- Confirmation that the specific condition has an immune-mediated or SYK-dependent component
- Mechanism of action data and package insert warnings and contraindications from Health Canada
- Preclinical or case-level evidence of platelet benefit in inherited thrombocytopenia
- Approved indication text and dosage forms for the Canadian DINs

---

### Note on Other Predicted Indications

The other prediction, non-syndromic esophageal malformation (score 0.9905), also has no clinical trials and only L5 evidence. It has no identifiable mechanistic rationale and is likely a TxGNN model (deep learning) artifact.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Tavalisse (fostamatinib) prescribing information, Rigel Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=21149cc3-049b-43e2-b141-c9499160556c) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for TAVALISSE added as a quotation | Added a sourced section | [TAVALISSE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00062151.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for TAVALISSE added as a quotation | Added a sourced section | [TAVALISSE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00063126.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

