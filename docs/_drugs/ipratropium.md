---
layout: default
title: Ipratropium
parent: Model Prediction Only (L5)
nav_order: 494
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "Ipratropium"
predicted_indications: ["nasal cavity disease", "pharyngitis", "acute laryngopharyngitis", "respiratory malformation", "papillary conjunctivitis", "Rienhoff syndrome", "tracheal disease", "anaphylaxis", "food-dependent exercise-induced anaphylaxis"]
description: "Ipratropium: predicted new indication Nasal cavity disease (evidence level L5). In Canada: 12 DINs (12 marketed)"
---

# Ipratropium
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **9** 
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

## Ipratropium: Nasal cavity disease
{: .text-alpha }

## One-Sentence Summary

Ipratropium is an inhaled anticholinergic bronchodilator originally used for chronic obstructive pulmonary disease (COPD), rhinitis, bronchitis and related airway conditions.
This prediction largely overlaps with the existing COPD use, so it is closer to on-label use than true repurposing.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Nasal cavity disease |
| TxGNN Prediction Score | 0.9986 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 12 of 12) |
| Number of DINs | 12 (marketed: 12) |
| Recommended Decision | Proceed with Guardrails |

## Why is This Prediction Reasonable?

Ipratropium is a muscarinic receptor antagonist. It blocks muscarinic receptors on airway smooth muscle, which reduces cholinergic (vagal) bronchoconstriction and mucus secretion. According to the Mechanism of Action section of the US FDA-approved prescribing information for ipratropium: "Ipratropium bromide is an anticholinergic (parasympatholytic) agent which, based on animal studies, appears to inhibit vagally-mediated reflexes by antagonizing the action of acetylcholine, the transmitter agent released at the neuromuscular junctions in the lung. Anticholinergics prevent the increases in intracellular concentration of Ca++ which is caused by interaction of acetylcholine with the muscarinic receptors on bronchial smooth muscle." ([DailyMed: Atrovent Hfa (ipratropium bromide) prescribing information, Boehringer Ingelheim Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=170e98ef-5560-4068-be7d-e649068eb884), label version 2025-11-05; accessed 2026-11-19.) The published reviews describe this as the established mechanism.

COPD is itself a form of obstructive lung disease. The predicted indication therefore sits within the drug's existing use rather than outside it. Asthma, acute exacerbations and COPD all involve airway narrowing that is partly driven by cholinergic tone, which is why anticholinergics are used alone or combined with salbutamol (a beta-agonist).

## Clinical Trial Evidence

The compiled data contains 25 trials for this indication. The most relevant are listed below.

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT02177253](https://clinicaltrials.gov/study/NCT02177253) | Phase 3 | Completed | 1118 | 12-week study comparing ipratropium/salbutamol via Respimat with Combivent aerosol, ipratropium alone and placebo in COPD |
| [NCT01136421](https://clinicaltrials.gov/study/NCT01136421) | Phase 3 | Completed | 124 | Magnesium sulfate vs ipratropium (each with a short-acting beta-agonist) in acute COPD exacerbation |
| [NCT02172469](https://clinicaltrials.gov/study/NCT02172469) | Phase 3 | Completed | 215 | Tiotropium vs Atrovent MDI in COPD, bronchodilator efficacy and safety |
| [NCT00239434](https://clinicaltrials.gov/study/NCT00239434) | Phase 3 | Completed | 200 | Once-daily tiotropium vs Atrovent MDI four times daily in COPD |
| [NCT02172404](https://clinicaltrials.gov/study/NCT02172404) | Phase 3 | Completed | 160 | HandiHaler vs MDI: administration technique and ease of use in COPD (device-focused, not efficacy) |
| [NCT02686086](https://clinicaltrials.gov/study/NCT02686086) | N/A | Completed | 60 | Lung volume and symptom scores after bronchodilator via vibrating mesh vs jet nebuliser in COPD |
| [NCT01415518](https://clinicaltrials.gov/study/NCT01415518) | Phase 4 | Completed | 581 | Symbicort added to Atrovent plus theophylline vs Atrovent plus theophylline in severe COPD |
| [NCT06918418](https://clinicaltrials.gov/study/NCT06918418) | Phase 4 | Completed | 60 | Salbutamol alone vs salbutamol plus ipratropium in children with acute asthma |
| [NCT04446637](https://clinicaltrials.gov/study/NCT04446637) | Phase 3 | Withdrawn | 0 | Ipratropium/levosalbutamol fixed-dose combination in COPD; no participants enrolled |
| [NCT02235428](https://clinicaltrials.gov/study/NCT02235428) | Phase 4 | Terminated | 3 | Ipratropium added to high-dose salbutamol in young children with acute asthma; too small to inform efficacy |

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [35616126](https://pubmed.ncbi.nlm.nih.gov/35616126/) | 2022 | Review (Cochrane) | Cochrane Database Syst Rev | Magnesium sulfate as an adjunct in COPD exacerbations |
| [29578103](https://pubmed.ncbi.nlm.nih.gov/29578103/) | 2018 | RCT | Respir Physiol Neurobiol | Acute bronchodilators did not reduce wasted ventilation during exercise in 20 COPD patients |
| [23170031](https://pubmed.ncbi.nlm.nih.gov/23170031/) | 2012 | Review | Ann Pharmacother | Efficacy and safety of ipratropium used together with tiotropium in COPD |
| [26391969](https://pubmed.ncbi.nlm.nih.gov/26391969/) | 2015 | Review (Cochrane) | Cochrane Database Syst Rev | Tiotropium vs ipratropium in stable COPD (update) |
| [24043433](https://pubmed.ncbi.nlm.nih.gov/24043433/) | 2013 | Review (Cochrane) | Cochrane Database Syst Rev | Tiotropium vs ipratropium in stable COPD |
| [20163324](https://pubmed.ncbi.nlm.nih.gov/20163324/) | 2010 | Review | Expert Opin Drug Metab Toxicol | Mechanism, efficacy and safety of albuterol, ipratropium and their combination in COPD |
| [10565879](https://pubmed.ncbi.nlm.nih.gov/10565879/) | 1999 | Review | Respir Care Clin N Am | Ipratropium as an effective, safe bronchodilator, alone and with albuterol |
| [2977109](https://pubmed.ncbi.nlm.nih.gov/2977109/) | 1988 | Review | Clin Pharm | Pharmacology, efficacy, adverse effects and dosing of ipratropium in obstructive lung disease |
| [25515181](https://pubmed.ncbi.nlm.nih.gov/25515181/) | 2015 | Guideline | Basic Clin Pharmacol Toxicol | Finnish guideline on diagnosis and pharmacotherapy of stable COPD |
| [38457591](https://pubmed.ncbi.nlm.nih.gov/38457591/) | 2024 | Retrospective study | Medicine | Probiotics added to budesonide and ipratropium in 118 COPD patients, assessing lung function and gut microbiota |

## Canada Market Information

The table below lists each DIN with its current status in the DPD. Dosage form and approved-indication text were not available in the records compiled for this report.

<!-- review:begin ca-lic-20261106-ipratropium-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Twelve single-ingredient licences are valid in Canada." Removed: it described the products as single-ingredient or combination products in a way that did not match the Health Canada DPD data (the Health Canada Drug Product Database as of 2026-11-06). Revised 2026-11-24: the number of DINs and any reference to the earlier licence table, which showed only some of the DINs, were removed from the corrected sentence; the Quick Overview and the table under Canada Market Information show the current number and status of DINs. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261106-ipratropium-1 -->

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02126222 | AA-IPRAVENT | IPRATROPIUM BROMIDE | Marketed |
| 02216221 | TEVA-IPRATROPIUM STERINEBS | IPRATROPIUM BROMIDE | Marketed |
| 02231135 | PMS-IPRATROPIUM | IPRATROPIUM BROMIDE | Marketed |
| 02231244 | PMS-IPRATROPIUM | IPRATROPIUM BROMIDE | Marketed |
| 02231245 | PMS-IPRATROPIUM | IPRATROPIUM BROMIDE | Marketed |
| 02239627 | PMS-IPRATROPIUM | IPRATROPIUM BROMIDE | Marketed |
| 02246084 | IPRAVENT | IPRATROPIUM BROMIDE | Marketed |
| 02247686 | ATROVENT HFA | IPRATROPIUM BROMIDE | Marketed |
| 02272695 | TEVA-COMBO STERINEBS | IPRATROPIUM BROMIDE (IPRATROPIUM BROMIDE MONOHYDRATE); SALBUTAMOL (SALBUTAMOL SULFATE) | Marketed |
| 02419106 | COMBIVENT RESPIMAT | IPRATROPIUM BROMIDE (IPRATROPIUM BROMIDE MONOHYDRATE); SALBUTAMOL (SALBUTAMOL SULFATE) | Marketed |
| 02483394 | IPRATROPIUM BROMIDE AND SALBUTAMOL SULPHATE INHALATION SOLUTION | IPRATROPIUM BROMIDE (IPRATROPIUM BROMIDE MONOHYDRATE); SALBUTAMOL (SALBUTAMOL SULFATE) | Marketed |
| 02542587 | JAMP IPRATROPIUM HFA | IPRATROPIUM BROMIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

Other licences include AA-IPRAVENT, IPRAVENT, TEVA-COMBO STERINEBS and an ipratropium/salbutamol inhalation solution. Several of these are combination-type products registered as single entries.

<!-- review:begin ca-lsmpc-20261225-ipratropium-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for AA-IPRAVENT (DIN 02126222), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> AA-IPRAVENT (ipratropium bromide inhalation solution) is indicated for:
> • the treatment of bronchospasm associated with acute exacerbations of chronic obstructive pulmonary disease (COPD), including chronic bronchitis and emphysema.
> • the treatment of bronchospasm associated with acute severe exacerbations of bronchial asthma when used in conjunction with a beta2 adrenergic agonist such as salbutamol.

Source: [AA-IPRAVENT — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00072339.PDF), section 1 INDICATIONS; DIN 02126222; product monograph date 2023-09-05; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-ipratropium-1 -->

<!-- review:begin ca-lsmpcfr-20261225-ipratropium-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for AA-IPRAVENT (DIN 02126222), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> AA-IPRAVENT (solution de bromure d’ipratropium pour inhalation) est indiqué pour les cas suivants :
> • le traitement du bronchospasme associé aux exacerbations aiguës de la maladie pulmonaire obstructive chronique (MPOC), notamment la bronchite chronique et l’emphysème;
> • le traitement du bronchospasme associé aux exacerbations aiguës graves d’asthme bronchique, lorsqu’elle est utilisée en association avec un agoniste des récepteurs β2- adrénergiques (comme le salbutamol).

Source: [AA-IPRAVENT — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00073598.PDF), section 1 INDICATIONS (French product monograph); DIN 02126222; product monograph date 2023-09-05; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-ipratropium-1 -->

## Safety Considerations

- **Disease contraindication signals (knowledge graph, not label text):** The graph links ipratropium to caution in angle-closure glaucoma, benign prostatic hyperplasia and bladder neck obstruction, which fit anticholinergic effects. It also lists cardiovascular conditions (hypertension, long QT syndrome, myocardial ischaemia, coronary artery disease, sudden cardiac arrest, heart conduction disease), diabetes and diabetic ketoacidosis, hyperthyroidism, epilepsy, potassium deficiency and metabolic acidosis. Some of these probably reflect the salbutamol component of combination products. They should be confirmed against the approved labelling.
- **Drug interactions:** 100 interactions were found, all of Moderate level among those shown. Most involve other anticholinergic or antimuscarinic agents (atropine, hyoscyamine, glycopyrronium, scopolamine, dicyclomine, trospium, aclidinium), with additive anticholinergic effects. Others include promethazine, chlorpheniramine, eluxadoline, prucalopride and inhaled insulin.
- **Case reports in the literature:** Severe anaphylaxis after inhaled ipratropium (PMID 8449120) and unilateral mydriasis after inhalation in an infant (PMID 40069469).

Please refer to the package insert for the full warnings and contraindications.

## Conclusion and Next Steps

**Decision: Proceed with Guardrails**

**Rationale:**
Several large, completed Phase 3 trials, including one with 1,118 COPD participants, plus Cochrane reviews support ipratropium as a bronchodilator in obstructive airway disease. Because this overlaps with its approved COPD use, the case is strong but is closer to on-label use than to new repurposing. The evidence level of L1 should be read cautiously: many trials are active-comparator or device studies, and the data contains no placebo-controlled efficacy summary specific to ipratropium alone.

**To proceed, the following is needed:**
- Canadian package insert warnings, contraindications and approved-indication text, which are missing from the compiled data
- Detailed mechanism-of-action data from DrugBank
- A clear definition of the target population within "obstructive lung disease" (COPD vs asthma, adult vs paediatric)
- A review of the anticholinergic and cardiovascular safety signals, especially in patients with glaucoma, prostatic or bladder outlet obstruction, or heart rhythm disorders

## Other Predicted Indications (for reference)

| Rank | Predicted Indication | Evidence Level | Recommendation | Note |
|------|------|------|------|------|
| 2 | Nasal cavity disease | L5 | Research Question | Consistent with the known rhinitis use, but the retrieved studies are indirect or preclinical |
| 3 | Pharyngitis | L5 | Hold | No study tests ipratropium in pharyngitis |
| 4 | Acute laryngopharyngitis | L5 | Hold | Prediction only |
| 5 | Respiratory malformation | L5 | Hold | Evidence is indirect |
| 6 | Papillary conjunctivitis | L5 | Hold | Prediction only |
| 7 | Rienhoff syndrome | L5 | Hold | Prediction only |
| 8 | Tracheal disease | L4 | Hold | Preclinical and mechanistic work only |
| 9 | Anaphylaxis | L4 | Hold | Preclinical only, and one case report of anaphylaxis caused by ipratropium |
| 10 | Food-dependent exercise-induced anaphylaxis | L5 | Hold | Prediction only |

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "single-ingredient"; revised 2026-11-24 to remove the DIN count and the reference to the earlier licence table | Corrected (revised 2026-11-24; earlier version kept in the record) | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-11-19 | "Detailed mechanism-of-action data was not available in the data compiled for this report, but t" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Atrovent Hfa (ipratropium bromide) prescribing information, Boehringer Ingelheim Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=170e98ef-5560-4068-be7d-e649068eb884) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for AA-IPRAVENT added as a quotation | Added a sourced section | [AA-IPRAVENT — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00072339.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for AA-IPRAVENT added as a quotation | Added a sourced section | [AA-IPRAVENT — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00073598.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

