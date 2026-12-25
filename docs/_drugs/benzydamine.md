---
layout: default
title: Benzydamine
parent: Model Prediction Only (L5)
nav_order: 105
drugbank_id: DB09084
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Benzydamine: predicted new indication benign prostatic hyperplasia (evidence level L5). Approved use: Not specified in the available licence data"
monitor_inn: "Benzydamine"
predicted_indications: ["benign prostatic hyperplasia (disease)"]
---

# Benzydamine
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

## Benzydamine: From Locally Marketed Single-Ingredient Products to Benign Prostatic Hyperplasia
{: .text-alpha }

## One-Sentence Summary

Benzydamine is a non-steroidal anti-inflammatory agent with local anesthetic activity, and it is listed in the Health Canada Drug Product Database (DPD) as single-ingredient products. The TxGNN model predicts it may be effective for **benign prostatic hyperplasia (BPH)**. At present there are **no clinical trials and no publications** supporting this direction, so the prediction rests on model output alone.

<!-- review:begin ca-lic-20261201s-benzydamine-2 -->

> **Review correction (2026-12-01)**: Originally stated: "and it is currently marketed in Canada in four single-ingredient products." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-benzydamine-2 -->

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not specified in the available licence data |
| Predicted New Indication | Benign prostatic hyperplasia |
| TxGNN Prediction Score | 0.9926 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 4 of 4) |
| Number of DINs | 4 (marketed: 4) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of benzydamine as: Cyclooxygenase inhibitor ([ChEMBL CHEMBL12610 (benzydamine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL12610), CC BY-SA 3.0; accessed 2026-11-19.) Based on general knowledge, benzydamine is a non-steroidal anti-inflammatory agent with local anesthetic activity. Its reported actions include inhibition of pro-inflammatory cytokines (TNF-alpha, IL-1beta) and membrane-stabilizing effects. This description could not be confirmed from the supplied data.

Chronic prostatic inflammation and lower urinary tract symptoms are thought to contribute to BPH. A plausible, but unverified, link therefore exists through anti-inflammatory and analgesic effects. No direct evidence shows that benzydamine affects prostate growth or urinary outflow obstruction. The score of 0.9926 comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. It should be treated as a hypothesis, not as evidence of efficacy.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available.

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02229777 | PHARIXIA | BENZYDAMINE HYDROCHLORIDE | Marketed |
| 02239537 | PMS-BENZYDAMINE | BENZYDAMINE HYDROCHLORIDE | Marketed |
| 02463105 | ODAN-BENZYDAMINE | BENZYDAMINE HYDROCHLORIDE | Marketed |
| 02494434 | PHARIXIA ALCOHOL FREE | BENZYDAMINE HYDROCHLORIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The DINs in the table above are single-ingredient products; the table shows the current status of each in the DPD.

<!-- review:begin ca-lic-20261201s-benzydamine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All four licences are valid single-ingredient products." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-benzydamine-1 -->

---

<!-- review:begin ca-lsmpc-20261225-benzydamine-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for PHARIXIA (DIN 02229777), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> PHARIXIA (benzydamine hydrochloride) is indicated for the relief of pain in acute sore throat and for the symptomatic relief of oro-pharyngeal mucositis caused by radiation therapy.

Source: [PHARIXIA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00022448.PDF), section 1 INDICATIONS; DIN 02229777; product monograph date 2013-10-11; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-benzydamine-1 -->

<!-- review:begin ca-lsmpcfr-20261225-benzydamine-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for PHARIXIA (DIN 02229777), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> PHARIXIA (chlorhydrate de benzydamine) est indiqué pour soulager la douleur associée au mal de gorge aigu et pour le soulagement symptomatique de la mucosite oropharyngée causée par la radiothérapie.

Source: [PHARIXIA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00022611.PDF), section 1 INDICATIONS (French product monograph); DIN 02229777; product monograph date 2013-10-11; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-benzydamine-1 -->

## Safety Considerations

Please refer to the package insert for safety information. No drug interaction records were found in the data compiled for this report, and no disease-level contraindications were identified from the knowledge graph.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The only support for this indication is a score from the TxGNN model (deep learning), which may reflect similarities the model learned between related diseases, not biological evidence. There are no clinical trials or publications, the mechanism of action data is missing, and the Canadian licence data lack indication text and dosage forms. Without these, the prediction cannot be meaningfully assessed. The Health Canada safety label data are also missing, which blocks progression to safety screening.

**To proceed, the following is needed:**
- Health Canada package insert (warnings, contraindications, approved indications, dosage forms)
- Mechanism of action data from DrugBank
- Route-of-administration compatibility assessment. Benzydamine products are typically topical or oral-rinse, which may not reach prostate tissue, so this needs to be checked.
- A targeted literature and trial search for benzydamine in BPH or prostatic inflammation
- Preclinical or mechanistic studies, if no clinical evidence is found

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL12610 (benzydamine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL12610) |
| 2026-12-01 | „All four licences are valid single-ingredient products.“ → „The DINs in the table above are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-01 | „and it is currently marketed in Canada in four single-ingredient products.“ → „and it is listed in the Health Canada Drug Product Database (DPD) as single-ingredient pr…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for PHARIXIA added as a quotation | Added a sourced section | [PHARIXIA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00022448.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for PHARIXIA added as a quotation | Added a sourced section | [PHARIXIA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00022611.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

