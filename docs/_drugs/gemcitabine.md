---
layout: default
title: Gemcitabine
parent: Model Prediction Only (L5)
nav_order: 428
evidence_level: L5
indication_count: 8
last_modified_at: 2026-11-24
monitor_inn: "GEMCITABINE"
predicted_indications: ["rectum mucinous adenocarcinoma", "colon mucinous adenocarcinoma", "villoglandular endometrial endometrioid adenocarcinoma", "endometrial mixed adenocarcinoma", "endometrial mucinous adenocarcinoma", "cervical mucinous adenocarcinoma", "gallbladder mucinous adenocarcinoma", "mucin-rich endometrial endometrioid adenocarcinoma"]
description: "Gemcitabine: predicted new indication Rectum mucinous adenocarcinoma (evidence level L5). In Canada: 2 DINs (2 marketed)"
---

# Gemcitabine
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

## Gemcitabine: Rectum mucinous adenocarcinoma
{: .text-alpha }

## One-Sentence Summary

Gemcitabine is a cytotoxic nucleoside analog originally used for ovarian cancer.
The TxGNN model predicts it may be effective for **rectum mucinous adenocarcinoma**.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Rectum mucinous adenocarcinoma |
| TxGNN Prediction Score | 0.9977 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Proceed with Guardrails |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for gemcitabine: "Gemcitabine kills cells undergoing DNA synthesis and blocks the progression of cells through the G1/S-phase boundary. Gemcitabine is metabolized by nucleoside kinases to diphosphate (dFdCDP) and triphosphate (dFdCTP) nucleosides." ([DailyMed: Avgemsi (gemcitabine) prescribing information, Avyxa Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e11eeff7-bcaf-4bf1-8da8-88138e01af84), label version 2026-07-27; accessed 2026-11-19.) Based on known information, gemcitabine is a nucleoside (pyrimidine) analog that inhibits DNA synthesis and ribonucleotide reductase. Its efficacy in ovarian cancer has been established, and this cytotoxic mechanism is not tissue-specific, so it may be applicable to breast carcinoma.

The link is supported by clinical experience. Gemcitabine combined with paclitaxel has shown activity in metastatic breast cancer, and reviews describe single-agent response rates of 16% to 37% and higher rates in combination with platinum agents, taxanes, vinorelbine or anthracyclines. The very high TxGNN score is consistent with this body of evidence.

Several trials also enrol breast and ovarian cancer patients together (for example, carboplatin, gemcitabine and mifepristone), which reflects the shared use of this drug across both tumour types.

## Clinical Trial Evidence

The data include more than 30 trials. The most relevant are listed below. Three are Phase 3: the gemcitabine plus paclitaxel trial and two adjuvant/neoadjuvant trials. Only the first has a relevance grade of A, and its enrollment is not available in the data. Because of that missing detail, I could not confirm two completed Phase 3 RCTs, so the L1 level assigned in the source data should be checked.

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00006459](https://clinicaltrials.gov/study/NCT00006459) | Phase 3 | Completed | N/A | Gemcitabine plus paclitaxel vs paclitaxel in unresectable, locally recurrent or metastatic breast cancer |
| [NCT00093795](https://clinicaltrials.gov/study/NCT00093795) | Phase 3 | Completed | 4894 | Three adjuvant regimens in node-positive breast cancer, including dose-dense AC followed by paclitaxel plus gemcitabine |
| [NCT00408408](https://clinicaltrials.gov/study/NCT00408408) | Phase 3 | Unknown | 1206 | Neoadjuvant capecitabine or gemcitabine added to docetaxel before AC, with or without bevacizumab |
| [NCT00070278](https://clinicaltrials.gov/study/NCT00070278) | Phase 3 | Unknown | 800 | Neoadjuvant epirubicin/cyclophosphamide then paclitaxel with or without gemcitabine in poor-risk early breast cancer |
| [NCT00039546](https://clinicaltrials.gov/study/NCT00039546) | Phase 3 | Unknown | N/A | tAnGo: gemcitabine added to paclitaxel/epirubicin-based adjuvant therapy in ER/PgR-poor early breast cancer |
| [NCT00006007](https://clinicaltrials.gov/study/NCT00006007) | Phase 2 | Completed | 59 | Pemetrexed plus gemcitabine in metastatic breast cancer |
| [NCT00110084](https://clinicaltrials.gov/study/NCT00110084) | Phase 2 | Completed | 50 | Nab-paclitaxel plus gemcitabine in metastatic breast cancer |
| [NCT00244933](https://clinicaltrials.gov/study/NCT00244933) | Phase 2 | Completed | 19 | Gemcitabine plus genistein in stage IV breast cancer |
| [NCT06027268](https://clinicaltrials.gov/study/NCT06027268) | Phase 2 | Active, not recruiting | 36 | Trilaciclib, pembrolizumab, gemcitabine and carboplatin in metastatic triple-negative breast cancer |
| [NCT07528768](https://clinicaltrials.gov/study/NCT07528768) | Phase 2 | Not yet recruiting | 750 | Gemcitabine vs paclitaxel in women of African ancestry with metastatic triple-negative breast cancer |

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [40779028](https://pubmed.ncbi.nlm.nih.gov/40779028/) | 2025 | Phase 1 clinical study | Breast Cancer Res Treat | Carboplatin, gemcitabine and mifepristone in advanced breast and recurrent ovarian cancer |
| [15685819](https://pubmed.ncbi.nlm.nih.gov/15685819/) | 2004 | Review | Oncology (Williston Park) | Gemcitabine plus paclitaxel in metastatic breast cancer; response rate of 52% in phase II trials |
| [15685821](https://pubmed.ncbi.nlm.nih.gov/15685821/) | 2004 | Review | Oncology (Williston Park) | Gemcitabine with platinum agents gives significant clinical benefit and response rates |
| [15685820](https://pubmed.ncbi.nlm.nih.gov/15685820/) | 2004 | Review | Oncology (Williston Park) | Gemcitabine plus docetaxel, with partly non-overlapping toxicities |
| [14768404](https://pubmed.ncbi.nlm.nih.gov/14768404/) | 2003 | Review | Oncology (Williston Park) | Gemcitabine, anthracycline and taxane combinations in advanced breast cancer |
| [12138397](https://pubmed.ncbi.nlm.nih.gov/12138397/) | 2002 | Review | Semin Oncol | Single-agent response rates of 16% to 37%; role confirmed in about 20 phase II trials |
| [14754469](https://pubmed.ncbi.nlm.nih.gov/14754469/) | 2004 | Review | Clin Breast Cancer | Gemcitabine plus trastuzumab in HER2-positive metastatic breast cancer |
| [12057045](https://pubmed.ncbi.nlm.nih.gov/12057045/) | 2002 | Review | Clin Breast Cancer | Neoadjuvant gemcitabine in breast cancer |
| [12057039](https://pubmed.ncbi.nlm.nih.gov/12057039/) | 2002 | Preclinical | Clin Breast Cancer | Gemcitabine and trastuzumab in breast and lung cancer cell lines |
| [28961673](https://pubmed.ncbi.nlm.nih.gov/28961673/) | 2017 | Case report (adverse event) | Retina | Gemcitabine-induced retinopathy |

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02402831 | GEMCITABINE INJECTION | GEMCITABINE (GEMCITABINE HYDROCHLORIDE) | Marketed |
| 02412292 | GEMCITABINE INJECTION | GEMCITABINE (GEMCITABINE HYDROCHLORIDE) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-gemcitabine-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for GEMCITABINE INJECTION (DIN 02402831), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Pr
> Gemcitabine Injection (gemcitabine hydrochloride) is indicated for the:
> • Treatment of patients with locally advanced (non-resectable Stage II or Stage III) or metastatic (Stage IV) adenocarcinoma of the pancreas to achieve a Clinical Benefit Response (a composite measure of clinical improvement).
> • Treatment of patients with locally advanced or metastatic non-small cell lung cancer (NSCLC) as either a single agent or in combination with cisplatin.
> • Treatment of patients with Stage IV (locally advanced or metastatic) transitional cell carcinoma (TCC) of the bladder in combination with cisplatin.
> • Treatment, in combination with paclitaxel, of patients with unresectable, locally recurrent or metastatic breast cancer, who have good performance status and have relapsed following adjuvant anthracycline-based chemotherapy.

Source: [GEMCITABINE INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00078192.PDF), section 1 INDICATIONS; DIN 02402831; product monograph date 2025-01-03; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-gemcitabine-1 -->

<!-- review:begin ca-lsmpcfr-20261225-gemcitabine-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for GEMCITABINE INJECTION (DIN 02402831), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Pr
> Gemcitabine injectable (chlorhydrate de gemcitabine) est indiqué :
>  pour le traitement des patients atteints d’un adénocarcinome du pancréas au stade local avancé (stade II ou III non résécable) ou métastatique (stade IV) en vue d’obtenir une réponse clinique (un critère composite de l’amélioration clinique);

Source: [GEMCITABINE INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00078277.PDF), section 1 INDICATIONS (French product monograph); DIN 02402831; product monograph date 2025-01-03; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-gemcitabine-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Conventional cytotoxic (nucleoside analog / antimetabolite) |
| Myelosuppression Risk | Medium to high. Knowledge-graph contraindication links include thrombocytopenia, leukopenia and anaemia, so haematological monitoring is important |
| Emetogenicity Classification | Low to moderate |
| Monitoring Items | Complete blood count with differential, liver and renal function |
| Handling Protection | Must follow cytotoxic drug handling regulations |

Please also refer to the package insert warnings and precautions.

## Safety Considerations

- **Contraindication signals from the knowledge graph** (not label text): kidney disease, liver disease, gallbladder disease, thrombocytopenia, leukopenia, anaemia, macrocytic anaemia, interstitial lung disease, infectious disease, pyoureter, and haemolytic-uremic syndrome (including the typical form).
- **Drug interactions**: 100 interactions were recorded. The only graded ones are Naltrexone (Moderate) and Levofloxacin (Minor). The others are listed without a severity grade, including pantoprazole, omeprazole, lansoprazole, metformin, simvastatin, morphine, prednisone, aprepitant, palonosetron and vancomycin.
- **Literature signal**: a case report describes gemcitabine-induced retinopathy.

Please refer to the package insert for label warnings and contraindications.

## Conclusion and Next Steps

**Decision: Proceed with Guardrails**

**Rationale:**
Several Phase 2 and Phase 3 trials, plus multiple reviews, support gemcitabine-based regimens in breast cancer, and the drug is already marketed in Canada. The package insert safety information has not yet been reviewed, and the Canadian licences list no approved indication text, so the decision should be conditional.

**To proceed, the following is needed:**
- Review of Health Canada package insert warnings and contraindications
- Mechanism of action data from DrugBank
- Confirmation of the Phase 3 results (NCT00006459 enrollment and outcomes) to validate the evidence level
- Approved indication text and dosage forms for the two Canadian DINs
- A haematological monitoring plan, with attention to the myelosuppression signals
- A review of the interactions rated Moderate and the ungraded ones

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Avgemsi (gemcitabine) prescribing information, Avyxa Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e11eeff7-bcaf-4bf1-8da8-88138e01af84) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for GEMCITABINE INJECTION added as a quotation | Added a sourced section | [GEMCITABINE INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00078192.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for GEMCITABINE INJECTION added as a quotation | Added a sourced section | [GEMCITABINE INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00078277.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

