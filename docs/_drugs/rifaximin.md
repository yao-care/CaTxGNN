---
layout: default
title: Rifaximin
parent: Model Prediction Only (L5)
nav_order: 807
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
monitor_inn: "RIFAXIMIN"
predicted_indications: ["oral candidiasis", "commissural lip fistula", "osteoradionecrosis of the mandible", "oral leukoedema", "burning mouth syndrome", "candidiasis"]
description: "Rifaximin: predicted new indication Oral candidiasis (evidence level L5). In Canada: 1 DIN (1 marketed)"
---

# Rifaximin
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

## Rifaximin: Oral candidiasis
{: .text-alpha }

## One-Sentence Summary

Rifaximin is a gut-targeted oral antibiotic, originally used for hepatic encephalopathy and hepatic coma.
The TxGNN model predicts it may be effective for **Oral Candidiasis**,
but there are **0 clinical trials** and only **1 publication**, and that publication points to increased Candida infection risk rather than benefit.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Oral candidiasis |
| TxGNN Prediction Score | 0.9975 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for rifaximin: "Rifaximin is an antibacterial drug. […] Rifaximin is a semi-synthetic derivative of rifampin and acts by binding to the beta-subunit of bacterial DNA-dependent RNA polymerase blocking one of the steps in transcription. This results in inhibition of bacterial protein synthesis and consequently inhibits the growth of bacteria." ([DailyMed: Xifaxan (rifaximin) prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7afafa63-3236-4212-9589-045db6b01c0b), label version 2025-08-27; accessed 2026-11-19.) Based on known information, rifaximin is a minimally absorbed, gut-targeted antibiotic. Its efficacy in hepatic encephalopathy is established, and it acts by reducing bacteria in the gut.

A mechanistic link to oral candidiasis is weak. Candidiasis is a fungal infection, and rifaximin has no known antifungal activity. The one available publication (PMID 34180023) suggests the opposite of a therapeutic effect: rifaximin use was associated with micafungin-resistant Candida infections in patients receiving allogeneic stem cell transplants. This may reflect selection pressure or disruption of the microbiome. The high TxGNN score is therefore not supported by a plausible mechanism or by clinical evidence of benefit.

The other top predictions (commissural lip fistula, osteoradionecrosis of the mandible, oral leukoedema, burning mouth syndrome) have no clinical trials or literature at all, and no plausible rationale for rifaximin. The broader candidiasis prediction (score 0.9915) is likewise supported only by studies showing increased Candida risk.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [34180023](https://pubmed.ncbi.nlm.nih.gov/34180023/) | 2021 | Cohort | Annals of Hematology | Rifaximin was proposed as prophylaxis against gut bacterial infection and acute graft-versus-host disease in stem cell transplant recipients. Its use favoured micafungin-resistant Candida infections. |

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02410702 | ZAXINE | RIFAXIMIN | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-rifaximin-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for ZAXINE (DIN 02410702), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> ZAXINE is indicated for:
> • the treatment of irritable bowel syndrome with diarrhea (IBS-D) in adults.
> • the reduction in risk of overt hepatic encephalopathy (HE) recurrence in patients ≥ 18 years of age.

Source: [ZAXINE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00073922.PDF), section 1 INDICATIONS; DIN 02410702; product monograph date 2023-12-21; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-rifaximin-1 -->

<!-- review:begin ca-lsmpcfr-20261225-rifaximin-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for ZAXINE (DIN 02410702), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> ZAXINE est indiqué pour :
> • le traitement du syndrome du côlon irritable avec diarrhée (SCI-D) chez les adultes.
> • la réduction du risque de récurrence de l'encéphalopathie hépatique (EH) manifeste (EH) chez les patients ≥ 18 ans.

Source: [ZAXINE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00075894.PDF), section 1 INDICATIONS (French product monograph); DIN 02410702; product monograph date 2023-12-21; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-rifaximin-1 -->

## Safety Considerations

- **Knowledge-graph contraindications (not label text)**: Clostridium difficile colitis; perinatal necrotizing enterocolitis.
- **Drug Interactions**: 69 interactions were identified. Examples:
  - **Major**: Vibrio cholerae CVD 103-HgR live vaccine
  - **Moderate**: warfarin, cyclosporine, tolvaptan, apalutamide, darolutamide, cabozantinib, brigatinib, encorafenib, alpelisib, bempedoic acid, daclatasvir, ledipasvir, elagolix, eliglustat, enasidenib, istradefylline, picosulfuric acid
- **Candida signal**: The available literature links rifaximin use to resistant Candida infections in transplant patients, which is a safety consideration for this proposed use.

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is very high, but the evidence is thin and points the wrong way. Rifaximin has no known antifungal activity, there are no clinical trials, and the only study links it to increased risk of resistant Candida infection. The other top predictions have no evidence at all.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications. This is a blocking gap for safety screening.
- Mechanism of action data
- In vitro or preclinical data showing any antifungal or anti-candidal effect
- Prospective or controlled studies, which should include monitoring of Candida colonisation and resistance
- Route and formulation compatibility assessment, since rifaximin is minimally absorbed and oral candidiasis is a local mucosal infection

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Xifaxan (rifaximin) prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7afafa63-3236-4212-9589-045db6b01c0b) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for ZAXINE added as a quotation | Added a sourced section | [ZAXINE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00073922.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for ZAXINE added as a quotation | Added a sourced section | [ZAXINE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00075894.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

