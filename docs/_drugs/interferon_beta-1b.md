---
layout: default
title: Interferon Beta-1B
parent: Model Prediction Only (L5)
nav_order: 488
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Interferon Beta-1B: predicted new indication Hairy cell leukemia (evidence level L5). Approved use: Relapsing-remitting multiple sclerosis"
monitor_inn: "INTERFERON BETA-1B"
predicted_indications: ["hairy cell leukemia", "autoimmune disease of central nervous system"]
---

# Interferon Beta-1B
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **2** 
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

## Interferon Beta-1b: From Relapsing-Remitting Multiple Sclerosis to Hairy Cell Leukemia
{: .text-alpha }

## One-Sentence Summary

Interferon beta-1b was originally developed to treat relapsing-remitting multiple sclerosis (RRMS).
The TxGNN model predicts it may be effective for **hairy cell leukemia**, but the compiled data contain **0 clinical trials** and **0 publications** for this indication, so the prediction rests on the model score and class-level reasoning alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Relapsing-remitting multiple sclerosis |
| Predicted New Indication | Hairy cell leukemia |
| TxGNN Prediction Score | 0.9916 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for interferon beta-1b: "The mechanism of action of BETASERON (interferon beta-1b) in patients with multiple sclerosis is unknown." ([DailyMed: Betaseron (interferon beta-1b) prescribing information, Bayer HealthCare Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=66311f74-0472-4fa3-848a-06002ca0def5), label version 2026-03-03; accessed 2026-11-19.) Based on known information, interferon beta-1b is a type I interferon. Its efficacy in relapsing-remitting MS is established, and it acts as an immune modulator.

The link to hairy cell leukemia comes from the interferon class. Interferon alpha was historically used to treat this leukemia. Interferon beta-1b signals through the same IFNAR receptor pathway, so antiproliferative and immunomodulatory effects are plausible.

This reasoning is at class level only, with no direct evidence for interferon beta-1b in this disease. Hairy cell leukemia treatment is now dominated by purine analogs (cladribine, pentostatin) and BRAF inhibitors, so there is little clinical need to pursue interferon beta-1b here.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available.

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02169649 | BETASERON | INTERFERON BETA-1B | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-interferon_beta-1b-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for BETASERON (DIN 02169649), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> BETASERON (interferon beta-1b) is indicated for:
> • the treatment of patients with a single demyelinating event accompanied by at least two clinically silent lesions typical of multiple sclerosis (MS) on magnetic resonance imaging, to delay progression to definite MS. Before initiating treatment with Betaseron, alternate diagnoses should first be excluded.
> • the reduction of the frequency of clinical exacerbations in ambulatory patients with relapsing- remitting multiple sclerosis. Relapsing-remitting MS is characterized by recurrent attacks of neurologic dysfunction followed by complete or incomplete recovery.
> • the slowing of progression in disability and the reduction of the frequency of clinical exacerbations in patients with secondary-progressive multiple sclerosis.

Source: [BETASERON — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00072199.PDF), section 1 INDICATIONS; DIN 02169649; product monograph date 2023-08-10; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-interferon_beta-1b-1 -->

<!-- review:begin ca-lsmpcfr-20261225-interferon_beta-1b-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for BETASERON (DIN 02169649), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> BETASERON (interféron bêta-1b) est indiqué pour :
> • retarder la progression vers la sclérose en plaques (SEP) certaine chez les patients qui ont présenté un seul épisode de démyélinisation accompagné, selon l’imagerie par résonance magnétique (IRM), d’au moins deux lésions cliniquement muettes caractéristiques de la SEP.

Source: [BETASERON — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00074486.PDF), section 1 INDICATIONS (French product monograph); DIN 02169649; product monograph date 2023-08-10; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-interferon_beta-1b-1 -->

## Safety Considerations

- **Drug Interactions**: The interaction screen returned 100 interacting drugs, of which the first 20 were reviewed.
  - **Major**: Bupropion.
  - **Moderate**, examples: acarbose, pioglitazone, rosiglitazone, clarithromycin, levofloxacin, minocycline, naltrexone, orlistat, rosuvastatin, simvastatin, oxandrolone, oxymetholone, stanozolol, chenodeoxycholic acid, nicotinamide, clotrimazole, and bowel-preparation agents (picosulfuric acid, polyethylene glycol with electrolytes, sodium sulfate).

For warnings and contraindications, please refer to the package insert.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The TxGNN score is very high (0.9916), but there are no clinical trials or publications for hairy cell leukemia, so the evidence level is L5. Current standard therapies are highly effective, which leaves little clinical need for this indication.

For context, the model's second-ranked prediction, autoimmune disease of the central nervous system, has substantial supporting evidence. This includes a completed Phase 3 BENEFIT extension study (NCT00185211, 468 patients) and a Cochrane network meta-analysis. However, that evidence is essentially for MS, the drug's already approved use, so it is not a true repurposing opportunity.

**To proceed, the following is needed:**
- Direct preclinical or clinical evidence for interferon beta-1b in hairy cell leukemia
- A comparison against current standard therapies (purine analogs, BRAF inhibitors) to establish unmet need
- Mechanism of action data
- Warnings and contraindications from the Health Canada package insert, for safety screening

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available for this drug in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Betaseron (interferon beta-1b) prescribing information, Bayer HealthCare Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=66311f74-0472-4fa3-848a-06002ca0def5) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for BETASERON added as a quotation | Added a sourced section | [BETASERON — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00072199.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for BETASERON added as a quotation | Added a sourced section | [BETASERON — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00074486.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

