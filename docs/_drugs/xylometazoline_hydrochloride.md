---
layout: default
title: Xylometazoline Hydrochloride
parent: Model Prediction Only (L5)
nav_order: 1176
evidence_level: L5
indication_count: 1
drugbank_id: DB06694
monitor_inn: "Xylometazoline"
predicted_indications: ["nasal cavity disease"]
last_modified_at: 2026-12-22
description: "Xylometazoline Hydrochloride: predicted new indication Nasal cavity disease (evidence level L5). In Canada: 5 DINs (5 marketed)"
---

# Xylometazoline Hydrochloride
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **1** 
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

## Xylometazoline Hydrochloride: Nasal cavity disease
{: .text-alpha }

## One-Sentence Summary

Xylometazoline hydrochloride is an imidazoline-class nasal decongestant that is currently marketed in Canada in single-ingredient products.
The TxGNN model predicts it may be relevant to **nasal cavity disease**, but **no clinical trials are registered** and the 6 publications found mostly cover procedural use, healthy volunteers and symptom relief.
Nasal cavity disease is a very broad category, so this is best treated as a research question.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Nasal cavity disease |
| TxGNN Prediction Score | 0.9991 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 5 of 5) |
| Number of DINs | 5 (marketed: 5) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of xylometazoline hydrochloride as: Adrenergic receptor alpha agonist ([ChEMBL CHEMBL1256400 (xylometazoline hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1256400), CC BY-SA 3.0; accessed 2026-12-21.) From general pharmacology, xylometazoline is an imidazoline alpha-adrenergic agonist. It constricts blood vessels in the nasal mucosa, which reduces swelling and lowers nasal airway resistance. This is a topical, symptom-relieving effect.

That mechanism fits conditions where mucosal swelling and a blocked airway are the main problem, so a link to nasal disease is plausible. However, "nasal cavity disease" covers many different conditions. The mechanism supports short-term relief of congestion. It does not suggest the drug changes the course of the underlying disease. The high model score should therefore be read as a prompt for further study, not as proof of benefit for any specific nasal condition.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [24158493](https://pubmed.ncbi.nlm.nih.gov/24158493/) | 2013 | RCT (double-blind, placebo-controlled) | JAMA Otolaryngol Head Neck Surg | Compared nasal preparation sprays (local anaesthetic and decongestant) with placebo before flexible nasendoscopy in children |
| [22427029](https://pubmed.ncbi.nlm.nih.gov/22427029/) | 2013 | Prospective randomized blinded study | Eur Arch Otorhinolaryngol | Compared cotton pledget packing with topical spray for nose preparation before nasal endoscopy in 100 patients |
| [8740084](https://pubmed.ncbi.nlm.nih.gov/8740084/) | 1996 | Double-blind randomized study | Arzneimittel-Forschung | Rhinomanometry in 18 healthy subjects comparing a tuaminoheptane and N-acetyl-cysteine nasal product with xylometazoline and placebo for reducing nasal resistance |
| [24023995](https://pubmed.ncbi.nlm.nih.gov/24023995/) | 2013 | Clinical pharmacodynamic study | Korean J Anesthesiol | Compared xylometazoline spray with epinephrine gauze packing for expanding the nasal cavity before nasotracheal intubation |
| [1281924](https://pubmed.ncbi.nlm.nih.gov/1281924/) | 1992 | Physiological study | Rhinology | Measured nasal airflow asymmetry in healthy subjects and in people with acute rhinitis from the common cold, and how xylometazoline changed it |
| [34783482](https://pubmed.ncbi.nlm.nih.gov/34783482/) | 2021 | Review | Vestn Otorinolaringol | Reviewed nasal mucosa changes in the elderly and approaches to treating inflammatory diseases of the nose and sinuses, including a combined decongestant nasal spray |

---

## Canada Market Information

Five single-ingredient licences are currently valid.

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00653330 | OTRIVIN MEDICATED COLD & ALLERGY RELIEF | XYLOMETAZOLINE HYDROCHLORIDE | Marketed |
| 02208903 | OTRIVIN MEDICATED COLD & ALLERGY RELIEF WITH MOISTURIZERS | XYLOMETAZOLINE HYDROCHLORIDE | Marketed |
| 02331403 | OTRIVIN MEDICATED COMPLETE NASAL CARE | XYLOMETAZOLINE HYDROCHLORIDE | Marketed |
| 02452812 | DECONGESTANT NASAL SPRAY | XYLOMETAZOLINE HYDROCHLORIDE | Marketed |
| 02452863 | NASAL DECONGESTANT SPRAY WITH MOISTURIZERS | XYLOMETAZOLINE HYDROCHLORIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

Dosage form and approved-indication text are not recorded in the local data.

---

## Safety Considerations

Please refer to the package insert for safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
No clinical trials are registered, and none of the 6 publications studies nasal cavity disease as a defined condition. They cover procedural preparation, healthy volunteers and symptom relief, so the evidence level is L5 (model prediction only). Safety warnings and contraindications are also missing, so a safety screen cannot yet be completed.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from Health Canada
- Mechanism-of-action data from DrugBank
- A narrower, clinically defined target condition in place of the broad "nasal cavity disease" category
- Studies, or a registered clinical trial, in patients with that specific condition

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism-of-action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1256400 (xylometazoline hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1256400) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

