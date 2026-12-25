---
layout: default
title: Selinexor
parent: Model Prediction Only (L5)
nav_order: 841
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Selinexor: predicted new indication Drug-induced osteoporosis (evidence level L5). Approved use: Not available in the data compiled for this report"
monitor_inn: "SELINEXOR"
predicted_indications: ["drug-induced osteoporosis"]
---

# Selinexor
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

## Selinexor: From an Unspecified Original Indication to Drug-Induced Osteoporosis
{: .text-alpha }

## One-Sentence Summary

Selinexor is listed in the Health Canada Drug Product Database (DPD) under the brand name XPOVIO, but the data compiled for this report do not list its approved indication text.
The TxGNN model predicts it may be effective for **drug-induced osteoporosis**, but there are currently **no clinical trials** and **no publications** supporting this direction, so the prediction rests on the model score alone.

<!-- review:begin ca-lic-20261201s-selinexor-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Selinexor is marketed in Canada under the brand name XPOVIO, but the data compiled for this report do not list its approved indication text." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-selinexor-1 -->

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not available in the data compiled for this report |
| Predicted New Indication | Drug-induced osteoporosis |
| TxGNN Prediction Score | 0.9922 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for selinexor: "In nonclinical studies, selinexor reversibly inhibits nuclear export of tumor suppressor proteins (TSPs), growth regulators, and mRNAs of oncogenic proteins by blocking exportin 1 (XPO1). XPO1 inhibition by selinexor leads to accumulation of TSPs in the nucleus and reductions in several oncoproteins, such as c-myc and cyclin D1, cell cycle arrest, and apoptosis of cancer cells." ([DailyMed: Xpovio (selinexor) prescribing information, Karyopharm Therapeutics Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f6dd2682-75a6-4863-90a8-a3197f6f78a8), label version 2026-05-12; accessed 2026-11-19.) Selinexor is generally known as an inhibitor of XPO1 (exportin-1), a selective inhibitor of nuclear export. This general knowledge has not been verified against the data compiled for this report.

A possible but unverified link is that XPO1 inhibition changes the nuclear retention of tumour suppressors and signalling regulators (for example in the NF-kB and Wnt pathways). These pathways are involved in bone remodelling, so in theory they could affect osteoclast and osteoblast activity. The data give no indication of whether the effect would be protective or harmful.

The prediction should be treated with caution. Drug-induced osteoporosis is a drug-adverse-effect category, so the TxGNN model (deep learning) score of 0.9922 may reflect similarities the model learned between related diseases, not biological evidence. At this point the link is a hypothesis only and needs experimental validation.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02527677 | XPOVIO | SELINEXOR | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-selinexor-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for XPOVIO (DIN 02527677), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> XPOVIO® (selinexor) is indicated:
> • in combination with bortezomib and dexamethasone for the treatment of adult patients with multiple myeloma who have received at least one prior therapy.

Source: [XPOVIO — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086529.PDF), section 1 INDICATIONS; DIN 02527677; product monograph date 2026-10-29; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-selinexor-1 -->

<!-- review:begin ca-lsmpcfr-20261225-selinexor-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for XPOVIO (DIN 02527677), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> XPOVIO® (sélinexor) est indiqué :
> • en association avec le bortézomib et la dexaméthasone pour le traitement des patients adultes atteints d’un myélome multiple et ayant reçu au moins un traitement antérieur.

Source: [XPOVIO — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086799.PDF), section 1 INDICATIONS (French product monograph); DIN 02527677; product monograph date 2026-10-29; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-selinexor-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (XPO1 / nuclear export inhibitor), based on general drug knowledge; not confirmed in the compiled data |
| Myelosuppression Risk | Please refer to the package insert warnings and precautions |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Please refer to the package insert warnings and precautions (typically CBC, liver and renal function, electrolytes) |
| Handling Protection | Please refer to the package insert warnings and precautions |

## Safety Considerations

- **Drug Interactions**: The interaction query found **81 interacting drugs** in total. The first 20 returned are shown below, and the full list was not reviewed.
  - **Major**: Deferiprone, Samarium (153Sm) lexidronam, Adalimumab, Baricitinib, Certolizumab pegol, Cladribine, Clozapine
  - **Moderate**: Strontium chloride Sr-89, Roflumilast, Chloramphenicol (systemic and ophthalmic), Zidovudine, Alefacept, Alemtuzumab, Anakinra, Azathioprine, Canakinumab, tetanus toxoid vaccine, anthrax vaccine, live oral cholera vaccine

  Many of the listed drugs are immunosuppressants, myelosuppressive agents or live vaccines, so combined use needs careful review.

For warnings and contraindications, please refer to the package insert, as no label data were available.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a high model score (0.9922) but no clinical trials, no literature and no verified mechanism, which places it at evidence level L5. Drug-induced osteoporosis is also an adverse-effect category, so the prediction may reflect a TxGNN model (deep learning) artefact. The label warnings and contraindications are missing, so safety screening cannot proceed.

**To proceed, the following is needed:**
- Health Canada package insert (warnings, contraindications and approved indication), which currently blocks safety screening
- Mechanism of action data from DrugBank, to support analysis of the mechanistic link
- Preclinical or literature evidence on the effect of XPO1 inhibition on bone metabolism, including whether the effect is protective or harmful
- Review of the full list of 81 drug interactions
- Confirmation of the original indication, dosage form and manufacturer for the XPOVIO licence

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Xpovio (selinexor) prescribing information, Karyopharm Therapeutics Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f6dd2682-75a6-4863-90a8-a3197f6f78a8) |
| 2026-12-01 | „Selinexor is marketed in Canada under the brand name XPOVIO, but the data compiled for th…“ → „Selinexor is listed in the Health Canada Drug Product Database (DPD) under the brand name…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for XPOVIO added as a quotation | Added a sourced section | [XPOVIO — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086529.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for XPOVIO added as a quotation | Added a sourced section | [XPOVIO — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086799.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

