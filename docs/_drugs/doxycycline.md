---
layout: default
title: Doxycycline
parent: Model Prediction Only (L5)
nav_order: 305
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-25
description: "Doxycycline: predicted new indication Punctate epithelial keratoconjunctivitis (evidence level L5). Approved use: Bronchitis, acne, bacterial pneumonia, anthrax…"
monitor_inn: "DOXYCYCLINE"
predicted_indications: ["punctate epithelial keratoconjunctivitis", "otitis externa", "postinfectious vasculitis", "post-bacterial disorder", "post-infectious syndrome", "infective urethral stricture", "Chagas cardiomyopathy", "infection-related hemolytic uremic syndrome", "exposure keratitis", "chronic gingivitis"]
---

# Doxycycline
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

## Doxycycline: From Bacterial Infections to Punctate Epithelial Keratoconjunctivitis
{: .text-alpha }

## One-Sentence Summary

Doxycycline is a tetracycline antibiotic originally used for infections such as bronchitis, bacterial pneumonia, acne, anthrax, gonorrhea and chlamydia-type infections.
The TxGNN model predicts it may be useful for **post-bacterial disorder** (the highest-ranked prediction that has registered clinical trials), with **11 clinical trials** supporting this direction, although most of them test infection prevention rather than a post-bacterial disorder as such.
The top-scoring prediction, punctate epithelial keratoconjunctivitis, has only a single 1992 case report behind it.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Bronchitis, acne, bacterial pneumonia, anthrax, gonorrhea and other bacterial infections (the Canadian licence records contain no indication text) |
| Predicted New Indication | Punctate epithelial keratoconjunctivitis |
| TxGNN Prediction Score | 0.9994 (rank 1); 0.9989 (post-bacterial disorder) |
| Evidence Level | L5 for rank 1 (a single case report); L1 for post-bacterial disorder (as graded in the compiled data, though the indication fit is loose) |
| Canada Market Status | Marketed (marketed DINs: 18 of 20; dormant: 2) |
| Number of DINs | 20 (marketed: 18) |
| Recommended Decision | Hold for rank 1; Proceed with Guardrails for post-bacterial disorder |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for doxycycline: "Doxycycline inhibits bacterial protein synthesis by binding to the 30S ribosomal subunit. Doxycycline has bacteriostatic activity against a broad range of Gram-positive and Gram-negative bacteria." ([DailyMed: Doxycyclate Hyclate (doxycycline hyclate) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4dc319c1-b7ef-40e4-9e66-fb24cfdefea8), label version 2026-07-09; accessed 2026-11-19.) Based on what is known, doxycycline is a broad-spectrum tetracycline antibiotic with proven efficacy against many bacterial infections, including chlamydia, gonorrhea, syphilis-related organisms, rickettsial infections and brucellosis. It is also known to have anti-inflammatory and matrix metalloproteinase (MMP)-inhibiting effects.

For **punctate epithelial keratoconjunctivitis**, the link is that doxycycline treats chlamydial conjunctivitis and may calm ocular-surface inflammation. The only supporting paper, however, is a 1992 report of two patients whose punctate keratitis persisted after chlamydial conjunctivitis had resolved. It offers no controlled evidence that doxycycline treats the keratitis.

For **post-bacterial disorder**, the registered trials mainly test doxycycline as post-exposure prophylaxis (doxy-PEP) to prevent bacterial sexually transmitted infections, plus prevention of relapsing fever and treatment of chlamydia-induced reactive arthritis. This is prevention of bacterial infection rather than treatment of a post-bacterial condition, so the disease label is only loosely mapped to the trials and the indication fit should be confirmed.

---

## Clinical Trial Evidence

The rank 1 prediction (punctate epithelial keratoconjunctivitis) has no registered clinical trials. The table below shows trials linked to the rank 4 prediction, post-bacterial disorder.

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00237016](https://clinicaltrials.gov/study/NCT00237016) | Phase 2/3 | Completed | 140 | Double-blind, placebo-controlled trial of post-exposure doxycycline to prevent tick-borne relapsing fever |
| [NCT00351273](https://clinicaltrials.gov/study/NCT00351273) | Phase 3 | Completed | 42 | 6-month combination antibiotics for chlamydia-induced reactive arthritis lasting more than 6 months |
| [NCT03980223](https://clinicaltrials.gov/study/NCT03980223) | Phase 4 | Completed | 641 | Doxy-PEP to reduce gonorrhea, chlamydia and syphilis in PrEP users and men with HIV who have sex with men |
| [NCT04050540](https://clinicaltrials.gov/study/NCT04050540) | Phase 4 | Completed | 449 | Doxy-PEP to reduce bacterial STIs among Kenyan women taking HIV PrEP |
| [NCT01207739](https://clinicaltrials.gov/study/NCT01207739) | Phase 4 | Completed | 280 | Prolonged oral antibiotic strategies after IV ceftriaxone in persistent Lyme disease |
| [NCT04067011](https://clinicaltrials.gov/study/NCT04067011) | Phase 2 | Completed | 210 | Drug-vaccine interaction study of AV7909 with ciprofloxacin or doxycycline (pharmacokinetics and immunogenicity); not directly about this indication |
| [NCT06468462](https://clinicaltrials.gov/study/NCT06468462) | Phase 4 | Recruiting | 2900 | WHO-recommended periodic presumptive treatment vs doxy-PEP for STI control in men who have sex with men in Kenya |
| [NCT04762134](https://clinicaltrials.gov/study/NCT04762134) | Not applicable | Recruiting | 560 | Randomized trial of doxycycline chemoprophylaxis for STIs in gay, bisexual and other men who have sex with men (Canada) |
| [NCT06069141](https://clinicaltrials.gov/study/NCT06069141) | Not applicable | Recruiting | 688 | Single-dose benzathine penicillin G with or without doxycycline for early syphilis in people living with HIV |
| [NCT07397403](https://clinicaltrials.gov/study/NCT07397403) | Phase 4 | Recruiting | 400 | Efficacy and safety of doxy-PEP against gonorrhea, chlamydia and syphilis in Bangkok |

---

## Literature Evidence

The rank 4 prediction has no linked literature. The table below shows the single paper behind the rank 1 prediction.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [1424659](https://pubmed.ncbi.nlm.nih.gov/1424659/) | 1992 | Case report | Cornea | Two patients with chlamydial follicular conjunctivitis treated with tetracycline or doxycycline had resolution of follicles, then developed recurrent punctate epithelial keratitis |

---

## Canada Market Information

The licences are single-ingredient products and are currently valid in Canada; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. The compiled data contain no dosage form or indication text for them.

<!-- review:begin ca-lic-20261125b-doxycycline-1 -->

> **Review correction (2026-11-25)**: Originally stated: "Seventeen single-ingredient licences are currently valid in Canada." Corrected: DINs marketed after the March 2026 DPD extract were added to the evidence for this page (same matching rule as the original collector), so the earlier count no longer applies. The current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261125b-doxycycline-1 -->

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00725250 | TEVA-DOXYCYCLINE | DOXYCYCLINE (DOXYCYCLINE HYCLATE) | Marketed |
| 00740713 | APO-DOXY | DOXYCYCLINE (DOXYCYCLINE HYCLATE) | Marketed |
| 00860751 | DOXYCIN TAB 100MG | DOXYCYCLINE (DOXYCYCLINE HYCLATE) | Marketed |
| 00874256 | APO-DOXY-TABS | DOXYCYCLINE (DOXYCYCLINE HYCLATE) | Marketed |
| 00887064 | DOXYTAB | DOXYCYCLINE (DOXYCYCLINE HYCLATE) | Marketed |
| 02158574 | TEVA-DOXYCYCLINE | DOXYCYCLINE (DOXYCYCLINE HYCLATE) | Marketed |
| 02247104 | PMS-DOXYCYCLINE | DOXYCYCLINE (DOXYCYCLINE HYCLATE) | Marketed |
| 02375885 | APPRILON | DOXYCYCLINE (DOXYCYCLINE MONOHYDRATE) | Marketed |
| 02512645 | APO-DOXYCYCLINE MR | DOXYCYCLINE (DOXYCYCLINE MONOHYDRATE) | Marketed |
| 02528568 | JAMP DOXYCYCLINE | DOXYCYCLINE (DOXYCYCLINE HYCLATE) | Marketed |
| 02528940 | JAMP DOXYCYCLINE CAPSULES | DOXYCYCLINE (DOXYCYCLINE HYCLATE) | Marketed |
| 02536250 | PRZ-DOXYCYCLINE | DOXYCYCLINE (DOXYCYCLINE HYCLATE) | Marketed |
| 02543478 | M-DOXYCYCLINE | DOXYCYCLINE (DOXYCYCLINE HYCLATE) | Marketed |
| 02554372 | JAMP DOXYCYCLINE TABLETS | DOXYCYCLINE (DOXYCYCLINE HYCLATE) | Marketed |
| 02556928 | AG-DOXYCYCLINE | DOXYCYCLINE (DOXYCYCLINE HYCLATE) | Marketed |
| 02558505 | NRA-DOXYCYCLINE | DOXYCYCLINE (DOXYCYCLINE HYCLATE) | Marketed |
| 02561115 | BIO-DOXYCYCLINE | DOXYCYCLINE (DOXYCYCLINE HYCLATE) | Marketed |
| 02561441 | DOXYCYCLINE FOR INJECTION USP | DOXYCYCLINE (DOXYCYCLINE HYCLATE) | Marketed |
| 02351234 | DOXYCYCLINE CAPSULES | DOXYCYCLINE (DOXYCYCLINE HYCLATE) | Dormant |
| 02351242 | DOXYCYCLINE TABLETS | DOXYCYCLINE (DOXYCYCLINE HYCLATE) | Dormant |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The licences also include **DOXYCYCLINE FOR INJECTION USP** (DIN 02561441), so an injectable form exists alongside the oral products.

<!-- review:begin ca-lic-20261124b-doxycycline-1 -->

> **Review correction (2026-11-24)**: Originally stated: "One further licence is **DOXYCYCLINE FOR INJECTION USP** (DIN 02561441)" Reworded without the reference to the earlier licence table, which showed only some of the DINs (and without its counts); the products named are unchanged. The table under Canada Market Information is now generated from the Health Canada DPD data and lists every DIN in the data with its current status. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261124b-doxycycline-1 -->

---

<!-- review:begin ca-lsmpc-20261225-doxycycline-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for TEVA-DOXYCYCLINE (DIN 00725250), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Teva-Doxycycline Capsules / Teva-Doxycycline Tablets (doxycycline hyclate) may be indicated for the treatment of:
> Pneumonia: Single and multilobe pneumonia and bronchopneumonia due to susceptible strains of Streptococcus pneunomiae and other Streptococcus spp., Staphylococcus spp., H. influenzae and Klebsiella pneumoniae.

Source: [TEVA-DOXYCYCLINE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00050482.PDF), section 1 INDICATIONS; DIN 00725250; product monograph date 2018-11-02; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-doxycycline-1 -->

<!-- review:begin ca-lsmpcfr-20261225-doxycycline-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for TEVA-DOXYCYCLINE (DIN 00725250), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Teva-Doxycycline (sous forme de comprimés ou de capsules d’hyclate de doxycycline) peut être indiqué pour le traitement des infections suivantes :
> Pneumonies : Pneumonie simple ou double et bronchopneumonie causées par les souches sensibles de Streptococcus pneumoniae et d’autres espèces du genre Streptococcus, du genre Staphylococcus, de H.

Source: [TEVA-DOXYCYCLINE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00050483.PDF), section 1 INDICATIONS (French product monograph); DIN 00725250; product monograph date 2018-11-02; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-doxycycline-1 -->

## Safety Considerations

- **Drug Interactions**: A screening query returned 100 interacting drugs. The first 20 reviewed include these:
  - **Major**: isotretinoin, acitretin, aminolevulinic acid
  - **Moderate**: aluminum hydroxide, aminophylline, amoxicillin, ampicillin, bedaquiline, balsalazide, attapulgite and others
  - **Minor**: acetazolamide, amiloride, bendroflumethiazide
- **Knowledge-graph contraindication signals** (not label text): *Clostridium difficile* colitis, perinatal necrotizing enterocolitis, and dyskinesia of the esophagus.
- **Prediction-specific concerns**:
  - Otitis externa: an in vitro study shows tetracycline cytotoxicity in human tympanic membrane fibroblasts, a concern for ear use.
  - Doxy-PEP: tetracycline resistance (for example in gonococci and *S. aureus*) and microbiome effects.
  - Infection-related hemolytic uremic syndrome: antibiotics in Shiga toxin-producing *E. coli* infection may raise HUS risk.

Please refer to the package insert for the official warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold for punctate epithelial keratoconjunctivitis (rank 1); Proceed with Guardrails for post-bacterial disorder (rank 4)**

**Rationale:**
- The top-scoring prediction rests on a single 1992 case report with no trials, so it cannot support action yet.
- Post-bacterial disorder has the strongest trial base (a completed Phase 2/3 trial, a completed Phase 3 trial and several Phase 4 trials). These trials mainly show prevention of bacterial infection, so the fit to a "post-bacterial disorder" is loose.
- Other predictions are weaker: chronic gingivitis has many periodontitis studies but they concern a different condition (L3), while Chagas cardiomyopathy has a negative preclinical result and infection-related hemolytic uremic syndrome has no evidence at all.

**To proceed, the following is needed:**
- Confirmation that the post-bacterial disorder label matches the conditions studied in the trials
- Package insert warnings and contraindications from Health Canada, which are currently missing and block safety screening
- Mechanism of action data
- A guardrail plan covering antimicrobial resistance, microbiome effects and drug interactions (especially retinoids)
- For gingivitis, verification of whether the periodontitis evidence applies, and for rank 1, controlled evidence in keratoconjunctivitis

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available for this drug" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Doxycyclate Hyclate (doxycycline hyclate) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4dc319c1-b7ef-40e4-9e66-fb24cfdefea8) |
| 2026-11-24 | Reworded: "One further licence is **DOXYCYCLINE FOR INJECTION USP** (DIN 02561441)" | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-11-25 | Corrected: "Seventeen single-ingredient licences are currently valid in Canada." | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for TEVA-DOXYCYCLINE added as a quotation | Added a sourced section | [TEVA-DOXYCYCLINE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00050482.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for TEVA-DOXYCYCLINE added as a quotation | Added a sourced section | [TEVA-DOXYCYCLINE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00050483.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

