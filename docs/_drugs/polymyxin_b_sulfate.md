---
layout: default
title: Polymyxin B Sulfate
parent: Model Prediction Only (L5)
nav_order: 891
evidence_level: L5
indication_count: 2
drugbank_id: DB00781
monitor_inn: "Polymyxin B"
predicted_indications: ["bronchitis", "laryngotracheitis"]
last_modified_at: 2026-12-22
description: "Polymyxin B Sulfate: predicted new indication Bronchitis (evidence level L5). In Canada: at least 20 DINs"
---

# Polymyxin B Sulfate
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

## Polymyxin B Sulfate: Bronchitis
{: .text-alpha }

## One-Sentence Summary

Polymyxin B sulfate is a polymyxin-class antibiotic that acts against Gram-negative bacteria and is found in Canada mainly in combination topical and ophthalmic products.
The TxGNN model predicts it may be relevant for **Bronchitis**, but there are **no registered clinical trials** and the **12 publications** are mostly small cohort studies in multidrug-resistant tracheobronchitis, animal models, and bronchial provocation studies.
For bronchitis in general, the evidence is weak.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Bronchitis |
| TxGNN Prediction Score | 0.9987 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs on record: at least 20) |
| Number of DINs | at least 20 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for polymyxin b sulfate: "Polymyxin B sulfate has a bactericidal action against almost all gram-negative bacilli except the Proteus group. Polymyxins increase the permeability of the bacterial cell membrane leading to death of the cell. All gram-positive bacteria, fungi, and gram-negative cocci are resistant to polymyxin B. For specific information regarding susceptibility test criteria and associated test methods and quality control standards recognized by FDA for this drug, please see: https://www.fda.gov/STIC." ([DailyMed: Polymyxin B (polymyxin b sulfate) prescribing information, Hikma Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=18daf0d1-b6f5-46f4-ab2f-01a594f3959c), label version 2022-04-28; accessed 2026-12-21.) Based on known pharmacology, polymyxin B binds the lipid A portion of lipopolysaccharide and disrupts the outer membrane of Gram-negative bacteria. This gives plausible activity in tracheobronchitis caused by multidrug-resistant Gram-negative organisms, especially when delivered by inhalation.

That rationale covers only a narrow subset of bronchitis, namely bacterial tracheobronchitis or ventilator-associated lower respiratory infection. It does not explain any benefit in non-infectious bronchitis (chronic or eosinophilic) or in viral bronchitis. The very high TxGNN score is a model output only and should not be read as clinical proof.

Inhaled polymyxin B also carries a documented airway liability. It has been used as a non-specific bronchial provocation agent in asthma and chronic obstructive bronchitis. It is also used to induce eosinophilic bronchitis in animal models, and a 1971 report warns about the dangers of inhalation. Any airway indication would need to address this.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

No cited study directly tests polymyxin B as a treatment for bronchitis as a disease in general. The closest studies address multidrug-resistant Gram-negative tracheobronchitis or pneumonia. Several others use polymyxin B to provoke or model airway disease rather than treat it.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [23124906](https://pubmed.ncbi.nlm.nih.gov/23124906/) | 2013 | Cohort | Infection | Compared polymyxin B with other antimicrobials for ventilator-associated pneumonia and tracheobronchitis caused by *P. aeruginosa* or *A. baumannii* |
| [17350201](https://pubmed.ncbi.nlm.nih.gov/17350201/) | 2007 | Cohort | Diagnostic Microbiology and Infectious Disease | Inhaled polymyxin B in 19 patients with multidrug-resistant Gram-negative respiratory infections (14 pneumonia, plus tracheobronchitis) |
| [4373513](https://pubmed.ncbi.nlm.nih.gov/4373513/) | 1974 | Clinical report | J Kans Med Soc | Pseudomonas tracheobronchitis treated with systemic gentamicin and aerosolised polymyxin B |
| [4319158](https://pubmed.ncbi.nlm.nih.gov/4319158/) | 1970 | Preclinical | Chest | Experimental observations of endobronchial polymyxin B in chronic bronchitis |
| [231152](https://pubmed.ncbi.nlm.nih.gov/231152/) | 1979 | Clinical physiology | Lung | Bronchial reactivity to inhaled polymyxin B in asthma and chronic obstructive bronchitis |
| [2984629](https://pubmed.ncbi.nlm.nih.gov/2984629/) | 1985 | Clinical physiology | Orvosi Hetilap | Polymyxin B used for bronchial provocation in asthma and chronic bronchitis |
| [4322737](https://pubmed.ncbi.nlm.nih.gov/4322737/) | 1971 | Safety report | Ann Intern Med | Warning about the danger of polymyxin B inhalation |
| [8054833](https://pubmed.ncbi.nlm.nih.gov/8054833/) | 1994 | Animal model | Clin Auton Res | Guinea-pig eosinophilic bronchitis model induced by intranasal polymyxin B |
| [11359434](https://pubmed.ncbi.nlm.nih.gov/11359434/) | 2001 | Animal model | Clin Exp Allergy | Polymyxin B-induced airway eosinophil accumulation reduced bronchial responsiveness in guinea pigs |
| [28441858](https://pubmed.ncbi.nlm.nih.gov/28441858/) | 2017 | Animal model | Zhonghua Yi Xue Za Zhi | Mouse model of eosinophilic bronchitis induced by polymyxin B |

---

## Canada Market Information

The data compiled for this report list at least 20 valid licences, and the list may be partial. All listed licences are combination products, so they do not describe how polymyxin B as a single ingredient is approved. No approved indication text is recorded for them.

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00042676 | MAXITROL | DEXAMETHASONE; NEOMYCIN (NEOMYCIN SULFATE); POLYMYXIN B SULFATE | Marketed |
| 00358177 | MAXITROL | DEXAMETHASONE; NEOMYCIN (NEOMYCIN SULFATE); POLYMYXIN B SULFATE | Marketed |
| 00621366 | BIODERM OINTMENT | BACITRACIN; POLYMYXIN B (POLYMYXIN B SULFATE) | Marketed |
| 00701785 | OPTIMYXIN | GRAMICIDIN; POLYMYXIN B (POLYMYXIN B SULFATE) | Marketed |
| 02181908 | POLYDERM OINTMENT USP | BACITRACIN ZINC; POLYMYXIN B SULFATE | Marketed |
| 02230251 | ANTIBIOTIC OINTMENT USP | BACITRACIN ZINC; POLYMYXIN B SULFATE | Marketed |
| 02230844 | POLYSPORIN ANTIBIOTIC CREAM | GRAMICIDIN; POLYMYXIN B (POLYMYXIN B SULFATE) | Marketed |
| 02236917 | OZONOL ANTIBIOTICS PLUS | BACITRACIN; LIDOCAINE HYDROCHLORIDE; POLYMYXIN B (POLYMYXIN B SULFATE) | Marketed |
| 02236954 | BAND-AID BRAND ADHESIVE BANDAGES PLUS ANTIBIOTIC | BACITRACIN ZINC; POLYMYXIN B SULFATE | Marketed |
| 02237227 | POLYSPORIN ANTIBIOTIC OINTMENT | BACITRACIN ZINC; POLYMYXIN B (POLYMYXIN B SULFATE) | Marketed |
| 02239155 | POLYSPORIN PLUS PAIN RELIEF EAR DROPS | LIDOCAINE HYDROCHLORIDE; POLYMYXIN B (POLYMYXIN B SULFATE) | Marketed |
| 02239156 | POLYSPORIN EYE AND EAR DROPS STERILE | GRAMICIDIN; POLYMYXIN B (POLYMYXIN B SULFATE) | Marketed |
| 02239201 | POLYSPORIN PLUS PAIN RELIEF | GRAMICIDIN; LIDOCAINE HYDROCHLORIDE; POLYMYXIN B (POLYMYXIN B SULFATE) | Marketed |
| 02239234 | SANDOZ POLYTRIMETHOPRIM | POLYMYXIN B SULFATE; TRIMETHOPRIM (TRIMETHOPRIM SULFATE) | Marketed |
| 02246693 | TRIPLE ANTIBIOTIC OINTMENT | BACITRACIN ZINC; GRAMICIDIN; POLYMYXIN B (POLYMYXIN B SULFATE) | Marketed |
| 02304457 | ANTIBIOTIC PLUS PAIN RELIEF CREAM | GRAMICIDIN; LIDOCAINE HYDROCHLORIDE; POLYMYXIN B SULFATE | Marketed |
| 02315033 | ANTIBIOTIC CREAM FOR KIDS | GRAMICIDIN; LIDOCAINE HYDROCHLORIDE; POLYMYXIN B SULFATE | Marketed |
| 02317656 | ORIGINAL ANTIBIOTIC CREAM | GRAMICIDIN; POLYMYXIN B SULFATE | Marketed |
| 02359928 | STERISPORIN | BACITRACIN ZINC; POLYMYXIN B SULFATE | Marketed |
| 02552418 | SOOTHE ANTIBIOTIC DROPS | GRAMICIDIN; POLYMYXIN B SULFATE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

The data contain only part of the DINs for this ingredient; the list may be incomplete.

<!-- licenses:end -->

---

## Safety Considerations

- **Airway reactivity:** Published reports show that inhaled polymyxin B can provoke bronchoconstriction and airway hyperreactivity in people with asthma and chronic obstructive bronchitis, and a 1971 report warns of the dangers of inhalation. This matters for any respiratory indication.

Please refer to the package insert for full warnings, contraindications, and drug interactions.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
No cited study directly evaluates polymyxin B as a treatment for bronchitis, so the evidence level is L5 and the prediction rests on the model score alone. The only supportive clinical signal is in small cohorts of multidrug-resistant Gram-negative tracheobronchitis. Inhaled polymyxin B also has a documented airway-irritation liability.

**To proceed, the following is needed:**
- A clearly defined target population, limited to bacterial or multidrug-resistant Gram-negative tracheobronchitis rather than bronchitis in general
- Controlled clinical data on inhaled polymyxin B for that population, including bronchospasm and airway safety outcomes
- Package insert warnings and contraindications from Health Canada
- Mechanism of action data from DrugBank
- Route and formulation assessment, since the Canadian licences listed are topical or ophthalmic combination products

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Polymyxin B (polymyxin b sulfate) prescribing information, Hikma Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=18daf0d1-b6f5-46f4-ab2f-01a594f3959c) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

