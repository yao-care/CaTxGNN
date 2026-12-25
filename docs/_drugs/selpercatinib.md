---
layout: default
title: Selpercatinib
parent: Model Prediction Only (L5)
nav_order: 842
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-25
description: "Selpercatinib: predicted new indication Pulmonary hypertension (evidence level L5). Approved use: Not available in the data compiled for this report"
monitor_inn: "SELPERCATINIB"
predicted_indications: ["pulmonary hypertension", "migraine disorder", "migraine with brainstem aura"]
---

# Selpercatinib
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **3** 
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

## Selpercatinib: From an Unspecified Original Indication to Pulmonary Hypertension
{: .text-alpha }

## One-Sentence Summary

Selpercatinib is a selective RET kinase inhibitor marketed in Canada as RETEVMO, but the data compiled for this report do not state its approved indication.
The TxGNN model predicts it may be effective for **pulmonary hypertension**, but this is a model prediction only, with **0 registered clinical trials** and **3 publications**, none of which studies pulmonary hypertension.
The evidence is weak, and the supplied data suggest a possible safety signal rather than a therapeutic link.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not available in the data compiled for this report |
| Predicted New Indication | Pulmonary hypertension |
| TxGNN Prediction Score | 0.9918 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 4 of 4) |
| Number of DINs | 4 (marketed: 4) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for selpercatinib: "Selpercatinib is a kinase inhibitor. Selpercatinib inhibited wild-type RET and multiple mutated RET isoforms as well as VEGFR1 and VEGFR3 with IC 50 values ranging from 0.92 nM to 67.8 nM. In other enzyme assays, selpercatinib also inhibited FGFR 1, 2, and 3 at higher concentrations that were still clinically achievable." ([DailyMed: Retevmo (selpercatinib) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7fa848ba-a59c-4144-9f52-64d090f4d828), label version 2026-09-11; accessed 2026-11-19.) Based on known information, selpercatinib is a selective RET kinase inhibitor. The literature compiled for this report relates to RET fusion-positive non-small-cell lung cancer and RET-mutated medullary thyroid carcinoma. The official Canadian indication text is not available here.

The prediction score is very high (0.9905), but the data do not document any pathway linking RET inhibition to pulmonary vascular remodelling. Multi-kinase inhibitors have been explored in pulmonary arterial hypertension, but selective RET inhibition has no established rationale in this setting. Other kinase-inhibitor classes have been associated with vascular or hypertensive adverse effects, so a safety signal is more plausible than a therapeutic benefit. The score should be treated as a hypothesis-generating signal only.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [39372206](https://pubmed.ncbi.nlm.nih.gov/39372206/) | 2024 | Cohort (real-world pharmacovigilance) | Frontiers in Pharmacology | Compares adverse event profiles of pralsetinib and selpercatinib using FDA adverse event reports |
| [34178121](https://pubmed.ncbi.nlm.nih.gov/34178121/) | 2021 | Cohort (retrospective) | Therapeutic Advances in Medical Oncology | Real-world use of selpercatinib in RET fusion-positive NSCLC through an access program |
| [41918669](https://pubmed.ncbi.nlm.nih.gov/41918669/) | 2026 | Case report | Cureus | Long-term management and targeted therapy in metastatic medullary thyroid carcinoma with MEN 2B and RET M918T mutation |

None of these publications addresses pulmonary hypertension as a treatment target.

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02516918 | RETEVMO | SELPERCATINIB | Marketed |
| 02516926 | RETEVMO | SELPERCATINIB | Marketed |
| 02565668 | RETEVMO | SELPERCATINIB | Marketed |
| 02565676 | RETEVMO | SELPERCATINIB | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-selpercatinib-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for RETEVMO (DIN 02516918), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> RETEVMO (selpercatinib) is indicated as monotherapy for the treatment of:
> • metastatic RET fusion-positive non-small cell lung cancer (NSCLC) in adult patients,
> • RET-mutant medullary thyroid cancer (MTC) in adult and pediatric patients 12 years of age and older with unresectable advanced or metastatic disease,
> • RET fusion-positive differentiated thyroid carcinoma in adult patients with advanced or metastatic disease (not amenable to surgery or radioactive iodine therapy) following prior treatment with sorafenib and/or lenvatinib.

Source: [RETEVMO — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086472.PDF), section 1 INDICATIONS; DIN 02516918; product monograph date 2026-10-19; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-selpercatinib-1 -->

<!-- review:begin ca-lsmpcfr-20261225-selpercatinib-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for RETEVMO (DIN 02516918), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> RETEVMO (selpercatinib) est indiqué en monothérapie pour le traitement :
> • des adultes atteints d’un cancer du poumon non à petites cellules (CPNPC) métastatique comportant une fusion du gène RET,
> • des adultes et des enfants de 12 ans et plus atteints d’un cancer médullaire de la thyroïde (CMT) non résécable de stade avancé ou métastatique comportant des mutations du gène RET,
> • des adultes atteints d’un cancer de la thyroïde différencié de stade avancé ou métastatique comportant une fusion du gène RET (ne se prêtant pas à une intervention chirurgicale ou à un traitement par de l’iode radioactif) ayant reçu un traitement antérieur par le sorafénib ou le lenvatinib, ou les deux.

Source: [RETEVMO — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086671.PDF), section 1 INDICATIONS (French product monograph); DIN 02516918; product monograph date 2026-10-19; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-selpercatinib-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (selective RET kinase inhibitor) |
| Myelosuppression Risk | Please refer to the package insert warnings and precautions |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Please refer to the package insert warnings and precautions |
| Handling Protection | Please refer to the package insert warnings and precautions |

---

## Safety Considerations

- **Drug Interactions**: The interaction query returned 100 records. The 20 shown in the data include the following.
  - **Major**: famotidine, ranitidine, cimetidine, rabeprazole, omeprazole, dexlansoprazole (acid-suppressing agents), aprepitant, dexamethasone, clarithromycin, magnesium oxide.
  - **Moderate**: hydrocortisone, triamcinolone, betamethasone, budesonide, pioglitazone, saxagliptin, loperamide, bisacodyl, polyethylene glycol (3350 with electrolytes).

For warnings and contraindications, please refer to the package insert.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on model output alone (L5), with no clinical trials and no literature on pulmonary hypertension. No mechanistic link is documented, and a vascular adverse-effect signal is more plausible than benefit.

**To proceed, the following is needed:**
- Health Canada package insert warnings, contraindications and approved indication text (currently blocking safety screening)
- Mechanism of action data from DrugBank
- A preclinical hypothesis and supporting data linking RET inhibition to pulmonary vascular biology
- A review of pulmonary or vascular adverse events in pharmacovigilance data
- Dosage form and route information to assess route compatibility

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Retevmo (selpercatinib) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7fa848ba-a59c-4144-9f52-64d090f4d828) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for RETEVMO added as a quotation | Added a sourced section | [RETEVMO — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086472.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for RETEVMO added as a quotation | Added a sourced section | [RETEVMO — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086671.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

