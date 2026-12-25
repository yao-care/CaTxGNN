---
layout: default
title: Simvastatin
parent: Model Prediction Only (L5)
nav_order: 850
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
monitor_inn: "SIMVASTATIN"
predicted_indications: ["brain stem infarction", "cholesterol-ester transfer protein deficiency", "HIV infectious disease", "ABri amyloidosis", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
description: "Simvastatin: predicted new indication Brain stem infarction (evidence level L5). In Canada: at least 20 DINs"
---

# Simvastatin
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

## Simvastatin: Brain stem infarction
{: .text-alpha }

## One-Sentence Summary

Simvastatin is a statin originally used to treat lipid disorders such as hypertriglyceridemia, hyperlipoproteinemia and homozygous familial hypercholesterolemia, as well as atherosclerosis and stroke-related conditions.
The TxGNN model predicts it may be effective for **brain stem infarction**, with **8 clinical trials** and **20 publications** currently supporting this direction.
This is closer to an on-label or closely related indication than a true repurposing, because homozygous familial hypercholesterolemia is already among the original indications.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Brain stem infarction |
| TxGNN Prediction Score | 0.9941 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs on record: at least 19; cancelled: 1) |
| Number of DINs | at least 20 |
| Recommended Decision | Proceed with Guardrails |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for simvastatin: "Simvastatin is a prodrug and is hydrolyzed to its active β-hydroxyacid form, simvastatin acid, after administration. Simvastatin acid and its metabolites are inhibitors of HMG-CoA reductase, the rate-limiting enzyme that converts HMG-CoA to mevalonate, a precursor of cholesterol." ([DailyMed: Zocor (simvastatin) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8f55d5de-5a4f-4a39-8c84-c53976dd6af9), label version 2025-03-28; accessed 2026-11-19.) Based on known pharmacology, simvastatin is an HMG-CoA reductase inhibitor. It lowers hepatic cholesterol synthesis and upregulates LDL receptors, which increases clearance of LDL cholesterol.

Predictions for brain stem infarction, CETP deficiency, ABri amyloidosis and a rare neurodevelopmental disorder rest on model output alone or on very weak evidence, and are on Hold. The HIV prediction is a safety-constrained research question, not an efficacy signal.

---

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00552097](https://clinicaltrials.gov/study/NCT00552097) | Phase 3 | Completed | 720 | ENHANCE: ezetimibe plus high-dose simvastatin vs simvastatin alone on carotid atherosclerosis progression in heterozygous FH |
| [NCT00129402](https://clinicaltrials.gov/study/NCT00129402) | Phase 3 | Completed | 248 | Ezetimibe coadministered with simvastatin in adolescents with heterozygous FH (randomized, double-blind) |
| [NCT01709500](https://clinicaltrials.gov/study/NCT01709500) | Phase 3 | Completed | 249 | Alirocumab vs placebo in heterozygous FH on background lipid-modifying therapy (simvastatin role indirect) |
| [NCT00654446](https://clinicaltrials.gov/study/NCT00654446) | Phase 3 | Completed | 442 | Renal effects of rosuvastatin vs simvastatin in dyslipidaemia, including heterozygous FH (open-label) |
| [NCT03884452](https://clinicaltrials.gov/study/NCT03884452) | Phase 3 | Completed | 50 | Ezetimibe 10 mg added to atorvastatin or simvastatin in homozygous FH |
| [NCT03885921](https://clinicaltrials.gov/study/NCT03885921) | Phase 3 | Completed | 44 | 24-month open-label safety extension of ezetimibe with atorvastatin or simvastatin in homozygous FH |
| [NCT03510884](https://clinicaltrials.gov/study/NCT03510884) | Phase 3 | Completed | 153 | Alirocumab in children and adolescents with heterozygous FH on statin background |
| [NCT03510715](https://clinicaltrials.gov/study/NCT03510715) | Phase 3 | Completed | 18 | Open-label alirocumab in children with homozygous FH (simvastatin as background only) |
| [NCT01890967](https://clinicaltrials.gov/study/NCT01890967) | Phase 2 | Completed | 527 | Dose-ranging study of LY3015014 in primary hypercholesterolemia on stable statin therapy (indirect) |

Note: Most trials test simvastatin in combination (mainly with ezetimibe) or as background therapy, so the simvastatin-specific contribution is only clearly shown in the ENHANCE and adolescent ezetimibe/simvastatin studies.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [18376000](https://pubmed.ncbi.nlm.nih.gov/18376000/) | 2008 | Trial (ENHANCE) | N Engl J Med | Simvastatin with or without ezetimibe in familial hypercholesterolemia, measuring atherosclerosis progression |
| [31696945](https://pubmed.ncbi.nlm.nih.gov/31696945/) | 2019 | Cochrane systematic review | Cochrane Database Syst Rev | Statins for children with familial hypercholesterolemia |
| [28685504](https://pubmed.ncbi.nlm.nih.gov/28685504/) | 2017 | Cochrane systematic review | Cochrane Database Syst Rev | Earlier update of statins in children with FH |
| [18940534](https://pubmed.ncbi.nlm.nih.gov/18940534/) | 2008 | Clinical study | J Am Coll Cardiol | Efficacy and safety of ezetimibe plus simvastatin in adolescents with heterozygous FH |
| [12908847](https://pubmed.ncbi.nlm.nih.gov/12908847/) | 2003 | Review | Drug Saf | Benefits and risks of simvastatin in familial hypercholesterolaemia |
| [15794711](https://pubmed.ncbi.nlm.nih.gov/15794711/) | 2005 | Review | Expert Opin Drug Saf | Long-term safety and tolerability of simvastatin in FH |
| [11383320](https://pubmed.ncbi.nlm.nih.gov/11383320/) | 2001 | Comparative study | Nutr Metab Cardiovasc Dis | Atorvastatin vs simvastatin in heterozygous FH for reaching LDL-C goals |
| [2679083](https://pubmed.ncbi.nlm.nih.gov/2679083/) | 1989 | Clinical study | Am J Med | Simvastatin 20 to 40 mg reduced LDL-C by about 38% to 42% in FH |
| [41824590](https://pubmed.ncbi.nlm.nih.gov/41824590/) | 2026 | Guideline | J Am Coll Cardiol | 2026 ACC/AHA multisociety dyslipidemia management guideline |
| [28437620](https://pubmed.ncbi.nlm.nih.gov/28437620/) | 2017 | Guideline | Endocr Pract | AACE/ACE guidelines for dyslipidemia and cardiovascular disease prevention |

---

## Canada Market Information

Simvastatin is marketed in Canada. Dosage form and approved-indication text were not available for these licences.

<!-- review:begin ca-lic-20261105-simvastatin-1 -->

> **Review correction (2026-11-05)**: Originally stated: "Simvastatin is marketed in Canada with 20 valid single-ingredient licences and no cancelled licences. Dosage form and approved-indication text were not available for these licences." Removed: the number or status of DINs stated here did not match the Health Canada DPD data (the Health Canada Drug Product Database as of 2026-11-05). Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261105-simvastatin-1 -->

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02247015 | APO-SIMVASTATIN | SIMVASTATIN | Marketed |
| 02247221 | PRO-SIMVASTATIN | SIMVASTATIN | Marketed |
| 02250187 | TEVA-SIMVASTATIN | SIMVASTATIN | Marketed |
| 02284758 | SIMVASTATIN | SIMVASTATIN | Marketed |
| 02284766 | SIMVASTATIN | SIMVASTATIN | Marketed |
| 02329174 | TARO-SIMVASTATIN | SIMVASTATIN | Marketed |
| 02329182 | TARO-SIMVASTATIN | SIMVASTATIN | Marketed |
| 02372967 | MINT-SIMVASTATIN | SIMVASTATIN | Marketed |
| 02375605 | JAMP-SIMVASTATIN | SIMVASTATIN | Marketed |
| 02386305 | SIMVASTATIN | SIMVASTATIN | Marketed |
| 02386313 | SIMVASTATIN | SIMVASTATIN | Marketed |
| 02405148 | AURO-SIMVASTATIN | SIMVASTATIN | Marketed |
| 02469979 | PHARMA-SIMVASTATIN | SIMVASTATIN | Marketed |
| 02469987 | PHARMA-SIMVASTATIN | SIMVASTATIN | Marketed |
| 02470004 | PHARMA-SIMVASTATIN | SIMVASTATIN | Marketed |
| 02470012 | PHARMA-SIMVASTATIN | SIMVASTATIN | Marketed |
| 02549638 | PMSC-SIMVASTATIN | SIMVASTATIN | Marketed |
| 02549654 | PMSC-SIMVASTATIN | SIMVASTATIN | Marketed |
| 02549670 | PMSC-SIMVASTATIN | SIMVASTATIN | Marketed |
| 02375044 | MAR-SIMVASTATIN | SIMVASTATIN | Cancelled post market |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

The data contain only part of the DINs for this ingredient; the list may be incomplete.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-simvastatin-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for APO-SIMVASTATIN (DIN 02247015), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> APO-SIMVASTATIN (simvastatin tablets) is indicated in adults as an adjunct to diet for:
> • Reduction of risk of total mortality, myocardial infarction and ischemic stroke in patients with high risk of coronary events (because of existing Coronary Heart Disease (CHD), occlusive arterial disease, or diabetic over the age of 40) regardless of their lipid status.
> • Slowing progression of coronary atherosclerosis, including reducing the development of new lesions and new total occlusions in hypercholesterolemic patients with CHD.
> • Reduction of elevated total cholesterol (total-C) and Low-Density Lipoprotein- cholesterol (LDL-C), apolipoprotein B (apo B), and triglycerides (TG) levels in patients with primary hypercholesterolemia (Type IIa)† or combined (mixed) hyperlipidemia (Type IIb)†

Source: [APO-SIMVASTATIN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00074901.PDF), section 1 INDICATIONS; DIN 02247015; product monograph date 2024-02-20; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-simvastatin-1 -->

<!-- review:begin ca-lsmpcfr-20261225-simvastatin-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for APO-SIMVASTATIN (DIN 02247015), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> APO-SIMVASTATIN (comprimés de simvastatine) est indiqué chez les adultes comme traitement d’appoint à un régime alimentaire pour :
> • Réduire le risque de mortalité générale, d’infarctus du myocarde et d’accident vasculaire ischémique cérébral chez les patients présentant un risque élevé d’événements coronariens (en raison d’une maladie coronarienne, d’une maladie artérielle occlusive, ou d’un diabète après l’âge de 40 ans), quels que soient leurs taux lipidiques;
> • Ralentir la progression de l’athérosclérose coronarienne et réduire le nombre de nouvelles lésions et de nouvelles occlusions complètes chez les patients hypercholestérolémiques qui sont atteints de maladie coronarienne;
> • Abaisser les taux élevés de cholestérol total, de cholestérol lié aux lipoprotéines de basse densité (LDL-cholestérol), d’apolipoprotéine B et de triglycérides chez les patients atteints d’hypercholestérolémie primitive (type IIa)† ou d’hyperlipidémie mixte (type IIb) †.

Source: [APO-SIMVASTATIN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00075064.PDF), section 1 INDICATIONS (French product monograph); DIN 02247015; product monograph date 2024-02-20; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-simvastatin-1 -->

## Safety Considerations

- **Contraindication signals (knowledge graph, not label text)**: Pancreatitis, liver disease, gallbladder disease, thrombocytopenia, hyperglycemia, peptic ulcer disease, myopathy and other muscle diseases, rhabdomyolysis, diabetes mellitus, diabetic ketoacidosis, hypotensive disorder, gout, substance abuse/dependence, blood coagulation disease, acute coronary syndrome, coronary artery disease, myocardial infarction, hemoglobinopathy, and hypophosphatemia. These should be checked against the Canadian product monograph.
- **Drug Interactions**: 100 interactions are recorded. Major-level examples include **amiodarone**, **amlodipine** and **fenofibrate**. Moderate-level examples include nifedipine, paclitaxel, zidovudine, omeprazole, aprepitant, apalutamide and ethanol. Strong CYP3A4 inhibitors, such as HIV protease inhibitors and cobicistat-boosted regimens, markedly raise simvastatin exposure and myopathy risk. The literature describes simvastatin-associated myopathy and rhabdomyolysis in HIV patients.
- **Dose-dependent myopathy**: The risk rises at high doses (the ENHANCE trial used high-dose simvastatin), and pediatric dosing needs particular care.

Please refer to the package insert for warnings and contraindications, because label-based safety data was not available for this report.

---

## Conclusion and Next Steps

**Decision: Proceed with Guardrails**

**Rationale:**
Multiple completed Phase 3 trials, Cochrane reviews and current guidelines support statin-based therapy, including simvastatin, in familial hypercholesterolemia. The indication largely overlaps the existing homozygous FH indication. Safety is the main constraint: the dose-dependent myopathy risk and the large number of drug interactions.

**To proceed, the following is needed:**
- Health Canada product monograph warnings and contraindications (a blocking gap for safety screening)
- Approved indication text and dosage forms for the Canadian licences
- Mechanism of action data from DrugBank
- Clarification of heterozygous vs homozygous disease, pediatric dosing, and the place of combination therapy (ezetimibe, PCSK9 inhibitors) when LDL-C targets are not met
- A DDI management plan, especially for CYP3A4 inhibitors, amiodarone, amlodipine and fibrates

**Other predicted indications:** Hold brain stem infarction, CETP deficiency, CYP7A1 deficiency, ABri amyloidosis and the rare neurodevelopmental disorder, because they rest on model prediction or non-simvastatin evidence. Treat HIV-associated dyslipidemia as a safety-constrained research question, with pitavastatin or pravastatin generally preferred alongside interacting antiretrovirals.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "with 20 valid single-ingredient licences and no cancelled licences" | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Zocor (simvastatin) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8f55d5de-5a4f-4a39-8c84-c53976dd6af9) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for APO-SIMVASTATIN added as a quotation | Added a sourced section | [APO-SIMVASTATIN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00074901.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for APO-SIMVASTATIN added as a quotation | Added a sourced section | [APO-SIMVASTATIN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00075064.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

