---
layout: default
title: Terbutaline Sulfate
parent: Model Prediction Only (L5)
nav_order: 1064
evidence_level: L5
indication_count: 2
drugbank_id: DB00871
monitor_inn: "Terbutaline"
predicted_indications: ["respiratory malformation", "Rienhoff syndrome"]
last_modified_at: 2026-12-22
description: "Terbutaline Sulfate: predicted new indication Respiratory malformation (evidence level L5). In Canada: 1 DIN (1 marketed)"
---

# Terbutaline Sulfate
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

## Terbutaline Sulfate: Respiratory malformation
{: .text-alpha }

## One-Sentence Summary

Terbutaline sulfate is a beta-2 adrenergic agonist that relaxes airway smooth muscle.
The TxGNN model predicts it may be relevant to **respiratory malformation**, but no study retrieved for this report directly tests it in this condition. The data compiled for this report include **1 clinical trial** (a broad pediatric pharmacokinetics study) and **13 publications**, most of which concern asthma, bronchitis or lung-function methods rather than malformation.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Respiratory malformation |
| TxGNN Prediction Score | 0.9952 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for terbutaline sulfate: "In vitro and in vivo pharmacologic studies have demonstrated that terbutaline exerts a preferential effect on beta 2 -adrenergic receptors. While it is recognized that beta 2 -adrenergic receptors are the predominant receptors in bronchial smooth muscle, data indicate that there is a population of beta 2 -receptors in the human heart, existing in a concentration between 10% to 50%." ([DailyMed: terbutaline sulfate prescribing information, ANI Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d810a15b-3e10-4f6c-a36e-8ddecbaba9c3), label version 2026-12-04; accessed 2026-12-21.) Based on the drug's known pharmacology, terbutaline stimulates beta-2 adrenergic receptors. This relaxes bronchial smooth muscle and increases ciliary beat frequency, which may help with bronchodilation and mucus clearance.

That could plausibly give symptomatic relief in airway disease that accompanies structural abnormalities. It would not correct the underlying malformation. The score is a computational prediction only.

The retrieved literature is indirect: it covers asthma, chronic bronchitis, central airway stenosis (as a differential diagnosis from asthma) and pulmonary-function methodology. None of it shows that terbutaline is effective for a defined respiratory malformation. Because no cited study directly addresses this disease, the evidence level is L5.

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT04278404](https://clinicaltrials.gov/study/NCT04278404) | N/A | Active, not recruiting | 5000 | Broad pediatric study of the pharmacokinetics and safety of understudied drugs. It was not designed to test terbutaline for respiratory malformation, so it offers no indication-specific efficacy evidence. |

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [3281307](https://pubmed.ncbi.nlm.nih.gov/3281307/) | 1988 | RCT | Thorax | Subcutaneous adrenaline versus terbutaline in 20 patients with acute severe asthma (not malformation). |
| [1629507](https://pubmed.ncbi.nlm.nih.gov/1629507/) | 1992 | RCT | J Allergy Clin Immunol | Inhaled budesonide versus terbutaline on airway inflammation in 14 adults with newly diagnosed asthma. |
| [12061354](https://pubmed.ncbi.nlm.nih.gov/12061354/) | 2002 | Case series | Acta Paediatr | Spirometry and chest X-ray for diagnosing central airway stenosis in 14 school-aged children, to distinguish it from asthma. |
| [1620986](https://pubmed.ncbi.nlm.nih.gov/1620986/) | 1992 | Physiological study | Respiration | Abnormal respiratory impedance in chronic bronchitis was acutely reversed by inhaled terbutaline. |
| [6314736](https://pubmed.ncbi.nlm.nih.gov/6314736/) | 1983 | Experimental study | Acta Otolaryngol Suppl | Beta-adrenergic stimulation enhanced ciliary beating; terbutaline aerosol was evaluated in chronic sinusitis. |
| [8327281](https://pubmed.ncbi.nlm.nih.gov/8327281/) | 1993 | Methodological analysis | Pediatr Pulmonol | Nonlinear analysis of flow-volume plots in intubated premature infants after terbutaline. |
| [19793774](https://pubmed.ncbi.nlm.nih.gov/19793774/) | 2009 | Review/Hypothesis | Toxicol Ind Health | Discusses terbutaline- and mold-associated brain and lung impairment in relation to autism. |
| [9628312](https://pubmed.ncbi.nlm.nih.gov/9628312/) | 1998 | Case report | Acta Paediatr | Follow-up of a patient with multiple anomalies and hypokalaemic paralysis who had partial symptomatic relief with terbutaline. |

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00786616 | BRICANYL TURBUHALER | TERBUTALINE SULFATE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

## Safety Considerations

Please refer to the package insert for safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is high, but no retrieved study directly examines terbutaline in respiratory malformation. The only trial is a broad pediatric pharmacokinetics study, and the literature is mostly about asthma and other airway conditions. At best, the plausible benefit is symptomatic bronchodilation rather than correction of the malformation.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications, which are currently missing and block safety screening
- Detailed mechanism-of-action data
- Studies or case series of terbutaline in a defined respiratory malformation
- Clinical review of whether symptomatic bronchodilation is a meaningful goal in this population

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism-of-action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: terbutaline sulfate prescribing information, ANI Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d810a15b-3e10-4f6c-a36e-8ddecbaba9c3) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

