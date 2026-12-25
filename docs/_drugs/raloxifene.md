---
layout: default
title: Raloxifene
parent: Model Prediction Only (L5)
nav_order: 789
drugbank_id: DB00481
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
description: "Raloxifene: predicted new indication Duodenal ulcer (evidence level L5). Approved use: Postmenopausal osteoporosis / osteoporosis"
monitor_inn: "Raloxifene"
predicted_indications: ["duodenal ulcer (disease)", "hypoalphalipoproteinemia", "duodenal obstruction", "duodenogastric reflux"]
---

# Raloxifene
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **4** 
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

## Raloxifene: From Postmenopausal Osteoporosis to Duodenal Ulcer
{: .text-alpha }

## One-Sentence Summary

Raloxifene is a selective estrogen receptor modulator (SERM) originally used to treat postmenopausal osteoporosis.
The TxGNN model predicts it may be effective for **duodenal ulcer**, but this is a model-based prediction only,
with **0 clinical trials** and **0 publications** currently supporting this direction.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Postmenopausal osteoporosis / osteoporosis |
| Predicted New Indication | Duodenal ulcer |
| TxGNN Prediction Score | 0.9972 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 3 of 3) |
| Number of DINs | 3 (marketed: 3) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for raloxifene: "Raloxifene is an estrogen agonist/antagonist, commonly referred to as a selective estrogen receptor modulator (SERM). The biological actions of raloxifene are largely mediated through binding to estrogen receptors. This binding results in activation of estrogenic pathways in some tissues (agonism) and blockade of estrogenic pathways in others (antagonism)." ([DailyMed: Evista (raloxifene hydrochloride) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fcaaa6dc-74e8-4fb8-800c-5574bf0f8de9), label version 2026-02-11; accessed 2026-11-19.) Based on known information, raloxifene is a selective estrogen receptor modulator (SERM) that acts on bone, lipid metabolism and breast/uterine tissue. Its efficacy in postmenopausal osteoporosis is established.

For duodenal ulcer, no clear mechanistic link has been identified. Duodenal ulcer is driven mainly by *H. pylori* infection, NSAID use and acid hypersecretion, and no recognized estrogen-receptor pathway connects raloxifene to these processes. The very high TxGNN score (0.9972) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. It is not backed by any clinical trial or publication in the data compiled for this report.

Other predictions from the same model were also reviewed, and all share the same limitation (L5, no supporting studies):

| Predicted Indication | TxGNN Score | Comment |
|------|------|------|
| Hypoalphalipoproteinemia | 0.9965 | Indirect plausibility: raloxifene lowers LDL cholesterol, but its effect on HDL is small and inconsistent. Low HDL is often genetic. |
| Duodenal obstruction | 0.9964 | No mechanistic rationale; this is usually a structural condition treated surgically or endoscopically. The score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. |
| Duodenogastric reflux | 0.9959 | No known prokinetic, bile-binding or mucosal-protective action. Raloxifene's adverse-effect profile offers no offsetting rationale. |

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02279215 | APO-RALOXIFENE | RALOXIFENE HYDROCHLORIDE | Marketed |
| 02358840 | ACT RALOXIFENE | RALOXIFENE HYDROCHLORIDE | Marketed |
| 02540681 | JAMP RALOXIFENE | RALOXIFENE HYDROCHLORIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The DINs in the table above are single-ingredient products; the table shows the current status of each in the DPD. Dosage form and approved-indication text are not available in the compiled data.

<!-- review:begin ca-lic-20261201s-raloxifene-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All three are valid single-ingredient authorizations." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-raloxifene-1 -->

<!-- review:begin ca-lsmpc-20261225-raloxifene-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for APO-RALOXIFENE (DIN 02279215), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> APO-RALOXIFENE (raloxifene hydrochloride) is indicated for the treatment and prevention of osteoporosis in postmenopausal women.
> For either osteoporosis treatment or prevention, supplemental calcium and/or vitamin D should be added to the diet if daily intake is inadequate.

Source: [APO-RALOXIFENE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00002184.PDF), section 1 INDICATIONS; DIN 02279215; product monograph date 2006-03-24; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-raloxifene-1 -->

<!-- review:begin ca-lsmpcfr-20261225-raloxifene-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for APO-RALOXIFENE (DIN 02279215), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> APO-RALOXIFENE (chlorhydrate de raloxifène) est indiqué dans :
> • le traitement de l’ostéoporose chez les femmes ménopausées;
> • la prévention de l’ostéoporose chez les femmes ménopausées.

Source: [APO-RALOXIFENE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00019869.PDF), section 1 INDICATIONS (French product monograph); DIN 02279215; product monograph date 2006-03-24; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-raloxifene-1 -->

## Safety Considerations

- **Contraindication-related conditions (from the knowledge graph, not label text)**: hypertensive disorder, hypertension, liver disease, gallbladder disease, atrial fibrillation, hypertriglyceridemia, thrombophlebitis, coronary artery disease, stroke disorder, cerebrovascular disorder, susceptibility to ischemic stroke, cerebral infarction, pulmonary embolism, retinal artery occlusion, thrombophilia, impaired renal function, transient ischemic attack, vertebrobasilar insufficiency, antiphospholipid syndrome. Many of these relate to thromboembolic and cardiovascular risk.
- **Drug Interactions**: The interaction screen returned 100 potentially interacting drugs, none with a severity rating. Examples include calcitriol, pantoprazole, omeprazole, lansoprazole, glimepiride, metformin, simvastatin, doxycycline, tetracycline, morphine and vancomycin. Because severity is unclassified, clinical significance cannot be judged from this data.

Please refer to the package insert for official warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction for duodenal ulcer rests only on a score from the TxGNN model (deep learning), which may reflect similarities the model learned between related diseases, not biological evidence. There is no clinical trial or literature evidence, and no plausible mechanistic link to raloxifene's SERM pharmacology. The known thromboembolic and cardiovascular risks argue against advancing without a clear rationale.

**To proceed, the following is needed:**
- Mechanism of action data (MOA) from DrugBank, to enable a proper mechanistic-link analysis
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- A targeted literature search on raloxifene in peptic or duodenal ulcer disease, and on HDL effects if hypoalphalipoproteinemia is to be considered
- Dosage form and approved-indication details for the three Canadian DINs
- Severity classification of the drug interactions

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Evista (raloxifene hydrochloride) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fcaaa6dc-74e8-4fb8-800c-5574bf0f8de9) |
| 2026-12-01 | „All three are valid single-ingredient authorizations.“ → „The DINs in the table above are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for APO-RALOXIFENE added as a quotation | Added a sourced section | [APO-RALOXIFENE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00002184.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for APO-RALOXIFENE added as a quotation | Added a sourced section | [APO-RALOXIFENE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00019869.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

