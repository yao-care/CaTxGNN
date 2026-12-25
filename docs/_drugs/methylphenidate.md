---
layout: default
title: Methylphenidate
parent: Model Prediction Only (L5)
nav_order: 605
drugbank_id: DB00422
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
description: "Methylphenidate: predicted new indication Specific developmental disorder (evidence level L5). Approved use: Attention deficit hyperactivity disorder (ADHD), narcolepsy"
monitor_inn: "Methylphenidate"
predicted_indications: ["faciodigitogenital syndrome", "chondromyxoid fibroma", "specific developmental disorder", "dysthymic disorder"]
---

# Methylphenidate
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

## Methylphenidate: From ADHD to Specific Developmental Disorder
{: .text-alpha }

## One-Sentence Summary

Methylphenidate is a central nervous system stimulant, originally used to treat attention deficit hyperactivity disorder (ADHD) and narcolepsy.
The TxGNN model's top-ranked prediction is faciodigitogenital syndrome (score 1.0000), but this has no supporting studies. The best-supported candidate in the data compiled for this report is **specific developmental disorder**, with **0 clinical trials** and **18 publications**, mostly about ADHD itself.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Attention deficit hyperactivity disorder (ADHD), narcolepsy |
| Predicted New Indication | Specific developmental disorder (rank 3; best-supported of the four candidates. The top-ranked candidate, faciodigitogenital syndrome, has no evidence.) |
| TxGNN Prediction Score | 0.9999 for specific developmental disorder (1.0000 for the top-ranked faciodigitogenital syndrome) |
| Evidence Level | L5 (preclinical/mechanistic studies and indirect literature; no trials) |
| Canada Market Status | Marketed (marketed DINs on record: at least 20) |
| Number of DINs | at least 20 |
| Recommended Decision | Hold |

**All four candidates in the data:**

| Rank | Predicted Indication | TxGNN Score | Evidence Level | Recommendation |
|------|------|------|------|------|
| 1 | Faciodigitogenital syndrome | 1.0000 | L5 | Hold |
| 2 | Chondromyxoid fibroma | 0.9999 | L5 | Hold |
| 3 | Specific developmental disorder | 0.9999 | L5 | Research Question |
| 4 | Dysthymic disorder | 0.9911 | L5 | Research Question |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for methylphenidate: "Methylphenidate hydrochloride is a central nervous system (CNS) stimulant. The mode of therapeutic action of METADATE CD in the treatment of ADHD in pediatric patients 6 years of age and older is not known. Methylphenidate blocks the reuptake of norepinephrine and dopamine into the presynaptic neuron and increases the release of these monoamines into the extraneuronal space." ([DailyMed: Metadate Cd (methylphenidate hydrochloride) prescribing information, Lannett Company, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=29f06562-6b6a-4ca6-b62e-d08a45fb3dd4), label version 2026-10-21; accessed 2026-11-19.) Based on general pharmacological knowledge, methylphenidate blocks the dopamine and norepinephrine transporters (DAT/NET), increasing these neurotransmitters in the brain. A longitudinal PET study in adults with ADHD (PMID 41128391) supports this effect on transporter binding.

**Specific developmental disorder:** This category is closely related to ADHD, which is already an approved use. The retrieved papers are almost entirely about ADHD, so the prediction may largely reflect a relabeling of the existing indication rather than true repurposing. No evidence was found for other specific developmental conditions, such as learning disabilities or developmental coordination disorder.

**Dysthymic disorder:** Dopamine and noradrenaline dysfunction is implicated in low energy and loss of pleasure, so stimulant augmentation is plausible. The available evidence only covers ADHD with accompanying mild depressive symptoms, which is indirect.

**Faciodigitogenital syndrome and chondromyxoid fibroma:** No mechanistic link to methylphenidate is evident. Despite very high scores, these are likely TxGNN model (deep learning) artifacts and should not be treated as evidence.

---

## Clinical Trial Evidence

Currently no related clinical trials registered for any of the four predicted indications.

---

## Literature Evidence

Of 18 publications retrieved for specific developmental disorder, 10 are shown here. Most concern ADHD, not other developmental disorders.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [40527386](https://pubmed.ncbi.nlm.nih.gov/40527386/) | 2025 | Cohort | Prog Neuropsychopharmacol Biol Psychiatry | Longitudinal MRI in 89 youths with ADHD and 91 controls; examines how cumulative methylphenidate exposure relates to brain structure and symptom improvement by age |
| [41128391](https://pubmed.ncbi.nlm.nih.gov/41128391/) | 2026 | Cohort | Psychiatry Clin Neurosci | Dual-tracer PET study of extended-release methylphenidate effects on dopamine and norepinephrine transporters in adults with ADHD |
| [42819375](https://pubmed.ncbi.nlm.nih.gov/42819375/) | 2026 | Cohort | Front Pediatr | Age-stratified FAERS pharmacovigilance analysis of ADHD medications in children (2014–2024) |
| [41655471](https://pubmed.ncbi.nlm.nih.gov/41655471/) | 2026 | Cohort | Psychiatry Res | Meta-analysis of whether polygenic scores predict ADHD treatment response |
| [41057091](https://pubmed.ncbi.nlm.nih.gov/41057091/) | 2025 | Preclinical | Prog Neuropsychopharmacol Biol Psychiatry | Guanfacine improved ADHD-like symptoms in a manganese-exposure model; methylphenidate previously shown effective in this model |
| [19627998](https://pubmed.ncbi.nlm.nih.gov/19627998/) | 2009 | Review | Neuropharmacology | Neurobiology of ADHD, including frontal lobe, caudate and cerebellar differences |
| [22923783](https://pubmed.ncbi.nlm.nih.gov/22923783/) | 2015 | Review | J Atten Disord | Methylphenidate efficacy, safety and dosing in adult versus juvenile brain |
| [22449217](https://pubmed.ncbi.nlm.nih.gov/22449217/) | 2012 | Review | Expert Rev Neurother | Psychostimulants for ADHD-like symptoms in autism spectrum disorders (11 studies reviewed) |
| [18309764](https://pubmed.ncbi.nlm.nih.gov/18309764/) | 2007 | Review | Nutr Health | Compares drug and nutritional approaches to ADHD; notes side effects of stimulants |
| [11563573](https://pubmed.ncbi.nlm.nih.gov/11563573/) | 2001 | Review | Am Fam Physician | Evaluation and treatment of ADHD in school-age children |

**Dysthymic disorder (3 publications):**

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [24045603](https://pubmed.ncbi.nlm.nih.gov/24045603/) | 2013 | Cohort | Clin Neuropharmacol | Methylphenidate's effect on ADHD and mood symptoms in youths with comorbid subsyndromal depression |
| [14609500](https://pubmed.ncbi.nlm.nih.gov/14609500/) | 2003 | Observational | Curr Psychiatry Rep | Antidepressants, amphetamine and methylphenidate may reverse negative interpersonal bias in depression and dysphoria |
| [1351794](https://pubmed.ncbi.nlm.nih.gov/1351794/) | 1992 | Review | Clin Ther | Overview of adult ADHD |

---

## Canada Market Information

The DINs in the table below are single-ingredient products; the table shows the current status of each in the DPD. Dosage form and approved indication text are not available in the data compiled for this report.

<!-- review:begin ca-lic-20261201s-methylphenidate-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Methylphenidate has 20 valid single-ingredient licences in Canada and none cancelled." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-methylphenidate-1 -->

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02234749 | PMS-METHYLPHENIDATE | METHYLPHENIDATE HYDROCHLORIDE | Marketed |
| 02247733 | CONCERTA | METHYLPHENIDATE HYDROCHLORIDE | Marketed |
| 02247734 | CONCERTA | METHYLPHENIDATE HYDROCHLORIDE | Marketed |
| 02249332 | APO-METHYLPHENIDATE | METHYLPHENIDATE HYDROCHLORIDE | Marketed |
| 02273950 | APO-METHYLPHENIDATE | METHYLPHENIDATE HYDROCHLORIDE | Marketed |
| 02277131 | BIPHENTIN | METHYLPHENIDATE HYDROCHLORIDE | Marketed |
| 02277182 | BIPHENTIN | METHYLPHENIDATE HYDROCHLORIDE | Marketed |
| 02441942 | ACT METHYLPHENIDATE ER | METHYLPHENIDATE HYDROCHLORIDE | Marketed |
| 02441950 | ACT METHYLPHENIDATE ER | METHYLPHENIDATE HYDROCHLORIDE | Marketed |
| 02452731 | APO-METHYLPHENIDATE ER | METHYLPHENIDATE HYDROCHLORIDE | Marketed |
| 02470314 | FOQUEST | METHYLPHENIDATE HYDROCHLORIDE | Marketed |
| 02470322 | FOQUEST | METHYLPHENIDATE HYDROCHLORIDE | Marketed |
| 02470330 | FOQUEST | METHYLPHENIDATE HYDROCHLORIDE | Marketed |
| 02536943 | PMS-METHYLPHENIDATE CR | METHYLPHENIDATE HYDROCHLORIDE | Marketed |
| 02536951 | PMS-METHYLPHENIDATE CR | METHYLPHENIDATE HYDROCHLORIDE | Marketed |
| 02536978 | PMS-METHYLPHENIDATE CR | METHYLPHENIDATE HYDROCHLORIDE | Marketed |
| 02537001 | PMS-METHYLPHENIDATE CR | METHYLPHENIDATE HYDROCHLORIDE | Marketed |
| 02537028 | PMS-METHYLPHENIDATE CR | METHYLPHENIDATE HYDROCHLORIDE | Marketed |
| 02553023 | JORNAY PM | METHYLPHENIDATE HYDROCHLORIDE | Marketed |
| 02553066 | JORNAY PM | METHYLPHENIDATE HYDROCHLORIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

The data contain only part of the DINs for this ingredient; the list may be incomplete.

<!-- licenses:end -->

Other products include PMS-Methylphenidate CR, ACT Methylphenidate ER and Apo-Methylphenidate.

---

<!-- review:begin ca-lsmpc-20261225-methylphenidate-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for PMS-METHYLPHENIDATE (DIN 02234749), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> pms-METHYLPHENIDATE is indicated for the treatment of:
>  Attention Deficit Hyperactivity Disorder (ADHD)

Source: [PMS-METHYLPHENIDATE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00068339.PDF), section 1 INDICATIONS; DIN 02234749; product monograph date 2022-10-17; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-methylphenidate-1 -->

<!-- review:begin ca-lsmpcfr-20261225-methylphenidate-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for CONCERTA (DIN 02247733), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> CONCERTA® (chlorhydrate de méthylphénidate) est indiqué pour :
>  le traitement du trouble déficitaire de l’attention avec hyperactivité (TDAH).

Source: [CONCERTA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085437.PDF), section 1 INDICATIONS (French product monograph); DIN 02247733; product monograph date 2026-06-11; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-methylphenidate-1 -->

## Safety Considerations

**Contraindication-related conditions (from the knowledge graph, not label text):**
- Cardiovascular: hypertension, coronary artery disease, myocardial infarction, stroke and cerebrovascular disorders, sudden cardiac arrest, heart conduction disease
- Psychiatric: bipolar disorder, major affective disorder, psychotic disorders, schizophreniform and schizoaffective disorders, substance abuse/dependence, anorexia nervosa
- Neurological: epilepsy
- Blood disorders: thrombocytopenia, leukopenia, anemia, hemoglobinopathy
- Other: glaucoma, hyperthyroidism, Graves disease, thyrotoxicosis

**Drug Interactions** (100 interactions in total; the first 20 returned are summarised):
- **Major:** Bupropion
- **Moderate:** Isometheptene, ephedrine, epinephrine, polyethylene glycol with electrolytes, picosulfuric acid, sodium sulfate
- **Unknown severity:** doxycycline, clotrimazole, metformin, pantoprazole, omeprazole, morphine, sucralfate, rosiglitazone, vancomycin, lactulose, triamcinolone, prednisone, simvastatin

Please refer to the package insert for official warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
- No clinical trials exist for any predicted indication. The two highest-scoring predictions (faciodigitogenital syndrome, chondromyxoid fibroma) have no supporting evidence or plausible mechanism, and their scores should not be treated as evidence.
- The evidence for specific developmental disorder mostly concerns ADHD, which is already an approved use, so it does not show genuinely new repurposing value. Dysthymic disorder is mechanistically plausible but supported only by indirect data. Both remain research questions rather than candidates ready for development.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Mechanism-of-action data, to allow a proper mechanistic analysis
- Clarification of which conditions fall under "specific developmental disorder" and whether they differ from the approved ADHD indication
- For dysthymic disorder: controlled trial evidence in patients with dysthymia who do not have ADHD
- A cardiovascular, psychiatric and substance-abuse risk assessment given the contraindication-related conditions and the major interaction with bupropion

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Metadate Cd (methylphenidate hydrochloride) prescribing information, Lannett Company, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=29f06562-6b6a-4ca6-b62e-d08a45fb3dd4) |
| 2026-12-01 | „Methylphenidate has 20 valid single-ingredient licences in Canada and none cancelled.“ → „The DINs in the table below are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for PMS-METHYLPHENIDATE added as a quotation | Added a sourced section | [PMS-METHYLPHENIDATE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00068339.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for CONCERTA added as a quotation | Added a sourced section | [CONCERTA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085437.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

