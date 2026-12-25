---
layout: default
title: Dienogest
parent: Model Prediction Only (L5)
nav_order: 281
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Dienogest: predicted new indication Amenorrhea (evidence level L5). Approved use: Not listed in the Canadian licence records (the literature describes…"
monitor_inn: "DIENOGEST"
predicted_indications: ["amenorrhea (disease)", "primary ovarian failure", "breast fibrocystic disease", "isolated growth hormone deficiency", "symptomatic form of fragile X syndrome in female carrier", "blepharophimosis-epicanthus inversus-ptosis", "hypogonadotropic hypogonadism with or without anosmia", "partial trisomy/tetrasomy of the short arm of chromosome 5", "blepharophimosis-epicanthus inversus-ptosis due to 3q23 rearrangement syndrome", "partial trisomy/tetrasomy of the short arm of chromosome 18"]
---

# Dienogest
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

## Dienogest: From Endometriosis to Amenorrhea
{: .text-alpha }

## One-Sentence Summary

Dienogest is a progestin that is marketed in Canada as a single-ingredient product. The Health Canada records compiled for this report do not list an approved indication text, but the literature shows it is used mainly for endometriosis.
The TxGNN model predicts it may be effective for **amenorrhea**, with **no registered clinical trials** and **7 publications**, none of which directly tests this use.
Amenorrhea is better understood as an expected effect of dienogest than as a disease it treats, so the prediction is best treated as a research question.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not listed in the Canadian licence records (the literature describes endometriosis as its main use) |
| Predicted New Indication | Amenorrhea |
| TxGNN Prediction Score | 0.9971 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 5 of 5) |
| Number of DINs | 5 (marketed: 5) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of dienogest as: Unknown ([ChEMBL CHEMBL1201864 (dienogest): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201864), CC BY-SA 3.0; accessed 2026-11-19.) Based on what is known, dienogest is a fourth-generation, 19-nortestosterone-derived progestin with strong progestogenic activity and minimal androgenic activity. It partially suppresses ovulation and lowers circulating estradiol.

The link to amenorrhea is therefore real but points the wrong way. Amenorrhea is a well-known result of dienogest treatment in endometriosis, where inducing amenorrhea and a low-estrogen environment is a treatment goal. It is an expected pharmacological effect, not a condition the drug is shown to cure.

Using dienogest to treat secondary amenorrhea is biologically uncertain. Progestins are used for withdrawal-bleed challenges and for endometrial protection when estrogen is present, but dienogest itself suppresses the cycle. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence of a demonstrated therapeutic benefit.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [39090694](https://pubmed.ncbi.nlm.nih.gov/39090694/) | 2024 | Systematic review/meta-analysis | BMC Pharmacol Toxicol | Bayesian summary of adverse events and their frequency during dienogest treatment for endometriosis and adenomyosis |
| [29161960](https://pubmed.ncbi.nlm.nih.gov/29161960/) | 2018 | Retrospective cohort (514 women) | Reprod Sci | Long-term efficacy, safety and recurrence of ovarian endometrioma with dienogest 2 mg daily beyond 12 months |
| [34405378](https://pubmed.ncbi.nlm.nih.gov/34405378/) | 2022 | Review | Rev Endocr Metab Disord | Endocrine background of hormonal treatments for endometriosis, including estrogen dependency and progesterone resistance |
| [41329046](https://pubmed.ncbi.nlm.nih.gov/41329046/) | 2026 | Cohort/laboratory study | Eur J Contracept Reprod Health Care | Dienogest 2 mg shows a high inhibition ratio and transformation index, supporting its use in endometriosis |
| [42438810](https://pubmed.ncbi.nlm.nih.gov/42438810/) | 2026 | Case report | JCEM Case Rep | Primary hyperparathyroidism became overt about 6 months after starting dienogest for menorrhagia |
| [40543564](https://pubmed.ncbi.nlm.nih.gov/40543564/) | 2025 | Review | J Pediatr Adolesc Gynecol | 3-D and virtual-reality visualization for Müllerian anomalies; not directly about dienogest efficacy |
| [34918698](https://pubmed.ncbi.nlm.nih.gov/34918698/) | 2021 | Case report | Medicine | Ovarian granulosa cell tumour in a patient with polycystic ovarian syndrome; not directly relevant |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02374900 | VISANNE | DIENOGEST | Marketed |
| 02493055 | ASPEN-DIENOGEST | DIENOGEST | Marketed |
| 02498189 | JAMP DIENOGEST | DIENOGEST | Marketed |
| 02543613 | M-DIENOGEST | DIENOGEST | Marketed |
| 02551683 | MAR-DIENOGEST | DIENOGEST | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-dienogest-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for VISANNE (DIN 02374900), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> VISANNE (dienogest) is indicated for the management of pelvic pain associated with endometriosis.
> Efficacy of VISANNE has not been tested beyond 15 months.

Source: [VISANNE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00033782.PDF), section 1 INDICATIONS; DIN 02374900; product monograph date 2016-02-16; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-dienogest-1 -->

<!-- review:begin ca-lsmpcfr-20261225-dienogest-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for VISANNE (DIN 02374900), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> VISANNE (diénogest) est indiqué pour la gestion de la douleur pelvienne liée à l’endométriose.
> L’efficacité de VISANNE n’a pas été évaluée au-delà de 15 mois.

Source: [VISANNE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00033884.PDF), section 1 INDICATIONS (French product monograph); DIN 02374900; product monograph date 2016-02-16; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-dienogest-1 -->

## Safety Considerations

- **Knowledge-graph contraindication signals** (from drug-disease links in the TxGNN knowledge graph, not from label text): hypertension, epilepsy, anxiety and neurotic disorders, porphyria, kidney disease, liver disease, gallbladder disease, hypothyroidism, systemic lupus erythematosus, asthma, diabetes mellitus and diabetic ketoacidosis, hypertriglyceridemia, hypercalcemia and related calcium or phosphorus disorders, female breast carcinoma, and thrombophlebitis.
- **Drug Interactions**: 37 interactions were identified. Of the 20 detailed entries, the **Major** ones are sugammadex, griseofulvin, bexarotene, brigatinib, dabrafenib and encorafenib. Most of the others are Moderate, including linaclotide, metreleptin, prucalopride, miltefosine, adalimumab, alefacept, anakinra, asparaginase, canakinumab, certolizumab pegol, cladribine, emapalumab and enasidenib. Ethanol is Minor.
- **Case report signal**: one 2026 report describes primary hyperparathyroidism becoming overt after dienogest-related estrogen changes, which suggests attention to calcium homeostasis.

Please refer to the package insert for the official warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
No clinical trials exist, and the literature covers only endometriosis and safety, with no direct support for treating amenorrhea. Amenorrhea is an expected effect of dienogest, so the prediction has little therapeutic logic and remains a research question.

**To proceed, the following is needed:**
- Health Canada package insert warnings, contraindications and approved indication text, which are required before any safety screening
- Mechanism of action data
- A clear clinical question, such as whether any form of amenorrhea could benefit from dienogest, supported by a literature review or a pilot study
- Review of the knowledge-graph contraindication signals against the official label

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1201864 (dienogest): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201864) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for VISANNE added as a quotation | Added a sourced section | [VISANNE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00033782.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for VISANNE added as a quotation | Added a sourced section | [VISANNE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00033884.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

