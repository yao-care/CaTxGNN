---
layout: default
title: Besifloxacin
parent: Model Prediction Only (L5)
nav_order: 108
evidence_level: L5
indication_count: 8
last_modified_at: 2026-11-24
description: "Besifloxacin: predicted new indication Bronchitis (evidence level L5). Approved use: Conjunctivitis"
monitor_inn: "BESIFLOXACIN"
predicted_indications: ["bronchitis", "postinfectious vasculitis", "post-bacterial disorder", "post-infectious syndrome", "infective urethral stricture", "Chagas cardiomyopathy", "infection-related hemolytic uremic syndrome", "otitis externa"]
---

# Besifloxacin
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

## Besifloxacin: From Conjunctivitis to Bronchitis
{: .text-alpha }

## One-Sentence Summary

Besifloxacin is a fluoroquinolone antibiotic, originally used to treat bacterial conjunctivitis (including acute contagious conjunctivitis).
The TxGNN model predicts it may be effective for **bronchitis**, with a very high score, but **no clinical trials and no publications** currently support this direction.
This is a computational prediction only.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Conjunctivitis; acute contagious conjunctivitis |
| Predicted New Indication | Bronchitis |
| TxGNN Prediction Score | 0.9984 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for besifloxacin: "Besifloxacin is a fluoroquinolone antibacterial." ([DailyMed: Besivance (besifloxacin) prescribing information, Sportpharm LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f312ddb2-3173-4c2c-bf1b-4ade8fb75d94), label version 2026-07-28; accessed 2026-11-19.) Based on known information, besifloxacin is a fluoroquinolone, a class that inhibits bacterial DNA gyrase and topoisomerase IV. Its efficacy in bacterial conjunctivitis has been established, and mechanistically it could be applicable to other bacterial infections.

Systemic fluoroquinolones have activity against respiratory pathogens, so a class-level link to bacterial bronchitis is plausible. However, besifloxacin is formulated as an ophthalmic suspension with minimal systemic exposure. It is unlikely to reach relevant concentrations in the airways. The high score therefore comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence of a demonstrated pharmacological or clinical link.

<!-- review:begin ca-lic-20261201s-besifloxacin-1 -->

> **Review correction (2026-12-01)**: Originally stated: "However, besifloxacin is marketed only as an ophthalmic suspension with minimal systemic exposure." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-besifloxacin-1 -->

**Other predicted indications (all L5, all Hold):**

| Rank | Predicted Indication | Score | Assessment |
|------|------|------|------|
| 2 | Postinfectious vasculitis | 0.9931 | Immune-mediated; no clear antibacterial rationale |
| 3 | Post-bacterial disorder | 0.9931 | Vague category; only a Phase 1 PK study is linked |
| 4 | Post-infectious syndrome | 0.9929 | Immune or sequelae-driven; weak rationale |
| 5 | Infective urethral stricture | 0.9921 | Fibrotic, structural condition; ocular drug does not reach the urinary tract |
| 6 | Chagas cardiomyopathy | 0.9916 | Protozoal cause; not mechanistically plausible, likely a network artifact |
| 7 | Infection-related hemolytic uremic syndrome | 0.9913 | Antibiotics may worsen risk; a safety concern rather than a benefit |
| 8 | Otitis externa | 0.9903 | Most biologically plausible; topical fluoroquinolones are established treatments, but besifloxacin is untested for otic use |

---

## Clinical Trial Evidence

Currently no related clinical trials registered for bronchitis.

For context, one trial is linked to the rank 3 prediction (post-bacterial disorder). It is not an efficacy study:

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00407589](https://clinicaltrials.gov/study/NCT00407589) | Phase 1 | Completed | 24 | Systemic pharmacokinetics after single and multiple ocular instillations in people with suspected bacterial conjunctivitis; indicates low systemic exposure |

---

## Literature Evidence

Currently no related literature available.

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02336847 | BESIVANCE | BESIFLOXACIN (BESIFLOXACIN HYDROCHLORIDE) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-besifloxacin-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for BESIVANCE (DIN 02336847), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> BESIVANCE™ (besifloxacin ophthalmic suspension) 0.6% w/v is indicated for the treatment of patients one year of age and older with bacterial conjunctivitis caused by susceptible strains of the following organisms:

Source: [BESIVANCE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00043976.PDF), section 1 INDICATIONS; DIN 02336847; product monograph date 2018-02-08; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-besifloxacin-1 -->

<!-- review:begin ca-lsmpcfr-20261225-besifloxacin-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for BESIVANCE (DIN 02336847), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> BESIVANCEMC (suspension ophtalmique de bésifloxacine) à 0,6 % p/v est indiqué chez les patients âgés d’un an et plus atteints d’une conjonctivite bactérienne causée par une souche sensible des micro-organismes suivants :

Source: [BESIVANCE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00043977.PDF), section 1 INDICATIONS (French product monograph); DIN 02336847; product monograph date 2018-02-08; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-besifloxacin-1 -->

## Safety Considerations

- **Contraindications (knowledge graph, not label text)**: The knowledge graph lists an association with obsolete superimposed infection.
- **Drug Interactions**: No interactions were found in the queried data.

For full warnings and contraindications, please refer to the package insert.

For the hemolytic uremic syndrome prediction, antibiotics (fluoroquinolones in particular) may increase Shiga toxin release, which would be a potential harm rather than a benefit.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The bronchitis prediction rests on a model score alone, with no trials or literature. Besifloxacin is an ophthalmic product with minimal systemic exposure, so it is unlikely to reach the airways. Safety review is also incomplete because package insert warnings are not yet available.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Mechanism of action data from DrugBank
- Evidence that a non-ocular route or formulation could deliver adequate drug levels to the airways
- For a more feasible research question, a preclinical or early clinical assessment of topical besifloxacin in otitis externa, including safety with a perforated tympanic membrane

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Besivance (besifloxacin) prescribing information, Sportpharm LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f312ddb2-3173-4c2c-bf1b-4ade8fb75d94) |
| 2026-12-01 | „However, besifloxacin is marketed only as an ophthalmic suspension with minimal systemic …“ → „However, besifloxacin is formulated as an ophthalmic suspension with minimal systemic exp…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for BESIVANCE added as a quotation | Added a sourced section | [BESIVANCE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00043976.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for BESIVANCE added as a quotation | Added a sourced section | [BESIVANCE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00043977.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

