---
layout: default
title: Fusidate Sodium
parent: Model Prediction Only (L5)
nav_order: 494
evidence_level: L5
indication_count: 10
drugbank_id: DB02703
monitor_inn: "Fusidic acid"
predicted_indications: ["exposure keratitis", "non-human animal disease", "otitis externa", "postinfectious vasculitis", "post-bacterial disorder", "post-infectious syndrome", "infective urethral stricture", "Chagas cardiomyopathy", "infection-related hemolytic uremic syndrome", "parasitic eyelid infestation"]
last_modified_at: 2026-12-22
description: "Fusidate Sodium: predicted new indication Exposure keratitis (evidence level L5). In Canada: 7 DINs (7 marketed)"
---

# Fusidate Sodium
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

## Fusidate Sodium: Exposure keratitis
{: .text-alpha }

## One-Sentence Summary

Fusidate sodium is an antibacterial drug that blocks bacterial protein synthesis.
The TxGNN model predicts it may be effective for **exposure keratitis**.
No clinical trials and only **1 indirectly related publication** were found, so this remains a model prediction without direct support.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Exposure keratitis |
| TxGNN Prediction Score | 0.9995 |
| Evidence Level | L5 (model prediction only) |
| Canada Market Status | Marketed (marketed DINs: 7 of 7) |
| Number of DINs | 7 (marketed: 7) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of fusidate sodium as: Elongation factor G inhibitor ([ChEMBL CHEMBL374975 (fusidic acid): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL374975), CC BY-SA 3.0; accessed 2026-12-22.) Based on known pharmacology, fusidate inhibits bacterial protein synthesis by blocking elongation factor G. It is mainly active against Gram-positive bacteria, particularly *Staphylococcus aureus*.

Exposure keratitis is corneal damage that occurs when the eyelids do not adequately cover and protect the eye. A damaged, exposed cornea can become infected with bacteria, and this is where an antibacterial drug could plausibly help.

The link is limited. Fusidate would at most address a secondary bacterial infection. It would not correct the exposure or dryness that causes the condition. The high model score is a prediction only and is not backed by clinical data on this disease.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [31246677](https://pubmed.ncbi.nlm.nih.gov/31246677/) | 2019 | Case series | Cornea | Describes eye infections caused by *Tsukamurella* species, including risk factors, treatment and outcomes. The available abstract excerpt does not report on fusidate or exposure keratitis. |

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00586668 | FUCIDIN CREAM 2% | FUSIDIC ACID | Marketed |
| 00586676 | FUCIDIN OINTMENT 2% | FUSIDATE SODIUM | Marketed |
| 02238578 | FUCIDIN H | FUSIDIC ACID; HYDROCORTISONE ACETATE | Marketed |
| 02243862 | FUCITHALMIC | FUSIDIC ACID | Marketed |
| 02474883 | FUCIBET | BETAMETHASONE (BETAMETHASONE VALERATE); FUSIDIC ACID | Marketed |
| 02528096 | TARO-FUSIDIC ACID | FUSIDIC ACID (FUSIDIC ACID HEMIHYDRATE) | Marketed |
| 02565587 | TARO-SODIUM FUSIDATE | FUSIDATE SODIUM | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

Fusidate products are marketed in Canada. Single-ingredient products with valid licences include Fucithalmic, Fucidin Cream 2%, Fucidin Ointment 2%, Taro-Fusidic Acid and Taro-Sodium Fusidate. Dosage forms and approved indication text are not recorded in the data compiled for this report.

## Safety Considerations

Please refer to the package insert for safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
No clinical trial or publication directly studies fusidate in exposure keratitis. The mechanistic case only covers possible secondary bacterial infection, not the underlying condition.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from Health Canada, which are required before any safety screening
- Detailed mechanism of action data
- Confirmation of which products are suitable for use in the eye, including their dosage forms
- A targeted literature search on fusidic acid for exposure keratitis and for preventing or treating secondary corneal infection
- A clearly defined clinical question, such as infection prevention versus treatment, with comparison against current standard care
- Local antibiotic resistance data for common eye pathogens

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-22 | "Detailed mechanism of action data was not available for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL374975 (fusidic acid): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL374975) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

