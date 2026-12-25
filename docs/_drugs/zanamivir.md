---
layout: default
title: Zanamivir
parent: Model Prediction Only (L5)
nav_order: 988
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
monitor_inn: "ZANAMIVIR"
predicted_indications: ["pyelonephritis", "disorder of tyrosine metabolism"]
description: "Zanamivir: predicted new indication Pyelonephritis (evidence level L5). In Canada: 1 DIN (1 marketed)"
---

# Zanamivir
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

## Zanamivir: Pyelonephritis
{: .text-alpha }

## One-Sentence Summary

Zanamivir is an antiviral drug originally used to treat influenza.
The TxGNN model predicts it may be effective for **pyelonephritis**, but **no clinical trials and no publications** currently support this direction. The prediction rests on the model alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Pyelonephritis |
| TxGNN Prediction Score | 0.9984 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for zanamivir: "Zanamivir is an antiviral drug with activity against influenza virus. […] Zanamivir is an inhibitor of influenza virus neuraminidase (NA), an enzyme that releases viral particles from the plasma membrane of infected cells and promotes virus spread in the respiratory tract. In neuraminidase inhibition assays, zanamivir is active against all NA enzyme subtypes N1 to N9." ([DailyMed: Relenza (zanamivir) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b4e68930-4e6d-4d27-b1f0-abf60d12e28d), label version 2026-07-23; accessed 2026-11-19.) Zanamivir is known to be a viral neuraminidase inhibitor, and its efficacy in influenza is established. However, the mechanism does not readily extend to pyelonephritis.

Pyelonephritis is mainly a bacterial infection of the upper urinary tract, most often caused by *E. coli*. Some bacteria produce neuraminidase-like enzymes (sialidases), but zanamivir has no established antibacterial activity. Its poor systemic bioavailability (inhaled or intravenous use only) further limits plausibility.

The very high TxGNN score (0.9984) comes from the TxGNN model (deep learning). It may reflect similarities the model learned between related diseases, not biological evidence. It should be treated as a hypothesis-generating signal, not as supporting evidence.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available for pyelonephritis.

*Note on the second-ranked prediction (disorder of tyrosine metabolism, score 0.9902):* the three publications retrieved concern oseltamivir resistance, a neuraminidase inhibition assay, and a neuraminidase mutation in H5N1 influenza. None address tyrosine metabolism, and no mechanistic link is apparent. This prediction is likely a TxGNN model (deep learning) artifact.

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02240863 | RELENZA | ZANAMIVIR | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-zanamivir-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for RELENZA (DIN 02240863), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Treatment of Influenza
> RELENZA (zanamivir dry powder for inhalation) is indicated for treatment of uncomplicated acute illness due to influenza A and B virus in adults and pediatric patients 7 years of age and older, who have been symptomatic for no more than 2 days.

Source: [RELENZA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00046474.PDF), section 1 INDICATIONS; DIN 02240863; product monograph date 2018-07-20; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-zanamivir-1 -->

<!-- review:begin ca-lsmpcfr-20261225-zanamivir-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for RELENZA (DIN 02240863), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Traitement de l’influenza
> RELENZA (zanamivir en poudre sèche pour inhalation) est indiqué pour le traitement des infections aiguës non compliquées causées par les virus de l’influenza de type A et de type B chez les adultes et les enfants de 7 ans et plus qui présentent des symptômes depuis 2 jours ou moins. Aucune donnée permettant d’établir l’innocuité et l’efficacité du zanamivir chez les patients traités plus de 48 heures après l’apparition des symptômes n’est disponible.

Source: [RELENZA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00046497.PDF), section 1 INDICATIONS (French product monograph); DIN 02240863; product monograph date 2018-07-20; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-zanamivir-1 -->

## Safety Considerations

**Knowledge-graph contraindication associations** (these come from the model's knowledge graph, not from label text, and should be verified against the product monograph):
- Epilepsy
- Chronic obstructive pulmonary disease (including severe early-onset COPD)
- Bronchial disease
- Delirium

**Drug Interactions** (8 recorded; only one has a severity rating):
- Insulin human (inhalation, rapid acting): Moderate
- Severity not classified: clarithromycin, loratadine, montelukast, ketotifen, fexofenadine, ibuprofen, diclofenac

Please refer to the package insert for full warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
Evidence is limited to a model prediction (L5). There are no clinical trials or relevant publications, and no plausible mechanistic link between a viral neuraminidase inhibitor and a bacterial kidney infection. The poor systemic exposure of zanamivir further reduces feasibility.

**To proceed, the following is needed:**
- Mechanism of action data and a credible biological rationale for activity in pyelonephritis
- Evidence of antibacterial or relevant host-directed activity (preclinical studies)
- Route and formulation compatibility assessment, since zanamivir is available only by inhalation or intravenous use
- Health Canada product monograph warnings and contraindications, to complete safety screening

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Relenza (zanamivir) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b4e68930-4e6d-4d27-b1f0-abf60d12e28d) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for RELENZA added as a quotation | Added a sourced section | [RELENZA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00046474.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for RELENZA added as a quotation | Added a sourced section | [RELENZA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00046497.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

