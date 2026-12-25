---
layout: default
title: Meperidine
parent: Model Prediction Only (L5)
nav_order: 587
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Meperidine: predicted new indication Tourette syndrome (evidence level L5). Approved use: Not specified in the available data"
monitor_inn: "Meperidine"
predicted_indications: ["Tourette syndrome", "trichotillomania"]
---

# Meperidine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **2** 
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

## Meperidine: From an Unspecified Original Indication to Tourette Syndrome
{: .text-alpha }

## One-Sentence Summary

Meperidine is an opioid medicine listed in the Health Canada Drug Product Database (DPD) as an injectable hydrochloride product, but the data compiled for this report do not specify its approved indication.
The TxGNN model predicts it may be effective for **Tourette syndrome**, but there are currently **0 clinical trials** and **0 publications** supporting this direction.
The prediction rests only on a model score and should not be treated as clinical evidence.

<!-- review:begin ca-lic-20261201s-meperidine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Meperidine is an opioid medicine marketed in Canada as an injectable hydrochloride product, but the data compiled for this report do not specify its approved indication." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-meperidine-1 -->

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not specified in the available data |
| Predicted New Indication | Tourette syndrome |
| TxGNN Prediction Score | 0.9946 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for meperidine: "Meperidine hydrochloride is an opioid agonist with multiple actions qualitatively similar to those of morphine; the most prominent of these involve the central nervous system and organs composed of smooth muscle. The principal actions of therapeutic value are analgesia and sedation." ([DailyMed: Demerol (meperidine hydrochloride) prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b31d1308-28c3-43f4-e0a6-2f3ed76b8975), label version 2026-07-20; accessed 2026-11-19.) Based on general pharmacology, meperidine is a mu-opioid receptor agonist with weak serotonin reuptake inhibition and anticholinergic/local anaesthetic-like properties.

A plausible but unverified link is that the opioid system modulates the dopaminergic and cortico-striatal-thalamo-cortical circuits implicated in tics. This reasoning rests on general knowledge, not on the supplied dataset.

There are significant concerns. Mu-opioid agonism carries risks of dependence and respiratory depression. Meperidine's active metabolite, normeperidine, is neurotoxic and can cause seizures. The model's high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence, so it cannot be regarded as evidence of therapeutic benefit.

A second predicted indication, **trichotillomania** (score 0.9939, also L5, Hold), has no supporting trials or literature either. It is mechanistically questionable, because opioid antagonists such as naltrexone, not agonists, have been studied for this condition.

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
| 00725765 | MEPERIDINE HYDROCHLORIDE INJECTION USP | MEPERIDINE HYDROCHLORIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-meperidine-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for MEPERIDINE HYDROCHLORIDE INJECTION USP (DIN 00725765), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Meperidine Hydrochloride Injection USP is indicated for the relief of acute episodes of moderate to severe pain in many medical, surgical, obstetrical and dental situations (see DOSAGE AND ADMINISTRATION).
> Meperidine Hydrochloride Injection USP is not indicated as an as-needed (prn) analgesic.

Source: [MEPERIDINE HYDROCHLORIDE INJECTION USP — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00070434.PDF), section 1 INDICATIONS; DIN 00725765; product monograph date 2023-05-02; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-meperidine-1 -->

## Safety Considerations

- **Disease-level contraindication signals (knowledge graph, not label text)**: The TxGNN knowledge graph links meperidine to contraindications in many conditions. Main groups include:
  - Respiratory: COPD, respiratory failure, sleep apnoea syndromes, congenital central hypoventilation syndrome
  - Liver and biliary: liver failure, liver disease, gallbladder disease, hyperbilirubinaemia, Gilbert syndrome
  - Neurological: epilepsy, basal ganglia disease, focal hand dystonia, blepharospasm
  - Endocrine: hypothyroidism, myxedema, Addison disease
  - Other: peptic ulcer disease, benign prostatic hyperplasia, hypotensive disorder, substance abuse/dependence, sickle cell anaemia, thrombophlebitis, angle-closure glaucoma
- **Drug Interactions**: 100 interactions are recorded, of which 20 were reviewed here.
  - **Major**: alvimopan, bupropion, morphine, lorcaserin, dolasetron, palonosetron
  - **Moderate**: hyoscyamine, loperamide, atropine, glycopyrronium, cimetidine, dicyclomine, dronabinol, eluxadoline, naloxone, phentermine, trospium, picosulfuric acid, sodium sulfate, polyethylene glycol (3350 with electrolytes)
- **Relevance to Tourette syndrome**: Patients commonly take SSRIs, alpha-2 agonists and antipsychotics. Meperidine also carries serotonin syndrome and MAOI interaction risks (from general pharmacology, not the supplied data).

Please refer to the package insert for the official warnings and contraindications, as these were not available in the compiled data.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The only support is a high model score. There are no clinical trials or publications, and the mechanism is uncertain and possibly opposed in direction. Meperidine's safety profile (dependence, neurotoxic metabolite, serotonin syndrome, many interactions) is unfavourable for a chronic neuropsychiatric condition.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Approved indication and dosage form for the Canadian product
- Mechanism of action data from DrugBank
- Preclinical or clinical evidence linking meperidine to tic disorders
- A comparison with established Tourette therapies, and an assessment of whether safer opioid-system or alternative candidates exist

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Demerol (meperidine hydrochloride) prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b31d1308-28c3-43f4-e0a6-2f3ed76b8975) |
| 2026-12-01 | „Meperidine is an opioid medicine marketed in Canada as an injectable hydrochloride produc…“ → „Meperidine is an opioid medicine listed in the Health Canada Drug Product Database (DPD) …“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for MEPERIDINE HYDROCHLORIDE INJECTION USP added as a quotation | Added a sourced section | [MEPERIDINE HYDROCHLORIDE INJECTION USP — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00070434.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

