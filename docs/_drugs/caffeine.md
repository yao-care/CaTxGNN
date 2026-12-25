---
layout: default
title: Caffeine
parent: Model Prediction Only (L5)
nav_order: 145
drugbank_id: DB00201
evidence_level: L5
indication_count: 8
monitor_inn: "CAFFEINE"
predicted_indications: ["nasal cavity disease", "thrombotic disease", "papillary conjunctivitis", "neuralgia", "glossodynia", "coccygodynia", "trigeminal autonomic cephalalgia", "vein disease"]
last_modified_at: 2026-11-24
description: "Caffeine: predicted new indication nasal cavity disease (evidence level L5). In Canada: at least 20 DINs"
---

# Caffeine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **8** 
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

## Caffeine: adenosine receptor antagonist and phosphodiesterase inhibitor → nasal cavity disease
{: .text-alpha }

## One-Sentence Summary

Caffeine is a methylxanthine that acts as an adenosine receptor antagonist and phosphodiesterase inhibitor.
The TxGNN model predicts it may be useful for **nasal cavity disease**, but there are currently **no registered clinical trials** and only **3 indirectly related publications**, so the prediction rests on the model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | nasal cavity disease |
| TxGNN Prediction Score | 0.9991 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs on record: at least 20) |
| Number of DINs | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for caffeine: "Caffeine is structurally related to other methylxanthines, theophylline, and theobromine. It is a bronchial smooth muscle relaxant, a CNS stimulant, a cardiac muscle stimulant, and a diuretic. Although the mechanism of action of caffeine in apnea of prematurity is not known, several mechanisms have been hypothesized." ([DailyMed: caffeine citrate prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5f38c395-0093-4afd-89ec-f96e5dc0934a), label version 2026-07-29; accessed 2026-11-19.) Caffeine is generally known as a methylxanthine that blocks adenosine receptors and inhibits phosphodiesterase. These actions could in principle influence inflammation and airway tone.

One indirect line of reasoning involves bitter taste receptors (TAS2Rs), which are found in the human airway and nasal epithelium. They respond to caffeine-like compounds and may affect ciliary beating and innate defence. A nasal caffeine gel has been studied in a preclinical formulation study, but for cognition after sleep deprivation, not for nasal disease.

The high score probably reflects the model's proximity to other upper-airway conditions rather than new evidence. The link between caffeine and nasal disease is plausible but unproven.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

None of the publications below studies nasal cavity disease as a treatment target for caffeine.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [26272040](https://pubmed.ncbi.nlm.nih.gov/26272040/) | 2015 | Review | Pharmacology & Therapeutics | Bitter taste receptors are expressed in the nasal cavity and lungs, among other tissues, and their pharmacology and role in human airways are reviewed |
| [35579146](https://pubmed.ncbi.nlm.nih.gov/35579146/) | 2022 | Preclinical formulation study | Current Drug Delivery | Thermo-sensitive nasal caffeine in situ gel evaluated for cognition after sleep deprivation, not for nasal disease |
| [9751618](https://pubmed.ncbi.nlm.nih.gov/9751618/) | 1998 | Animal study | Cancer Research | Black tea and caffeine inhibited lung tumour formation in rats given a tobacco-specific carcinogen |

## Canada Market Information

The list may be partial. The licence records available here do not include dosage form or approved indication text.

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00176192 | FIORINAL-C 1/4 | ACETYLSALICYLIC ACID; BUTALBITAL; CAFFEINE; CODEINE PHOSPHATE | Marketed |
| 00176206 | FIORINAL-C 1/2 | ACETYLSALICYLIC ACID; BUTALBITAL; CAFFEINE; CODEINE PHOSPHATE | Marketed |
| 00226327 | FIORINAL | ACETYLSALICYLIC ACID; BUTALBITAL; CAFFEINE | Marketed |
| 00608203 | TEVA-TECNAL C 1/4 | ACETYLSALICYLIC ACID; BUTALBITAL; CAFFEINE; CODEINE PHOSPHATE | Marketed |
| 00608211 | TEVA-TECNAL | ACETYLSALICYLIC ACID; BUTALBITAL; CAFFEINE | Marketed |
| 00608238 | TEVA-TECNAL | ACETYLSALICYLIC ACID; BUTALBITAL; CAFFEINE | Marketed |
| 00653233 | TEVA-LENOLTEC NO. 1 | ACETAMINOPHEN; CAFFEINE; CODEINE PHOSPHATE | Marketed |
| 00653241 | TEVA-LENOLTEC NO. 2 | ACETAMINOPHEN; CAFFEINE; CODEINE PHOSPHATE | Marketed |
| 00653276 | TEVA-LENOLTEC NO. 3 | ACETAMINOPHEN; CAFFEINE; CODEINE PHOSPHATE | Marketed |
| 01971409 | TRIANAL TABLET | ACETYLSALICYLIC ACID; BUTALBITAL; CAFFEINE | Marketed |
| 02143933 | ACETAMINOPHEN WITH CODEINE - CAPLET | ACETAMINOPHEN; CAFFEINE; CODEINE PHOSPHATE | Marketed |
| 02154234 | ACETAMINOPHEN, CAFFEINE AND CODEINE PHOSPHATE TABLETS | ACETAMINOPHEN; CAFFEINE; CODEINE PHOSPHATE | Marketed |
| 02254468 | TYLENOL ULTRA RELIEF | ACETAMINOPHEN; CAFFEINE | Marketed |
| 02264870 | ULTRA HEADACHE RELIEF | ACETAMINOPHEN; CAFFEINE | Marketed |
| 02275201 | MIDOL COMPLETE | ACETAMINOPHEN; CAFFEINE; PYRILAMINE MALEATE | Marketed |
| 02496771 | PEYONA | CAFFEINE CITRATE | Marketed |
| 02526751 | CAFFEINE CITRATE ORAL SOLUTION USP | CAFFEINE CITRATE | Marketed |
| 02526778 | CAFFEINE CITRATE INJECTION USP | CAFFEINE CITRATE | Marketed |
| 02544687 | EXTRA STRENGTH TYLENOL DAYTIME RELIEF | ACETAMINOPHEN; CAFFEINE | Marketed |
| 02554690 | APO-BUTALBITAL-ACETYLSALICYLIC ACID-CAFFEINE | ACETYLSALICYLIC ACID; BUTALBITAL; CAFFEINE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

The data contain only part of the DINs for this ingredient; the list may be incomplete.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-caffeine-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for PEYONA (DIN 02496771), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> PEYONATM (caffeine citrate), 20 mg / mL solution for infusion and oral use, is indicated:
>  for the short-term treatment of primary apnea of premature newborns.

Source: [PEYONA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00055283.PDF), section 1 INDICATIONS; DIN 02496771; product monograph date 2020-03-03; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-caffeine-1 -->

<!-- review:begin ca-lsmpcfr-20261225-caffeine-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for PEYONA (DIN 02496771), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> PEYONAMC (citrate de caféine), 20 mg / mL, solution pour perfusion et voie orale, est indiqué pour :
>  le traitement à court terme de l’apnée primaire des nouveau-nés prématurés.

Source: [PEYONA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00055399.PDF), section 1 INDICATIONS (French product monograph); DIN 02496771; product monograph date 2020-03-03; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-caffeine-1 -->

## Safety Considerations

- **Drug Interactions**: 75 interactions are recorded. Examples include major interactions with nasal and topical cocaine, and moderate interactions with alosetron, obeticholic acid, adenosine, anagrelide, bendamustine, capmatinib, ciprofloxacin, cycloserine, dipyridamole and duloxetine.

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is very high, but no clinical trial or publication directly studies caffeine in nasal cavity disease. The evidence level is therefore L5 and the prediction is hypothesis-generating only.

**To proceed, the following is needed:**
- Mechanism of action data for caffeine
- Preclinical or clinical studies of caffeine in nasal or upper-airway disease, such as the effect of bitter taste receptors on nasal epithelium
- Review of the package insert warnings and contraindications, including cardiovascular and stimulant effects
- Evaluation of a suitable route and formulation, since no route compatibility data are available

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: caffeine citrate prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5f38c395-0093-4afd-89ec-f96e5dc0934a) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for PEYONA added as a quotation | Added a sourced section | [PEYONA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00055283.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for PEYONA added as a quotation | Added a sourced section | [PEYONA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00055399.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

