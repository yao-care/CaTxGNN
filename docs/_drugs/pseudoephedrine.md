---
layout: default
title: Pseudoephedrine
parent: Model Prediction Only (L5)
nav_order: 783
drugbank_id: DB00852
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Pseudoephedrine: predicted new indication Nasal cavity disease (evidence level L5). Approved use: Allergic rhinitis (also vasomotor rhinitis, pharyngitis, common cold…"
monitor_inn: "Pseudoephedrine"
predicted_indications: ["nasal cavity disease", "allergic urticaria"]
---

# Pseudoephedrine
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

## Pseudoephedrine: From Allergic Rhinitis to Nasal Cavity Disease
{: .text-alpha }

## One-Sentence Summary

Pseudoephedrine is a nasal decongestant originally used for allergic rhinitis, vasomotor rhinitis, the common cold and related upper-airway conditions.
The TxGNN model predicts it may be effective for **nasal cavity disease**, but this is mostly a broader version of its existing uses.
Currently there are **0 registered clinical trials** and **7 publications** (2 human or review papers, 5 animal-model studies) for this direction.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Allergic rhinitis (also vasomotor rhinitis, pharyngitis, common cold, rhinitis, nasopharyngitis and others). Health Canada indication text is not available. |
| Predicted New Indication | Nasal cavity disease |
| TxGNN Prediction Score | 0.9975 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs on record: at least 19; cancelled: 1) |
| Number of DINs | at least 20 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of pseudoephedrine as: Norepinephrine transporter releasing agent ([ChEMBL CHEMBL1201483 (pseudoephedrine polistirex): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201483), CC BY-SA 3.0; accessed 2026-12-01.) Based on known pharmacology, pseudoephedrine is an indirect sympathomimetic with alpha-adrenergic activity. It constricts blood vessels in the nasal lining and reduces congestion.

The original indications (allergic rhinitis, vasomotor rhinitis, rhinitis, common cold) already cover most nasal conditions. "Nasal cavity disease" is a broad category, so this prediction is largely a generalization of existing use, not a true repurposing. The very high score is consistent with this overlap.

The other two predictions are weaker:
- **Allergic urticaria** (score 0.9914, L5): pseudoephedrine has no antihistaminic activity. The retrieved papers are about antihistamines, and pseudoephedrine appears only as a combination partner or analytical context.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [11345158](https://pubmed.ncbi.nlm.nih.gov/11345158/) | 2001 | Clinical study (human) | Am J Rhinol | Compared oral and topical decongestant effects of phenylpropanolamine and d-pseudoephedrine on nasal cavity dimensions, measured by acoustic rhinometry |
| [22794679](https://pubmed.ncbi.nlm.nih.gov/22794679/) | 2012 | Review | Allergy Asthma Proc | Overview of nonallergic rhinitis (inflammatory and noninflammatory causes) with nasal congestion as a shared symptom |
| [19769798](https://pubmed.ncbi.nlm.nih.gov/19769798/) | 2009 | Animal model (cat) | Am J Rhinol Allergy | Loratadine plus montelukast produced decongestion; d-pseudoephedrine was also studied with and without desloratadine |
| [24492651](https://pubmed.ncbi.nlm.nih.gov/24492651/) | 2014 | Animal model | J Pharmacol Exp Ther | Selective α2c-adrenergic agonists were evaluated in nasal congestion models |
| [12962193](https://pubmed.ncbi.nlm.nih.gov/12962193/) | 2003 | Animal model (dog) | Am J Rhinol | Allergic nasal congestion model in ragweed-sensitized dogs using acoustic rhinometry |
| [12387934](https://pubmed.ncbi.nlm.nih.gov/12387934/) | 2002 | Animal model (dog) | J Pharmacol Toxicol Methods | Pharmacological characterization of a chronic dog model of nasal congestion |
| [11895194](https://pubmed.ncbi.nlm.nih.gov/11895194/) | 2002 | Animal model (dog) | Am J Rhinol | Acoustic rhinometry dog model of nasal congestion induced by mast cell degranulation |

---

## Canada Market Information

Pseudoephedrine is marketed in Canada. Dosage form and approved indication text are not available in the data compiled for this report.

<!-- review:begin ca-lic-20261112-pseudoephedrine-1 -->

> **Review correction (2026-11-12)**: Originally stated: "Pseudoephedrine is marketed in Canada under 20 valid single-ingredient licences." Removed: the number or status of DINs stated here did not match the Health Canada DPD data (the Health Canada Drug Product Database as of 2026-11-12). Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261112-pseudoephedrine-1 -->

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 01938371 | EXTRA STRENGTH SINUTAB SINUS DAYTIME | ACETAMINOPHEN; PSEUDOEPHEDRINE HYDROCHLORIDE | Marketed |
| 01944746 | BENYLIN FOR CHILDREN COUGH & COLD | DEXTROMETHORPHAN HYDROBROMIDE; PSEUDOEPHEDRINE HYDROCHLORIDE | Marketed |
| 01945157 | CLARITIN ALLERGY + SINUS | LORATADINE; PSEUDOEPHEDRINE SULFATE | Marketed |
| 02229538 | CHILDREN'S TYLENOL COLD & STUFFY NOSE | ACETAMINOPHEN; PSEUDOEPHEDRINE HYDROCHLORIDE | Marketed |
| 02239159 | EXTRA STRENGTH SUDAFED HEAD COLD & SINUS | ACETAMINOPHEN; PSEUDOEPHEDRINE HYDROCHLORIDE | Marketed |
| 02239853 | ALLEGRA-D | FEXOFENADINE HYDROCHLORIDE; PSEUDOEPHEDRINE HYDROCHLORIDE | Marketed |
| 02242217 | SUDAFED SINUS ADVANCE | IBUPROFEN; PSEUDOEPHEDRINE HYDROCHLORIDE | Marketed |
| 02246162 | REACTINE COMPLETE | CETIRIZINE HYDROCHLORIDE; PSEUDOEPHEDRINE HYDROCHLORIDE | Marketed |
| 02248646 | EXTRA STRENGTH HEAD COLD AND SINUS | ACETAMINOPHEN; PSEUDOEPHEDRINE HYDROCHLORIDE | Marketed |
| 02250705 | ADVIL COLD & SINUS LIQUI-GELS | IBUPROFEN; PSEUDOEPHEDRINE HYDROCHLORIDE | Marketed |
| 02260557 | CLARITIN ALLERGY + SINUS EXTRA STRENGTH | LORATADINE; PSEUDOEPHEDRINE SULFATE | Marketed |
| 02267616 | ADVIL COLD AND SINUS DAYTIME | IBUPROFEN; PSEUDOEPHEDRINE HYDROCHLORIDE | Marketed |
| 02309300 | AERIUS SINUS + ALLERGY | DESLORATADINE; PSEUDOEPHEDRINE SULFATE | Marketed |
| 02348071 | EXTRA STRENGTH TYLENOL COLD & SINUS DAYTIME | ACETAMINOPHEN; PSEUDOEPHEDRINE HYDROCHLORIDE | Marketed |
| 02352281 | COLD + SINUS | IBUPROFEN; PSEUDOEPHEDRINE HYDROCHLORIDE | Marketed |
| 02368854 | SINUS MEDICATION DAYTIME RELIEF | ACETAMINOPHEN; PSEUDOEPHEDRINE HYDROCHLORIDE | Marketed |
| 02385252 | COLD AND SINUS DAYTIME RELIEF | ACETAMINOPHEN; PSEUDOEPHEDRINE HYDROCHLORIDE | Marketed |
| 02478110 | EXTRA STRENGTH TYLENOL COLD & SINUS PLUS | ACETAMINOPHEN; PSEUDOEPHEDRINE HYDROCHLORIDE | Marketed |
| 02533626 | JACK & JILL MULTI-SYMPTOM COLD & COUGH | DEXTROMETHORPHAN HYDROBROMIDE; PSEUDOEPHEDRINE HYDROCHLORIDE | Marketed |
| 02044013 | ROBITUSSIN CHILDREN'S COUGH AND COLD | DEXTROMETHORPHAN HYDROBROMIDE; PSEUDOEPHEDRINE HYDROCHLORIDE | Cancelled post market |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

The data contain only part of the DINs for this ingredient; the list may be incomplete.

<!-- licenses:end -->

---

## Safety Considerations

- **Contraindications suggested by the knowledge graph** (these are model-derived links, not label text): hypertension, coronary artery disease, congestive heart failure, stroke and cerebrovascular disorder, diabetes mellitus and diabetic ketoacidosis, hypothyroidism, benign prostatic hyperplasia, epilepsy, liver and kidney disease, peptic ulcer disease, inflammatory bowel disease, severe COPD, pancreatitis and substance abuse/dependence, among others.
- **Drug interactions**: 100 interactions were found in total. The 20 shown are mostly Moderate and involve antidiabetic agents: sulfonylureas (chlorpropamide, glimepiride, glipizide, glyburide, acetohexamide), SGLT2 inhibitors (canagliflozin, dapagliflozin, empagliflozin, ertugliflozin), GLP-1 agonists (albiglutide, dulaglutide, exenatide), DPP-4 inhibitor alogliptin, acarbose and insulins. Diethylpropion is also Moderate. Ascorbic acid is Minor.

Official warnings and contraindications from the Health Canada package insert were not available. Please refer to the package insert for the full safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
- The prediction score is high, but the evidence is thin: there are no registered trials, and most literature comes from animal models. "Nasal cavity disease" largely restates indications pseudoephedrine already has, so a repurposing study would add little. The other two predictions are supported only by the model score.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Mechanism of action data from DrugBank
- Approved indication text and dosage forms for the Canadian products
- A defined, specific nasal condition beyond the existing indications, ideally with human trial data
- A cardiovascular and metabolic safety plan, given the knowledge-graph contraindications and the interactions with antidiabetic drugs

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-12 | Removed: "under 20 valid single-ingredient licences" | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-01 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1201483 (pseudoephedrine polistirex): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201483) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

