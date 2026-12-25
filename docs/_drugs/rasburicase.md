---
layout: default
title: Rasburicase
parent: Model Prediction Only (L5)
nav_order: 798
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Rasburicase: predicted new indication hypouricemia, renal (evidence level L5). Approved use: Hyperuricemia"
monitor_inn: "RASBURICASE"
predicted_indications: ["hypouricemia, renal", "hypoxanthine guanine phosphoribosyltransferase partial deficiency", "hepatic porphyria", "primitive portal vein thrombosis", "hepatopulmonary syndrome", "early-onset familial noncirrhotic portal hypertension", "idiopathic copper-associated cirrhosis", "hepatoportal sclerosis", "renal tubular acidosis", "disorder of phenylalanine metabolism"]
---

# Rasburicase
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

## Rasburicase: From Hyperuricemia to Hypouricemia, Renal
{: .text-alpha }

## One-Sentence Summary

Rasburicase is a recombinant urate oxidase originally used to treat hyperuricemia (high blood uric acid).
The TxGNN model predicts it may be effective for **renal hypouricemia**, but there are **0 clinical trials** and **0 publications** supporting this direction.
The prediction is most likely a model artifact and is not biologically plausible.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Hyperuricemia |
| Predicted New Indication | Renal hypouricemia |
| TxGNN Prediction Score | 0.9999 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for rasburicase: "In humans, uric acid is the final step in the catabolic pathway of purines. Rasburicase catalyzes enzymatic oxidation of poorly soluble uric acid into an inactive and more soluble metabolite (allantoin)." ([DailyMed: Elitek (rasburicase) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0ae10bc4-6b65-402f-9db5-2d7753054922), label version 2026-07-30; accessed 2026-11-19.) Based on known pharmacology, rasburicase is a recombinant urate oxidase enzyme that converts uric acid into allantoin, which lowers serum uric acid.

Renal hypouricemia is a condition in which uric acid is already abnormally low, typically because of loss-of-function variants in urate transporters such as URAT1 or GLUT9. Lowering uric acid further is mechanistically counterproductive and could increase the risk of harm. The relationship to the original indication is therefore one of opposition rather than similarity.

The very high TxGNN score (0.9999) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. This prediction should not be considered reasonable on mechanistic grounds.

The other nine predictions in the ranked list also have no supporting trials or literature. One of them, partial HPRT deficiency, is mechanistically related to the original indication because it causes hyperuricemia. However, rasburicase would not correct the underlying defect, and its injectable route and immunogenicity limit chronic use. Standard therapies are allopurinol and febuxostat. The remaining predictions are hepatic, renal tubular, and metabolic conditions with no evident mechanistic link.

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
| 02248416 | FASTURTEC | RASBURICASE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-rasburicase-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for FASTURTEC (DIN 02248416), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> FASTURTEC (Rasburicase for injection) is indicated for:
> • the treatment and prophylaxis of hyperuricemia in pediatric and adult cancer patients.

Source: [FASTURTEC — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00072338.PDF), section 1 INDICATIONS; DIN 02248416; product monograph date 2023-08-31; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-rasburicase-1 -->

<!-- review:begin ca-lsmpcfr-20261225-rasburicase-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for FASTURTEC (DIN 02248416), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> FASTURTEC (rasburicase pour injection) est indiqué pour :
> • le traitement et la prévention de l’hyperuricémie chez les enfants et les adultes atteints de cancer.

Source: [FASTURTEC — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00072699.PDF), section 1 INDICATIONS (French product monograph); DIN 02248416; product monograph date 2023-08-31; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-rasburicase-1 -->

## Safety Considerations

- **Drug Interactions**: 13 interactions were identified.
  - **Major (2):** Prilocaine and nitrous acid.
  - **Moderate (11):** Topical or ophthalmic local anaesthetics (tetracaine, lidocaine, benzocaine, cocaine, proparacaine, oxybuprocaine, cinchocaine) and idelalisib.
- **Other risks noted in the assessment**: Rasburicase carries potential risks of hemolysis in patients with G6PD deficiency, methemoglobinemia, and anti-drug antibody formation.

Please refer to the package insert for further safety information, including warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on model score alone. There are no clinical trials or publications, and the mechanism runs against the proposed use: further lowering uric acid in a condition of already low uric acid. The evidence level is L5.

**To proceed, the following is needed:**
- Mechanism of action data, to support any mechanistic analysis
- Health Canada package insert warnings and contraindications, to allow safety screening
- A biological rationale explaining why urate lowering would benefit renal hypouricemia, which currently appears absent
- Any clinical or preclinical evidence supporting the predicted indication
- If a different direction is pursued, a review of the higher-plausibility candidate (partial HPRT deficiency) against existing standard therapies

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Elitek (rasburicase) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0ae10bc4-6b65-402f-9db5-2d7753054922) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for FASTURTEC added as a quotation | Added a sourced section | [FASTURTEC — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00072338.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for FASTURTEC added as a quotation | Added a sourced section | [FASTURTEC — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00072699.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

