---
layout: default
title: Hydrocodone
parent: Moderate Evidence (L3-L4)
nav_order: 454
evidence_level: L4
indication_count: 1
last_modified_at: 2026-11-24
description: "Hydrocodone: predicted new indication Nasal cavity disease (evidence level L4). Approved use: Allergic rhinitis, vasomotor rhinitis, pharyngitis, common cold…"
monitor_inn: "hydrocodone"
drugbank_id: DB00956
predicted_indications: ["nasal cavity disease"]
---

# Hydrocodone
{: .fs-9 }

Evidence Level: **L4** | Predicted Indications: **1** 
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

## Hydrocodone: From Allergic Rhinitis and Upper Respiratory Conditions to Nasal Cavity Disease
{: .text-alpha }

## One-Sentence Summary

Hydrocodone is an opioid originally associated with symptom relief in upper respiratory conditions such as allergic rhinitis, pharyngitis, and the common cold.
The TxGNN model predicts it may be effective for **nasal cavity disease**, but there are **0 clinical trials** and only **1 publication** (a case report describing harm from misuse), so the evidence is very weak.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Allergic rhinitis, vasomotor rhinitis, pharyngitis, common cold, rhinitis, nasopharyngitis (the Canadian licence records contain no indication text) |
| Predicted New Indication | Nasal cavity disease |
| TxGNN Prediction Score | 0.9988 |
| Evidence Level | L4 |
| Canada Market Status | Marketed (marketed DINs: 1 of 2; dormant: 1) |
| Number of DINs | 2 (marketed: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for hydrocodone: "Hydrocodone is a full opioid agonist with relative selectivity for the mu-opioid receptor, although it can interact with other opioid receptors at higher doses. The principal therapeutic action of hydrocodone is analgesia." ([DailyMed: Hysingla Er (hydrocodone bitartrate) prescribing information, Knoa Pharma LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b7d23ac2-e776-9f62-3290-c64c2d6eb353), label version 2026-05-29; accessed 2026-11-19.) Hydrocodone is an opioid with known antitussive activity, and it is already linked to upper respiratory conditions such as rhinitis, pharyngitis, and the common cold. Mechanistically, it may relieve cough or symptoms associated with these conditions.

The high prediction score (0.9988) most likely reflects the network proximity of hydrocodone to those approved upper-respiratory indications, rather than a validated treatment effect. Symptom relief in upper-airway inflammation does not support treating structural nasal cavity disease.

The only supporting publication reports that intranasal abuse of hydrocodone-acetaminophen caused necrosis of the nasal cavity and pharynx. This is drug-induced harm to nasal tissue, not therapeutic benefit, so the available evidence points toward a safety concern rather than repurposing potential.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [22965281](https://pubmed.ncbi.nlm.nih.gov/22965281/) | 2012 | Case report | The Laryngoscope | Intranasal abuse of hydrocodone-acetaminophen was associated with necrosis of the nasal cavity and pharynx. This shows tissue damage, not a therapeutic effect. |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02324253 | PDP-HYDROCODONE | HYDROCODONE BITARTRATE | Marketed |
| 02230769 | DALMACOL | ALCOHOL ANHYDROUS; DOXYLAMINE SUCCINATE; ETAFEDRINE HYDROCHLORIDE; HYDROCODONE BITARTRATE; SODIUM CITRATE | Dormant |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-hydrocodone-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for PDP-HYDROCODONE (DIN 02324253), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Adults
> pdp-HYDROCODONE (hydrocodone bitartrate) is indicated for the control of exhausting, non- productive cough.

Source: [PDP-HYDROCODONE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00054223.PDF), section 1 INDICATIONS; DIN 02324253; product monograph date 2019-12-06; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-hydrocodone-1 -->

<!-- review:begin ca-lsmpcfr-20261225-hydrocodone-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for PDP-HYDROCODONE (DIN 02324253), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Adultes
> pdp-HYDROCODONE (bitartrate d’hydrocodone) est indiqué pour le contrôle de la toux épuisante et non productive.

Source: [PDP-HYDROCODONE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085537.PDF), section 1 INDICATIONS (French product monograph); DIN 02324253; product monograph date 2019-12-06; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-hydrocodone-1 -->

## Safety Considerations

- **Contraindications flagged in the knowledge graph (not label text):** The drug-disease network links hydrocodone to a wide range of conditions where caution or avoidance may apply, including:
  - Respiratory: chronic obstructive pulmonary disease
  - Liver and kidney: liver failure, liver disease, kidney disease
  - Gastrointestinal: pancreatitis, peptic and gastric ulcer, inflammatory bowel disease, gallbladder disease
  - Neurological and substance-related: epilepsy, substance abuse/dependence
  - Cardiovascular: hypertension, hypotension, coronary artery disease, myocardial infarction
  - Endocrine and metabolic: hypothyroidism, myxedema, diabetes mellitus, diabetic ketoacidosis
  - Bleeding and blood disorders: thrombocytopenia, hemophilia, blood coagulation disease
  - Other: benign prostatic hyperplasia, gout, rhabdomyolysis
- **Drug Interactions:** 525 known interactions were identified. Major-level examples include:
  - Opioids and opioid-related agents: morphine (including liposomal), naltrexone, alvimopan
  - Enzyme-interacting drugs: clarithromycin, cimetidine, bupropion, clotrimazole, dexamethasone, aprepitant
  - Moderate-level examples include anticholinergics (atropine, hyoscyamine, clidinium), loperamide, metoclopramide, naloxone, and dronabinol.
- **Misuse risk:** The literature shows that intranasal misuse can cause serious tissue necrosis. Opioid-related risks such as respiratory depression and dependence also need careful assessment.

Please also refer to the package insert for label-based warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by a high model score. The single publication is a case report of harm, not benefit, and there are no clinical trials. Combined with the opioid safety profile and extensive interaction burden, the evidence does not justify advancing nasal cavity disease as a repurposing target.

**To proceed, the following is needed:**
- Mechanism of action data to establish a plausible therapeutic link
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Clinical or observational evidence showing therapeutic benefit, not just harm from misuse
- Approved indication text, dosage forms, and routes for the two Canadian authorizations
- A clear distinction between genuine new uses and extensions of existing labelled indications (especially for acute laryngopharyngitis)
- A safety and misuse-risk assessment covering dependence, respiratory depression, and interactions

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not currently available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Hysingla Er (hydrocodone bitartrate) prescribing information, Knoa Pharma LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b7d23ac2-e776-9f62-3290-c64c2d6eb353) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for PDP-HYDROCODONE added as a quotation | Added a sourced section | [PDP-HYDROCODONE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00054223.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for PDP-HYDROCODONE added as a quotation | Added a sourced section | [PDP-HYDROCODONE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085537.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

