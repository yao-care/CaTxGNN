---
layout: default
title: Vernakalant Hydrochloride
parent: Model Prediction Only (L5)
nav_order: 1156
evidence_level: L5
indication_count: 5
drugbank_id: DB06217
monitor_inn: "Vernakalant"
predicted_indications: ["stroke disorder", "sick sinus syndrome 2, autosomal dominant", "sarcoglycanopathy", "Wildervanck syndrome", "ABri amyloidosis"]
last_modified_at: 2026-12-22
description: "Vernakalant Hydrochloride: predicted new indication Stroke disorder (evidence level L5). In Canada: 1 DIN (1 marketed)"
---

# Vernakalant Hydrochloride
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **5** 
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

## Vernakalant Hydrochloride: Stroke disorder
{: .text-alpha }

## One-Sentence Summary

Vernakalant is an atrial-selective antiarrhythmic agent that blocks potassium and sodium channels in the atria.
The TxGNN model predicts it may be relevant to **stroke disorder**, but **no clinical trials** and **17 publications** were found, and the publications are almost entirely reviews of atrial fibrillation and cardioversion rather than studies of stroke outcomes.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Stroke disorder |
| TxGNN Prediction Score | 0.9983 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of vernakalant hydrochloride as: Kir3.1/Kir3.4 blocker; Voltage-gated potassium channel subunit Kv1.5 blocker; HERG blocker; Voltage-gated potassium channel subunit Kv4.3 blocker ([ChEMBL CHEMBL2107383 (vernakalant hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2107383), CC BY-SA 3.0; accessed 2026-12-21.) Based on general pharmacological knowledge, vernakalant blocks early-activating potassium currents (such as IKur and IK,ACh) and has frequency-dependent sodium channel blocking activity. This gives it selectivity for atrial tissue and underlies its use in rapidly converting recent-onset atrial fibrillation to sinus rhythm.

The link to stroke is indirect. Atrial fibrillation is a major cause of cardioembolic stroke, so restoring sinus rhythm could in theory lower that risk. However, cardioversion itself carries a thromboembolic risk, and nothing in the retrieved material shows that vernakalant prevents or treats stroke. The high score is most likely driven by the network association between atrial fibrillation and stroke rather than by a direct therapeutic effect.

The publications retrieved discuss atrial fibrillation, cardioversion and antiarrhythmic drugs. None directly studies vernakalant in stroke. For this reason the evidence level is L5 (model prediction only).

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

None of the publications below studies stroke as an outcome of vernakalant treatment. They are listed as background on atrial fibrillation management.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [38828867](https://pubmed.ncbi.nlm.nih.gov/38828867/) | 2024 | Systematic review / network meta-analysis | Cochrane Database Syst Rev | Compares electrical and pharmacological cardioversion for atrial fibrillation, flutter or atrial tachycardia |
| [22166900](https://pubmed.ncbi.nlm.nih.gov/22166900/) | 2012 | Review | Lancet | Overview of atrial fibrillation management, including stroke risk stratification and anticoagulation |
| [17371199](https://pubmed.ncbi.nlm.nih.gov/17371199/) | 2007 | Review | Expert Opin Investig Drugs | Mechanism and development of vernakalant for acute conversion of atrial fibrillation |
| [19678722](https://pubmed.ncbi.nlm.nih.gov/19678722/) | 2009 | Review | J Manag Care Pharm | Established and emerging antiarrhythmic options for atrial fibrillation |
| [22576674](https://pubmed.ncbi.nlm.nih.gov/22576674/) | 2012 | Review | Curr Hypertens Rep | Recent trials in atrial fibrillation in hypertensive patients, including vernakalant and dronedarone |
| [24886207](https://pubmed.ncbi.nlm.nih.gov/24886207/) | 2014 | Observational prospective study | J Cardiothorac Surg | Escalating strategy with vernakalant, flecainide and electrical cardioversion for new-onset atrial fibrillation after cardiac surgery |
| [27292602](https://pubmed.ncbi.nlm.nih.gov/27292602/) | 2016 | Observational study | Am J Emerg Med | Safety and efficacy of pharmacological cardioversion of recent-onset atrial fibrillation, including 30-day thromboembolism or death |
| [24526513](https://pubmed.ncbi.nlm.nih.gov/24526513/) | 2014 | Registry | Cardiol J | Treatment patterns and success rates of cardioversion for atrial fibrillation in Poland |
| [22382136](https://pubmed.ncbi.nlm.nih.gov/22382136/) | 2012 | Review | Herz | New anticoagulants and antiarrhythmic drugs (vernakalant, dronedarone) for atrial fibrillation |
| [25004988](https://pubmed.ncbi.nlm.nih.gov/25004988/) | 2014 | Review / commentary | Curr Cardiol Rev | Commentary on novel oral anticoagulants, dronedarone and vernakalant |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02462400 | BRINAVESS | VERNAKALANT HYDROCHLORIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

## Safety Considerations

Please refer to the package insert for safety information.

Mechanistically, vernakalant is an ion-channel blocker with a recognized risk of bradycardia and conduction effects. Any use outside its established setting would need careful cardiac safety evaluation.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a model score and an indirect link through atrial fibrillation. No trial or publication directly studies vernakalant in stroke, and cardioversion itself carries a thromboembolic risk. Evidence is therefore at L5.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from Health Canada, which are required before any safety screening
- Mechanism of action data from a curated source such as DrugBank
- Direct evidence, such as preclinical or clinical studies, that vernakalant prevents or treats stroke rather than only converting atrial fibrillation
- A review of thromboembolic risk with pharmacological cardioversion in the context of stroke

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL2107383 (vernakalant hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2107383) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

