---
layout: default
title: Theophylline
parent: Model Prediction Only (L5)
nav_order: 907
evidence_level: L5
indication_count: 6
monitor_inn: "THEOPHYLLINE"
predicted_indications: ["thrombotic disease", "nasal cavity disease", "laryngotracheitis", "tracheal disease", "pharyngitis", "acute laryngopharyngitis"]
last_modified_at: 2026-12-01
description: "Theophylline: predicted new indication Thrombotic disease (evidence level L5). Approved use: Asthma"
---

# Theophylline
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

## Theophylline: From Asthma to Thrombotic Disease
{: .text-alpha }

## One-Sentence Summary

Theophylline is a methylxanthine bronchodilator whose relations recorded in the knowledge graph centre on asthma and other chronic airway diseases.
The TxGNN model predicts it may be effective for **thrombotic disease**, but **no clinical trials** and **no publications that directly study theophylline in thrombosis** are available, so the prediction rests on the model score alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Asthma (relation recorded in the knowledge graph; no approved indication text is available in the Canadian licence records) |
| Predicted New Indication | Thrombotic disease |
| TxGNN Prediction Score | 0.9962 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 6 of 6) |
| Number of DINs | 6 (marketed: 6) |
| Number of approvals | 6 (marketed: 6) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for theophylline: "Theophylline has two distinct actions in the airways of patients with reversible obstruction: smooth muscle relaxation (i.e., bronchodilation) and suppression of the response of the airways to stimuli (i.e., non-bronchodilator prophylactic effects)." ([DailyMed: Theo-24 (theophylline anhydrous) prescribing information, ENDO USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7a108fa0-c230-475f-be93-6f864b98a410), label version 2024-07-08; accessed 2026-11-19.) From general pharmacology, theophylline is a nonselective phosphodiesterase (PDE) inhibitor and an adenosine receptor antagonist. PDE inhibition raises cAMP in platelets, which could plausibly reduce platelet aggregation. This is the likely basis for the high model score.

The link to the original airway indications is weak. Asthma and thrombosis are different disease areas, and the data compiled for this report show no established similarity between them. The mechanism also works in two directions: adenosine receptor antagonism could counteract the antiplatelet effect of adenosine. No retrieved literature shows a clinical antithrombotic benefit from theophylline.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

None of the retrieved publications tests theophylline as a treatment for thrombotic disease. The table lists the items closest to the topic, and most are not direct evidence.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [8055680](https://pubmed.ncbi.nlm.nih.gov/8055680/) | 1994 | Review | Clin Pharmacokinet | Pharmacokinetics of ticlopidine, an antiplatelet drug; not about theophylline |
| [6771102](https://pubmed.ncbi.nlm.nih.gov/6771102/) | 1980 | Review | CRC Crit Rev Biochem | Prostaglandins, platelets and atherosclerosis; background on cAMP-mediated antiplatelet mechanisms |
| [8981060](https://pubmed.ncbi.nlm.nih.gov/8981060/) | 1996 | Laboratory study | Gen Pharmacol | Milrinone and adenosine inhibit human platelet response through cAMP; a different drug |
| [749930](https://pubmed.ncbi.nlm.nih.gov/749930/) | 1978 | Laboratory/methodological | Br J Haematol | Platelet factor 4 radioimmunoassay; theophylline appears only as a sample-preparation additive |
| [29254574](https://pubmed.ncbi.nlm.nih.gov/29254574/) | 2018 | Laboratory/methodological | Anal Chim Acta | Aptasensor for detecting theophylline; no therapeutic data |
| [4776567](https://pubmed.ncbi.nlm.nih.gov/4776567/) | 1973 | Not classified | Minerva Cardioangiol | Theophylline nicotinate derivative in chronic obliterating peripheral arteriopathy; a different compound, no abstract available |

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00627410 | ELIXIR DE THEOPHYLLINE | THEOPHYLLINE | Marketed |
| 00692689 | AA-THEO LA | THEOPHYLLINE | Marketed |
| 00692697 | AA-THEO LA | THEOPHYLLINE | Marketed |
| 00692700 | AA-THEO LA | THEOPHYLLINE | Marketed |
| 02360101 | THEO ER | THEOPHYLLINE | Marketed |
| 02360128 | THEO ER | THEOPHYLLINE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The DINs in the table above are single-ingredient products; the table shows the current status of each in the DPD. The licence records compiled for this report contain no indication text.

<!-- review:begin ca-lic-20261201s-theophylline-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All six licences are valid single-ingredient products." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-theophylline-1 -->

<!-- review:begin ca-lsmpc-20261225-theophylline-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for AA-THEO LA (DIN 00692689), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> AA-THEO LA (theophylline) Tablets are indicated for:
> Symptomatic treatment of reversible bronchospasm associated with asthma, chronic bronchitis, emphysema and related bronchospastic disorders in patients 12 years and older.

Source: [AA-THEO LA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00064324.PDF), section 1 INDICATIONS; DIN 00692689; product monograph date 2022-01-13; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-theophylline-1 -->

<!-- review:begin ca-lsmpcfr-20261225-theophylline-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for AA-THEO LA (DIN 00692689), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> AA-THEO LA (théophylline) en comprimés est indiqué dans :
> • le traitement symptomatique du bronchospasme réversible associé à l’asthme, à la bronchite chronique, à l’emphysème et aux troubles bronchospastiques associés chez les patients âgés de 12 ans ou plus.

Source: [AA-THEO LA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00064730.PDF), section 1 INDICATIONS (French product monograph); DIN 00692689; product monograph date 2022-01-13; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-theophylline-1 -->

## Safety Considerations

- **Contraindications recorded in the knowledge graph** (not label text): hypertension, liver failure and liver disease, epilepsy, anxiety and other mental disorders, porphyria, kidney disease, peptic ulcer disease, hypothyroidism, open-angle glaucoma, diabetes mellitus and diabetic ketoacidosis, benign prostatic hyperplasia, thrombocytopenia, neutropenia and agranulocytosis, and others. Thrombocytopenia is of particular note for any antithrombotic use.
- **Drug Interactions** (100 interactions in total; examples):
  - **Major**: bupropion
  - **Moderate**: cimetidine, famotidine, ranitidine, omeprazole, rabeprazole, clarithromycin, doxycycline, tetracycline, minocycline, and several corticosteroids (hydrocortisone, dexamethasone, betamethasone, budesonide, triamcinolone)
  - **Minor**: ephedrine

Please refer to the package insert for the full warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The high model score is not backed by any trial or study that directly examines theophylline in thrombotic disease. The retrieved papers mostly use theophylline as an assay reagent or concern other drugs. The evidence level is therefore L5. The adenosine antagonism could also work against an antiplatelet effect.

**To proceed, the following is needed:**
- Mechanism of action data and the Health Canada package insert warnings and contraindications
- Preclinical or clinical evidence that theophylline reduces thrombus formation or platelet aggregation at tolerated doses
- A safety assessment covering the narrow therapeutic window and the drug interaction burden in patients likely to take anticoagulants or antiplatelet agents

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Theo-24 (theophylline anhydrous) prescribing information, ENDO USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7a108fa0-c230-475f-be93-6f864b98a410) |
| 2026-12-01 | „All six licences are valid single-ingredient products.“ → „The DINs in the table above are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for AA-THEO LA added as a quotation | Added a sourced section | [AA-THEO LA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00064324.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for AA-THEO LA added as a quotation | Added a sourced section | [AA-THEO LA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00064730.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

