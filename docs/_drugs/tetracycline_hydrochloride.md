---
layout: default
title: Tetracycline Hydrochloride
parent: Model Prediction Only (L5)
nav_order: 1072
evidence_level: L5
indication_count: 4
drugbank_id: DB00759
monitor_inn: "Tetracycline"
predicted_indications: ["punctate epithelial keratoconjunctivitis", "chronic ethmoidal sinusitis", "chronic rhinosinusitis", "paranasal sinus neoplasm (disease)"]
last_modified_at: 2026-12-22
description: "Tetracycline Hydrochloride: predicted new indication Punctate epithelial keratoconjunctivitis (evidence level L5). In Canada: 2 DINs (2 marketed)"
---

# Tetracycline Hydrochloride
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

## Tetracycline Hydrochloride: Punctate epithelial keratoconjunctivitis
{: .text-alpha }

## One-Sentence Summary

Tetracycline hydrochloride is a tetracycline-class antibiotic that is currently marketed in Canada.
The TxGNN model predicts it may be relevant for **punctate epithelial keratoconjunctivitis**.
Evidence is very limited: **no registered clinical trials** and **1 publication**, a case report that does not show a treatment benefit.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Punctate epithelial keratoconjunctivitis |
| TxGNN Prediction Score | 0.9958 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of tetracycline hydrochloride as: Bacterial 70S ribosome inhibitor ([ChEMBL CHEMBL1440 (tetracycline): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1440), CC BY-SA 3.0; accessed 2026-12-21.) Tetracycline hydrochloride belongs to the tetracycline class of antibiotics, which as a class act against a broad range of bacteria. Some members of the class, such as doxycycline, are also described in the literature as having anti-inflammatory effects, including inhibition of matrix metalloproteinases. These properties could in principle matter for inflammatory or infection-related surface eye disease, but this is a general class-level argument. It has not been tested for this drug in this condition.

The only publication linked to this prediction is a 1992 case report. It describes two patients with chlamydial follicular conjunctivitis who were treated with oral tetracycline or doxycycline, and the follicles resolved. Both patients later developed recurrent punctate epithelial keratitis. This shows that the keratitis can persist after antibiotic treatment. It does not show that tetracycline treats the keratitis. The TxGNN score therefore reflects a computational association only, and the evidence needs careful interpretation.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [1424659](https://pubmed.ncbi.nlm.nih.gov/1424659/) | 1992 | Case report | Cornea | Two cases of chlamydial follicular conjunctivitis treated with oral tetracycline or doxycycline. The follicles resolved, but recurrent bilateral punctate epithelial keratitis followed. |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00580929 | TETRACYCLINE | TETRACYCLINE HYDROCHLORIDE | Marketed |
| 02246962 | PYLERA | BISMUTH OXIDE (BISMUTH SUBCITRATE POTASSIUM); METRONIDAZOLE; TETRACYCLINE HYDROCHLORIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

Dosage form and approved-indication text are not recorded in the local data for these licences. PYLERA is a combination product, so its licence does not describe how the single-ingredient drug is approved.

---

## Safety Considerations

Please refer to the package insert for safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
No clinical trials or studies show a benefit of tetracycline hydrochloride in punctate epithelial keratoconjunctivitis. The single publication is a case report in which the keratitis appeared after antibiotic treatment. The prediction therefore rests on the model score alone.

**To proceed, the following is needed:**
- A systematic literature search for studies of tetracycline-class drugs in punctate epithelial keratitis or keratoconjunctivitis
- Mechanism-of-action data for the drug
- Safety information from the Canadian package insert (warnings, contraindications, interactions)
- Confirmation of available dosage forms and routes, since none are recorded for the Canadian licences and the condition affects the eye surface
- Any registered or planned clinical studies in this condition, to move beyond a model-only prediction

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism-of-action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1440 (tetracycline): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1440) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

