---
layout: default
title: Exemestane
parent: Model Prediction Only (L5)
nav_order: 372
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
description: "Exemestane: predicted new indication Antithrombin deficiency type 2 (evidence level L5). Approved use: Not listed in the Canadian licence data"
monitor_inn: "EXEMESTANE"
predicted_indications: ["antithrombin deficiency type 2", "amenorrhea (disease)", "factor 5 excess with spontaneous thrombosis", "heparin cofactor 2 deficiency", "thrombophilia", "migraine disorder", "migraine with brainstem aura"]
---

# Exemestane
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **7** 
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

## Exemestane: From Breast Cancer to Antithrombin Deficiency Type 2
{: .text-alpha }

## One-Sentence Summary

Exemestane is a steroidal aromatase inhibitor that lowers estrogen levels. It is listed in the Health Canada Drug Product Database (DPD), but the data compiled for this report do not list an approved indication text.
The TxGNN model (deep learning) predicts it may be effective for **antithrombin deficiency type 2**, but **no clinical trials and no publications** currently support this prediction. It is a model prediction only.

<!-- review:begin ca-lic-20261201s-exemestane-1 -->

> **Review correction (2026-12-01)**: Originally stated: "It is marketed in Canada under three licences, but" Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-exemestane-1 -->

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not listed in the Canadian licence data |
| Predicted New Indication | Antithrombin deficiency type 2 |
| TxGNN Prediction Score | 0.9983 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 3 of 3) |
| Number of DINs | 3 (marketed: 3) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for exemestane: "Breast cancer cell growth may be estrogen-dependent. Aromatase is the principal enzyme that converts androgens to estrogens both in pre- and postmenopausal women. […] Exemestane is an irreversible, steroidal aromatase inactivator, structurally related to the natural substrate androstenedione." ([DailyMed: Aromasin (exemestane) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cf066b7a-032a-416c-8d40-15ba581423e3), label version 2025-12-24; accessed 2026-11-19.) Based on known information, exemestane is a steroidal aromatase inhibitor that blocks the conversion of androgens to estrogens and lowers circulating estrogen. It is used in hormone-receptor-positive breast cancer in postmenopausal women.

Antithrombin deficiency type 2 is an inherited defect of the *SERPINC1* gene that impairs the function of antithrombin. No plausible mechanistic path from aromatase inhibition to correcting this defect is evident. Lowering estrogen might marginally reduce estrogen-driven thrombotic risk, but this is speculative. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

Other predictions follow a similar pattern:

| Predicted Indication | Score | Evidence Level | Comment |
|------|------|------|------|
| Amenorrhea | 0.9982 | L4 | Literature covers amenorrhea as a treatment-related state in breast cancer patients, not as a condition exemestane treats |
| Factor 5 excess with spontaneous thrombosis | 0.9982 | L5 | No evident mechanism |
| Heparin cofactor 2 deficiency | 0.9982 | L5 | No known mechanism; the score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related thrombophilia diseases, not biological evidence |
| Thrombophilia | 0.9967 | L5 | Aromatase inhibitors carry a lower venous thromboembolism risk than tamoxifen, but this is a safety comparison, not therapeutic evidence |
| Migraine disorder | 0.9902 | L5 | Estrogen fluctuation is a migraine trigger, but aromatase inhibitors can cause headaches |
| Migraine with brainstem aura | 0.9901 | L5 | Largely genetic or channelopathy basis; no supported link |

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for the top-ranked indication, antithrombin deficiency type 2.

For the second-ranked prediction, amenorrhea, the following indirect literature was retrieved. It concerns breast cancer care and does not show that exemestane treats amenorrhea:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [23108951](https://pubmed.ncbi.nlm.nih.gov/23108951/) | 2013 | Cohort | Annals of Oncology | Incidence and predictors of ovarian function recovery in breast cancer patients with chemotherapy-induced amenorrhea who switched from tamoxifen to exemestane |
| [26178334](https://pubmed.ncbi.nlm.nih.gov/26178334/) | 2015 | Review | Oncology (Williston Park) | Role of ovarian suppression in premenopausal women with hormone-receptor-positive early breast cancer |
| [26951320](https://pubmed.ncbi.nlm.nih.gov/26951320/) | 2016 | Review | Journal of Clinical Oncology | Whether estradiol monitoring is needed in women receiving ovarian suppression for breast cancer |
| [31379370](https://pubmed.ncbi.nlm.nih.gov/31379370/) | 2019 | Review | Recenti Progressi in Medicina | Role of LHRH analogues in premenopausal breast cancer; chemotherapy-induced amenorrhea is linked to lower recurrence risk |
| [28118723](https://pubmed.ncbi.nlm.nih.gov/28118723/) | 2016 | Review | Klinicka Onkologie | Aromatase inhibitor treatment in postmenopausal breast cancer and management of side effects |

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02242705 | AROMASIN | EXEMESTANE | Marketed |
| 02390183 | ACT EXEMESTANE | EXEMESTANE | Marketed |
| 02407841 | MED-EXEMESTANE | EXEMESTANE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-exemestane-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for AROMASIN (DIN 02242705), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> AROMASIN (exemestane tablets) is indicated for:
>  the sequential adjuvant treatment of postmenopausal women with estrogen receptor-positive early breast cancer who have received 2-3 years of initial adjuvant tamoxifen therapy.

Source: [AROMASIN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00068416.PDF), section 1 INDICATIONS; DIN 02242705; product monograph date 2022-11-25; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-exemestane-1 -->

<!-- review:begin ca-lsmpcfr-20261225-exemestane-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for AROMASIN (DIN 02242705), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> AROMASIN (comprimés d’exémestane) est indiqué :
>  pour le traitement adjuvant séquentiel du cancer du sein au stade précoce avec récepteurs d’estrogènes, chez des femmes ménopausées qui ont déjà suivi un premier traitement adjuvant par le tamoxifène pendant 2 à 3 ans.

Source: [AROMASIN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00068726.PDF), section 1 INDICATIONS (French product monograph); DIN 02242705; product monograph date 2022-11-25; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-exemestane-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Hormonal therapy (steroidal aromatase inhibitor), not a conventional cytotoxic agent |
| Myelosuppression Risk | Please refer to the package insert warnings and precautions |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Please refer to the package insert warnings and precautions |
| Handling Protection | Please refer to the package insert warnings and precautions |

## Safety Considerations

- **Drug Interactions**: The interaction screen was completed and returned 100 potential interactions. Two are rated Moderate: **dexamethasone** and **troglitazone**. Most of the others, such as pantoprazole, morphine, metformin, omeprazole, simvastatin and acetylsalicylic acid, have no severity rating.
- **Other considerations**: Aromatase inhibitors are contraindicated in women with functional ovaries, and can cause headaches, which is relevant to the migraine predictions.

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a TxGNN model (deep learning) score of 0.9983. There are no clinical trials or publications for antithrombin deficiency type 2, and no plausible mechanism connects aromatase inhibition to the *SERPINC1* defect. The evidence level is L5. None of the other six predicted indications has better support.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from Health Canada
- Mechanism-of-action data for exemestane
- Approved indication text, dosage forms and manufacturers for the three Canadian licences
- Preclinical or mechanistic studies linking aromatase inhibition to antithrombin function, or a re-ranking of predictions toward indications with direct evidence

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Aromasin (exemestane) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cf066b7a-032a-416c-8d40-15ba581423e3) |
| 2026-12-01 | „It is marketed in Canada under three licences, but“ → „It is listed in the Health Canada Drug Product Database (DPD), but“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for AROMASIN added as a quotation | Added a sourced section | [AROMASIN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00068416.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for AROMASIN added as a quotation | Added a sourced section | [AROMASIN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00068726.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

