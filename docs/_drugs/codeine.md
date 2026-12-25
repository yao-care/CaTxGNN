---
layout: default
title: Codeine
parent: Model Prediction Only (L5)
nav_order: 221
drugbank_id: DB00318
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-15
description: "Codeine: predicted new indication Nasal cavity disease (evidence level L5). Approved use: Allergic rhinitis, vasomotor rhinitis, pharyngitis, common cold…"
monitor_inn: "CODEINE"
predicted_indications: ["nasal cavity disease", "trigeminal autonomic cephalalgia", "allergic urticaria"]
---

# Codeine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **3** 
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

## Codeine: From Allergic Rhinitis and Related Upper Airway Conditions to Nasal Cavity Disease
{: .text-alpha }

## One-Sentence Summary

Codeine is an opioid originally associated with symptom relief in upper airway and headache conditions, such as allergic rhinitis, pharyngitis, the common cold and headache disorder.
The TxGNN model predicts it may be useful for **nasal cavity disease**, but there are **0 clinical trials** and only **1 publication** (a case report describing an adverse event rather than a benefit), so the prediction rests almost entirely on the model.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Allergic rhinitis, vasomotor rhinitis, pharyngitis, common cold, rhinitis, nasopharyngitis, headache disorder (the Canadian licence records contain no indication text) |
| Predicted New Indication | Nasal cavity disease |
| TxGNN Prediction Score | 0.9993 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs on record: at least 18; cancelled: 2) |
| Number of DINs | at least 20 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for codeine: "Codeine sulfate is an opioid agonist relatively selective for the mu-opioid receptor, but with a much weaker affinity than morphine. The analgesic properties of codeine have been speculated to come from its conversion to morphine, although the exact mechanism of analgesic action remains unknown." ([DailyMed: codeine sulfate prescribing information, Lannett Company, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5819bdf7-300e-45b8-8f3a-447b53656293), label version 2026-01-16; accessed 2026-11-19.) Codeine is generally known as an opioid analgesic and cough suppressant, but the data compiled for this report do not include a mechanism entry, so no mechanism-based link can be drawn here.

The high score (0.9993) comes from the TxGNN model (deep learning). It may reflect similarities the model learned between "nasal cavity disease" and codeine's existing rhinitis, nasopharyngitis and common cold indications, not biological evidence that codeine treats nasal disease. The only publication is a case report of a rhinolith (nasal stone) formed around a hardened codeine and opium mixture, an incidental or harmful event rather than a therapeutic effect.

Other predictions in the same analysis show a similar pattern:

- **Trigeminal autonomic cephalalgia** (score 0.9943): opioids are not recommended for cluster headache and carry risks of medication-overuse headache and dependence. The two papers retrieved do not show any benefit.
- **Allergic urticaria** (score 0.9937): the literature points the opposite way. Codeine directly triggers mast cell histamine release, is used as a positive control in skin tests, and can itself cause urticarial rash. Repurposing for this condition is not supported and may be harmful.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [17315836](https://pubmed.ncbi.nlm.nih.gov/17315836/) | 2007 | Case report | Ear, Nose & Throat Journal | A 21-year-old man had a rhinolith formed around an impacted foreign body, which turned out to be a hardened codeine and opium mixture. This describes an adverse or incidental event, not a treatment effect. |

---

## Canada Market Information

The records do not include dosage form or approved indication text.

<!-- review:begin ca-lic-20261105-codeine-1 -->

> **Review correction (2026-11-05)**: Originally stated: "Twenty valid single-ingredient licences are on record. The records do not include dosage form or approved indication text." Removed: the number or status of DINs stated here did not match the Health Canada DPD data (the Health Canada Drug Product Database as of 2026-11-05). Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261105-codeine-1 -->

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00050024 | CODEINE PHOSPHATE SYRUP | CODEINE PHOSPHATE | Marketed |
| 00380571 | LINCTUS CODEINE BLANC | CODEINE PHOSPHATE | Marketed |
| 00535230 | CALMYLIN | AMMONIUM CHLORIDE; CODEINE PHOSPHATE; DIPHENHYDRAMINE HYDROCHLORIDE | Marketed |
| 00593435 | TEVA-CODEINE | CODEINE PHOSPHATE | Marketed |
| 00593451 | TEVA-CODEINE | CODEINE PHOSPHATE | Marketed |
| 00608882 | TEVA-EMTEC-30 | ACETAMINOPHEN; CODEINE PHOSPHATE | Marketed |
| 00621463 | TEVA-LENOLTEC NO. 4 | ACETAMINOPHEN; CODEINE PHOSPHATE | Marketed |
| 00690074 | COUGH SYRUP | AMMONIUM CHLORIDE; CODEINE PHOSPHATE; DIPHENHYDRAMINE HYDROCHLORIDE | Marketed |
| 00789828 | TRIATEC-30 | ACETAMINOPHEN; CODEINE PHOSPHATE | Marketed |
| 00816027 | PMS-ACETAMINOPHEN WITH CODEINE ELIXIR | ACETAMINOPHEN; CODEINE PHOSPHATE | Marketed |
| 02009757 | CODEINE 30 | CODEINE PHOSPHATE | Marketed |
| 02154234 | ACETAMINOPHEN, CAFFEINE AND CODEINE PHOSPHATE TABLETS | ACETAMINOPHEN; CAFFEINE; CODEINE PHOSPHATE | Marketed |
| 02163748 | CODEINE CONTIN 100MG CONTROLLED RELEASE TAB | CODEINE (CODEINE MONOHYDRATE, CODEINE SULFATE TRIHYDRATE) | Marketed |
| 02163780 | CODEINE CONTIN 150MG CONTROLLED RELEASE TAB | CODEINE (CODEINE MONOHYDRATE, CODEINE SULFATE TRIHYDRATE) | Marketed |
| 02163799 | CODEINE CONTIN 200MG CONTROLLED RELEASE TAB | CODEINE (CODEINE MONOHYDRATE, CODEINE SULFATE TRIHYDRATE) | Marketed |
| 02169126 | TEVA-COTRIDIN | CODEINE PHOSPHATE; PSEUDOEPHEDRINE HYDROCHLORIDE; TRIPROLIDINE HYDROCHLORIDE | Marketed |
| 02198630 | CALMYLIN ACE | CODEINE PHOSPHATE; GUAIFENESIN; PHENIRAMINE MALEATE | Marketed |
| 02230302 | CODEINE CONTIN 50MG CONTROLLED RELEASE TAB | CODEINE (CODEINE MONOHYDRATE, CODEINE SULFATE TRIHYDRATE) | Marketed |
| 02047667 | MERSYNDOL WITH CODEINE | ACETAMINOPHEN; CODEINE PHOSPHATE; DOXYLAMINE SUCCINATE | Cancelled post market |
| 02099748 | COUGH SYRUP WITH CODEINE | CODEINE PHOSPHATE; GUAIFENESIN; PSEUDOEPHEDRINE HYDROCHLORIDE | Cancelled post market |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

The data contain only part of the DINs for this ingredient; the list may be incomplete.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-codeine-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for CODEINE PHOSPHATE SYRUP (DIN 00050024), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> CODEINE PHOSPHATE SYRUP is indicated for the symptomatic treatment of mild to moderate pain.

Source: [CODEINE PHOSPHATE SYRUP — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00047134.PDF), section 1 INDICATIONS; DIN 00050024; product monograph date 2018-08-30; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-codeine-1 -->

<!-- review:begin ca-lsmpcfr-20261225-codeine-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for TEVA-CODEINE (DIN 00593435), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Adultes
> TEVA-CODEINE est indiqué pour le traitement symptomatique de douleurs légères à modérées de causes diverses, ainsi que pour la maîtrise des cas de toux non productive exténuante qui ne répondent pas aux antitussifs non opioïdes. TEVA-CODEINE n’est pas indiqué comme analgésique à prendre au besoin (prn).

Source: [TEVA-CODEINE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00053944.PDF), section 1 INDICATIONS (French product monograph); DIN 00593435; product monograph date 2019-11-05; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-codeine-1 -->

## Safety Considerations

- **Contraindications flagged in the knowledge graph** (these come from drug-disease relationships in the knowledge graph, not from label text): hypertension, liver failure and liver disease, kidney disease, epilepsy, insomnia, chronic obstructive pulmonary disease, anxiety and other mental disorders (including psychotic disorders), porphyria, pancreatitis, gallbladder disease, thrombocytopenia, hypothyroidism, peptic ulcer disease, inflammatory bowel disease, gastritis and dermatitis herpetiformis.
- **Drug Interactions**: 100 interactions were found in total. Two are rated Major: **alvimopan** and **bupropion**. Many others are rated Moderate, including atropine, cimetidine, dexamethasone, dicyclomine, loperamide, glycopyrronium, hyoscyamine, granisetron, dolasetron, dronabinol, eliglustat, eluxadoline and fenfluramine.
- Opioids can cause allergic urticarial rash and contact dermatitis, and codeine directly triggers mast cell histamine release (see the allergic urticaria literature above).

Warnings and contraindications from the Canadian package insert were not available. Please refer to the package insert for safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The score is very high, but there are no clinical trials, and the only publication is a case report of an adverse event. The prediction most likely reflects proximity to codeine's existing symptomatic indications, not a new therapeutic signal. The other top predictions are either simple extensions of current use, unsupported (trigeminal autonomic cephalalgia), or point to possible harm (allergic urticaria).

**To proceed, the following is needed:**
- Mechanism of action data, to allow any mechanistic-link analysis
- The Health Canada package insert, with its warnings and contraindications, so that safety screening can begin
- Evidence that codeine provides a therapeutic benefit in nasal cavity disease, such as controlled studies or mechanistic or preclinical data
- A clearer definition of what "nasal cavity disease" means here, since it is a broad category, and a check of whether any benefit goes beyond symptomatic cough or cold relief
- Review of opioid-specific risks (dependence, respiratory depression, and the genetic variability in codeine metabolism) against any proposed new use

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "Twenty valid single-ingredient licences are on record" | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: codeine sulfate prescribing information, Lannett Company, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5819bdf7-300e-45b8-8f3a-447b53656293) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for CODEINE PHOSPHATE SYRUP added as a quotation | Added a sourced section | [CODEINE PHOSPHATE SYRUP — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00047134.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for TEVA-CODEINE added as a quotation | Added a sourced section | [TEVA-CODEINE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00053944.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

