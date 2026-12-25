---
layout: default
title: Ethambutol
parent: Model Prediction Only (L5)
nav_order: 361
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
monitor_inn: "Ethambutol"
predicted_indications: ["epiglottitis", "laryngitis", "meningococcal infection", "peritonitis", "infectious otitis media"]
description: "Ethambutol: predicted new indication Epiglottitis (evidence level L5). In Canada: 2 DINs (2 marketed)"
---

# Ethambutol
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

## Ethambutol: Epiglottitis
{: .text-alpha }

## One-Sentence Summary

Ethambutol is an anti-mycobacterial drug originally used to treat pulmonary tuberculosis.
The TxGNN model predicts it may be effective for **epiglottitis**,
but there are currently **no registered clinical trials** and only **1 publication** (a retrospective case series on laryngeal tuberculosis), so the evidence rests essentially on model prediction.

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

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of ethambutol as: Arabinosyltransferase A inhibitor ([ChEMBL CHEMBL3140361 (ethambutol hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3140361), CC BY-SA 3.0; accessed 2026-12-01.) Based on general knowledge, ethambutol is a bacteriostatic anti-mycobacterial agent that is understood to inhibit arabinosyl transferase and so block synthesis of the cell-wall arabinogalactan. It is a standard component of multi-drug tuberculosis regimens.

The only linked publication describes laryngeal tuberculosis, in which the epiglottis was one of the affected sites. Ethambutol was part of the treatment there. This suggests the high prediction score reflects an anatomical association with tuberculosis, not a true epiglottitis indication.

Typical epiglottitis is caused by organisms such as *Haemophilus influenzae* type b and streptococci. Ethambutol has no activity against these. The prediction is therefore mechanistically weak, except for the rare tuberculous subset, which is essentially the original tuberculosis indication at a different site.

Other predicted indications were also reviewed:

| Rank | Predicted Indication | Score | Evidence Level | Assessment |
|------|------|------|------|------|
| 2 | Laryngitis | 0.9971 | L5 | Relevant only to tuberculous or nontuberculous mycobacterial laryngitis. Evidence is case reports and small series, and several retrieved papers are off-topic. |
| 3 | Meningococcal infection | 0.9963 | L5 | No evidence. *Neisseria meningitidis* lacks the mycobacterial target and has effective standard therapy. |
| 4 | Peritonitis | 0.9920 | L3 | Supported for tuberculous peritonitis within standard combination therapy (including a systematic review, PMID 16197489). This extends the existing TB indication to an extrapulmonary site. |
| 5 | Infectious otitis media | 0.9906 | L5 | No evidence. The common pathogens lack the target. |

Of the five, tuberculous peritonitis has the most support, though it is an extension of the existing indication, not new repurposing.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [2806495](https://pubmed.ncbi.nlm.nih.gov/2806495/) | 1989 | Case series (retrospective) | Eur Respir J | 41 cases of laryngeal tuberculosis (1975–1985). The epiglottis was among the affected sites, and patients were treated with isoniazid, rifampicin, ethambutol and other agents. |

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00247960 | ETIBI | ETHAMBUTOL HYDROCHLORIDE | Marketed |
| 00247979 | ETIBI | ETHAMBUTOL HYDROCHLORIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-ethambutol-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for ETIBI (DIN 00247960), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> ETIBI (ethambutol) is indicated in combination with other antituberculosis medications for:
> • Treatment of all forms of tuberculosis, including tuberculous meningitis, caused by Mycobacterium tuberculosis.

Source: [ETIBI — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082029.PDF), section 1 INDICATIONS; DIN 00247960; product monograph date 2025-09-26; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-ethambutol-1 -->

<!-- review:begin ca-lsmpcfr-20261225-ethambutol-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for ETIBI (DIN 00247960), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> ETIBI (éthambutol) est indiqué en association avec d'autres médicaments antituberculeux pour :
> • Le traitement de toutes les formes de tuberculose, y compris la méningite tuberculeuse, causées par Mycobacterium tuberculosis.

Source: [ETIBI — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082030.PDF), section 1 INDICATIONS (French product monograph); DIN 00247960; product monograph date 2025-09-26; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-ethambutol-1 -->

## Safety Considerations

- **Disease associations from the knowledge graph** (these come from graph contraindication edges, not package insert text): kidney disease, pyoureter, gout, diabetic retinopathy, diabetic cataract, and optic neuritis.
- **Drug Interactions**: 100 interactions were identified in total. The main moderate-level interactions are with metronidazole, picosulfuric acid, naltrexone, rosuvastatin, simvastatin, tinidazole, and aluminum hydroxide. Others, with the level listed as unknown, include proton pump inhibitors (omeprazole, pantoprazole, lansoprazole), corticosteroids (prednisone, prednisolone, hydrocortisone), morphine, vancomycin, and ranitidine.

Package insert warnings and contraindications were not available for this report. Please refer to the package insert for complete safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The predicted indication of epiglottitis has no registered trials and only one retrospective case series, which concerns laryngeal tuberculosis, not typical bacterial epiglottitis. Ethambutol is not expected to be active against the usual causative organisms, so the high model score is probably not clinically meaningful.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from Health Canada, as this is a blocking gap for safety screening
- Confirmed mechanism of action data from DrugBank
- Approved indication text and dosage form for the Canadian DINs
- If pursuing this direction, redefine the question toward tuberculous infection of the larynx or peritoneum, where ethambutol already has a role within combination therapy
- Attention to ocular toxicity (optic neuritis) and renal function in any further evaluation, in light of the graph-derived contraindications

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | "Currently, detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL3140361 (ethambutol hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3140361) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for ETIBI added as a quotation | Added a sourced section | [ETIBI — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082029.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for ETIBI added as a quotation | Added a sourced section | [ETIBI — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082030.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

