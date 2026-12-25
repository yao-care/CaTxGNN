---
layout: default
title: Fluticasone Furoate
parent: Model Prediction Only (L5)
nav_order: 405
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
description: "Fluticasone Furoate: predicted new indication Atopic eczema (evidence level L5). Approved use: Asthma, intrinsic asthma, allergic asthma, allergic rhinitis…"
monitor_inn: "FLUTICASONE FUROATE"
predicted_indications: ["atopic eczema", "bronchitis", "2-hydroxyethyl methacrylate sensitization", "dermatitis, atopic", "contact dermatitis", "occupational dermatitis", "phototoxic dermatitis"]
---

# Fluticasone Furoate
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **7** 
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

## Fluticasone Furoate: From Asthma and Allergic Rhinitis to Atopic Eczema
{: .text-alpha }

## One-Sentence Summary

Fluticasone furoate is an inhaled and intranasal corticosteroid originally used for asthma and allergic rhinitis.
The TxGNN model predicts it may be effective for **atopic eczema**, but this is a computational prediction only, with **no registered clinical trials** and **2 publications** that do not directly test the drug in this condition.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Asthma, intrinsic asthma, allergic asthma, allergic rhinitis, vasomotor rhinitis (the Canadian licence records contain no indication text) |
| Predicted New Indication | Atopic eczema |
| TxGNN Prediction Score | 0.9998 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 7 of 7) |
| Number of DINs | 7 (marketed: 7) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for fluticasone furoate: "Fluticasone furoate is a synthetic trifluorinated corticosteroid with anti-inflammatory activity. Fluticasone furoate has been shown in vitro to exhibit a binding affinity for the human glucocorticoid receptor that is approximately 29.9 times that of dexamethasone and 1.7 times that of fluticasone propionate." ([DailyMed: Fluticasone Furoate Ellipta (fluticasone furoate) prescribing information, Prasco Laboratories](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d3e797fc-2636-49a0-b89e-5246b18ee440), label version 2025-03-06; accessed 2026-11-19.) Based on known information, fluticasone furoate is a potent glucocorticoid receptor agonist with anti-inflammatory activity. Its efficacy in asthma and allergic rhinitis is established, and mechanistically it may be applicable to atopic eczema.

Asthma, allergic rhinitis and atopic eczema are all allergic (atopic) conditions that often occur together. Topical corticosteroids are a standard class of treatment for eczema, so the prediction is biologically plausible.

However, the plausibility comes from the drug class, not from evidence on fluticasone furoate itself. The model score is high, but none of the supplied studies evaluate this drug for eczema. Note also that the Canadian products are inhaled or intranasal forms, so a skin formulation and route would need separate consideration.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [19571596](https://pubmed.ncbi.nlm.nih.gov/19571596/) | 2009 | Review | Neuroimmunomodulation | Reviews adrenal suppression (HPA axis effects) with intranasal corticosteroids in allergic rhinitis, which often coexists with asthma and atopic dermatitis. It does not assess efficacy in eczema. |
| [40066386](https://pubmed.ncbi.nlm.nih.gov/40066386/) | 2025 | Case report | Indian J Otolaryngol Head Neck Surg | Case study of allergen immunotherapy in a patient with autoimmune disease. It is not about fluticasone furoate for eczema. |

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02298589 | AVAMYS | FLUTICASONE FUROATE | Marketed |
| 02408872 | BREO ELLIPTA | FLUTICASONE FUROATE; VILANTEROL (VILANTEROL TRIFENATATE) | Marketed |
| 02444186 | BREO ELLIPTA | FLUTICASONE FUROATE; VILANTEROL (VILANTEROL TRIFENATATE) | Marketed |
| 02446561 | ARNUITY ELLIPTA | FLUTICASONE FUROATE | Marketed |
| 02446588 | ARNUITY ELLIPTA | FLUTICASONE FUROATE | Marketed |
| 02474522 | TRELEGY ELLIPTA | FLUTICASONE FUROATE; UMECLIDINIUM (UMECLIDINIUM BROMIDE); VILANTEROL (VILANTEROL TRIFENATATE) | Marketed |
| 02515776 | TRELEGY ELLIPTA | FLUTICASONE FUROATE; UMECLIDINIUM (UMECLIDINIUM BROMIDE); VILANTEROL (VILANTEROL TRIFENATATE) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

DINs 02474522 and 02515776 are for TRELEGY ELLIPTA. The table above lists each DIN with its current status in the DPD.

<!-- review:begin ca-lic-20261124b-fluticasone_furoate-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Two further DINs (02474522 and 02515776) are for TRELEGY ELLIPTA." Reworded without the reference to the earlier licence table, which showed only some of the DINs (and without its counts); the products named are unchanged. The table under Canada Market Information is now generated from the Health Canada DPD data and lists every DIN in the data with its current status. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261124b-fluticasone_furoate-1 -->

<!-- review:begin ca-lic-20261201s-fluticasone_furoate-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All 7 licences are currently valid." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-fluticasone_furoate-1 -->

<!-- review:begin ca-lsmpc-20261225-fluticasone_furoate-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for AVAMYS (DIN 02298589), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> AVAMYS (fluticasone furoate nasal spray) is indicated for the treatment of the symptoms of seasonal and perennial allergic rhinitis in patients 2 years of age and older.

Source: [AVAMYS — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00063816.PDF), section 1 INDICATIONS; DIN 02298589; product monograph date 2021-12-02; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-fluticasone_furoate-1 -->

<!-- review:begin ca-lsmpcfr-20261225-fluticasone_furoate-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for AVAMYS (DIN 02298589), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> AVAMYS (furoate de fluticasone en vaporisateur nasal) est indiqué pour le traitement des symptômes de la rhinite allergique saisonnière ainsi que de la rhinite allergique apériodique chez les patients de 2 ans et plus.

Source: [AVAMYS — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00071669.PDF), section 1 INDICATIONS (French product monograph); DIN 02298589; product monograph date 2021-12-02; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-fluticasone_furoate-1 -->

## Safety Considerations

- **Contraindication signals from the knowledge graph** (drug–disease links, not label text): measles, herpes simplex keratitis, varicella zoster infection, fungal infections, dermatophytosis, pulmonary tuberculosis, parasitic and other infectious diseases, ocular hypertension, glaucoma, adrenocortical insufficiency, Addison disease, adrenal gland hyperfunction, Cushing syndrome, and diseases of the upper and lower respiratory tract, nasal cavity and paranasal sinuses.
- **Adrenal suppression**: the supplied review (PMID 19571596) discusses HPA-axis suppression with intranasal corticosteroids. This is relevant if the drug were used on large areas of skin or over long periods.
- **Drug interactions**: no interaction records were found.

Please refer to the package insert for full warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a model score and class-level plausibility only (Evidence Level L5). There are no registered trials and no literature testing fluticasone furoate in atopic eczema. Established topical corticosteroids already exist for this condition, and the licensed products are not skin formulations.

**To proceed, the following is needed:**
- Direct clinical or preclinical evidence of fluticasone furoate in atopic eczema
- Detailed mechanism of action data
- Package insert warnings and contraindications from Health Canada (currently missing)
- Assessment of a suitable topical formulation and route, and of systemic exposure and adrenal suppression risk
- Comparison with existing topical corticosteroids to show added value

**Note on other predicted indications:** Of the other seven predictions, bronchitis has the most indirect support (a COPD triple-therapy RCT, a chronic cough cohort study with fluticasone furoate, and an asthma RCT). It is best treated as a research question rather than a candidate for development. The remaining predictions have no supporting trials or literature.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Fluticasone Furoate Ellipta (fluticasone furoate) prescribing information, Prasco Laboratories](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d3e797fc-2636-49a0-b89e-5246b18ee440) |
| 2026-11-24 | Reworded: "Two further DINs (02474522 and 02515776) are for TRELEGY ELLIPTA." | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-01 | „All 7 licences are currently valid.“ → „The table above lists each DIN with its current status in the DPD.“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for AVAMYS added as a quotation | Added a sourced section | [AVAMYS — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00063816.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for AVAMYS added as a quotation | Added a sourced section | [AVAMYS — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00071669.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

