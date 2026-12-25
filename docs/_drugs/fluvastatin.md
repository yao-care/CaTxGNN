---
layout: default
title: Fluvastatin
parent: Model Prediction Only (L5)
nav_order: 406
evidence_level: L5
indication_count: 6
monitor_inn: "FLUVASTATIN"
predicted_indications: ["HIV infectious disease", "cholesterol-ester transfer protein deficiency", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "fibroma of prostate"]
last_modified_at: 2026-12-01
description: "Fluvastatin: predicted new indication HIV infectious disease (evidence level L5). Approved use: Arteriosclerosis disorder, atherosclerosis…"
---

# Fluvastatin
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

## Fluvastatin: From Atherosclerosis and Familial Combined Hyperlipidemia to HIV Infectious Disease
{: .text-alpha }

## One-Sentence Summary

Fluvastatin is a statin (HMG-CoA reductase inhibitor) whose relations recorded in the knowledge graph are arteriosclerosis disorder, atherosclerosis and familial combined hyperlipidemia.
The TxGNN model predicts it may be useful for **HIV infectious disease**, with **no registered clinical trials** and **13 publications** (mostly about lipid management, drug interactions and biomarkers in people with HIV, not HIV treatment itself).
This is a model-driven research question rather than an established use.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Arteriosclerosis disorder, atherosclerosis, familial combined hyperlipidemia (relations recorded in the knowledge graph; the Canadian licence records provide no indication text) |
| Predicted New Indication | HIV infectious disease |
| TxGNN Prediction Score | 0.9988 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Number of approvals | 2 (marketed: 2) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for fluvastatin: "Fluvastatin is a competitive inhibitor of HMG-CoA reductase, the rate limiting enzyme that converts 3-hydroxy-3-methylglutaryl-coenzyme A (HMG-CoA) to mevalonate, a precursor of cholesterol." ([DailyMed: Fluvastatin Sodium Er (fluvastatin sodium) prescribing information, Sandoz Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5ab4296c-87c2-4c64-b218-d620eef51310), label version 2024-01-31; accessed 2026-11-19.) Based on known class pharmacology, fluvastatin inhibits HMG-CoA reductase and lowers cholesterol. It has no established direct antiviral mechanism.

The links to HIV are indirect. First, HIV and protease-inhibitor therapy often cause dyslipidemia, and fluvastatin is metabolized mainly through CYP2C9, so it has fewer CYP3A4-mediated interactions with antiretrovirals. Second, statins may have anti-inflammatory and immunomodulatory effects, and one cohort study examined inflammation and immune activation biomarkers in people with HIV. Third, a mouse model of HIV-associated nephropathy showed reduced podocyte injury.

These points support managing HIV-associated comorbidities, not treating HIV infection itself. No cited study shows that fluvastatin treats HIV infection, so the evidence level is capped at L5 under the evidence rules.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [12351967](https://pubmed.ncbi.nlm.nih.gov/12351967/) | 2002 | Clinical study | AIDS | Efficacy and safety of fluvastatin in hyperlipidemic HIV patients on protease inhibitors |
| [15293079](https://pubmed.ncbi.nlm.nih.gov/15293079/) | 2004 | Clinical study | Infection | Fluvastatin vs pravastatin for lipid lowering in HIV patients on antiretrovirals; interaction with indinavir |
| [20118492](https://pubmed.ncbi.nlm.nih.gov/20118492/) | 2010 | Open-label RCT | J Antimicrob Chemother | Fluvastatin as adjuvant to pegylated interferon and ribavirin in HIV/HCV co-infection (a hepatitis C question) |
| [19215577](https://pubmed.ncbi.nlm.nih.gov/19215577/) | 2009 | Pilot clinical study | J Viral Hepat | Whether fluvastatin affects HCV replication in HIV-HCV co-infected patients |
| [33238713](https://pubmed.ncbi.nlm.nih.gov/33238713/) | 2021 | Cohort | AIDS Res Hum Retroviruses | Statin use and inflammation and immune activation biomarkers in HIV patients on effective antiretroviral therapy |
| [23703578](https://pubmed.ncbi.nlm.nih.gov/23703578/) | 2013 | Review | Clin Pharmacokinet | Drug interactions between statins and antiviral protease inhibitors |
| [12660532](https://pubmed.ncbi.nlm.nih.gov/12660532/) | 2003 | Review | AIDS | Statins and fibrates for hyperlipidaemia in HIV patients on HAART |
| [19188342](https://pubmed.ncbi.nlm.nih.gov/19188342/) | 2009 | Preclinical (mouse) | Nephrol Dial Transplant | Fluvastatin prevented podocyte injury in a model of HIV-associated nephropathy |
| [19838098](https://pubmed.ncbi.nlm.nih.gov/19838098/) | 2010 | RCT (indirect) | AIDS | Rosuvastatin vs pravastatin in dyslipidemic HIV patients on protease inhibitors; fluvastatin not tested |
| [16868453](https://pubmed.ncbi.nlm.nih.gov/16868453/) | 2006 | Clinical study (indirect) | AIDS | Ezetimibe vs fluvastatin 80 mg for LDL-cholesterol in HIV; LDL fell 20% vs 24% |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02299224 | TEVA-FLUVASTATIN | FLUVASTATIN (FLUVASTATIN SODIUM) | Marketed |
| 02299232 | TEVA-FLUVASTATIN | FLUVASTATIN (FLUVASTATIN SODIUM) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-fluvastatin-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for TEVA-FLUVASTATIN (DIN 02299224), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Therapy with lipid-altering agents should be considered a component of multiple risk factor intervention in those individuals at increased risk for atherosclerotic vascular disease due to hypercholesterolemia. TEVA-FLUVASTATIN (fluvastatin sodium) should be used in addition to a diet restricted in saturated fat and cholesterol when the response to diet and other non- pharmacological measures alone has been inadequate.

Source: [TEVA-FLUVASTATIN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00081221.PDF), section 1 INDICATIONS; DIN 02299224; product monograph date 2025-07-24; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-fluvastatin-1 -->

<!-- review:begin ca-lsmpcfr-20261225-fluvastatin-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for TEVA-FLUVASTATIN (DIN 02299224), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> L’emploi d’agents modifiant la lipidémie doit être considéré comme un élément de la stratégie thérapeutique employée en présence de facteurs de risque multiples chez les sujets dont l’hypercholestérolémie augmente le risque d’athérosclérose. TEVA-FLUVASTATIN (fluvastatine sodique) doit être utilisé en plus d’une diète prévoyant une consommation limitée de gras saturés et de cholestérol, lorsqu’une telle diète et les autres mesures non pharmacologiques se sont révélées insuffisantes.

Source: [TEVA-FLUVASTATIN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00081374.PDF), section 1 INDICATIONS (French product monograph); DIN 02299224; product monograph date 2025-07-24; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-fluvastatin-1 -->

## Safety Considerations

Relations recorded in the knowledge graph (not label text) list possible contraindications including liver disease, gallbladder disease, myopathy, muscular disease, skeletal muscle disease, familial periodic paralysis, hypotensive disorder, substance abuse/dependence, rhabdomyolysis, nodular fasciitis and injury.

**Drug Interactions** (100 recorded; the main ones are listed):
- **Moderate**: aprepitant, metronidazole, oxandrolone, naltrexone, nateglinide, nitisinone, rosuvastatin, simvastatin, tinidazole, glyburide, pectin
- **Unknown severity**: calcitriol, doxycycline, cimetidine, epinephrine, mannitol, dicyclomine, famotidine, acetylsalicylic acid, pantoprazole

Please refer to the package insert for warnings and contraindications from the label.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by studies of lipid management, drug interactions and biomarkers in people with HIV, plus one mouse study. None shows that fluvastatin treats HIV infection, and no trials are registered. The other predicted indications have model scores only.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications
- Mechanism of action data from DrugBank
- A clear research question (HIV comorbidity management versus antiviral or immunomodulatory effect), with a plan for a controlled study
- Safety review of interactions with antiretrovirals

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Fluvastatin Sodium Er (fluvastatin sodium) prescribing information, Sandoz Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5ab4296c-87c2-4c64-b218-d620eef51310) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for TEVA-FLUVASTATIN added as a quotation | Added a sourced section | [TEVA-FLUVASTATIN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00081221.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for TEVA-FLUVASTATIN added as a quotation | Added a sourced section | [TEVA-FLUVASTATIN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00081374.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

