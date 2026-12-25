---
layout: default
title: Metronidazole
parent: Model Prediction Only (L5)
nav_order: 611
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-15
monitor_inn: "Metronidazole"
predicted_indications: ["pneumocystosis", "punctate epithelial keratoconjunctivitis", "ulcerative proctosigmoiditis", "nocardiosis", "postmenopausal atrophic vaginitis", "Cryptococcal meningitis", "papillary conjunctivitis", "myiasis", "cap polyposis", "ulceration of vulva"]
description: "Metronidazole: predicted new indication Pneumocystosis (evidence level L5). In Canada: 18 DINs (18 marketed)"
---

# Metronidazole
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

## Metronidazole: Pneumocystosis
{: .text-alpha }

## One-Sentence Summary

Metronidazole is an antimicrobial originally used for anaerobic bacterial infections, giardiasis, bacterial vaginosis and rosacea.
The TxGNN model predicts it may be effective for **pneumocystosis**, with a very high score, but **no clinical trials** and only **10 publications** (mostly general reviews and case reports, none showing metronidazole activity against Pneumocystis) are available.
The prediction is therefore best treated as a computational signal rather than an evidence-backed lead.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Pneumocystosis |
| TxGNN Prediction Score | 0.9999 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 18 of 18) |
| Number of DINs | 18 (marketed: 18) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for metronidazole: "Metronidazole, a nitroimidazole, exerts antibacterial effects in an anaerobic environment against most obligate anaerobes. Once metronidazole enters the organism by passive diffusion and activated in the cytoplasm of susceptible anaerobic bacteria, it is reduced; this process includes intra-cellular electron transport donors such as ferredoxin and transfer of an electron to the nitro group of the metronidazole leading to formation of a short-lived nitroso free radical." ([DailyMed: metronidazole prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=49360d6f-c8b3-420e-af75-154cf7b05255), label version 2026-11-02; accessed 2026-11-19.) Based on general pharmacology, metronidazole is a nitroimidazole that is activated by reduction of its nitro group in anaerobic bacteria and protozoa, producing DNA-damaging radicals. Its efficacy in anaerobic infections and protozoal diseases such as giardiasis is well established.

The link to pneumocystosis is weak. Pneumocystis is a fungus and lacks this reductive activation pathway. The retrieved literature consists of general antiparasitic reviews, HIV opportunistic infection overviews and case reports in which metronidazole was given for a coexisting infection such as amoebiasis. None of it shows metronidazole efficacy against Pneumocystis. The high score is probably driven by network proximity to antiprotozoal and anti-infective drugs rather than a true mechanistic fit. The standard treatment cited in the literature is trimethoprim-sulfamethoxazole.

Other predictions in the list have more plausible biology, though still limited evidence:
- **Cap polyposis** (L3): case reports and small series describe remission with metronidazole, possibly through anti-inflammatory action.
- **Ulceration of vulva** (L3): metronidazole has an established role in vulvar Crohn's disease and genital amebiasis, with a 22-patient retrospective study and a systematic review.
- **Ulcerative proctosigmoiditis** (L4): plausible through gut dysbiosis, but evidence is indirect.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [1545596](https://pubmed.ncbi.nlm.nih.gov/1545596/) | 1992 | Review | Mayo Clinic Proceedings | General review of antiparasitic agents; no Pneumocystis-specific data for metronidazole |
| [7355683](https://pubmed.ncbi.nlm.nih.gov/7355683/) | 1980 | Review | American Family Physician | Lists metronidazole for amoebiasis and trichomoniasis; trimethoprim-sulfamethoxazole for Pneumocystis pneumonia |
| [1782741](https://pubmed.ncbi.nlm.nih.gov/1782741/) | 1991 | Review | Clinical Pharmacokinetics | Pharmacokinetic rationale for antiprotozoal therapy |
| [2996829](https://pubmed.ncbi.nlm.nih.gov/2996829/) | 1985 | Review | Clinical Pharmacy | Treatment of AIDS infectious complications, including Pneumocystis carinii pneumonia |
| [26518395](https://pubmed.ncbi.nlm.nih.gov/26518395/) | 2015 | Review | Topics in Antiviral Medicine | Overview of HIV-related opportunistic infections |
| [6771863](https://pubmed.ncbi.nlm.nih.gov/6771863/) | 1980 | Review | Reviews of Infectious Diseases | Critique of antimicrobial prophylaxis trials |
| [6282154](https://pubmed.ncbi.nlm.nih.gov/6282154/) | 1982 | Case report | American Review of Respiratory Disease | Pneumocystis and cytomegalovirus pneumonia in a patient previously treated with metronidazole for diarrhoea |
| [2338506](https://pubmed.ncbi.nlm.nih.gov/2338506/) | 1990 | Case report | Kansenshogaku Zasshi | Two AIDS patients; metronidazole used for amoebic dysentery, with Pneumocystis pneumonia as a separate problem |
| [16496064](https://pubmed.ncbi.nlm.nih.gov/16496064/) | 2005 | Case report | J Formos Med Assoc | Colon perforation with peritonitis in an AIDS patient with cytomegalovirus and amoebic colitis |
| [42178576](https://pubmed.ncbi.nlm.nih.gov/42178576/) | 2026 | Case report | J Med Case Reports | Streptococcus intermedius cerebellar abscess as first presentation of sarcoidosis |

Clinical trials: currently no related clinical trials registered.

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00545066 | APO-METRONIDAZOLE TABLETS | METRONIDAZOLE | Marketed |
| 00783137 | PMS-METRONIDAZOLE | METRONIDAZOLE | Marketed |
| 00870420 | METRONIDAZOLE INJECTION, USP | METRONIDAZOLE | Marketed |
| 01926829 | FLAGYSTATIN | METRONIDAZOLE; NYSTATIN | Marketed |
| 02092832 | METROGEL 0.75% | METRONIDAZOLE | Marketed |
| 02125226 | NIDAGEL | METRONIDAZOLE | Marketed |
| 02156091 | NORITATE | METRONIDAZOLE | Marketed |
| 02246962 | PYLERA | BISMUTH OXIDE (BISMUTH SUBCITRATE POTASSIUM); METRONIDAZOLE; TETRACYCLINE HYDROCHLORIDE | Marketed |
| 02248562 | APO-METRONIDAZOLE | METRONIDAZOLE | Marketed |
| 02297809 | METROGEL 1% | METRONIDAZOLE | Marketed |
| 02470284 | AURO-METRONIDAZOLE | METRONIDAZOLE | Marketed |
| 02518767 | METRONIDAZOLE | METRONIDAZOLE | Marketed |
| 02519755 | M-METRONIDAZOLE | METRONIDAZOLE | Marketed |
| 02534592 | METRONIDAZOLE | METRONIDAZOLE | Marketed |
| 02535807 | MINT-METRONIDAZOLE | METRONIDAZOLE | Marketed |
| 02564343 | PMS-METRONIDAZOLE GEL | METRONIDAZOLE | Marketed |
| 02567342 | TARO-METRONIDAZOLE GEL | METRONIDAZOLE | Marketed |
| 02567350 | TARO-METRONIDAZOLE GEL | METRONIDAZOLE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The table above lists each DIN with its current status in the DPD. Others include injection, gel and combination-brand products such as NIDAGEL and PYLERA.

<!-- review:begin ca-lic-20261106-metronidazole-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Fifteen valid single-ingredient licences are listed in total; the table shows the first five." Removed: it described the products as single-ingredient or combination products in a way that did not match the Health Canada DPD data (the Health Canada Drug Product Database as of 2026-11-06). Revised 2026-11-24: the number of DINs and any reference to the earlier licence table, which showed only some of the DINs, were removed from the corrected sentence; the Quick Overview and the table under Canada Market Information show the current number and status of DINs. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261106-metronidazole-1 -->

---

<!-- review:begin ca-lsmpc-20261225-metronidazole-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for APO-METRONIDAZOLE TABLETS (DIN 00545066), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> APO-METRONIDAZOLE TABLETS (Metronidazole Tablets) is indicated for:

Source: [APO-METRONIDAZOLE TABLETS — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084527.PDF), section 1 INDICATIONS; DIN 00545066; product monograph date 2026-04-20; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-metronidazole-1 -->

<!-- review:begin ca-lsmpcfr-20261225-metronidazole-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for APO-METRONIDAZOLE TABLETS (DIN 00545066), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> APO-METRONIDAZOLE TABLETS (comprimés de métronidazole) est indiqué pour :

Source: [APO-METRONIDAZOLE TABLETS — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084692.PDF), section 1 INDICATIONS (French product monograph); DIN 00545066; product monograph date 2026-04-20; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-metronidazole-1 -->

## Safety Considerations

**Contraindication-related conditions (knowledge graph, not label text):** liver failure, liver disease, epilepsy, kidney disease, haematological disease, neutropenia, leukopenia, agranulocytosis, blood coagulation disease, peripheral neuropathy and other peripheral nervous system disease, brain disease, optic nerve disease, visual pathway disease, congestive heart failure, diabetes mellitus, diabetic ketoacidosis, gout, gallbladder disease, dermatitis, substance abuse/dependence, non-infectious meningitis, and pyoureter.

**Drug interactions:** 100 interactions were identified; the first 20 reviewed include:
- **Major:** ethanol
- **Moderate:** paclitaxel, adalimumab, trastuzumab emtansine, ethinylestradiol, estradiol, butalbital, amiodarone, celecoxib, amobarbital, loperamide
- **Minor:** abiraterone, tramadol, famotidine, salbutamol, alfuzosin, amisulpride, amitriptyline, anagrelide, propofol

Please refer to the package insert for official warnings and contraindications, as label text was not available for this report.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a model score alone. There are no trials, the biology does not fit (Pneumocystis is a fungus), and the literature does not show metronidazole benefit. Standard therapy already exists.

**To proceed, the following is needed:**
- Direct preclinical or clinical evidence of metronidazole activity against Pneumocystis (none currently exists in the data)
- Mechanism of action data and the Canadian package insert warnings and contraindications
- Consideration of better-supported candidates from the same prediction list (cap polyposis and vulvar ulceration, both L3) as research questions, ideally with controlled studies

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "single-ingredient"; revised 2026-11-24 to remove the DIN count and the reference to the earlier licence table | Corrected (revised 2026-11-24; earlier version kept in the record) | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available from the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: metronidazole prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=49360d6f-c8b3-420e-af75-154cf7b05255) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for APO-METRONIDAZOLE TABLETS added as a quotation | Added a sourced section | [APO-METRONIDAZOLE TABLETS — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084527.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for APO-METRONIDAZOLE TABLETS added as a quotation | Added a sourced section | [APO-METRONIDAZOLE TABLETS — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084692.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

