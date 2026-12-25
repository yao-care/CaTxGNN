---
layout: default
title: Fomepizole
parent: Model Prediction Only (L5)
nav_order: 409
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Fomepizole: predicted new indication Sclerosing cholangitis (evidence level L5). Approved use: Not stated in the Canadian license records"
monitor_inn: "FOMEPIZOLE"
predicted_indications: ["sclerosing cholangitis"]
---

# Fomepizole
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **1** 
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

## Fomepizole: From Methanol/Ethylene Glycol Poisoning to Sclerosing Cholangitis
{: .text-alpha }

## One-Sentence Summary

Fomepizole is an alcohol dehydrogenase inhibitor, and the Canadian license records compiled for this report do not state an approved indication. The TxGNN model predicts it may be effective for **sclerosing cholangitis**, but **no clinical trials and no publications** currently support this direction. The prediction rests on the model score alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the Canadian license records (general pharmacological knowledge: methanol and ethylene glycol poisoning) |
| Predicted New Indication | Sclerosing cholangitis |
| TxGNN Prediction Score | 0.9928 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for fomepizole: "Fomepizole is a competitive inhibitor of alcohol dehydrogenase. Alcohol dehydrogenase catalyzes the oxidation of ethanol to acetaldehyde. Alcohol dehydrogenase also catalyzes the initial steps in the metabolism of ethylene glycol and methanol to their toxic metabolites." ([DailyMed: fomepizole prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1dea37fd-ec17-416e-b28e-980a87d49e1a), label version 2023-10-26; accessed 2026-11-19.) Based on general pharmacological knowledge, fomepizole is a competitive inhibitor of alcohol dehydrogenase. It is used to block the conversion of methanol and ethylene glycol into their toxic metabolites.

A possible link to sclerosing cholangitis is that blocking alcohol dehydrogenase might change oxidative or aldehyde stress in the liver and bile ducts. This is speculative, and nothing in the compiled data supports it. The high score (0.9928) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. A high prediction score alone is not enough to conclude biological relevance.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02242980 | ANTIZOL | FOMEPIZOLE | Marketed |
| 02435667 | FOMEPIZOLE FOR INJECTION | FOMEPIZOLE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-fomepizole-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for ANTIZOL (DIN 02242980), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Antizol (fomepizole) Injection is indicated as an antidote for ethylene glycol (such as antifreeze) or methanol (such as windshield washer fluid) poisoning, or for use in suspected ethylene glycol or methanol ingestion, either alone or in combination with hemodialysis (see DOSAGE AND ADMINISTRATION).

Source: [ANTIZOL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084186.PDF), section 1 INDICATIONS; DIN 02242980; product monograph date 2026-04-08; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-fomepizole-1 -->

<!-- review:begin ca-lsmpcfr-20261225-fomepizole-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for ANTIZOL (DIN 02242980), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Antizol (injection de fomépizole), administré seul ou accompagné d’une hémodialyse, est indiqué comme antidote à une intoxication à l’éthylèneglycol (notamment l’antigel) ou au méthanol (notamment le liquide lave-glace), ou dans les cas où l’on soupçonne une ingestion d’éthylèneglycol ou de méthanol (voir POSOLOGIE ET ADMINISTRATION).

Source: [ANTIZOL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084187.PDF), section 1 INDICATIONS (French product monograph); DIN 02242980; product monograph date 2026-04-08; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-fomepizole-1 -->

## Safety Considerations

- **Drug Interactions**: Ethanol, rated **Major** (DDInter). Fomepizole and ethanol both act on alcohol dehydrogenase, so co-administration needs careful review.
- **Disease associations from the knowledge graph (not label text)**: The TxGNN knowledge graph links fomepizole to contraindication edges for kidney disease, pyoureter, liver disease and gallbladder disease. These come from model data and not from the package insert, so they should be verified. The liver and gallbladder links are particularly relevant to a hepatobiliary indication.

Please refer to the package insert for the official warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The only support is a model prediction score. There are no clinical trials or publications, the mechanism of action data is missing, and the knowledge graph flags liver and gallbladder disease as potential contraindications. Evidence is at level L5.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications. This is a blocking gap for safety screening.
- Mechanism of action data, for example from DrugBank, to assess any link to sclerosing cholangitis.
- Literature and clinical trial searches on fomepizole in hepatobiliary or cholestatic disease, plus preclinical evidence if available.
- Approved indication text, dosage forms and route information for the two Canadian licenses.
- Review of the hepatobiliary safety signals and the ethanol interaction before any further evaluation.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: fomepizole prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1dea37fd-ec17-416e-b28e-980a87d49e1a) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for ANTIZOL added as a quotation | Added a sourced section | [ANTIZOL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084186.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for ANTIZOL added as a quotation | Added a sourced section | [ANTIZOL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084187.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

