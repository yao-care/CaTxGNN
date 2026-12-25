---
layout: default
title: Perphenazine
parent: Model Prediction Only (L5)
nav_order: 724
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Perphenazine: predicted new indication Retinal dystrophy with or without extraocular anomalies (evidence level L5). Approved use: Schizophrenia"
monitor_inn: "PERPHENAZINE"
predicted_indications: ["retinal dystrophy with or without extraocular anomalies", "syndromic myopia", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "hydranencephaly (disease)", "Charcot-Marie-Tooth disease, demyelinating, type 1G", "myopia 26, X-linked, female-limited", "congenital disorder of glycosylation with defective fucosylation", "myopia X-linked", "atypical glycine encephalopathy"]
---

# Perphenazine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **9** 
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

## Perphenazine: From Schizophrenia to Retinal Dystrophy with or without Extraocular Anomalies
{: .text-alpha }

## One-Sentence Summary

Perphenazine is a phenothiazine antipsychotic originally used for schizophrenia and mixed anxiety and depressive disorder.
The TxGNN model predicts it may be effective for **retinal dystrophy with or without extraocular anomalies**, but there are **0 clinical trials** and only **1 publication** behind this prediction. That publication is a 1964 case report of drug-induced retinal toxicity from a related drug, so it points to a safety concern rather than a benefit.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Schizophrenia; mixed anxiety and depressive disorder |
| Predicted New Indication | Retinal dystrophy with or without extraocular anomalies |
| TxGNN Prediction Score | 0.9996 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 4 of 4) |
| Number of DINs | 4 (marketed: 4) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for perphenazine: "Perphenazine has actions at all levels of the central nervous system, particularly the hypothalamus. However, the site and mechanism of action of therapeutic effect are not known." ([DailyMed: perphenazine prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0e87e78e-d39c-44fc-95a0-70cdb2a91941), label version 2026-11-11; accessed 2026-11-19.) Based on known information, perphenazine is a phenothiazine-class antipsychotic that acts mainly as a dopamine D2 receptor antagonist. Its efficacy in schizophrenia and in mixed anxiety and depression is established. Nothing in the data compiled for this report suggests a mechanism by which it would help an inherited retinal degeneration.

The only supporting item is a 1964 case report describing pigmentary retinopathy in a patient taking very high doses of **thioridazine**, a different phenothiazine. That is a drug-induced retinal toxicity signal, not a therapeutic one. Phenothiazines as a class carry a known risk of retinal toxicity, so this link raises a safety concern rather than a repurposing rationale.

The high TxGNN score (0.9996) is therefore not backed by any clinical or mechanistic evidence for perphenazine. The score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. It should be treated as a hypothesis only.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [14129300](https://pubmed.ncbi.nlm.nih.gov/14129300/) | 1964 | Case report | The American Journal of Psychiatry | Pigmentary retinopathy associated with thioridazine (not perphenazine) at a maximum daily dose of 1,400 mg. It describes toxicity, not benefit. |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00335096 | PERPHENAZINE | PERPHENAZINE | Marketed |
| 00335118 | PERPHENAZINE | PERPHENAZINE | Marketed |
| 00335126 | PERPHENAZINE | PERPHENAZINE | Marketed |
| 00335134 | PERPHENAZINE | PERPHENAZINE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-perphenazine-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for PERPHENAZINE (DIN 00335096), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> PERPHENAZINE (perphenazine tablets) is indicated for:
> • Management of manifestations of psychotic disorders.
> • Controlling nausea and vomiting due to stimulation of the chemoreceptor trigger zone.

Source: [PERPHENAZINE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084763.PDF), section 1 INDICATIONS; DIN 00335096; product monograph date 2026-05-15; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-perphenazine-1 -->

<!-- review:begin ca-lsmpcfr-20261225-perphenazine-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for PERPHENAZINE (DIN 00335096), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> PERPHENAZINE (comprimés de perphénazine) est indiqué pour :
> • la prise en charge des manifestations de troubles psychotiques;
> • la prise en charge des nausées et des vomissements dus à la stimulation de la zone de déclenchement des chimiorécepteurs;

Source: [PERPHENAZINE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084972.PDF), section 1 INDICATIONS (French product monograph); DIN 00335096; product monograph date 2026-05-15; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-perphenazine-1 -->

## Safety Considerations

- **Retinal toxicity (class concern):** The only literature item for this prediction documents pigmentary retinopathy with a related phenothiazine. Any ocular use would need careful retinal safety assessment.
- **Disease-level contraindication signals (from the knowledge graph, not label text):** These include cardiac conditions (long QT syndrome, familial long QT syndrome, torsades de pointes, sudden cardiac arrest, myocardial infarction), orthostatic hypotension, epilepsy, basal ganglia disease, liver disease, blood disorders (neutropenia, agranulocytosis, thrombocytopenia, anemia), hyperglycemia, open-angle glaucoma, benign prostatic hyperplasia and substance abuse/dependence. Other listed conditions are manic bipolar disorder, multiple system atrophy, postural orthostatic tachycardia syndrome, gallbladder disease, obesity, female breast carcinoma, hemoglobinopathy and focal dystonias (including blepharospasm).
- **Drug Interactions:** 100 interactions were identified. The major-level ones include **bupropion**, **morphine** and **potassium citrate**. Moderate-level ones include antidiabetic agents (metformin, pioglitazone, acarbose, alogliptin, canagliflozin, chlorpropamide, albiglutide), anticholinergics (atropine, hyoscyamine, glycopyrronium), clarithromycin, epinephrine, famotidine, loperamide, lorcaserin and laxatives (bisacodyl, picosulfuric acid).

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The retinal dystrophy prediction rests on a single 1964 case report of toxicity from a different drug. There are no trials and no plausible mechanism. The evidence points toward a safety risk rather than a benefit, so the prediction should not advance on current data.

**To proceed, the following is needed:**
- Mechanism of action data, to assess any biological link to retinal disease
- Package insert warnings and contraindications from Health Canada
- Any preclinical or clinical evidence specific to perphenazine in retinal dystrophy
- A dedicated retinal safety assessment, given the phenothiazine class signal
- For the anxiety indication: modern controlled data on perphenazine alone, plus a safety plan for elderly patients

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not currently available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: perphenazine prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0e87e78e-d39c-44fc-95a0-70cdb2a91941) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for PERPHENAZINE added as a quotation | Added a sourced section | [PERPHENAZINE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084763.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for PERPHENAZINE added as a quotation | Added a sourced section | [PERPHENAZINE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084972.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

