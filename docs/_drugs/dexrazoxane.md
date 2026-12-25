---
layout: default
title: Dexrazoxane
parent: Model Prediction Only (L5)
nav_order: 272
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-25
description: "Dexrazoxane: predicted new indication Sclerosing cholangitis (evidence level L5). Approved use: Not available in the compiled data"
monitor_inn: "DEXRAZOXANE"
predicted_indications: ["sclerosing cholangitis", "bronchitis", "paratyphoid fever", "conjunctivitis", "epiglottitis", "peritonitis", "laryngitis", "urinary tract infection (disease)", "pyelonephritis", "cystitis"]
---

# Dexrazoxane
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **10** 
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

## Dexrazoxane: From an Unspecified Original Indication to Sclerosing Cholangitis
{: .text-alpha }

## One-Sentence Summary

Dexrazoxane is marketed in Canada as a single-ingredient product, but the data compiled for this report do not list its approved indication.
The TxGNN model predicts it may be effective for **sclerosing cholangitis** with a very high score, yet **no clinical trials and no publications** currently support this prediction.
It is a model prediction only and should be treated as a hypothesis.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not available in the compiled data (Canadian license records contain no indication text) |
| Predicted New Indication | Sclerosing cholangitis |
| TxGNN Prediction Score | 0.9999 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 3 of 3) |
| Number of DINs | 3 (marketed: 3) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for dexrazoxane: "The mechanism by which dexrazoxane exerts its cytoprotective activity is not fully understood. Dexrazoxane is a cyclic derivative of EDTA that penetrates cell membranes. Results of laboratory studies suggest that dexrazoxane is converted intracellularly to a ring-opened chelating agent that interferes with iron-mediated free radical generation thought to be responsible, in part, for anthracycline-induced cardiomyopathy." ([DailyMed: dexrazoxane prescribing information, Novadoz Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a7c01089-85f5-40aa-b679-f53a425b4d68), label version 2025-07-31; accessed 2026-11-19.) Dexrazoxane is known as an iron-chelating agent and topoisomerase II inhibitor. This is general pharmacological knowledge, not part of the data compiled for this report.

A speculative link to sclerosing cholangitis is that iron chelation and topoisomerase II inhibition could influence oxidative stress and inflammation in cholestatic bile duct injury. No trial, publication, or mechanistic study in the compiled data supports this idea. The high score should not be read as proof of efficacy.

The other top-ranked predictions are also supported by the model score alone. These include bronchitis, paratyphoid fever, conjunctivitis, epiglottitis, laryngitis, and urinary tract infections. Several of them are infectious conditions for which dexrazoxane has no antimicrobial mechanism. These scores come from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

Among the lower-ranked predictions, **cystitis** (rank 10) has the most indirect support. Preclinical work links ferroptosis, an iron-dependent form of cell death, to cyclophosphamide-induced hemorrhagic cystitis and to interstitial cystitis. Two older reviews on chemoprotectants provide context. None of these tests dexrazoxane directly in cystitis, so it remains a research question.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available for sclerosing cholangitis.

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02153432 | ZINECARD | DEXRAZOXANE | Marketed |
| 02544083 | DEXRAZOXANE FOR INJECTION | DEXRAZOXANE | Marketed |
| 02557649 | DEXRAZOXANE FOR INJECTION | DEXRAZOXANE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lic-20261201s-dexrazoxane-1 -->

> **Review correction (2026-12-01)**: Originally stated: "None are cancelled." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-dexrazoxane-1 -->

The DINs in the table above are single-ingredient products; the table shows the current status of each in the DPD.

<!-- review:begin ca-lic-20261125b-dexrazoxane-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Both products are valid single-ingredient licenses." Corrected: DINs marketed after the March 2026 DPD extract were added to the evidence for this page (same matching rule as the original collector), so the earlier count no longer applies. The current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Updated 2026-12-01: fixed licence counts and statuses were removed; the current state is shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261125b-dexrazoxane-1 -->

---

<!-- review:begin ca-lsmpc-20261225-dexrazoxane-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for ZINECARD (DIN 02153432), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> ZINECARD (dexrazoxane for injection) is indicated for:
> • Reducing (preventing) the incidence and severity of cardiotoxicity associated with doxorubicin administration for the treatment of metastatic breast cancer in patients who have already experienced a partial response or at least maintained stable disease.

Source: [ZINECARD — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00070292.PDF), section 1 INDICATIONS; DIN 02153432; product monograph date 2023-04-11; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-dexrazoxane-1 -->

<!-- review:begin ca-lsmpcfr-20261225-dexrazoxane-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for ZINECARD (DIN 02153432), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Zinecard (dexrazoxane pour injection) est indiqué pour :
>  réduire l’incidence et la gravité (ou prévenir l’apparition) de la cardiotoxicité associée à l’administration de doxorubicine dans le traitement du cancer du sein métastatique, et ce, dans les cas de réponse partielle ou, à tout le moins, dans les cas de stabilisation de la maladie.

Source: [ZINECARD — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00070628.PDF), section 1 INDICATIONS (French product monograph); DIN 02153432; product monograph date 2023-04-11; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-dexrazoxane-1 -->

## Cytotoxicity

Dexrazoxane is used alongside antineoplastic therapy but is not itself classified here as a conventional cytotoxic agent. The data compiled for this report do not include its toxicity classification. Please refer to the package insert warnings and precautions, including any handling requirements.

---

## Safety Considerations

- **Contraindications (model signal, not label text)**: The TxGNN model (deep learning) links dexrazoxane to impaired renal function disease and non-infectious meningitis. This may reflect similarities the model learned between related diseases, not biological evidence. These should be verified against the official label.
- **Drug Interactions**: 19 interactions were identified, of which 11 are rated Major and 8 Moderate.
  - **Major**: mostly live vaccines or live-organism products: BCG (Tice), measles, mumps, rubella, rotavirus, smallpox (vaccinia), typhoid (live), yellow fever, varicella zoster, and talimogene laherparepvec.
  - **Moderate**: doxorubicin (including liposomal), dimethyl fumarate, diroximel fumarate, monomethyl fumarate, adenovirus type 4 antigen, *Bifidobacterium longum infantis*, *Lactobacillus acidophilus*, and live cholera vaccine (CVD 103-HgR).

Health Canada package insert warnings and contraindications were not available. Please refer to the package insert for complete safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The sclerosing cholangitis prediction rests on a model score alone (L5), with no trials, no literature, and only a speculative mechanism. The essential label information (indications, warnings, contraindications) is also missing, so safety screening cannot proceed.

**To proceed, the following is needed:**
- The Health Canada package insert, to confirm the approved indication, warnings, and contraindications
- Mechanism of action data (for example, from DrugBank)
- A targeted literature search on dexrazoxane in cholestatic or sclerosing liver disease, and on iron or ferroptosis pathways in bile duct injury
- Preclinical validation before any clinical study, if the hypothesis is pursued
- Review of the renal impairment and meningitis signals from the TxGNN model (deep learning), which may reflect similarities the model learned between related diseases, not biological evidence, together with the live vaccine interactions, before any new-use study
- Optionally, follow-up on cystitis (chemotherapy-induced or interstitial) as a lower-ranked but better-supported research question

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: dexrazoxane prescribing information, Novadoz Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a7c01089-85f5-40aa-b679-f53a425b4d68) |
| 2026-12-01 | Corrected: "Both products are valid single-ingredient licenses." | Corrected (revised 2026-12-01; earlier version kept in the record) | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-01 | „None are cancelled.“ → removed | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for ZINECARD added as a quotation | Added a sourced section | [ZINECARD — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00070292.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for ZINECARD added as a quotation | Added a sourced section | [ZINECARD — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00070628.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

