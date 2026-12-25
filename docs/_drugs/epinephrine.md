---
layout: default
title: Epinephrine
parent: Model Prediction Only (L5)
nav_order: 336
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
description: "Epinephrine: predicted new indication Obstructive lung disease (evidence level L5). Approved use: Asthma, bronchitis, anaphylaxis, hypotensive disorder…"
monitor_inn: "EPINEPHRINE"
predicted_indications: ["obstructive lung disease", "Rienhoff syndrome", "respiratory malformation"]
---

# Epinephrine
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

## Epinephrine: From Asthma and Anaphylaxis to Obstructive Lung Disease
{: .text-alpha }

## One-Sentence Summary

Epinephrine is a non-selective adrenergic agonist originally used for asthma, bronchitis, anaphylaxis, hypotensive disorder, open-angle glaucoma, pulmonary emphysema and bronchiectasis.
The TxGNN model predicts it may be effective for **obstructive lung disease**, with **15 clinical trials** and **20 publications** currently supporting this direction.
This is largely an extension or reclassification of existing uses rather than a true repurposing.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Asthma, bronchitis, anaphylaxis, hypotensive disorder, open-angle glaucoma, pulmonary emphysema, bronchiectasis (approved indication text is not available in the Canadian licence records) |
| Predicted New Indication | Obstructive lung disease |
| TxGNN Prediction Score | 0.9971 |
| Evidence Level | L5 (3 completed Phase 3 trials in asthma, though two are small paediatric studies and one is a safety extension) |
| Canada Market Status | Marketed (marketed DINs on record: at least 18; cancelled: 2) |
| Number of DINs | at least 20 |
| Recommended Decision | Proceed with Guardrails |

## Why is This Prediction Reasonable?

Epinephrine is a non-selective adrenergic agonist. Stimulating beta-2 receptors relaxes bronchial smooth muscle and causes bronchodilation. Stimulating alpha-1 receptors constricts blood vessels and reduces mucosal swelling in the airway. This description is based on the established pharmacology of the drug. According to the Mechanism of Action section of the US FDA-approved prescribing information for epinephrine: "Epinephrine acts on both alpha and beta-adrenergic receptors. Through its action on alpha-adrenergic receptors, epinephrine lessens the vasodilation and increased vascular permeability that occurs during anaphylaxis, which can lead to loss of intravascular fluid volume and hypotension." ([DailyMed: Auvi-Q (epinephrine) prescribing information, Sportpharm LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5f40988b-8365-4f7b-84d1-b88e053725cf), label version 2026-09-18; accessed 2026-11-19.)

Obstructive lung disease is the umbrella category that includes asthma, chronic obstructive pulmonary disease (COPD), bronchitis and bronchiectasis. Epinephrine is already associated with asthma, bronchitis and bronchiectasis, so this prediction mostly restates or broadens existing uses.

Bronchiolitis in infants is a separate sub-question. The trial and literature results there are less consistent, and the reviews describe the benefit as modest and uncertain.

## Clinical Trial Evidence

Fifteen trials were retrieved; the 10 most relevant are listed below.

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT01357642](https://clinicaltrials.gov/study/NCT01357642) | Phase 3 | Completed | 373 | 12-week efficacy and safety of epinephrine HFA inhalation aerosol versus placebo and Primatene Mist in adolescents and adults with asthma |
| [NCT01476904](https://clinicaltrials.gov/study/NCT01476904) | Phase 3 | Completed | 208 | 3-month safety extension of the above study, giving a 6-month safety profile of inhaled epinephrine versus placebo |
| [NCT01460511](https://clinicaltrials.gov/study/NCT01460511) | Phase 3 | Completed | 70 | 4-week placebo-controlled study of E004 inhaled epinephrine in children aged 4-11 with asthma |
| [NCT01737905](https://clinicaltrials.gov/study/NCT01737905) | Phase 3 | Completed | 28 | Single-dose crossover study of E004 in children with asthma; very small sample |
| [NCT01705964](https://clinicaltrials.gov/study/NCT01705964) | Phase 4 | Completed | 49 | Intramuscular epinephrine as an add-on to inhaled beta-2 agonists in severe paediatric asthma exacerbation |
| [NCT04207840](https://clinicaltrials.gov/study/NCT04207840) | Phase 4 | Completed | 28 | Systemic exposure of Primatene Mist versus intramuscular epinephrine and ProAir in healthy adults (pharmacokinetic and safety study) |
| [NCT01834820](https://clinicaltrials.gov/study/NCT01834820) | Phase 4 | Completed | 120 | Epinephrine, dexamethasone and hypertonic saline in children with bronchiolitis (pilot) |
| [NCT00817466](https://clinicaltrials.gov/study/NCT00817466) | Phase 4 | Unknown | 500 | Optimal inhalation treatment for infants aged 0-12 months with acute bronchiolitis |
| [NCT01255709](https://clinicaltrials.gov/study/NCT01255709) | Phase 2 | Completed | 24 | Pharmacokinetics of epinephrine inhalation aerosol (E004) in healthy volunteers |
| [NCT01276821](https://clinicaltrials.gov/study/NCT01276821) | Phase 4 | Completed | 100 | Nebulised 3% hypertonic saline in bronchiolitis; epinephrine is not the central intervention |

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [35093318](https://pubmed.ncbi.nlm.nih.gov/35093318/) | 2022 | RCT | The Journal of Pediatrics | Corticosteroids plus nebulised epinephrine versus standard care for children with bronchiolitis in intensive care, measuring duration of positive pressure support |
| [21678340](https://pubmed.ncbi.nlm.nih.gov/21678340/) | 2011 | Systematic review (Cochrane) | Cochrane Database of Systematic Reviews | Epinephrine for bronchiolitis; bronchodilators are widely used despite uncertain effectiveness |
| [14974006](https://pubmed.ncbi.nlm.nih.gov/14974006/) | 2004 | Systematic review (Cochrane) | Cochrane Database of Systematic Reviews | Earlier Cochrane review of epinephrine in bronchiolitis |
| [33893229](https://pubmed.ncbi.nlm.nih.gov/33893229/) | 2021 | Network meta-analysis | Pediatrics | Comparative efficacy of bronchiolitis interventions in acute care |
| [35953216](https://pubmed.ncbi.nlm.nih.gov/35953216/) | 2022 | Review | Emerg Med Clin North Am | Emergency department evaluation and management of asthma and COPD exacerbations |
| [30488718](https://pubmed.ncbi.nlm.nih.gov/30488718/) | 2019 | Review | Expert Rev Respir Med | Role of racemic epinephrine, corticosteroids, hypertonic saline and high-flow oxygen in infant bronchiolitis |
| [21157348](https://pubmed.ncbi.nlm.nih.gov/21157348/) | 2011 | Review | Curr Opin Pediatr | None of the bronchiolitis treatments has been conclusively shown to change the course of the disease |
| [23393929](https://pubmed.ncbi.nlm.nih.gov/23393929/) | 2012 | Review | Duodecim | Bronchiolitis overview; racemic epinephrine inhalation is mentioned as an option when required |
| [20876171](https://pubmed.ncbi.nlm.nih.gov/20876171/) | 2010 | Cost-effectiveness analysis | Pediatrics | Cost-effectiveness of epinephrine and dexamethasone in bronchiolitis, using Canadian trial data |
| [30856157](https://pubmed.ncbi.nlm.nih.gov/30856157/) | 2019 | News/commentary | Med Lett Drugs Ther | Return of over-the-counter Primatene Mist |

## Canada Market Information

Dosage form and approved indication text are not recorded for these licences.

<!-- review:begin ca-lic-20261105-epinephrine-1 -->

> **Review correction (2026-11-05)**: Originally stated: "Twenty single-ingredient licences are valid. Dosage form and approved indication text are not recorded for these licences." Removed: the number or status of DINs stated here did not match the Health Canada DPD data (the Health Canada Drug Product Database as of 2026-11-05). Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261105-epinephrine-1 -->

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00001791 | XYLOCAINE 1% W EPINEPHRINE 1:100000 | EPINEPHRINE (EPINEPHRINE BITARTRATE); LIDOCAINE HYDROCHLORIDE | Marketed |
| 00001805 | XYLOCAINE 1% W EPINEPHRINE 1:200000 | EPINEPHRINE (EPINEPHRINE BITARTRATE); LIDOCAINE HYDROCHLORIDE | Marketed |
| 00151866 | OCTOCAINE HCL 2% EPINEPHRINE 1:100000 | EPINEPHRINE (EPINEPHRINE BITARTRATE); LIDOCAINE HYDROCHLORIDE | Marketed |
| 00155357 | ADRENALIN | EPINEPHRINE (EPINEPHRINE HYDROCHLORIDE) | Marketed |
| 00155365 | ADRENALIN TOPICAL SOLUTION | EPINEPHRINE (EPINEPHRINE HYDROCHLORIDE) | Marketed |
| 00375780 | LIGNOSPAN STANDARD | EPINEPHRINE; LIDOCAINE HYDROCHLORIDE | Marketed |
| 00509558 | EPIPEN | EPINEPHRINE | Marketed |
| 00578657 | EPIPEN JR | EPINEPHRINE | Marketed |
| 00710814 | EPINEPHRINE INJECTION USP | EPINEPHRINE | Marketed |
| 00721891 | EPINEPHRINE INJECTION USP | EPINEPHRINE | Marketed |
| 01901915 | LIDOCAINE HYDROCHLORIDE AND EPINEPHRINE INJECTION USP | EPINEPHRINE; LIDOCAINE HYDROCHLORIDE | Marketed |
| 01976184 | SENSORCAINE WITH EPINEPHRINE | BUPIVACAINE HYDROCHLORIDE; EPINEPHRINE (EPINEPHRINE BITARTRATE) | Marketed |
| 02123398 | SEPTANEST SP | ARTICAINE HYDROCHLORIDE; EPINEPHRINE (EPINEPHRINE BITARTRATE) | Marketed |
| 02331640 | XYLOCAINE DENTAL LIDOCAINE HCL 2% AND EPINEPHRINE 1:100,000 | EPINEPHRINE; LIDOCAINE HYDROCHLORIDE | Marketed |
| 02373130 | XYLOCAINE 2% WITH EPINEPHRINE 1:200000 | EPINEPHRINE (EPINEPHRINE BITARTRATE); LIDOCAINE HYDROCHLORIDE | Marketed |
| 02435810 | EPINEPHRINE INJECTION USP | EPINEPHRINE | Marketed |
| 02473518 | LIDOCAINE 2% AND EPINEPHRINE 1:100,000 | EPINEPHRINE (EPINEPHRINE BITARTRATE); LIDOCAINE HYDROCHLORIDE | Marketed |
| 02521148 | EPINEPHRINE INJECTION | EPINEPHRINE (EPINEPHRINE BITARTRATE) | Marketed |
| 02458446 | EMERADE | EPINEPHRINE (EPINEPHRINE BITARTRATE) | Cancelled post market |
| 02458454 | EMERADE | EPINEPHRINE (EPINEPHRINE BITARTRATE) | Cancelled post market |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

The data contain only part of the DINs for this ingredient; the list may be incomplete.

<!-- licenses:end -->

The licences also include other epinephrine injections, ADRENALIN, and several dental or local anaesthetic products combining lidocaine with epinephrine.

<!-- review:begin ca-lic-20261124b-epinephrine-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The remaining licences include other epinephrine injections," Reworded without the reference to the earlier licence table, which showed only some of the DINs (and without its counts); the products named are unchanged. The table under Canada Market Information is now generated from the Health Canada DPD data and lists every DIN in the data with its current status. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261124b-epinephrine-1 -->

<!-- review:begin ca-lsmpc-20261225-epinephrine-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for ADRENALIN (DIN 00155357), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> ADRENALIN® (Epinephrine Injection) is indicated:
> • to relieve respiratory distress due to bronchospasm and bronchial asthmatic paroxysms;
> • to restore cardiac rhythm in cardiac arrest due to various causes, cardiac resuscitation in cardiac arrest following anesthetic accidents, and in syncope due to complete heart block or carotid sinus hypersensitivity;
> • to prolong the action of local and intraspinal anesthetics (see 2. Contraindications);
> • in simple (open angle) glaucoma;
> • to provide rapid relief of hypersensitivity reactions to drugs and other allergens;
> • to treat mucosal congestion of hay fever, rhinitis, and acute sinusitis;
> • for symptomatic relief of serum sickness, urticaria, angioneurotic edema;

Source: [ADRENALIN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086154.PDF), section 1 INDICATIONS; DIN 00155357; product monograph date 2026-09-17; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-epinephrine-1 -->

<!-- review:begin ca-lsmpcfr-20261225-epinephrine-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for ADRENALIN (DIN 00155357), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> ADRENALINMD (injection d’épinéphrine) est indiqué :
> • pour soulager la détresse respiratoire due aux bronchospasmes et aux paroxysmes asthmatiques bronchiques;
> • pour rétablir le rythme cardiaque en cas d’arrêt cardiaque dû à diverses causes, pour la réanimation cardiaque en cas d’arrêt cardiaque à la suite d’accidents liés à l’anesthésie et en cas de syncope due à un bloc cardiaque complet ou à une hypersensibilité du sinus carotidien;
> • pour prolonger l’action des anesthésiques locaux et rachidiens (voir 2. Contre-indications);
> • pour le glaucome simple (à angle ouvert);
> • pour soulager rapidement les réactions d’hypersensibilité aux médicaments et autres allergènes;
> • pour traiter la congestion des muqueuses due au rhume des foins, à la rhinite et à la sinusite aiguë;
> • pour le soulagement symptomatique de la maladie sérique, de l’urticaire et de l’angiœdème;

Source: [ADRENALIN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086317.PDF), section 1 INDICATIONS (French product monograph); DIN 00155357; product monograph date 2026-09-17; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-epinephrine-1 -->

## Safety Considerations

- **Contraindications suggested by the knowledge graph (not label text):** hypertension, coronary artery disease, myocardial infarction, atrial fibrillation, heart conduction disease, sudden cardiac arrest, cardiovascular and heart disease, hyperthyroidism, diabetes mellitus, diabetic ketoacidosis, angle-closure glaucoma, epilepsy, liver and kidney disease, benign prostatic hyperplasia, myasthenia gravis and respiratory failure. These flags need confirmation against the official labelling.
- **Drug Interactions:** 100 interactions were found. Those listed include the following.
  - Major: amitriptyline, amoxapine.
  - Moderate: beta-blockers (acebutolol, atenolol, betaxolol), other beta-agonists (formoterol, salbutamol, arformoterol), stimulants (methylphenidate, amphetamine, atomoxetine, benzphetamine), antidiabetic drugs (acarbose, acetohexamide, albiglutide, alogliptin), and antipsychotics (amisulpride, aripiprazole, asenapine).

Package insert warnings and contraindications from Health Canada were not available, so please refer to the package insert for authoritative safety information.

## Conclusion and Next Steps

**Decision: Proceed with Guardrails**

**Rationale:**
- Several completed Phase 3 trials of inhaled epinephrine in asthma support the obstructive lung disease direction, and the drug is already listed in the Health Canada Drug Product Database (DPD). However, the prediction largely overlaps with existing indications, the Phase 3 trials are mostly small or paediatric, and the bronchiolitis evidence is inconsistent.

<!-- review:begin ca-lic-20261201s-epinephrine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "and the drug is already marketed in Canada with 20 valid licences." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-epinephrine-1 -->

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Detailed mechanism-of-action data
- Confirmation of which Canadian products carry respiratory indications, and by which route; the inhaled formulations studied in the trials are not identified among the listed licences
- A cardiovascular and metabolic safety monitoring plan, given the knowledge-graph contraindication flags and the major interactions with tricyclic antidepressants

**Other predicted indications (not recommended for advancement at this stage):**
- Food-dependent exercise-induced anaphylaxis: L4, a subtype extension of the existing anaphylaxis indication supported by reviews only, with no dedicated trials. Treat as a research question.
- Respiratory malformation: L3, Hold. The only trial concerns transient tachypnoea of the newborn, a functional condition, and the retrieved literature is largely off-topic.
- Rienhoff syndrome: L5, Hold. There are no trials or literature, and the prediction is likely a TxGNN model (deep learning) artefact.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "Twenty single-ingredient licences are valid" | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-11-20 | "Detailed mechanism-of-action data was not available in the data compiled for this report, so this description is based on the established pharmacology of the drug" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt (revised 2026-11-20; earlier version kept in the record) | [DailyMed: Auvi-Q (epinephrine) prescribing information, Sportpharm LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5f40988b-8365-4f7b-84d1-b88e053725cf) |
| 2026-11-24 | Reworded: "The remaining licences include other epinephrine injections," | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-01 | „and the drug is already marketed in Canada with 20 valid licences.“ → „and the drug is already listed in the Health Canada Drug Product Database (DPD).“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for ADRENALIN added as a quotation | Added a sourced section | [ADRENALIN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086154.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for ADRENALIN added as a quotation | Added a sourced section | [ADRENALIN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086317.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

