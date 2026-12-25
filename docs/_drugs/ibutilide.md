---
layout: default
title: Ibutilide
parent: Model Prediction Only (L5)
nav_order: 464
drugbank_id: DB00308
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Ibutilide: predicted new indication Rheumatoid arthritis (evidence level L5). Approved use: Not stated in the Canadian licence data"
monitor_inn: "Ibutilide"
predicted_indications: ["rheumatoid arthritis", "nephrogenic syndrome of inappropriate antidiuresis"]
---

# Ibutilide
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

## Ibutilide: From Arrhythmia Treatment to Rheumatoid Arthritis
{: .text-alpha }

## One-Sentence Summary

Ibutilide is listed in the Health Canada Drug Product Database (DPD) as CORVERT. The data compiled for this report do not list an approved indication text for it.
The TxGNN model predicts it may be effective for **rheumatoid arthritis**, but **no clinical trials and no publications** currently support this direction, so the prediction rests on the model alone.

<!-- review:begin ca-lic-20261201s-ibutilide-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Ibutilide is marketed in Canada as CORVERT." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-ibutilide-1 -->

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the Canadian licence data |
| Predicted New Indication | Rheumatoid arthritis |
| TxGNN Prediction Score | 0.9931 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for ibutilide: "CORVERT Injection prolongs action potential duration in isolated adult cardiac myocytes and increases both atrial and ventricular refractoriness in vivo, ie, class III electrophysiologic effects. Voltage clamp studies indicate that CORVERT, at nanomolar concentrations, delays repolarization by activation of a slow, inward current (predominantly sodium), rather than by blocking outward potassium currents, which is the mechanism by which most other class III antiarrhythmics act." ([DailyMed: Corvert (ibutilide fumarate) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b7d717ed-022d-4459-b5e6-098c2a8b7427), label version 2024-01-25; accessed 2026-11-19.) Ibutilide is generally described as a class III antiarrhythmic. It prolongs cardiac repolarization by blocking the delayed rectifier potassium current (IKr/hERG) and promoting a slow inward sodium current. The licence data do not state an original indication.

No known pathway links IKr blockade to the inflammatory, autoimmune, or synovial processes of rheumatoid arthritis. The high TxGNN score reflects a model-based prediction that may capture network-level associations rather than biological causality. Any link, such as ion-channel modulation in immune cells or synoviocytes, would be speculative and is not supported by the available evidence.

A second prediction, nephrogenic syndrome of inappropriate antidiuresis (score 0.9930), has the same weaknesses. It is a very rare vasopressin V2 receptor disorder, and ibutilide has no recognized activity on that receptor or on renal water handling. It also has no supporting trials or literature, and its recommendation is also Hold.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02242470 | CORVERT | IBUTILIDE FUMARATE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-ibutilide-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for CORVERT (DIN 02242470), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> No antiarrhythmic drug has been shown to reduce the incidence of sudden death in patients with

Source: [CORVERT — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00050438.PDF), section 1 INDICATIONS; DIN 02242470; product monograph date 2019-03-29; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-ibutilide-1 -->

<!-- review:begin ca-lsmpcfr-20261225-ibutilide-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for CORVERT (DIN 02242470), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Aucun antiarythmique ne s’est avéré efficace pour diminuer l’incidence de mort subite chez les

Source: [CORVERT — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00050769.PDF), section 1 INDICATIONS (French product monograph); DIN 02242470; product monograph date 2019-03-29; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-ibutilide-1 -->

## Safety Considerations

- **Contraindication-related conditions (knowledge graph):** The TxGNN knowledge graph links ibutilide to the following conditions as contraindications. These come from graph edges, not from label text:
  - long QT syndrome
  - familial long QT syndrome
  - torsades de pointes
  - potassium deficiency disease
  - atrioventricular dissociation
  - atrioventricular block
  - heart block
- **Drug Interactions:** The data compiled for this report list 100 interactions, 20 of which are shown here. Several are rated Major, and most of those involve QT prolongation or electrolyte disturbance:
  - Clarithromycin
  - Levofloxacin
  - Cisapride
  - Ondansetron
  - Granisetron
  - Dolasetron
  - Palonosetron
  - Eliglustat
  - Picosulfuric acid
  - Sodium sulfate
  - Polyethylene glycol (3350 with electrolytes)

  Moderate interactions include famotidine, loperamide, bisacodyl, lactitol, lactulose, polyethylene glycol (3350), castor oil and glycerin. Metronidazole is rated Minor.
- **Serious proarrhythmic risk:** Ibutilide can cause torsades de pointes and generally requires in-hospital monitoring. This would be a major barrier to any chronic use, such as in rheumatoid arthritis.

Please refer to the package insert for the full warnings and contraindications, because that information is not available in the data compiled for this report.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a model score. There are no clinical trials or publications, and no plausible mechanistic link to rheumatoid arthritis. Ibutilide also has a serious proarrhythmic risk, and the licence data lack indication and safety information.

**To proceed, the following is needed:**
- The Health Canada package insert (warnings, contraindications, approved indication), which is needed before any safety screening
- Detailed mechanism of action data, for example from DrugBank
- Preclinical or mechanistic evidence for ion-channel involvement in rheumatoid arthritis
- A risk-benefit assessment of the torsades de pointes risk and the QT-prolonging drug interactions for any non-acute use

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Corvert (ibutilide fumarate) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b7d717ed-022d-4459-b5e6-098c2a8b7427) |
| 2026-12-01 | „Ibutilide is marketed in Canada as CORVERT.“ → „Ibutilide is listed in the Health Canada Drug Product Database (DPD) as CORVERT.“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for CORVERT added as a quotation | Added a sourced section | [CORVERT — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00050438.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for CORVERT added as a quotation | Added a sourced section | [CORVERT — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00050769.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

