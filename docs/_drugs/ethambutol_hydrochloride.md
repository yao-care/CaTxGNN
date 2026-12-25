---
layout: default
title: Ethambutol Hydrochloride
parent: Model Prediction Only (L5)
nav_order: 422
evidence_level: L5
indication_count: 5
drugbank_id: DB00330
monitor_inn: "Ethambutol"
predicted_indications: ["epiglottitis", "laryngitis", "meningococcal infection", "peritonitis", "infectious otitis media"]
last_modified_at: 2026-12-23
description: "Ethambutol Hydrochloride: predicted new indication Epiglottitis (evidence level L5). In Canada: 2 DINs (2 marketed)"
---

# Ethambutol Hydrochloride
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **5** 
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

## Ethambutol Hydrochloride: Epiglottitis
{: .text-alpha }

## One-Sentence Summary

Ethambutol hydrochloride is an antimycobacterial drug that inhibits cell wall synthesis in mycobacteria.
The TxGNN model predicts it may be useful for **epiglottitis**, but the support is thin: **0 clinical trials** and **1 publication** (a case series on laryngeal tuberculosis, not on epiglottitis itself).

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Epiglottitis |
| TxGNN Prediction Score | 0.9990 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

Ethambutol inhibits the arabinosyl transferases (embA/B/C) of mycobacteria. This blocks arabinogalactan synthesis, a key component of the mycobacterial cell wall, so the drug acts only against mycobacteria.

The one cited paper describes laryngeal tuberculosis, in which the epiglottis was among the affected sites. In that setting ethambutol was part of a multi-drug antituberculous regimen. That is tuberculosis of the larynx, not epiglottitis in the usual sense, which is an acute bacterial infection typically caused by *Haemophilus influenzae* type b or streptococci. Ethambutol has no activity against these organisms.

The high TxGNN score most likely reflects the link to tuberculous laryngeal disease rather than true epiglottitis. No study cited in the data compiled for this report directly addresses epiglottitis. The evidence level is therefore L5 (model prediction only), and the mechanistic rationale for the predicted indication is weak.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [2806495](https://pubmed.ncbi.nlm.nih.gov/2806495/) | 1989 | Case series (retrospective) | Eur Respir J | 41 cases of laryngeal tuberculosis (1975–1985). The epiglottis was the second most frequent site after the true vocal cords. Patients were treated with multi-drug antituberculous regimens that included ethambutol. The study does not address epiglottitis. |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00247960 | ETIBI | ETHAMBUTOL HYDROCHLORIDE | Marketed |
| 00247979 | ETIBI | ETHAMBUTOL HYDROCHLORIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-ethambutol_hydrochloride-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for ETIBI (DIN 00247960), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> ETIBI (ethambutol) is indicated in combination with other antituberculosis medications for:
> • Treatment of all forms of tuberculosis, including tuberculous meningitis, caused by Mycobacterium tuberculosis.

Source: [ETIBI — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082029.PDF), section 1 INDICATIONS; DIN 00247960; product monograph date 2025-09-26; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-ethambutol_hydrochloride-1 -->

<!-- review:begin ca-lsmpcfr-20261225-ethambutol_hydrochloride-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for ETIBI (DIN 00247960), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> ETIBI (éthambutol) est indiqué en association avec d'autres médicaments antituberculeux pour :
> • Le traitement de toutes les formes de tuberculose, y compris la méningite tuberculeuse, causées par Mycobacterium tuberculosis.

Source: [ETIBI — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082030.PDF), section 1 INDICATIONS (French product monograph); DIN 00247960; product monograph date 2025-09-26; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-ethambutol_hydrochloride-1 -->

## Safety Considerations

Please refer to the package insert for safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
No clinical trial or publication directly studies ethambutol in epiglottitis. The only cited paper concerns laryngeal tuberculosis, which is an existing antimycobacterial use rather than a repurposing signal. Ethambutol is also not expected to act against the usual bacterial causes of epiglottitis.

**To proceed, the following is needed:**
- Direct clinical or microbiological evidence that ethambutol is effective in epiglottitis, rather than in tuberculosis of the larynx
- Review of the Health Canada package insert for warnings and contraindications, which are not yet available
- Detailed mechanism-of-action data with an assessment of whether the mechanism applies to the pathogens that cause epiglottitis

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for ETIBI added as a quotation | Added a sourced section | [ETIBI — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082029.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for ETIBI added as a quotation | Added a sourced section | [ETIBI — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082030.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

