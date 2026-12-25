---
layout: default
title: Fluphenazine
parent: Model Prediction Only (L5)
nav_order: 401
drugbank_id: DB00623
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "Fluphenazine"
predicted_indications: ["retinal dystrophy with or without extraocular anomalies", "syndromic myopia", "myopia X-linked", "hydranencephaly (disease)", "congenital disorder of glycosylation with defective fucosylation", "myopia 26, X-linked, female-limited", "Charcot-Marie-Tooth disease, demyelinating, type 1G", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "atypical glycine encephalopathy", "manic bipolar affective disorder"]
description: "Fluphenazine: predicted new indication Retinal dystrophy with or without extraocular anomalies (evidence level L5). In Canada: 3 DINs (3 marketed)"
---

# Fluphenazine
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

## Fluphenazine: Retinal dystrophy with or without extraocular anomalies
{: .text-alpha }

## One-Sentence Summary

Fluphenazine is a first-generation antipsychotic originally used for psychotic disorders, including schizophrenia and schizoaffective disorder.
The TxGNN model predicts it may be effective for **retinal dystrophy with or without extraocular anomalies**,
but **no clinical trials and no publications** currently support this direction, so it is a model prediction only.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Retinal dystrophy with or without extraocular anomalies |
| TxGNN Prediction Score | 0.9999 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 3 of 3) |
| Number of DINs | 3 (marketed: 3) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for fluphenazine: "Fluphenazine hydrochloride has activity at all levels of the central nervous system as well as on multiple organ systems. The mechanism whereby its therapeutic action is exerted is unknown." ([DailyMed: Fluphenazine Hydrochoride (fluphenazine hydrochloride) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=91b85b8d-4c10-4395-915e-272b81ef3b12), label version 2026-07-03; accessed 2026-11-19.) Based on known information, fluphenazine is a phenothiazine-class antipsychotic that acts mainly by blocking dopamine D2 receptors. Its efficacy in psychotic disorders is well established.

Inherited retinal dystrophy is a genetically driven degenerative eye condition, and it is pharmacologically distant from psychosis. The data compiled for this report show no plausible mechanistic link between D2 antagonism and retinal degeneration. The very high score (0.9999) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. This prediction should be treated as a hypothesis only.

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
| 00405345 | FLUPHENAZINE | FLUPHENAZINE HYDROCHLORIDE | Marketed |
| 00405361 | FLUPHENAZINE | FLUPHENAZINE HYDROCHLORIDE | Marketed |
| 00410632 | FLUPHENAZINE | FLUPHENAZINE HYDROCHLORIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The DINs in the table above are single-ingredient products; the table shows the current status of each in the DPD. Dosage form and approved indication text were not available in the compiled data.

<!-- review:begin ca-lic-20261201s-fluphenazine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All three are valid single-ingredient authorizations." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-fluphenazine-1 -->

---

<!-- review:begin ca-lsmpc-20261225-fluphenazine-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for FLUPHENAZINE (DIN 00405345), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> FLUPHENAZINE (fluphenazine hydrochloride) is indicated for:
> • Management of manifestations of psychotic disorders.
> • Treatment of behavioral disorders in adults.

Source: [FLUPHENAZINE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00069653.PDF), section 1 INDICATIONS; DIN 00405345; product monograph date 2023-02-21; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-fluphenazine-1 -->

<!-- review:begin ca-lsmpcfr-20261225-fluphenazine-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for FLUPHENAZINE (DIN 00405345), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> FLUPHENAZINE (chlorhydrate de fluphénazine) est indiqué pour :
> • la prise en charge des manifestations de troubles psychotiques.
> • le traitement de troubles comportementaux chez les adultes.

Source: [FLUPHENAZINE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00069953.PDF), section 1 INDICATIONS (French product monograph); DIN 00405345; product monograph date 2023-02-21; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-fluphenazine-1 -->

## Safety Considerations

**Contraindication-related conditions (from the TxGNN knowledge graph, not label text):**
The knowledge graph links fluphenazine to the following conditions as contraindications. These should be confirmed against the official package insert.
- **Cardiovascular:** long QT syndrome (including familial), torsades de pointes, sudden cardiac arrest, heart conduction disease, myocardial infarction, coronary thrombosis, orthostatic hypotension, postural orthostatic tachycardia syndrome, multiple system atrophy
- **Blood disorders:** neutropenia, agranulocytosis, leukopenia, thrombocytopenia, anaemia (including macrocytic), hemoglobinopathy
- **Neurological:** epilepsy, basal ganglia disease, focal hand dystonia, blepharospasm
- **Hepatic and biliary:** liver disease, gallbladder disease
- **Metabolic and other:** hyperglycaemia, obesity disorder, monogenic obesity, benign prostatic hyperplasia, female breast carcinoma, substance abuse/dependence

**Drug Interactions:** 100 interactions were identified. The 20 reviewed include:
- **Major:** bupropion, morphine
- **Moderate:** acarbose, famotidine, epinephrine, hydrocortisone, albiglutide, alogliptin, metformin, pioglitazone, amphotericin B, hyoscyamine, loperamide, triamcinolone, atropine, dexamethasone, lorcaserin, betamethasone
- **Minor:** ascorbic acid

Several interacting agents are glucose-lowering drugs or corticosteroids, which is consistent with fluphenazine's hyperglycaemia concern.

Please refer to the package insert for official warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on the TxGNN model (deep learning) score alone, which may reflect similarities the model learned between related diseases, not biological evidence. There are no clinical trials, no literature, and no plausible mechanistic link between D2 antagonism and inherited retinal degeneration. The long list of knowledge-graph contraindications, particularly cardiac and neurological ones, adds caution.

**To proceed, the following is needed:**
- Mechanistic evidence linking fluphenazine to retinal dystrophy pathways, including mechanism of action data
- Preclinical studies (for example, retinal models) to support any biological rationale
- Official package insert warnings and contraindications from Health Canada
- Route and dosage-form compatibility assessment for an ocular or retinal indication

**Note:** Among the model's other predictions for fluphenazine, **manic bipolar affective disorder** (score 0.9998) is the most biologically coherent. It has indirect literature support, mainly reviews of long-acting injectable antipsychotics, and is classed as L4 and a research question. It would be a more reasonable candidate for further evaluation than the retinal prediction, though no fluphenazine-specific bipolar RCT or registered trial is available.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Fluphenazine Hydrochoride (fluphenazine hydrochloride) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=91b85b8d-4c10-4395-915e-272b81ef3b12) |
| 2026-12-01 | „All three are valid single-ingredient authorizations.“ → „The DINs in the table above are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for FLUPHENAZINE added as a quotation | Added a sourced section | [FLUPHENAZINE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00069653.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for FLUPHENAZINE added as a quotation | Added a sourced section | [FLUPHENAZINE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00069953.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

