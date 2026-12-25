---
layout: default
title: Elagolix
parent: Model Prediction Only (L5)
nav_order: 318
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Elagolix: predicted new indication Amenorrhea (evidence level L5). Approved use: Endometriosis (endometriosis of uterus)"
monitor_inn: "ELAGOLIX"
predicted_indications: ["amenorrhea (disease)"]
---

# Elagolix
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

## Elagolix: From Endometriosis to Amenorrhea
{: .text-alpha }

## One-Sentence Summary

Elagolix is an oral GnRH receptor antagonist originally used to treat endometriosis.
The TxGNN model predicts it may be effective for **amenorrhea**, but there are **no registered clinical trials** and only **4 publications**, none of which study amenorrhea as a disease to be treated.
Amenorrhea appears in that literature as an expected on-treatment effect of menstrual suppression, not as a therapeutic target.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Endometriosis (endometriosis of uterus) |
| Predicted New Indication | Amenorrhea |
| TxGNN Prediction Score | 0.9975 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for elagolix: "ORILISSA is a GnRH receptor antagonist that inhibits endogenous GnRH signaling by binding competitively to GnRH receptors in the pituitary gland. Administration of ORILISSA results in dose-dependent suppression of luteinizing hormone (LH) and follicle-stimulating hormone (FSH), leading to decreased blood concentrations of the ovarian sex hormones, estradiol and progesterone." ([DailyMed: Orilissa (elagolix) prescribing information, AbbVie Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a86757b3-09c5-fd3b-1223-244e94f50a66), label version 2025-12-19; accessed 2026-11-19.) Based on general pharmacology, elagolix is a GnRH receptor antagonist. It suppresses pituitary release of LH and FSH, which lowers ovarian production of estradiol and progesterone. This hypoestrogenic state reduces endometrial proliferation and is the basis of its benefit in endometriosis.

The same mechanism commonly leads to markedly reduced menstrual bleeding or amenorrhea. This overlap probably explains the very high model score. However, amenorrhea here is a pharmacodynamic effect of the drug, not a condition it would treat. Elagolix would be expected to cause or worsen amenorrhea of hypoestrogenic origin. The prediction is therefore mechanistically understandable but does not support a valid therapeutic use.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [37769311](https://pubmed.ncbi.nlm.nih.gov/37769311/) | 2023 | Clinical study (RCT per title) | Obstetrics and Gynecology | Elagolix 150 mg once daily monotherapy for heavy menstrual bleeding in uterine leiomyomas |
| [32702363](https://pubmed.ncbi.nlm.nih.gov/32702363/) | 2021 | Post hoc analysis of RCT data | American Journal of Obstetrics and Gynecology | Predictors of response to elagolix with add-back therapy in heavy menstrual bleeding with fibroids |
| [37103532](https://pubmed.ncbi.nlm.nih.gov/37103532/) | 2023 | Review | Obstetrics and Gynecology | Efficacy and safety of oral GnRH antagonists for uterine leiomyomas |
| [31695514](https://pubmed.ncbi.nlm.nih.gov/31695514/) | 2019 | Short report / Review | International Journal of Women's Health | Clinical utility and emerging efficacy data of elagolix in uterine fibroids |

None of these publications evaluate elagolix as a treatment for amenorrhea.

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02481332 | ORILISSA | ELAGOLIX (ELAGOLIX SODIUM) | Marketed |
| 02481340 | ORILISSA | ELAGOLIX (ELAGOLIX SODIUM) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-elagolix-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for ORILISSA (DIN 02481332), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> ORILISSA (elagolix) is indicated for the treatment of moderate to severe pain associated with endometriosis.

Source: [ORILISSA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00075728.PDF), section 1 INDICATIONS; DIN 02481332; product monograph date 2024-05-28; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-elagolix-1 -->

<!-- review:begin ca-lsmpcfr-20261225-elagolix-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for ORILISSA (DIN 02481332), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> ORILISSA (élagolix) est indiqué pour le traitement des douleurs modérées à intenses associées à l’endométriose.

Source: [ORILISSA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00075960.PDF), section 1 INDICATIONS (French product monograph); DIN 02481332; product monograph date 2024-05-28; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-elagolix-1 -->

## Safety Considerations

- **Knowledge-graph contraindication signals** (from the drug-disease network, not label text): liver failure, osteoporosis, postmenopausal osteoporosis. Consistent with the hypoestrogenic mechanism, bone loss is a relevant concern.
- **Drug Interactions**: 100 interactions were identified. Examples shown here are:
  - **Major**: clarithromycin
  - **Moderate**: loperamide, aprepitant, dexamethasone, cimetidine, saxagliptin, clotrimazole, eliglustat, empagliflozin, linagliptin, repaglinide, rifaximin, naltrexone, among others
  - **Minor**: fidaxomicin, prucalopride

Please refer to the package insert for label warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The high score probably reflects the drug's menstrual-suppressing effect rather than a therapeutic opportunity. Amenorrhea is an expected pharmacological effect of elagolix, so using it to treat amenorrhea is not supported. No clinical trials exist, and the literature does not address this indication.

**To proceed, the following is needed:**
- A clear clinical rationale showing a patient population in which inducing or treating amenorrhea would be a valid goal (for example, reframing toward heavy menstrual bleeding in uterine fibroids, which has actual literature support)
- Mechanism of action data from DrugBank
- Health Canada package insert warnings, contraindications, and approved indication text
- Bone-density and liver-safety risk assessment for any new use

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Orilissa (elagolix) prescribing information, AbbVie Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a86757b3-09c5-fd3b-1223-244e94f50a66) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for ORILISSA added as a quotation | Added a sourced section | [ORILISSA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00075728.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for ORILISSA added as a quotation | Added a sourced section | [ORILISSA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00075960.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

