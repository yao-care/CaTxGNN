---
layout: default
title: Abacavir
parent: Model Prediction Only (L5)
nav_order: 11
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-15
description: "Abacavir: predicted new indication Feline acquired immunodeficiency syndrome (evidence level L5). Approved use: HIV infectious disease"
monitor_inn: "ABACAVIR"
predicted_indications: ["feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
---

# Abacavir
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

## Abacavir: From HIV Infection to Feline Acquired Immunodeficiency Syndrome
{: .text-alpha }

## One-Sentence Summary

Abacavir was originally used to treat HIV infection and AIDS.
The TxGNN model predicts it may be effective for **feline acquired immunodeficiency syndrome (FIV infection)**,
but there are currently **no clinical trials** and only **1 publication** (a preclinical combination-therapy study), so the evidence is very limited.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | HIV infectious disease; AIDS |
| Predicted New Indication | Feline acquired immunodeficiency syndrome |
| TxGNN Prediction Score | 0.9979 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 7 of 9; dormant: 1; cancelled: 1) |
| Number of DINs | 9 (marketed: 7) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Abacavir is a nucleoside reverse transcriptase inhibitor (NRTI). Inside cells it is converted to carbovir triphosphate, which stops viral DNA chains from growing. This description reflects general knowledge of the drug class. ChEMBL (EMBL-EBI) records the mechanism of action of abacavir as: Human immunodeficiency virus type 1 reverse transcriptase inhibitor ([ChEMBL CHEMBL4303288 (abacavir sulfate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL4303288), CC BY-SA 3.0; accessed 2026-12-01.)

Feline immunodeficiency virus (FIV) is a lentivirus whose reverse transcriptase is similar to that of HIV-1. This gives the prediction a plausible mechanistic basis. The original indication (HIV/AIDS) and the predicted one are essentially the same type of disease, caused by closely related viruses, and the cat is widely used as an animal model for HIV.

Two caveats apply. The only supporting study tested abacavir together with zidovudine and lamivudine, so abacavir's own contribution cannot be separated. And because this is a veterinary indication, direct translation to human use is not applicable. The high score likely reflects similarity to the existing HIV indication more than independent evidence.

Two other predictions were also reviewed:
- **Simian immunodeficiency virus infection** (score 0.9979): supported only by a 2004 in vitro susceptibility study (PMID 15040537). It is mainly a research model for HIV and does not represent a distinct opportunity for humans.
- **Neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter** (score 0.9978): no trials or literature, and no identified mechanistic link. It is a computational prediction only (evidence level L5).

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [11684314](https://pubmed.ncbi.nlm.nih.gov/11684314/) | 2002 | Preclinical / animal study | Antiviral Research | Combined zidovudine, lamivudine and abacavir therapy suppressed FIV replication in vitro; FIV in cats is used as a model of HIV infection |

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02240358 | ZIAGEN | ABACAVIR (ABACAVIR SULFATE) | Marketed |
| 02396769 | APO-ABACAVIR | ABACAVIR (ABACAVIR SULFATE) | Marketed |
| 02416662 | TEVA-ABACAVIR/LAMIVUDINE | ABACAVIR (ABACAVIR SULFATE); LAMIVUDINE | Marketed |
| 02430932 | TRIUMEQ | ABACAVIR (ABACAVIR SULFATE); DOLUTEGRAVIR (DOLUTEGRAVIR SODIUM); LAMIVUDINE | Marketed |
| 02450682 | MYLAN-ABACAVIR/LAMIVUDINE | ABACAVIR (ABACAVIR SULFATE); LAMIVUDINE | Marketed |
| 02454513 | AURO-ABACAVIR/LAMIVUDINE | ABACAVIR (ABACAVIR SULFATE); LAMIVUDINE | Marketed |
| 02497654 | JAMP ABACAVIR / LAMIVUDINE | ABACAVIR (ABACAVIR SULFATE); LAMIVUDINE | Marketed |
| 02399539 | APO-ABACAVIR-LAMIVUDINE | ABACAVIR (ABACAVIR SULFATE); LAMIVUDINE | Dormant |
| 02480956 | MINT-ABACAVIR | ABACAVIR (ABACAVIR SULFATE) | Cancelled post market |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lic-20261124b-abacavir-1 -->

> **Review correction (2026-11-24)**: Originally stated: "None is cancelled." Removed: this was the remainder of a sentence describing the earlier licence table, which showed only some of the DINs; the table under Canada Market Information now shows the current status of each DIN. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261124b-abacavir-1 -->

<!-- review:begin ca-lsmpc-20261225-abacavir-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for ZIAGEN (DIN 02240358), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> ZIAGEN (abacavir) is indicated in antiretroviral combination therapy for the treatment of Human Immunodeficiency Virus (HIV) infection.

Source: [ZIAGEN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00071490.PDF), section 1 INDICATIONS; DIN 02240358; product monograph date 2023-07-05; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-abacavir-1 -->

<!-- review:begin ca-lsmpcfr-20261225-abacavir-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for ZIAGEN (DIN 02240358), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> ZIAGEN (abacavir) est indiqué pour le traitement antirétroviral d’association de l’infection par le virus de l’immunodéficience humaine (VIH).

Source: [ZIAGEN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00071815.PDF), section 1 INDICATIONS (French product monograph); DIN 02240358; product monograph date 2023-07-05; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-abacavir-1 -->

## Safety Considerations

- **Contraindication-related conditions (from the knowledge graph, not label text)**: liver failure, liver disease, fatty liver disease, non-alcoholic steatohepatitis, kidney disease, pancreatitis, gallbladder disease, lactic acidosis, neutropenia, agranulocytosis, anemia (including macrocytic anemia), hypertriglyceridemia, obesity disorders, myopathy and other muscle diseases (including myositis and dermatomyositis), familial periodic paralysis, and pyoureter.
- **Drug Interactions**: 93 interactions were identified. The ones with a stated severity are **Naltrexone** (Moderate) and **Orlistat** (Moderate). Others, such as metformin, morphine, omeprazole, pantoprazole, prednisone and vancomycin, have no severity classification.
- **Genetic hypersensitivity risk**: abacavir is associated with HLA-B*57:01 hypersensitivity, which is relevant to any new use in humans.

Please refer to the package insert for full warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The top prediction is a veterinary indication supported by a single preclinical combination-therapy study, so abacavir's own effect is not isolated and human translation does not apply. The SIV prediction rests on in vitro data only, and the neurodevelopmental disorder prediction has no supporting evidence and no mechanistic link.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Mechanism of action data
- Abacavir-alone data (not in combination) for the predicted indications
- Dosage form and approved indication details for the Canadian licenses
- A clear definition of the target use (veterinary vs. human) before any further development

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | "Detailed mechanism of action data is not available in the data compiled for this report, so this description reflects general knowledge of the drug class" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt (revised 2026-12-01; earlier version kept in the record) | [ChEMBL CHEMBL4303288 (abacavir sulfate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL4303288) |
| 2026-11-24 | Removed: "None is cancelled." | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for ZIAGEN added as a quotation | Added a sourced section | [ZIAGEN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00071490.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for ZIAGEN added as a quotation | Added a sourced section | [ZIAGEN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00071815.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

