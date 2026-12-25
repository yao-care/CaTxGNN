---
layout: default
title: Dolutegravir
parent: Model Prediction Only (L5)
nav_order: 296
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-25
description: "Dolutegravir: predicted new indication Feline acquired immunodeficiency syndrome (evidence level L5). Approved use: HIV infectious disease"
monitor_inn: "DOLUTEGRAVIR"
predicted_indications: ["feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
---

# Dolutegravir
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

## Dolutegravir: From HIV Infection to Feline Acquired Immunodeficiency Syndrome
{: .text-alpha }

## One-Sentence Summary

Dolutegravir is an HIV-1 integrase inhibitor originally used to treat HIV infection and AIDS.
The TxGNN model predicts it may be effective for **feline acquired immunodeficiency syndrome (FIV)**,
but there are **0 registered clinical trials** and only **1 publication** (a veterinary preclinical study) supporting this direction.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | HIV infectious disease; AIDS |
| Predicted New Indication | Feline acquired immunodeficiency syndrome |
| TxGNN Prediction Score | 0.9985 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 6 of 6) |
| Number of DINs | 6 (marketed: 6) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

Dolutegravir is an HIV-1 integrase strand transfer inhibitor. It blocks the viral enzyme that inserts viral DNA into the host genome, a step required for the virus to replicate. This description is based on the drug's known class. According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for dolutegravir: "Dolutegravir is an HIV-1 antiretroviral agent. […] Dolutegravir inhibits HIV integrase by binding to the integrase active site and blocking the strand transfer step of retroviral DNA integration which is essential for the HIV replication cycle. Strand transfer biochemical assays using purified HIV-1 integrase and pre-processed substrate DNA resulted in IC 50 values of 2.7 nM and 12.6 nM." ([DailyMed: Tivicay (dolutegravir sodium) prescribing information, ViiV Healthcare Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=63df5af3-b8ac-4e76-9830-2dbb340af922), label version 2026-08-25; accessed 2026-11-19.)

Feline immunodeficiency virus (FIV) is a lentivirus that causes progressive immune dysfunction in cats, much like HIV does in humans. Its integrase enzyme is structurally related to that of HIV, so a mechanistic rationale exists for the prediction.

The very high TxGNN score reflects a network-based prediction, not clinical validation. The only supporting study is a 2023 preclinical report of a combination regimen (dolutegravir, tenofovir, emtricitabine) in FIV-infected cats, so dolutegravir's individual contribution is unclear. Because this is a veterinary indication and dolutegravir is already marketed for HIV, the repurposing value for human medicine is limited.

Two other predictions were also generated, but they are weaker or of limited relevance:
- **Simian immunodeficiency virus infection** (score 0.9985): Evidence is animal and preclinical only, including dolutegravir monotherapy in SIV-infected macaques. SIV is mainly a research model for HIV, not a new human indication.
- **A rare neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter** (score 0.9980): No mechanistic link, trials or literature were found. This is likely a TxGNN model (deep learning) artifact.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [37112803](https://pubmed.ncbi.nlm.nih.gov/37112803/) | 2023 | Preclinical/Veterinary study | Viruses | Evaluated pharmacokinetics and clinical outcomes of combination antiretroviral therapy (dolutegravir, tenofovir, emtricitabine) in FIV-infected domestic cats, along with immunophenotype. |

For reference, the related SIV prediction has more preclinical literature, for example [30381490](https://pubmed.ncbi.nlm.nih.gov/30381490/) (2019, *J Virol*), which describes dolutegravir monotherapy in SIV-infected macaques selecting for several resistance mutation patterns with variable virological outcomes.

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02414945 | TIVICAY | DOLUTEGRAVIR (DOLUTEGRAVIR SODIUM) | Marketed |
| 02430932 | TRIUMEQ | ABACAVIR (ABACAVIR SULFATE); DOLUTEGRAVIR (DOLUTEGRAVIR SODIUM); LAMIVUDINE | Marketed |
| 02475774 | JULUCA | DOLUTEGRAVIR (DOLUTEGRAVIR SODIUM); RILPIVIRINE (RILPIVIRINE HYDROCHLORIDE) | Marketed |
| 02491753 | DOVATO | DOLUTEGRAVIR (DOLUTEGRAVIR SODIUM); LAMIVUDINE | Marketed |
| 02511517 | TIVICAY | DOLUTEGRAVIR (DOLUTEGRAVIR SODIUM) | Marketed |
| 02556782 | PMS-DOLUTEGRAVIR | DOLUTEGRAVIR (DOLUTEGRAVIR SODIUM) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-dolutegravir-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for TIVICAY (DIN 02414945), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> TIVICAY, in combination with other antiretroviral agents, is indicated for the treatment of human immunodeficiency virus (HIV-1) infection in adults and in INSTI-naïve pediatric patients aged 4 weeks and older and weighing at least 3 kg.

Source: [TIVICAY — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082179.PDF), section 1 INDICATIONS; DIN 02414945; product monograph date 2025-10-24; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-dolutegravir-1 -->

<!-- review:begin ca-lsmpcfr-20261225-dolutegravir-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for TIVICAY (DIN 02414945), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> TIVICAY est indiqué en association avec d’autres agents antirétroviraux pour le traitement de l’infection par le virus de l’immunodéficience humaine de type 1 (VIH-1) chez les adultes ainsi que chez les enfants âgés d’au moins 4 semaines et pesant au moins 3 kg n’ayant jamais reçu d’inhibiteur de transfert de brin de l’intégrase (ITBI).

Source: [TIVICAY — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082497.PDF), section 1 INDICATIONS (French product monograph); DIN 02414945; product monograph date 2025-10-24; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-dolutegravir-1 -->

## Safety Considerations

- **Drug Interactions**: 62 interactions were identified. Major interactions are mainly with polyvalent cation products, which can reduce dolutegravir absorption by chelation:
  - Antacids and minerals: aluminum hydroxide, magaldrate, magnesium carbonate, magnesium chloride, magnesium citrate
  - Calcium salts: calcium acetate, calcium carbonate, calcium citrate, calcium glubionate, calcium gluconate, calcium lactate, calcium phosphate
  - Others: iron, kaolin, attapulgite
- Minor interactions include aprepitant, cimetidine, clarithromycin, clotrimazole and dexamethasone.
- Neural tube defect and neuropsychiatric adverse event considerations are relevant to dolutegravir, particularly in any neurodevelopmental context.

Please refer to the package insert for warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported by only one veterinary preclinical study of a combination regimen and no clinical trials. The predicted indication is a veterinary disease, and dolutegravir is already marketed for HIV, so the value as a human repurposing candidate is limited.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications, which are required before safety screening
- Detailed mechanism of action data
- Dolutegravir-specific efficacy and pharmacokinetic data in FIV-infected cats (separate from the combination regimen)
- A decision on whether a veterinary indication falls within the scope of this repurposing program
- Target and pathway analysis for the neurodevelopmental disorder prediction, if it is to be pursued at all

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-20 | "Detailed mechanism of action data is not available in the data compiled for this report, so this description is based on the drug's known class" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt (revised 2026-11-20; earlier version kept in the record) | [DailyMed: Tivicay (dolutegravir sodium) prescribing information, ViiV Healthcare Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=63df5af3-b8ac-4e76-9830-2dbb340af922) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for TIVICAY added as a quotation | Added a sourced section | [TIVICAY — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082179.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for TIVICAY added as a quotation | Added a sourced section | [TIVICAY — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082497.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

