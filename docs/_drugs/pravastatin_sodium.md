---
layout: default
title: Pravastatin Sodium
parent: Model Prediction Only (L5)
nav_order: 907
evidence_level: L5
indication_count: 6
drugbank_id: DB00175
monitor_inn: "Pravastatin"
predicted_indications: ["HIV infectious disease", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "hypoalphalipoproteinemia", "cholesterol-ester transfer protein deficiency"]
last_modified_at: 2026-12-22
description: "Pravastatin Sodium: predicted new indication HIV infectious disease (evidence level L5). In Canada: at least 20 DINs"
---

# Pravastatin Sodium
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **6** 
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

## Pravastatin Sodium: HIV infectious disease
{: .text-alpha }

## One-Sentence Summary

Pravastatin sodium is a statin (an HMG-CoA reductase inhibitor) that is marketed in Canada.
The TxGNN model predicts it may be relevant to **HIV infectious disease**, with a score of 0.9974.
The data compiled for this report include **13 clinical trials** and **20 publications**, but they mostly examine cholesterol and cardiovascular management in people with HIV. None tests pravastatin as a treatment for HIV infection itself.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | HIV infectious disease |
| TxGNN Prediction Score | 0.9974 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs on record: at least 20) |
| Number of DINs | at least 20 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for pravastatin sodium: "Pravastatin is a reversible inhibitor of HMG-CoA reductase, the rate-limiting enzyme that converts HMG-CoA to mevalonate, a precursor of cholesterol." ([DailyMed: pravastatin sodium prescribing information, Glenmark Pharmaceuticals Inc., USA](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6ca01de3-a0f9-4cfb-b36a-723c7c42e2a4), label version 2026-12-03; accessed 2026-12-21.) Pravastatin belongs to the statin class, which lowers LDL cholesterol by inhibiting HMG-CoA reductase.

The listed studies concern dyslipidemia, cardiovascular risk and drug interactions in people with HIV. These problems often arise from HIV itself or from antiretroviral therapy, especially protease inhibitors. They do not show that pravastatin treats HIV infection. An antiviral effect through depletion of cellular cholesterol is a hypothesis that the supplied data do not support.

The model score is therefore best read as a signal to investigate, not as evidence of efficacy against HIV. Because no cited study directly tests pravastatin against HIV infection itself, the evidence level is capped at L5.

---

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00006412](https://clinicaltrials.gov/study/NCT00006412) | Phase 3 | Completed | 630 | Fenofibrate vs pravastatin for lipid abnormalities in HIV-infected patients; compares safety and effectiveness |
| [NCT00227500](https://clinicaltrials.gov/study/NCT00227500) | Phase 4 | Completed | 40 | Randomised, double-blind, placebo-controlled pravastatin for hyperlipidaemia in HIV patients on protease inhibitors |
| [NCT00221754](https://clinicaltrials.gov/study/NCT00221754) | Phase 2 | Completed | 21 | Randomised, double-blind pravastatin in hypercholesterolaemic HIV patients on protease inhibitors |
| [NCT00117494](https://clinicaltrials.gov/study/NCT00117494) | Phase 4 | Completed | 86 | Rosuvastatin vs pravastatin for efficacy and safety in dyslipidaemic HIV patients on antiretrovirals (ANRS 126) |
| [NCT00843661](https://clinicaltrials.gov/study/NCT00843661) | Phase 4 | Unknown | 60 | Ezetimibe plus fenofibrate vs pravastatin 40 mg monotherapy in HIV patients on protease inhibitors |
| [NCT00982189](https://clinicaltrials.gov/study/NCT00982189) | N/A | Completed | 37 | Polypill pilot to reduce cardiovascular risk in people with HIV; the role of pravastatin cannot be isolated |
| [NCT02841774](https://clinicaltrials.gov/study/NCT02841774) | Phase 2 | Completed | 10 | Pravastatin 40 mg vs high-dose rosuvastatin in HIV patients with coronary heart disease |
| [NCT00630734](https://clinicaltrials.gov/study/NCT00630734) | Phase 4 | Completed | 32 | Genetic (SLCO1B1) predictors of the darunavir/ritonavir–pravastatin interaction |
| [NCT00000941](https://clinicaltrials.gov/study/NCT00000941) | Phase 1 | Completed | 56 | Pharmacokinetic interactions between protease inhibitors and lipid-lowering drugs, including pravastatin |
| [NCT00017758](https://clinicaltrials.gov/study/NCT00017758) | Phase 1 | Completed | 56 | Effect of efavirenz and nelfinavir on statin blood levels, including pravastatin |

These studies address lipid control, cardiovascular risk or drug interactions. None reports an antiviral outcome.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|---------|---------|
| [28416195](https://pubmed.ncbi.nlm.nih.gov/28416195/) | 2017 | RCT (Phase 4) | Lancet HIV | INTREPID: pitavastatin vs pravastatin for safety and efficacy in adults with HIV-1 and dyslipidaemia |
| [16603852](https://pubmed.ncbi.nlm.nih.gov/16603852/) | 2006 | RCT | AIDS | Effect of pravastatin on body composition and cardiovascular markers in HIV-infected men on protease inhibitors |
| [18991624](https://pubmed.ncbi.nlm.nih.gov/18991624/) | 2008 | Randomised open-label study | Curr HIV Res | Rosuvastatin, pravastatin and atorvastatin for hypercholesterolaemia in HIV patients on protease inhibitors |
| [30174281](https://pubmed.ncbi.nlm.nih.gov/30174281/) | 2018 | Secondary analysis of RCT | EBioMedicine | Proteomic look at statin effects on cardiovascular pathways in HIV, using INTREPID data |
| [28011249](https://pubmed.ncbi.nlm.nih.gov/28011249/) | 2017 | Clinical study | C R Biol | Effect of 45 days of rosuvastatin or pravastatin on HDL subfractions in HIV-1 patients on boosted protease inhibitors |
| [25907504](https://pubmed.ncbi.nlm.nih.gov/25907504/) | 2015 | Systematic review | Am J Cardiol | Usefulness of statin therapy in HIV-infected patients |
| [28364370](https://pubmed.ncbi.nlm.nih.gov/28364370/) | 2017 | Recommendations | Am J Cardiovasc Drugs | Managing drug interactions between statins and HIV medications |
| [23703578](https://pubmed.ncbi.nlm.nih.gov/23703578/) | 2013 | Review | Clin Pharmacokinet | Interactions between statins and antiviral protease inhibitors |
| [32240298](https://pubmed.ncbi.nlm.nih.gov/32240298/) | 2020 | Observational study | J Antimicrob Chemother | Real-life management of interactions between antiretrovirals and statins |
| [14727985](https://pubmed.ncbi.nlm.nih.gov/14727985/) | 2002 | Review | Am J Cardiovasc Drugs | Management of protease inhibitor-associated hyperlipidemia |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02243508 | APO-PRAVASTATIN | PRAVASTATIN SODIUM | Marketed |
| 02243824 | PRO-PRAVASTATIN | PRAVASTATIN SODIUM | Marketed |
| 02243825 | PRO-PRAVASTATIN | PRAVASTATIN SODIUM | Marketed |
| 02247010 | TEVA-PRAVASTATIN | PRAVASTATIN SODIUM | Marketed |
| 02317486 | MINT-PRAVASTATIN | PRAVASTATIN SODIUM | Marketed |
| 02330954 | JAMP-PRAVASTATIN | PRAVASTATIN SODIUM | Marketed |
| 02356546 | PRAVASTATIN | PRAVASTATIN SODIUM | Marketed |
| 02356554 | PRAVASTATIN | PRAVASTATIN SODIUM | Marketed |
| 02389703 | PRAVASTATIN | PRAVASTATIN SODIUM | Marketed |
| 02389738 | PRAVASTATIN | PRAVASTATIN SODIUM | Marketed |
| 02389746 | PRAVASTATIN | PRAVASTATIN SODIUM | Marketed |
| 02432056 | MAR-PRAVASTATIN | PRAVASTATIN SODIUM | Marketed |
| 02446278 | BIO-PRAVASTATIN | PRAVASTATIN SODIUM | Marketed |
| 02458985 | AURO-PRAVASTATIN | PRAVASTATIN SODIUM | Marketed |
| 02476142 | AG-PRAVASTATIN | PRAVASTATIN SODIUM | Marketed |
| 02476150 | AG-PRAVASTATIN | PRAVASTATIN SODIUM | Marketed |
| 02476169 | AG-PRAVASTATIN | PRAVASTATIN SODIUM | Marketed |
| 02476274 | M-PRAVASTATIN | PRAVASTATIN SODIUM | Marketed |
| 02535661 | NRA-PRAVASTATIN | PRAVASTATIN SODIUM | Marketed |
| 02535688 | NRA-PRAVASTATIN | PRAVASTATIN SODIUM | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

The data contain only part of the DINs for this ingredient; the list may be incomplete.

<!-- licenses:end -->

## Safety Considerations

- **Drug Interactions**: The trials and literature above consistently report pharmacokinetic interactions between statins and HIV protease inhibitors (for example darunavir/ritonavir, nelfinavir and others). Review pravastatin exposure and dosing whenever it is combined with antiretroviral therapy. No separate interaction list was available in the data compiled for this report.

Please refer to the package insert for warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The available studies show pravastatin being used for lipid and cardiovascular management in people with HIV. None shows an effect on HIV infection itself, and no mechanism for an antiviral effect is supported by the supplied data. The high model score alone is not enough to proceed.

**To proceed, the following is needed:**
- Mechanism-of-action data and a documented rationale for any antiviral hypothesis
- Preclinical or clinical evidence with virological outcomes (viral load, reservoir or immune activation) in people with HIV
- Package insert warnings and contraindications from Health Canada, for the safety review
- A plan for managing interactions with antiretroviral regimens

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism-of-action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: pravastatin sodium prescribing information, Glenmark Pharmaceuticals Inc., USA](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6ca01de3-a0f9-4cfb-b36a-723c7c42e2a4) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

