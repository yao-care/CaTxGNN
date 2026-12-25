---
layout: default
title: Isosorbide Mononitrate
parent: Model Prediction Only (L5)
nav_order: 503
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-25
description: "Isosorbide Mononitrate: predicted new indication Hypertrichosis (disease) (evidence level L5). Approved use: Not stated in the available licence records"
monitor_inn: "Isosorbide mononitrate"
predicted_indications: ["hypertrichosis (disease)", "Ambras type hypertrichosis universalis congenita", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "alopecia", "isolated genetic hair shaft abnormality", "hypotrichosis simplex of the scalp", "congenital hypotrichosis milia", "diffuse alopecia areata", "pulmonary arterial hypertension"]
---

# Isosorbide Mononitrate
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

## Isosorbide Mononitrate: From Angina-Type Cardiovascular Use to hypertrichosis (disease)
{: .text-alpha }

## One-Sentence Summary

Isosorbide mononitrate is a nitric oxide (NO)-releasing vasodilator listed in the Health Canada Drug Product Database (DPD) as single-ingredient products. The TxGNN model predicts it may be effective for **hypertrichosis** (score 1.0000), but **no clinical trials and no publications** support this prediction. It is a computational signal only.

<!-- review:begin ca-lic-20261201s-isosorbide_mononitrate-2 -->

> **Review correction (2026-12-01)**: Originally stated: "that is marketed in Canada in 4 single-ingredient products." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-isosorbide_mononitrate-2 -->

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the available licence records |
| Predicted New Indication | Hypertrichosis (disease) |
| TxGNN Prediction Score | 1.0000 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 4 of 5; dormant: 1) |
| Number of DINs | 5 (marketed: 4) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for isosorbide mononitrate: "Isosorbide mononitrate extended-release tablet are an oral extended-release formulation of ISMN, the major active metabolite of isosorbide dinitrate; most of the clinical activity of the dinitrate is attributable to the mononitrate. The principal pharmacological action of ISMN and all organic nitrates in general is relaxation of vascular smooth muscle, producing dilatation of peripheral arteries and veins, especially the latter." ([DailyMed: isosorbide mononitrate prescribing information, Golden State Medical Supply, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=86be0e85-5337-bee4-e053-2a91aa0a8158), label version 2026-11-10; accessed 2026-11-19.) Based on general pharmacology, isosorbide mononitrate is an organic nitrate that releases nitric oxide, activates soluble guanylate cyclase and raises cGMP, which causes vasodilation.

The link to hypertrichosis is weak. Nitrates are not known to cause excess hair growth. A minoxidil-like vasodilation argument is sometimes raised for hair growth, but minoxidil acts mainly through potassium channel opening, and there is no direct evidence for isosorbide mononitrate. The high TxGNN score (1.0000) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

The other top predictions are mostly hair-related or congenital conditions (Ambras-type hypertrichosis, alopecia, hair shaft abnormalities, hypotrichosis, alopecia areata, and developmental malformation syndromes). None has trial or literature support, and most are genetic or autoimmune diseases that a vasodilator would not be expected to address. The only prediction with some biological plausibility is **pulmonary arterial hypertension** (rank 10, score 0.9994), where the NO-cGMP pathway is a validated target. Even there, organic nitrates are not recommended, and tolerance and hypotension are concerns.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available for hypertrichosis.

For the most plausible alternative prediction (pulmonary arterial hypertension), only indirect studies were found:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [16422873](https://pubmed.ncbi.nlm.nih.gov/16422873/) | 2005 | Clinical hemodynamic study | J Sex Med | Hemodynamic effects of sildenafil and isosorbide mononitrate in men with coronary artery disease and erectile dysfunction (not a PAH population) |
| [29705351](https://pubmed.ncbi.nlm.nih.gov/29705351/) | 2018 | Preclinical animal study | Life Sci | sGC stimulation in monocrotaline-induced pulmonary hypertensive rats; examined whether NO-enhancing drugs can halt disease progression |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02272830 | APO-ISMN | ISOSORBIDE-5-MONONITRATE | Marketed |
| 02301288 | PMS-ISMN | ISOSORBIDE-5-MONONITRATE | Marketed |
| 02311321 | PRO-ISMN - 60 | ISOSORBIDE-5-MONONITRATE | Marketed |
| 02562561 | PRZ-ISMN | ISOSORBIDE-5-MONONITRATE | Marketed |
| 02126559 | IMDUR | ISOSORBIDE-5-MONONITRATE | Dormant |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The DINs in the table above are single-ingredient products; the table shows the current status of each in the DPD.

<!-- review:begin ca-lic-20261201s-isosorbide_mononitrate-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All five licences are valid single-ingredient products." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-isosorbide_mononitrate-1 -->

---

<!-- review:begin ca-lsmpc-20261225-isosorbide_mononitrate-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for APO-ISMN (DIN 02272830), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> APO-ISMN (isosorbide-5-mononitrate) is indicated for the prevention of anginal attacks in patients with chronic stable angina pectoris associated with coronary artery disease.
> APO-ISMN is not intended for the immediate relief of acute attacks of angina pectoris.

Source: [APO-ISMN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00012129.PDF), section 1 INDICATIONS; DIN 02272830; product monograph date 2010-12-15; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-isosorbide_mononitrate-1 -->

<!-- review:begin ca-lsmpcfr-20261225-isosorbide_mononitrate-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for APO-ISMN (DIN 02272830), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> APO-ISMN (5-mononitrate d’isosorbide) est indiqué pour prévenir les crises d’angine dans les cas d’angine chronique stable associée à une coronaropathie.
> APO-ISMN n’est pas destiné au soulagement immédiat des crises aiguës d’angine.

Source: [APO-ISMN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00012434.PDF), section 1 INDICATIONS (French product monograph); DIN 02272830; product monograph date 2010-12-15; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-isosorbide_mononitrate-1 -->

## Safety Considerations

- **Disease-level cautions from the knowledge graph** (drug-disease contraindication links, not label text): hypotensive disorder, hypertrophic cardiomyopathy, myocardial infarction, coronary thrombosis, hemoglobinopathy, anaemia (including macrocytic anaemia), hyperthyroidism, Graves disease, thyrotoxicosis, and intracerebral haemorrhage.
- **Drug Interactions**: 100 interactions were identified. Those listed as moderate include bupropion, morphine, opium, dronabinol, nabilone, sapropterin, and the SGLT2 inhibitors (canagliflozin, dapagliflozin, empagliflozin, ertugliflozin), as well as rosiglitazone. Omeprazole is listed as minor. Several others (e.g., calcitriol, pantoprazole, glimepiride, metformin) have an unclassified severity.

Please refer to the package insert for the official warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on model score alone, with no clinical trials, no literature, and no plausible mechanism for hypertrichosis. Nitrates are not known to affect hair growth, and the same applies to the other hair and congenital disorder predictions.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications, and approved indication text for each DIN
- Mechanism of action data
- Any preclinical or clinical evidence linking NO donors to hair follicle biology, if this indication is to be pursued
- Consider redirecting evaluation to pulmonary arterial hypertension as a research question only, with a review of nitrate tolerance, hypotension risk, and the guideline position against organic nitrates in PAH

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: isosorbide mononitrate prescribing information, Golden State Medical Supply, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=86be0e85-5337-bee4-e053-2a91aa0a8158) |
| 2026-12-01 | „All five licences are valid single-ingredient products.“ → „The DINs in the table above are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-01 | „that is marketed in Canada in 4 single-ingredient products.“ → „listed in the Health Canada Drug Product Database (DPD) as single-ingredient products.“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for APO-ISMN added as a quotation | Added a sourced section | [APO-ISMN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00012129.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for APO-ISMN added as a quotation | Added a sourced section | [APO-ISMN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00012434.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

