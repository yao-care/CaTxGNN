---
layout: default
title: Formoterol
parent: Model Prediction Only (L5)
nav_order: 410
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-25
monitor_inn: "Formoterol"
predicted_indications: ["respiratory malformation", "Rienhoff syndrome"]
description: "Formoterol: predicted new indication Respiratory malformation (evidence level L5). In Canada: 9 DINs (9 marketed)"
---

# Formoterol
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

## Formoterol: Respiratory malformation
{: .text-alpha }

## One-Sentence Summary

Formoterol is a long-acting beta2-adrenergic agonist that relaxes bronchial smooth muscle and is marketed in Canada.
The TxGNN model predicts it may be relevant to **respiratory malformation**, but **no clinical trials** and **no publications that directly study this condition** support the prediction, so it rests on the model score alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Respiratory malformation |
| TxGNN Prediction Score | 0.9992 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 9 of 9) |
| Number of DINs | 9 (marketed: 9) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for formoterol: "Formoterol fumarate is a long-acting, beta 2 -adrenergic receptor agonist (beta 2 -agonist). Inhaled formoterol fumarate acts locally in the lung as a bronchodilator. In vitro studies have shown that formoterol has more than 200-fold greater agonist activity at beta 2 -receptors than at beta 1 -receptors." ([DailyMed: Formoterol Fumarate Inhalation Solution (formoterol fumarate dihydrate) prescribing information, Ritedose Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2d9bf685-8886-4865-834b-2748af124b79), label version 2025-12-10; accessed 2026-11-19.) Formoterol is generally known as a long-acting beta2-adrenergic agonist, which relaxes bronchial smooth muscle and widens the airways.

That mechanism is symptomatic. It offers no plausible route for correcting structural congenital malformations of the respiratory tract. The high score of 0.9992 most likely reflects the model linking the drug to the broader category of respiratory disease rather than a real biological connection to this condition.

The publications retrieved for this prediction cover asthma, COPD, Down syndrome cognition and long COVID sequelae. None addresses respiratory malformation, so the literature match appears to be driven by keywords.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

None of the publications below studies respiratory malformation directly. They are listed to show what was retrieved.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [40840693](https://pubmed.ncbi.nlm.nih.gov/40840693/) | 2026 | Systematic review / meta-analysis | J Am Pharm Assoc | Compares budesonide/glycopyrrolate/formoterol with glycopyrrolate/formoterol for COPD safety and efficacy |
| [35115339](https://pubmed.ncbi.nlm.nih.gov/35115339/) | 2022 | RCT | Eur Respir J | Repeated-dose budesonide/formoterol vs salbutamol in adult asthma: bronchodilator, systemic and cardiovascular effects |
| [22541245](https://pubmed.ncbi.nlm.nih.gov/22541245/) | 2012 | RCT | J Allergy Clin Immunol | Long-term safety of budesonide/formoterol pMDI in African American patients with asthma |
| [14738234](https://pubmed.ncbi.nlm.nih.gov/14738234/) | 2004 | RCT | Eur Respir J | Formoterol protects against platelet-activating factor-induced effects in asthma |
| [20528601](https://pubmed.ncbi.nlm.nih.gov/20528601/) | 2010 | Review | J Asthma | Review of budesonide/formoterol pMDI in persistent asthma |
| [24842803](https://pubmed.ncbi.nlm.nih.gov/24842803/) | 2014 | Review | Prog Neuropsychopharmacol Biol Psychiatry | Neurotransmitter-based strategies for cognitive dysfunction in Down syndrome |
| [35034195](https://pubmed.ncbi.nlm.nih.gov/35034195/) | 2022 | Cohort | Eur J Appl Physiol | Compensatory responses to increased mechanical loading in COPD during sleep |
| [37691104](https://pubmed.ncbi.nlm.nih.gov/37691104/) | 2023 | Case report | J Med Case Rep | Small airway disease in a long COVID patient followed for three years |
| [41686546](https://pubmed.ncbi.nlm.nih.gov/41686546/) | 2026 | Case report | Medicine | Schizophyllum commune-associated allergic bronchopulmonary mycosis after lung cancer surgery |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02237224 | OXEZE TURBUHALER | FORMOTEROL FUMARATE DIHYDRATE | Marketed |
| 02237225 | OXEZE TURBUHALER | FORMOTEROL FUMARATE DIHYDRATE | Marketed |
| 02245385 | SYMBICORT 100 TURBUHALER | BUDESONIDE; FORMOTEROL FUMARATE DIHYDRATE | Marketed |
| 02245386 | SYMBICORT 200 TURBUHALER | BUDESONIDE; FORMOTEROL FUMARATE DIHYDRATE | Marketed |
| 02361752 | ZENHALE | FORMOTEROL FUMARATE DIHYDRATE; MOMETASONE FUROATE | Marketed |
| 02361760 | ZENHALE | FORMOTEROL FUMARATE DIHYDRATE; MOMETASONE FUROATE | Marketed |
| 02439530 | DUAKLIR GENUAIR | ACLIDINIUM BROMIDE; FORMOTEROL FUMARATE DIHYDRATE | Marketed |
| 02518058 | BREZTRI AEROSPHERE | BUDESONIDE; FORMOTEROL FUMARATE DIHYDRATE; GLYCOPYRRONIUM (GLYCOPYRRONIUM BROMIDE) | Marketed |
| 02557592 | TRIMBOW | BECLOMETHASONE DIPROPIONATE; FORMOTEROL FUMARATE DIHYDRATE; GLYCOPYRRONIUM (GLYCOPYRRONIUM BROMIDE) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The table above lists each DIN with its current status in the DPD.

<!-- review:begin ca-lic-20261201s-formoterol-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All 9 licences on record are valid." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-formoterol-1 -->

---

<!-- review:begin ca-lsmpc-20261225-formoterol-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for OXEZE TURBUHALER (DIN 02237224), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Asthma:
> OXEZE TURBUHALER (formoterol fumarate dihydrate) is indicated for the treatment of asthma only as add-on therapy to an inhaled corticosteroid, a long-term asthma control medication, in patients 6 years of age and older with reversible obstructive airways disease, including patients with symptoms of nocturnal asthma.

Source: [OXEZE TURBUHALER — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00044980.PDF), section 1 INDICATIONS; DIN 02237224; product monograph date 2018-04-23; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-formoterol-1 -->

<!-- review:begin ca-lsmpcfr-20261225-formoterol-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for OXEZE TURBUHALER (DIN 02237224), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Asthme
> OXEZE TURBUHALER (fumarate de formotérol dihydraté) est indiqué uniquement comme traitement d’appoint à un traitement par corticostéroïde en inhalation, agent de maîtrise de l’asthme à long terme, chez les patients de 6 ans et plus atteints d’une maladie pulmonaire obstructive réversible, y compris les patients présentant des symptômes d'asthme nocturne.

Source: [OXEZE TURBUHALER — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00045301.PDF), section 1 INDICATIONS (French product monograph); DIN 02237224; product monograph date 2018-04-23; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-formoterol-1 -->

## Safety Considerations

- **Drug Interactions**: 100 interactions were found in the interaction screening. Moderate-level examples include acarbose, famotidine, clarithromycin, cisapride, dolasetron, ephedrine, and several diabetes drugs (alogliptin, canagliflozin, dapagliflozin, empagliflozin, chlorpropamide, albiglutide, dulaglutide). Minor-level examples include the corticosteroids budesonide, beclomethasone, betamethasone and dexamethasone.

Please refer to the package insert for warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a model score. There are no clinical trials, no publications on respiratory malformation, and no plausible mechanism by which a bronchodilator would correct a structural congenital defect.

**To proceed, the following is needed:**
- Mechanism-of-action data for formoterol
- Package insert warnings and contraindications from Health Canada
- Any direct preclinical or clinical evidence in respiratory malformation
- A clear biological rationale linking beta2-adrenergic agonism to this condition

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Formoterol Fumarate Inhalation Solution (formoterol fumarate dihydrate) prescribing information, Ritedose Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2d9bf685-8886-4865-834b-2748af124b79) |
| 2026-12-01 | „All 9 licences on record are valid.“ → „The table above lists each DIN with its current status in the DPD.“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for OXEZE TURBUHALER added as a quotation | Added a sourced section | [OXEZE TURBUHALER — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00044980.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for OXEZE TURBUHALER added as a quotation | Added a sourced section | [OXEZE TURBUHALER — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00045301.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

