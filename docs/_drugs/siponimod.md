---
layout: default
title: Siponimod
parent: Model Prediction Only (L5)
nav_order: 852
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
description: "Siponimod: predicted new indication Pulmonary hypertension (evidence level L5). Approved use: Not specified in the licence data compiled for this report"
monitor_inn: "Siponimod"
predicted_indications: ["pulmonary hypertension", "migraine disorder", "kyphoscoliotic heart disease", "migraine with brainstem aura", "Prinzmetal angina", "rheumatoid arthritis", "atrophoderma vermiculata"]
---

# Siponimod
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

## Siponimod: From Its Approved Use to Pulmonary Hypertension
{: .text-alpha }

## One-Sentence Summary

Siponimod is a selective S1P1/S5 receptor modulator marketed in Canada under the brand name MAYZENT. The TxGNN model predicts it may be effective for **pulmonary hypertension**, but **no clinical trials and no publications** currently support this prediction. It is a computational signal only.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not specified in the licence data compiled for this report |
| Predicted New Indication | Pulmonary hypertension |
| TxGNN Prediction Score | 0.9968 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for siponimod: "Siponimod is an S1P receptor modulator. Siponimod binds with high affinity to S1P receptors 1 and 5. Siponimod blocks the capacity of lymphocytes to egress from lymph nodes, reducing the number of lymphocytes in peripheral blood." ([DailyMed: Mayzent (siponimod) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=44492772-5aed-4627-bd85-e8e89f308bb3), label version 2026-06-30; accessed 2026-11-19.) Siponimod is known as a selective modulator of the S1P1 and S5 receptors. S1P signalling affects lymphocyte trafficking, vascular endothelial barrier function and vascular remodelling, so a biological rationale for pulmonary vascular disease is conceivable.

However, this link is speculative. S1P1 modulators are associated with bradycardia and other cardiovascular effects, which is a concern in a cardiopulmonary condition. The high TxGNN score reflects network-based computational similarity and is not evidence of clinical benefit.

Other top-ranked predictions for this drug are also worth noting. Rheumatoid arthritis (rank 7, score 0.9916) is the most biologically plausible, because S1P signalling regulates immune cell trafficking. A 2021 review supports this mechanism. It is a research question only, and no rheumatoid arthritis trials exist.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available for pulmonary hypertension.

For context, the migraine-related predictions (ranks 2, 4 and 5) are linked only to indirect literature:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [35382764](https://pubmed.ncbi.nlm.nih.gov/35382764/) | 2022 | Review (case report) | BMC Anesthesiology | A patient with multiple sclerosis had remission of comorbid migraine after starting interferon β1a. Siponimod is discussed only as an immunomodulator therapy, and this is not evidence of efficacy. |
| [28703543](https://pubmed.ncbi.nlm.nih.gov/28703543/) | 2017 | Review | Revue Médicale Suisse | A general neurology annual update. No specific link to siponimod in migraine. |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02496429 | MAYZENT | SIPONIMOD | Marketed |
| 02496437 | MAYZENT | SIPONIMOD | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-siponimod-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for MAYZENT (DIN 02496429), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> MAYZENT® (siponimod) is indicated for the treatment of patients with secondary progressive multiple sclerosis (SPMS) with active disease evidenced by relapses or imaging features characteristic of multiple sclerosis inflammatory activity, to delay the progression of physical disability.
> MAYZENT should only be prescribed by neurologists who are experienced in the treatment of multiple sclerosis, and are knowledgeable of the efficacy and safety profile of MAYZENT and are able to discuss benefits/harms with patients.

Source: [MAYZENT — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085948.PDF), section 1 INDICATIONS; DIN 02496429; product monograph date 2026-09-01; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-siponimod-1 -->

<!-- review:begin ca-lsmpcfr-20261225-siponimod-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for MAYZENT (DIN 02496429), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> MAYZENTMD (siponimod) est indiqué pour le traitement des patients atteints de sclérose en plaques progressive secondaire (SPPS) active, caractérisée par la survenue de poussées ou la présence de lésions inflammatoires typiques de la sclérose en plaques aux épreuves d’imagerie, afin de retarder la progression de l’incapacité physique.
> MAYZENT ne doit être prescrit que par un neurologue expérimenté dans le traitement de la sclérose en plaques, qui connaît bien le profil d’efficacité et d’innocuité de MAYZENT et qui est en mesure de discuter des risques et des bienfaits du traitement avec le patient.

Source: [MAYZENT — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086198.PDF), section 1 INDICATIONS (French product monograph); DIN 02496429; product monograph date 2026-09-01; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-siponimod-1 -->

## Safety Considerations

**Drug Interactions:** The interaction screening returned 100 interacting drugs in total. The 20 reviewed for this report include many rated Major, such as:
- Corticosteroids: hydrocortisone, dexamethasone, betamethasone, budesonide, triamcinolone
- Acid reducers: famotidine, ranitidine, cimetidine
- Antiemetics and related drugs: aprepitant, dolasetron, palonosetron
- Anti-infectives: clarithromycin, levofloxacin
- Anabolic steroid: oxandrolone

Moderate-level interactions include loperamide, bisacodyl, picosulfuric acid, polyethylene glycol, sodium sulfate and naltrexone.

**Class-related concern:** S1P1 modulators are associated with bradycardia and cardiac conduction effects. This is relevant to cardiovascular conditions such as pulmonary hypertension. Lymphopenia is also expected, and it is relevant for infection risk.

Please refer to the package insert for full warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction for pulmonary hypertension rests only on a computational score. There are no clinical trials or publications, and the drug's known cardiovascular effects raise a safety concern. The evidence level is L5.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from Health Canada, which are a blocking gap for safety screening
- Original approved indication text and dosage form for the two DINs
- Mechanism of action data (for example, from DrugBank)
- Preclinical or mechanistic studies of S1P1/S5 modulation in pulmonary vascular disease
- A cardiovascular safety assessment, especially for heart rate and conduction effects
- Consider prioritising rheumatoid arthritis for exploratory preclinical investigation, as it has the most plausible mechanistic rationale among the predictions

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Mayzent (siponimod) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=44492772-5aed-4627-bd85-e8e89f308bb3) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for MAYZENT added as a quotation | Added a sourced section | [MAYZENT — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085948.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for MAYZENT added as a quotation | Added a sourced section | [MAYZENT — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086198.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

