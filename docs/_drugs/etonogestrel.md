---
layout: default
title: Etonogestrel
parent: Model Prediction Only (L5)
nav_order: 366
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
monitor_inn: "ETONOGESTREL"
predicted_indications: ["amenorrhea (disease)", "breast fibrocystic disease", "blunt duct adenosis of breast", "apocrine adenosis of breast", "benign mammary dysplasia"]
description: "Etonogestrel: predicted new indication Amenorrhea (disease) (evidence level L5). In Canada: 3 DINs (3 marketed)"
---

# Etonogestrel
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **5** 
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

## Etonogestrel: Amenorrhea (disease)
{: .text-alpha }

## One-Sentence Summary

Etonogestrel is a progestin hormone marketed in Canada in a contraceptive implant and vaginal rings.
The TxGNN model predicts it may be relevant to **amenorrhea**, but there are **0 clinical trials** and **1 publication** (unrelated to this drug or indication) behind this prediction.
The prediction rests on the model alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Amenorrhea (disease) |
| TxGNN Prediction Score | 0.9984 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 3 of 3) |
| Number of DINs | 3 (marketed: 3) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for etonogestrel: "The contraceptive effect of NEXPLANON is achieved by suppression of ovulation, increased viscosity of the cervical mucus, and alterations in the endometrium." ([DailyMed: Nexplanon (etonogestrel) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=487f8a62-e142-457c-97cc-2e398fde7594), label version 2026-05-28; accessed 2026-11-19.) Based on general pharmacology, etonogestrel is a progestin that suppresses ovulation and thins the endometrium.

Amenorrhea is a well-known effect of the implant, usually seen as a bleeding-pattern outcome of use. So a biological link exists. However, this is an expected pharmacologic effect, not a therapeutic goal that has been tested. The score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

Other predicted indications are all L5 and none has any trials or relevant literature:
- Breast fibrocystic disease (0.9961)
- Blunt duct adenosis of breast (0.9929)
- Apocrine adenosis of breast (0.9929)
- Benign mammary dysplasia (0.9921)

These are benign breast conditions where progestins might oppose estrogen-driven proliferation. This rationale is theoretical only.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [33430924](https://pubmed.ncbi.nlm.nih.gov/33430924/) | 2021 | RCT protocol | Trials | Study protocol for BIO101 in preventing respiratory deterioration in COVID-19 pneumonia. Unrelated to etonogestrel or amenorrhea, so it gives no supporting evidence. |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02253186 | NUVARING | ETHINYL ESTRADIOL; ETONOGESTREL | Marketed |
| 02499509 | NEXPLANON | ETONOGESTREL | Marketed |
| 02520028 | HALOETTE | ETHINYL ESTRADIOL; ETONOGESTREL | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-etonogestrel-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for NEXPLANON (DIN 02499509), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> NEXPLANON® (etonogestrel) is indicated for:
> • Prevention of pregnancy for up to 3 years.

Source: [NEXPLANON — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085224.PDF), section 1 INDICATIONS; DIN 02499509; product monograph date 2026-07-02; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-etonogestrel-1 -->

<!-- review:begin ca-lsmpcfr-20261225-etonogestrel-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for NEXPLANON (DIN 02499509), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> NEXPLANON® (étonogestrel) est indiqué pour :
> • la prévention de la grossesse pour une période allant jusqu’à 3 ans.

Source: [NEXPLANON — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085543.PDF), section 1 INDICATIONS (French product monograph); DIN 02499509; product monograph date 2026-07-02; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-etonogestrel-1 -->

## Safety Considerations

**Knowledge-graph contraindication signals** (from drug-disease links in the TxGNN knowledge graph, not from label text) include:
- Cardiovascular and metabolic: hypertension, coronary artery disease, thrombophlebitis, diabetes mellitus, diabetic ketoacidosis, hyperlipidemia, hypertriglyceridemia, obesity
- Liver, gallbladder and kidney disease
- Neurological: epilepsy, migraine
- Female breast carcinoma
- Others: porphyria, systemic lupus erythematosus, asthma, anxiety and related disorders

**Drug interactions:** 100 interactions were found. The 20 shown in the data are all rated Moderate. They fall mainly into these groups:
- Antidiabetic agents: acarbose, metformin, glimepiride, chlorpropamide, alogliptin, saxagliptin, canagliflozin, dapagliflozin, empagliflozin, albiglutide, dulaglutide, semaglutide, and insulins (aspart, degludec, detemir, glargine, glulisine)
- Others: aprepitant, clarithromycin, linaclotide

Please refer to the package insert for official warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The evidence is model prediction only (L5). No trials exist, and the one linked publication is unrelated. Amenorrhea is an expected effect of etonogestrel rather than a treatment target, so it is hard to frame as a repurposing opportunity.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Mechanism of action data
- Approved indication text for each Canadian license
- Relevant clinical or observational studies of etonogestrel in amenorrhea or benign breast conditions
- A clear clinical rationale for whether amenorrhea would be a therapeutic goal rather than a side effect

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available from the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Nexplanon (etonogestrel) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=487f8a62-e142-457c-97cc-2e398fde7594) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for NEXPLANON added as a quotation | Added a sourced section | [NEXPLANON — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085224.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for NEXPLANON added as a quotation | Added a sourced section | [NEXPLANON — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085543.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

