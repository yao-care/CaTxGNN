---
layout: default
title: Erdafitinib
parent: Model Prediction Only (L5)
nav_order: 341
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
description: "Erdafitinib: predicted new indication Pulmonary hypertension (evidence level L5). Approved use: Not available in the data compiled for this report"
monitor_inn: "Erdafitinib"
predicted_indications: ["pulmonary hypertension", "kyphoscoliotic heart disease", "amenorrhea (disease)", "rheumatoid arthritis", "amyotrophic lateral sclerosis", "brachydactyly-syndactyly syndrome"]
---

# Erdafitinib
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

## Erdafitinib: From Its Marketed Use to Pulmonary Hypertension
{: .text-alpha }

## One-Sentence Summary

Erdafitinib is a pan-FGFR (FGFR1-4) tyrosine kinase inhibitor marketed in Canada as BALVERSA. The approved indication text is not available in the data compiled for this report.
The TxGNN model predicts it may be effective for **pulmonary hypertension**, but there are **0 clinical trials** and **0 publications** supporting this direction, so the prediction rests on the model alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not available in the data compiled for this report |
| Predicted New Indication | Pulmonary hypertension |
| TxGNN Prediction Score | 0.9938 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 3 of 3) |
| Number of DINs | 3 (marketed: 3) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for erdafitinib: "Erdafitinib is a kinase inhibitor that binds to and inhibits enzymatic activity of FGFR1, FGFR2, FGFR3 and FGFR4 based on in vitro data. Erdafitinib inhibited FGFR phosphorylation and signaling and decreased cell viability in cell lines expressing FGFR genetic alterations, including point mutations, amplifications, and fusions." ([DailyMed: Balversa (erdafitinib) prescribing information, Janssen Products LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2a8aa5c0-6c92-4566-8c45-e8f4d1fc20ee), label version 2025-10-24; accessed 2026-11-19.) Based on known information, erdafitinib is a pan-FGFR (FGFR1-4) tyrosine kinase inhibitor.

FGF/FGFR signaling has been implicated in pulmonary vascular remodeling and smooth muscle proliferation. This offers a plausible but unvalidated rationale for pulmonary hypertension. The TxGNN score is very high (0.9938, rank 10,953), but it is a model prediction only.

Safety is a concern. FGFR inhibitors are known to cause hyperphosphatemia, ocular toxicity, and nail and skin effects. The net benefit in a cardiopulmonary population is unknown.

Other predictions in the top 10 are weaker or lack a clear mechanistic link:
- **Rheumatoid arthritis** is the only one with any literature. That literature is a general kinase inhibitor review, not RA-specific evidence.
- **Kyphoscoliotic heart disease, amenorrhea, ALS (and related entries), brachydactyly-syndactyly syndrome, axial spondylometaphyseal dysplasia, and Mills syndrome** have no supporting trials or literature.
- **For several of these**, inhibiting FGFR could be ineffective or even harmful.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available for pulmonary hypertension.

The only literature in the top 10 predictions is for rheumatoid arthritis (rank 4). It is general context, not evidence of efficacy:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [31862477](https://pubmed.ncbi.nlm.nih.gov/31862477/) | 2020 | Review | Pharmacological Research | 2020 update on properties of FDA-approved small molecule kinase inhibitors, including erdafitinib. It has no RA-specific clinical data. |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02493217 | BALVERSA | ERDAFITINIB | Marketed |
| 02493225 | BALVERSA | ERDAFITINIB | Marketed |
| 02493233 | BALVERSA | ERDAFITINIB | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-erdafitinib-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for BALVERSA (DIN 02493217), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> BALVERSA (erdafitinib) is indicated for the treatment of adult patients with locally advanced unresectable or metastatic urothelial carcinoma (UC), harbouring susceptible fibroblast growth factor receptor (FGFR)3 genetic alterations, who have disease progression during or following at least one line of prior therapy including within 12 months of neoadjuvant or adjuvant therapy.
> BALVERSA should not be used for the treatment of patients who are eligible for and have not received prior programmed death receptor-1 (PD-1) or programmed death-ligand 1(PD-L1) inhibitor therapy (see 14 Clinical Trials).

Source: [BALVERSA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082880.PDF), section 1 INDICATIONS; DIN 02493217; product monograph date 2025-12-18; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-erdafitinib-1 -->

<!-- review:begin ca-lsmpcfr-20261225-erdafitinib-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for BALVERSA (DIN 02493217), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> BALVERSA (erdafitinib) est indiqué pour le traitement des patients adultes atteints d’un carcinome urothélial (CU) non résécable localement avancé ou métastatique, présentant des altérations génétiques du FGFR3 (récepteur du facteur de croissance des fibroblastes 3) sensibles au traitement, et dont la maladie a progressé pendant ou après au moins une ligne de traitement, y compris au cours des 12 mois suivant un traitement néoadjuvant ou adjuvant.

Source: [BALVERSA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00083333.PDF), section 1 INDICATIONS (French product monograph); DIN 02493217; product monograph date 2025-12-18; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-erdafitinib-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (kinase inhibitor, FGFR1-4) |
| Myelosuppression Risk | Please refer to the package insert warnings and precautions |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Serum phosphate, ocular examination, and skin and nail assessment, based on the known class effects of FGFR inhibitors. Please also refer to the package insert. |
| Handling Protection | Please refer to the package insert warnings and precautions |

---

## Safety Considerations

- **Drug Interactions**: The interaction screen was completed and returned 100 interacting drugs. The 20 entries reviewed include:
  - **Major**: cholecalciferol, calcitriol, calcifediol, calcium phosphate, calcium acetate, dexamethasone, clarithromycin, magnesium oxide, magnesium sulfate, magnesium chloride.
  - **Moderate**: metformin, loperamide, saxagliptin, linagliptin, empagliflozin, eliglustat, naldemedine, naloxegol, prucalopride, rifaximin.
- **Class-related concerns**: Hyperphosphatemia, ocular toxicity, and nail and skin effects are known with FGFR inhibitors. The interactions with vitamin D and calcium or phosphate-containing products are consistent with the phosphate-related concern.

Please refer to the package insert for warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction for pulmonary hypertension has a very high model score but no clinical trials or literature behind it (evidence level L5). The mechanistic rationale is plausible but unvalidated. The known toxicity profile of FGFR inhibitors adds uncertainty for a cardiopulmonary population.

**To proceed, the following is needed:**
- Health Canada package insert warnings, contraindications, and approved indications (a blocking gap for safety screening)
- Detailed mechanism of action data
- Preclinical evidence for FGFR inhibition in pulmonary vascular remodeling
- A benefit-risk assessment of hyperphosphatemia, ocular, and skin and nail toxicity in patients with pulmonary hypertension
- Review of the major drug interactions, particularly with vitamin D, calcium, and magnesium products

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Balversa (erdafitinib) prescribing information, Janssen Products LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2a8aa5c0-6c92-4566-8c45-e8f4d1fc20ee) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for BALVERSA added as a quotation | Added a sourced section | [BALVERSA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082880.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for BALVERSA added as a quotation | Added a sourced section | [BALVERSA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00083333.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

