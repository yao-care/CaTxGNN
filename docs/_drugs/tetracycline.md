---
layout: default
title: Tetracycline
parent: Model Prediction Only (L5)
nav_order: 903
drugbank_id: DB00759
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
monitor_inn: "Tetracycline"
predicted_indications: ["punctate epithelial keratoconjunctivitis", "chronic ethmoidal sinusitis", "chronic rhinosinusitis", "paranasal sinus neoplasm (disease)"]
description: "Tetracycline: predicted new indication Punctate epithelial keratoconjunctivitis (evidence level L5). In Canada: 2 DINs (2 marketed)"
---

# Tetracycline
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **4** 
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

## Tetracycline: Punctate epithelial keratoconjunctivitis
{: .text-alpha }

## One-Sentence Summary

Tetracycline is a broad-spectrum antibiotic originally used for infections such as urinary tract infection, bronchitis, pneumonia, acne, gonorrhea and conjunctivitis.
The TxGNN model predicts it may be effective for **punctate epithelial keratoconjunctivitis**,
but there are currently **0 clinical trials** and only **1 publication** (a 1992 case report that is indirect evidence), so the support is very limited.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Punctate epithelial keratoconjunctivitis |
| TxGNN Prediction Score | 0.9958 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of tetracycline as: Bacterial 70S ribosome inhibitor ([ChEMBL CHEMBL1440 (tetracycline): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1440), CC BY-SA 3.0; accessed 2026-11-19.) Based on known information, tetracycline is a member of the tetracycline antibiotic class. Its efficacy in bacterial infections, including chlamydial (trachoma/inclusion) conjunctivitis, is established, and mechanistically it may be applicable to punctate epithelial keratoconjunctivitis.

Punctate keratitis can follow chlamydial follicular conjunctivitis, which is already within tetracycline's established uses. Tetracyclines also have antibacterial activity against *Chlamydia*, as well as anti-inflammatory and matrix metalloproteinase (MMP)-inhibiting effects that could plausibly matter on the ocular surface.

The high score from the TxGNN model (deep learning) may reflect similarities the model learned between this disease and the existing conjunctivitis indications. It is not biological evidence and not a sign of direct evidence for this use.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [1424659](https://pubmed.ncbi.nlm.nih.gov/1424659/) | 1992 | Case report | Cornea | Two patients with chlamydial follicular conjunctivitis were treated with oral tetracycline or doxycycline, and the follicles resolved. Both later had recurrent bilateral punctate epithelial keratitis. This describes persistent keratitis after treatment, not a test of tetracycline for this condition. |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00580929 | TETRACYCLINE | TETRACYCLINE HYDROCHLORIDE | Marketed |
| 02246962 | PYLERA | BISMUTH OXIDE (BISMUTH SUBCITRATE POTASSIUM); METRONIDAZOLE; TETRACYCLINE HYDROCHLORIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-tetracycline-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for TETRACYCLINE (DIN 00580929), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> TETRACYCLINE (tetracycline hydrochloride capsules) is indicated for infections caused by the following microorganisms:
> • Rickettsiae (Rocky Mountain spotted fever, typhus fever and the typhus group, Q fever, rickettsialpox, tick fevers), M. pneumoniae (PPLO, Eaton agent), agents of psittacosis and ornithosis, agents of L. venereum and G. inguinale, and the spirochetal agent of relapsing fever (B. recurrentis).
> • The following gram-negative organisms: H. ducreyi (chancroid), P. pestis and P. tularensis, B.

Source: [TETRACYCLINE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084169.PDF), section 1 INDICATIONS; DIN 00580929; product monograph date 2026-03-17; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-tetracycline-1 -->

<!-- review:begin ca-lsmpcfr-20261225-tetracycline-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for TETRACYCLINE (DIN 00580929), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> TETRACYCLINE (capsules de chlorhydrate de tétracycline) est indiqué pour les infections causées par les micro-organismes suivants :
> • Rickettsiae (fièvre pourprée des montagnes Rocheuses, fièvre typhoïde et fièvre Q du groupe typhus, rickettsiose varicelliforme, fièvres à tiques), M. pneumoniae (mycoplasme, agent de Eaton), agents de psittacose et d’ornithose, agents de L. venereum et de G. inguinale et agent spirochétal de fièvres récurrentes (B. recurrentis).
> • Les organismes à Gram négatif suivants : H. ducreyi (chancre mou), P. pestis et P. tularensis, B.

Source: [TETRACYCLINE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084170.PDF), section 1 INDICATIONS (French product monograph); DIN 00580929; product monograph date 2026-03-17; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-tetracycline-1 -->

## Safety Considerations

- **Contraindication signals from the knowledge graph (not label text):** liver failure and liver disease, kidney disease and kidney failure, uremia, epilepsy, diabetes mellitus and diabetic ketoacidosis, neutropenia and agranulocytosis, G6PD deficiency, blood coagulation disease, *Clostridium difficile* colitis, gout, peripheral neuropathy, atrial fibrillation and atrioventricular block, respiratory failure, and others. These need confirmation against the Health Canada package insert.
- **Drug Interactions:** 100 interactions were identified in total; the first 20 are reviewed here.
  - **Major:** isotretinoin, acitretin, aminolevulinic acid
  - **Moderate:** ethinylestradiol, amoxicillin, ampicillin, aminophylline, atracurium, atovaquone, balsalazide, bismuth subcitrate potassium, aluminum hydroxide, sodium citrate, topical aminolevulinic acid, asparaginase (*E. coli* and *Erwinia* forms), attapulgite
  - **Minor:** acetazolamide, hydrochlorothiazide, amiloride

Please refer to the package insert for the full set of warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The only evidence is a single 1992 case report, which is indirect, and there are no registered trials. The high TxGNN score probably reflects proximity to existing conjunctivitis indications rather than real support for this use (L4).

**To proceed, the following is needed:**
- Direct clinical evidence of tetracycline (or an ocular formulation) in punctate epithelial keratoconjunctivitis
- Detailed mechanism of action data (MOA)
- Health Canada package insert warnings and contraindications, plus approved indication text for the two licences
- Route and formulation compatibility assessment, since an ocular route is likely needed
- Review of the knowledge-graph contraindication signals and major drug interactions

---

## Other Predicted Indications (Reference)

| Predicted Indication | TxGNN Score | Evidence Level | Evidence Summary | Recommendation |
|------|------|------|------|------|
| Chronic ethmoidal sinusitis | 0.9915 | L5 | One 2006 in vitro susceptibility study of streptococci; no trials | Hold |
| Chronic rhinosinusitis | 0.9915 | L5 | A Cochrane review, a 2023 meta-analysis of doxycycline, and other class-level papers; no tetracycline-specific trials | Research Question |
| Paranasal sinus neoplasm | 0.9910 | L5 | Model prediction only | Hold |

Chronic rhinosinusitis has the most supporting literature, but it is mostly about doxycycline and other class members rather than tetracycline itself.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not currently available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1440 (tetracycline): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1440) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for TETRACYCLINE added as a quotation | Added a sourced section | [TETRACYCLINE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084169.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for TETRACYCLINE added as a quotation | Added a sourced section | [TETRACYCLINE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084170.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

