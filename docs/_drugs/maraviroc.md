---
layout: default
title: Maraviroc
parent: Model Prediction Only (L5)
nav_order: 573
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-25
description: "Maraviroc: predicted new indication Multiple endocrine neoplasia (evidence level L5). Approved use: Not available in the compiled data"
monitor_inn: "Maraviroc"
predicted_indications: ["multiple endocrine neoplasia", "acne (disease)", "primary cutaneous T-cell lymphoma", "pediatric systemic lupus erythematosus", "primary cutaneous T-cell non-Hodgkin lymphoma", "primary cutaneous B-cell lymphoma", "candidiasis", "complement component 4a deficiency", "cytomegalovirus infection", "HER2 positive breast carcinoma"]
---

# Maraviroc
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

## Maraviroc: From an Unspecified Original Indication to Multiple Endocrine Neoplasia
{: .text-alpha }

## One-Sentence Summary

Maraviroc is a CCR5 antagonist marketed in Canada as CELSENTRI, but the data compiled for this report do not include the text of its approved indication.
The TxGNN model predicts it may be effective for **multiple endocrine neoplasia** (score 0.9982), yet there are **0 clinical trials** and **0 publications** supporting this specific prediction, so it rests on model output alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not available in the compiled data (the Canadian licence records contain no indication text) |
| Predicted New Indication | Multiple endocrine neoplasia |
| TxGNN Prediction Score | 0.9982 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 4 of 4) |
| Number of DINs | 4 (marketed: 4) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for maraviroc: "Maraviroc is an HIV-1 antiviral drug. […] Maraviroc is a member of a therapeutic class called CCR5 co-receptor antagonists. Maraviroc selectively binds to the human chemokine receptor CCR5 present on the cell membrane, preventing the interaction of HIV-1 gp120 and CCR5 necessary for CCR5-tropic HIV-1 to enter cells." ([DailyMed: Selzentry (maraviroc) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3c52dddd-0457-41cd-99e0-d30d4fd00ec5), label version 2023-11-10; accessed 2026-11-19.) Based on general knowledge, maraviroc is a CCR5 antagonist, a class that blocks the chemokine receptor CCR5 on immune cells. This is the mechanism behind its use in HIV infection, but the Canadian licence records here do not state its approved indication.

For multiple endocrine neoplasia (MEN), the analysis found **no direct mechanistic link**. MEN is driven mainly by MEN1 and RET alterations, and nothing in the data shows that CCR5 plays a role in these pathways. The high TxGNN score is a computational prediction only and should not be read as evidence of efficacy.

Other predictions for this drug are somewhat better grounded biologically, though still unproven:
- **HER2-positive breast carcinoma** (score 0.9922): a 2020 preclinical study reported that autocrine CCL5 drives trastuzumab resistance through ERK pathway activation. Blocking CCR5 could theoretically reverse this, making it the most biologically grounded candidate. It remains hypothesis-generating, with no clinical trials.
- **Primary cutaneous T-cell lymphoma** (score 0.9972): chemokine receptors are implicated in skin-homing T-cell trafficking, but the only literature is an indirect 2023 review on ACKR1.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available for multiple endocrine neoplasia.

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02299844 | CELSENTRI | MARAVIROC | Marketed |
| 02299852 | CELSENTRI | MARAVIROC | Marketed |
| 02561921 | WAYMADE-MARAVIROC | MARAVIROC | Marketed |
| 02561948 | WAYMADE-MARAVIROC | MARAVIROC | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The DINs in the table above are single-ingredient products; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information.

<!-- review:begin ca-lic-20261125b-maraviroc-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Both authorizations are valid single-ingredient products." Corrected: DINs marketed after the March 2026 DPD extract were added to the evidence for this page (same matching rule as the original collector), so the earlier count no longer applies. The current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Updated 2026-12-01: fixed licence counts and statuses were removed; the current state is shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261125b-maraviroc-1 -->

---

<!-- review:begin ca-lsmpc-20261225-maraviroc-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for CELSENTRI (DIN 02299844), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> CELSENTRI (maraviroc), in combination with other antiretroviral agents, is indicated for adult patients infected with CCR5-tropic HIV-1.
> The following points should be considered when initiating therapy with CELSENTRI:
> • CCR5 tropism should be confirmed using a highly sensitive tropism assay prior to initiation of CELSENTRI therapy. Outgrowth of pre-existing low-level CXCR4- or dual/mixed-tropic HIV-1 not detected by tropism testing at screening has been associated with virologic failure on CELSENTRI (see 15 MICROBIOLOGY).
> • CELSENTRI is not recommended in patients infected with dual/mixed- or CXCR4-tropic HIV-1;

Source: [CELSENTRI — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00071613.PDF), section 1 INDICATIONS; DIN 02299844; product monograph date 2023-07-12; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-maraviroc-1 -->

<!-- review:begin ca-lsmpcfr-20261225-maraviroc-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for CELSENTRI (DIN 02299844), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> CELSENTRI (maraviroc) est indiqué en association avec d’autres agents antirétroviraux pour le traitement de l’infection par le VIH-1 à tropisme CCR5 chez les adultes.
> Les éléments suivants doivent être pris en considération au moment de l’instauration du traitement par CELSENTRI.

Source: [CELSENTRI — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00071876.PDF), section 1 INDICATIONS (French product monograph); DIN 02299844; product monograph date 2023-07-12; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-maraviroc-1 -->

## Safety Considerations

- **Contraindication signals from the knowledge graph** (these come from drug-disease links in a computational knowledge graph, not from label text): orthostatic hypotension, postural orthostatic tachycardia syndrome, multiple system atrophy, liver disease (including drug-induced liver injury, chronic hepatitis B and hepatitis C infection), kidney disease (including chronic and end-stage renal failure), coronary artery disease, myocardial infarction and ischemia, gallbladder disease, and hemoglobinopathy.
- **Drug Interactions**: 93 interactions were recorded. The only **Major** interaction among the 20 listed is with **clarithromycin**. Most others are Moderate, including aprepitant, dexamethasone, cimetidine, cobicistat, clotrimazole, miconazole, eliglustat, naltrexone, promethazine, rolapitant and deferasirox. Maraviroc is generally understood to be metabolised via CYP3A, so strong CYP3A inhibitors and inducers deserve particular attention.

Please refer to the package insert for official warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no clinical trials or literature behind it (evidence level L5), and no mechanistic link between CCR5 antagonism and multiple endocrine neoplasia was identified. A high model score alone is not enough to justify moving forward.

**To proceed, the following is needed:**
- The Health Canada package insert (warnings, contraindications and approved indication), which is currently missing and blocks safety screening
- Mechanism of action data from DrugBank
- A defined mechanistic hypothesis linking CCR5 to MEN pathogenesis, or a switch in focus to a better-supported candidate such as HER2-positive breast carcinoma (preclinical CCL5–CCR5 evidence)
- Preclinical or early exploratory studies before any clinical consideration

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Selzentry (maraviroc) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3c52dddd-0457-41cd-99e0-d30d4fd00ec5) |
| 2026-12-01 | Corrected: "Both authorizations are valid single-ingredient products." | Corrected (revised 2026-12-01; earlier version kept in the record) | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for CELSENTRI added as a quotation | Added a sourced section | [CELSENTRI — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00071613.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for CELSENTRI added as a quotation | Added a sourced section | [CELSENTRI — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00071876.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

