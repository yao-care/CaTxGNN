---
layout: default
title: Tenofovir Disoproxil
parent: Model Prediction Only (L5)
nav_order: 893
drugbank_id: DB00300
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
monitor_inn: "Tenofovir disoproxil"
predicted_indications: ["feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "obsolete familial combined hyperlipidemia"]
description: "Tenofovir Disoproxil: predicted new indication Feline acquired immunodeficiency syndrome (evidence level L5). In Canada: at least 20 DINs"
---

# Tenofovir Disoproxil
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

## Tenofovir Disoproxil: Feline acquired immunodeficiency syndrome
{: .text-alpha }

## One-Sentence Summary

Tenofovir disoproxil is an antiviral originally used to treat chronic hepatitis B virus infection, HIV infection and AIDS.
The TxGNN model's top-ranked prediction is feline acquired immunodeficiency syndrome. However, it has only one supporting publication and is a veterinary indication, so this report focuses on the best-supported prediction, **simian immunodeficiency virus (SIV) infection**. That prediction has **no registered clinical trials** and **19 publications**, nearly all of them animal-model studies.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Feline acquired immunodeficiency syndrome |
| TxGNN Prediction Score | 0.9995 |
| Evidence Level | L5 (preclinical/animal studies only) |
| Canada Market Status | Marketed (marketed DINs on record: at least 20) |
| Number of DINs | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for tenofovir disoproxil: "Tenofovir disoproxil fumarate is an antiviral drug. […] Tenofovir disoproxil fumarate is an acyclic nucleoside phosphonate diester analog of adenosine monophosphate. Tenofovir disoproxil fumarate requires initial diester hydrolysis for conversion to tenofovir and subsequent phosphorylations by cellular enzymes to form tenofovir diphosphate (TFV-DP), an obligate chain terminator." ([DailyMed: Viread (tenofovir disoproxil fumarate) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=33fd6418-fbdc-42ca-a50d-ce2a476a5418), label version 2025-02-18; accessed 2026-11-19.) Tenofovir is a nucleotide reverse transcriptase inhibitor: it terminates viral DNA chain elongation, and this is the basis of its use in HIV and hepatitis B.

Feline immunodeficiency virus (FIV) and simian immunodeficiency virus (SIV) are both lentiviruses closely related to HIV. Their reverse transcriptases are similar enough that a shared mechanism is plausible. SIV and SHIV (simian-human immunodeficiency virus) infection in macaques are standard animal models of HIV. The macaque studies show partial to substantial protection by tenofovir disoproxil, alone or with emtricitabine.

These results mainly support the existing human HIV indications as translational evidence. SIV infection and feline AIDS are not new human indications, so they are not true repurposing opportunities. The very high TxGNN scores largely reflect similarity to HIV.

The other two predictions, a rare neurodevelopmental disorder (0.9995) and an obsolete familial combined hyperlipidemia term (0.9960), have no identifiable mechanistic link, no trials and no literature. They are most likely network-level artifacts rather than real biology.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Selected publications for SIV infection (all animal or review studies, no human trials of the predicted indication):

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [26743846](https://pubmed.ncbi.nlm.nih.gov/26743846/) | 2016 | Animal study | J Infect Dis | Oral FTC/TDF prevented vaginal SHIV infection in macaques despite co-infection with Chlamydia and Trichomonas |
| [16960777](https://pubmed.ncbi.nlm.nih.gov/16960777/) | 2006 | Animal study | J Infect Dis | TDF chemoprophylaxis gave partial protection against repeated SHIV challenges in macaques |
| [24043812](https://pubmed.ncbi.nlm.nih.gov/24043812/) | 2013 | Animal study | PNAS | A TDF-eluting intravaginal ring completely protected macaques from multiple vaginal SHIV challenges |
| [27275923](https://pubmed.ncbi.nlm.nih.gov/27275923/) | 2016 | Animal study | PLoS One | Pod-intravaginal rings delivering TDF and FTC protected macaques from multiple SHIV exposures |
| [23633402](https://pubmed.ncbi.nlm.nih.gov/23633402/) | 2013 | Animal study | J Infect Dis | Oral FTC/TDF prophylaxis against a tenofovir-resistant (K65R) SHIV in macaques |
| [16810108](https://pubmed.ncbi.nlm.nih.gov/16810108/) | 2006 | Animal study | J Acquir Immune Defic Syndr | Oral TDF and topical GS-7340 were evaluated for protecting infant macaques from repeated oral SIV challenges |
| [12404171](https://pubmed.ncbi.nlm.nih.gov/12404171/) | 2002 | Animal study | J Infect Dis | Low-dose topical TDF for infant macaques exposed repeatedly to oral SIV |
| [24914761](https://pubmed.ncbi.nlm.nih.gov/24914761/) | 2014 | Animal study | AIDS Res Hum Retroviruses | A VLP HIV vaccine combined with partially protective oral PrEP prevented SHIV infection in macaques |
| [20497048](https://pubmed.ncbi.nlm.nih.gov/20497048/) | 2010 | Animal study | J Infect Dis | HAART in SIV-infected macaques reduced CNS viral replication and inflammation, but viral DNA persisted |
| [14557287](https://pubmed.ncbi.nlm.nih.gov/14557287/) | 2003 | Review | Clin Microbiol Rev | Reviews acyclic nucleoside phosphonates (cidofovir, adefovir, tenofovir) against DNA virus and retrovirus infections |

For feline AIDS, the only publication is [37112803](https://pubmed.ncbi.nlm.nih.gov/37112803/) (2023, *Viruses*), a study of combination antiretroviral therapy (dolutegravir, tenofovir, emtricitabine) in FIV-infected cats. The abstract available for this report is truncated, so its results could not be confirmed.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02247128 | VIREAD | TENOFOVIR DISOPROXIL FUMARATE | Marketed |
| 02274906 | TRUVADA | EMTRICITABINE; TENOFOVIR DISOPROXIL FUMARATE | Marketed |
| 02399059 | TEVA-EMTRICITABINE/TENOFOVIR | EMTRICITABINE; TENOFOVIR DISOPROXIL FUMARATE | Marketed |
| 02403889 | TEVA-TENOFOVIR | TENOFOVIR DISOPROXIL FUMARATE | Marketed |
| 02443902 | MYLAN-EMTRICITABINE/TENOFOVIR DISOPROXIL | EMTRICITABINE; TENOFOVIR DISOPROXIL FUMARATE | Marketed |
| 02451980 | APO-TENOFOVIR | TENOFOVIR DISOPROXIL FUMARATE | Marketed |
| 02452006 | APO-EMTRICITABINE-TENOFOVIR | EMTRICITABINE; TENOFOVIR DISOPROXIL FUMARATE | Marketed |
| 02452634 | MYLAN-TENOFOVIR DISOPROXIL | TENOFOVIR DISOPROXIL FUMARATE | Marketed |
| 02453940 | PMS-TENOFOVIR | TENOFOVIR DISOPROXIL FUMARATE | Marketed |
| 02460173 | AURO-TENOFOVIR | TENOFOVIR DISOPROXIL FUMARATE | Marketed |
| 02472511 | NAT-TENOFOVIR | TENOFOVIR DISOPROXIL FUMARATE | Marketed |
| 02479087 | JAMP-TENOFOVIR | TENOFOVIR DISOPROXIL FUMARATE | Marketed |
| 02490684 | AURO-EMTRICITABINE-TENOFOVIR | EMTRICITABINE; TENOFOVIR DISOPROXIL FUMARATE | Marketed |
| 02496356 | AG-EMTRICITABINE / TENOFOVIR DISOPROXIL FUMARATE | EMTRICITABINE; TENOFOVIR DISOPROXIL FUMARATE | Marketed |
| 02512327 | TENOFOVIR | TENOFOVIR DISOPROXIL FUMARATE | Marketed |
| 02512939 | MINT-TENOFOVIR | TENOFOVIR DISOPROXIL FUMARATE | Marketed |
| 02515156 | RIVA-TENOFOVIR | TENOFOVIR DISOPROXIL FUMARATE | Marketed |
| 02516276 | AG-TENOFOVIR | TENOFOVIR DISOPROXIL FUMARATE | Marketed |
| 02521547 | MINT-EMTRICITABINE/TENOFOVIR | EMTRICITABINE; TENOFOVIR DISOPROXIL FUMARATE | Marketed |
| 02523922 | TENOFOVIR | TENOFOVIR DISOPROXIL FUMARATE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

The data contain only part of the DINs for this ingredient; the list may be incomplete.

<!-- licenses:end -->

They include generic tenofovir products and emtricitabine/tenofovir products.

<!-- review:begin ca-lsmpc-20261225-tenofovir_disoproxil-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for VIREAD (DIN 02247128), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> HIV-1 Infection
> VIREAD (tenofovir disoproxil fumarate \[TDF\]) is indicated for the treatment of HIV-1 infection in combination with other antiretroviral agents in patients 12 years of age and older.

Source: [VIREAD — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00045932.PDF), section 1 INDICATIONS; DIN 02247128; product monograph date 2018-06-13; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-tenofovir_disoproxil-1 -->

<!-- review:begin ca-lsmpcfr-20261225-tenofovir_disoproxil-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for VIREAD (DIN 02247128), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Infection par VIH-1
> VIREADMD (fumarate de ténofovir disoproxil \[TDF\]) est indiqué pour le traitement de l’infection par VIH-1 en association avec d’autres agents antirétroviraux chez les patients âgés de 12 ans et plus.

Source: [VIREAD — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00046062.PDF), section 1 INDICATIONS (French product monograph); DIN 02247128; product monograph date 2018-06-13; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-tenofovir_disoproxil-1 -->

## Safety Considerations

The knowledge graph lists the following drug-disease contraindication associations. They are not taken from label text and should be verified against the package insert:

- **Liver and kidney:** liver failure, liver disease, kidney disease, fatty liver disease, non-alcoholic steatohepatitis, Fanconi renotubular syndrome
- **Metabolic and bone:** lactic acidosis, hypophosphatemia, osteomalacia, rickets, hypertriglyceridemia, obesity disorder, monogenic obesity
- **Cardiac:** long QT syndrome (including familial), torsades de pointes
- **Infectious:** chronic hepatitis C virus infection, hepatitis C virus infection
- **Neuropsychiatric:** epilepsy, anxiety disorder, neurotic disorder, dysthymic disorder, delusional disorder, paranoid schizophrenia
- **Other:** gallbladder disease, pyoureter, obsolete pathologic fracture

No drug interaction records were found. Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The predicted indications (feline AIDS and SIV infection) are animal diseases. The evidence is limited to preclinical and veterinary studies (L4). It mainly supports the existing human HIV use rather than a new repurposing opportunity. The remaining two predictions have no evidence and no plausible mechanism.

**To proceed, the following is needed:**
- Detailed mechanism-of-action data
- Package insert warnings and contraindications from Health Canada, including approved indication text, dosage forms and manufacturers for the licences
- Confirmation of whether the 2023 FIV study actually evaluated tenofovir, and with what results
- A decision on whether a veterinary or translational-model indication is within the scope of this repurposing programme. If not, the evaluation should be reframed around human indications.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Viread (tenofovir disoproxil fumarate) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=33fd6418-fbdc-42ca-a50d-ce2a476a5418) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for VIREAD added as a quotation | Added a sourced section | [VIREAD — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00045932.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for VIREAD added as a quotation | Added a sourced section | [VIREAD — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00046062.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

