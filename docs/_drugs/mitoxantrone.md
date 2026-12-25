---
layout: default
title: Mitoxantrone
parent: Model Prediction Only (L5)
nav_order: 625
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
monitor_inn: "MITOXANTRONE"
predicted_indications: ["upper aerodigestive tract neoplasm", "small cell lung carcinoma", "primary pulmonary lymphoma", "well-differentiated fetal adenocarcinoma of the lung", "pulmonary blastoma", "head and neck cancer", "bladder exstrophy-epispadias-cloacal exstrophy complex"]
description: "Mitoxantrone: predicted new indication Upper aerodigestive tract neoplasm (evidence level L5). In Canada: 1 DIN (1 marketed)"
---

# Mitoxantrone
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

## Mitoxantrone: Upper aerodigestive tract neoplasm
{: .text-alpha }

## One-Sentence Summary

Mitoxantrone is an anthracenedione chemotherapy agent, originally used to treat acute myeloid leukemia (AML) and related myeloid malignancies.
The TxGNN model predicts it may be effective for **head and neck cancer**, the most developed of its eight predicted new indications. Support comes from **6 clinical trials** (1 completed Phase Ib, 1 Phase III not yet recruiting, 3 Phase II, 1 Phase IV imaging study) and **20 publications**, most of them older Phase II studies with modest activity.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Upper aerodigestive tract neoplasm |
| TxGNN Prediction Score | 0.9978 |
| Evidence Level | L5 (head and neck cancer); L4 for the broader upper aerodigestive tract category |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Proceed with Guardrails (head and neck cancer); Hold for the other predictions |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for mitoxantrone: "Mitoxantrone, a DNA-reactive agent that intercalates into deoxyribonucleic acid (DNA) through hydrogen bonding, causes crosslinks and strand breaks. Mitoxantrone also interferes with ribonucleic acid (RNA) and is a potent inhibitor of topoisomerase II, an enzyme responsible for uncoiling and repairing damaged DNA." ([DailyMed: mitoxantrone prescribing information, Meitheal Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1634528a-30c5-4309-acc8-4c0293ae14ae), label version 2026-09-01; accessed 2026-11-19.) Based on the supporting literature, mitoxantrone is a topoisomerase II inhibitor and DNA intercalator with a mechanism similar to the anthracyclines. This makes it cytotoxic to rapidly dividing cells. Its efficacy in AML is established.

Head and neck cancers, including squamous cell carcinoma, nasopharyngeal carcinoma and adenoid cystic carcinoma, are rapidly proliferating tumours that can respond to DNA-damaging chemotherapy. Historic Phase II trials of mitoxantrone in head and neck cancer showed modest activity, and response rates were low. Interest has recently revived with liposomal mitoxantrone, which has a completed Phase Ib study in recurrent/metastatic disease and several ongoing Phase II/III nasopharyngeal carcinoma trials.

The link is plausible, but it rests on a general cytotoxic class effect rather than a disease-specific mechanism. A randomized Phase III trial has not yet reported.

---

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT04902027](https://clinicaltrials.gov/study/NCT04902027) | Phase 1 | Completed | 45 | Single-arm Phase Ib of liposomal mitoxantrone in recurrent/metastatic head and neck cancer, evaluating safety and preliminary efficacy |
| [NCT05717764](https://clinicaltrials.gov/study/NCT05717764) | Phase 3 | Not yet recruiting | 500 | Randomized study of liposomal mitoxantrone plus capecitabine vs capecitabine alone in platinum-refractory recurrent/metastatic nasopharyngeal carcinoma |
| [NCT06472713](https://clinicaltrials.gov/study/NCT06472713) | Phase 2 | Recruiting | 32 | Single-arm study of liposomal mitoxantrone plus PD-1 blockade in previously treated recurrent/metastatic nasopharyngeal carcinoma |
| [NCT06892431](https://clinicaltrials.gov/study/NCT06892431) | Phase 2 | Not yet recruiting | 150 | JMT101 plus liposomal mitoxantrone in nasopharyngeal cancer after at least two prior lines of therapy; the contribution of mitoxantrone is hard to isolate |
| [NCT07070479](https://clinicaltrials.gov/study/NCT07070479) | Phase 2 | Recruiting | 208 | Bayesian adaptive trial of four regimens in PD-1-resistant nasopharyngeal carcinoma; one arm is liposomal mitoxantrone plus anti-PD-1, and mitoxantrone is not the primary agent |
| [NCT07354698](https://clinicaltrials.gov/study/NCT07354698) | Phase 4 | Not yet recruiting | 114 | Mitoxantrone as a lymph node tracer in transoral robotic thyroid cancer surgery (a diagnostic/surgical use, not antitumour) |

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [39952083](https://pubmed.ncbi.nlm.nih.gov/39952083/) | 2025 | Phase 1b study | Oral Oncology | Liposomal mitoxantrone in recurrent/metastatic head and neck squamous cell carcinoma, evaluating safety and efficacy |
| [11290867](https://pubmed.ncbi.nlm.nih.gov/11290867/) | 2001 | Phase II | Anti-Cancer Drugs | Ifosfamide plus mitoxantrone in recurrent/metastatic squamous cell carcinoma of the head and neck (22 patients) |
| [12045460](https://pubmed.ncbi.nlm.nih.gov/12045460/) | 2002 | Phase II | Anti-Cancer Drugs | Mitoxantrone plus cisplatin in recurrent/metastatic salivary gland malignancies (14 patients) |
| [8922205](https://pubmed.ncbi.nlm.nih.gov/8922205/) | 1996 | Phase II | Annals of Oncology | EORTC study of mitoxantrone in adenoid cystic carcinoma of the head and neck |
| [1650529](https://pubmed.ncbi.nlm.nih.gov/1650529/) | 1991 | Phase II | Am J Clin Oncol | Mitoxantrone 14 mg/m² in 19 patients with incurable head and neck carcinoma |
| [6511239](https://pubmed.ncbi.nlm.nih.gov/6511239/) | 1984 | Phase II | Investigational New Drugs | Mitoxantrone every 3 weeks in advanced head and neck cancer |
| [4066226](https://pubmed.ncbi.nlm.nih.gov/4066226/) | 1985 | Phase II | Investigational New Drugs | Southeastern Cancer Study Group trial; 53 evaluable patients with advanced squamous cell carcinoma |
| [6511243](https://pubmed.ncbi.nlm.nih.gov/6511243/) | 1984 | Phase II | Investigational New Drugs | Southwest Oncology Group trial; 1 partial response among 22 evaluable patients, with no significant antitumour activity and leukopenia and thrombocytopenia as the main toxicities |
| [34659878](https://pubmed.ncbi.nlm.nih.gov/34659878/) | 2021 | Review | Am J Cancer Res | Systemic therapies for salivary gland adenoid cystic carcinoma |
| [31324333](https://pubmed.ncbi.nlm.nih.gov/31324333/) | 2019 | Systematic review | Bulletin du Cancer | Systemic treatments for recurrent/metastatic adenoid cystic carcinoma of the head and neck |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02286300 | MITOXANTRONE INJECTION | MITOXANTRONE (MITOXANTRONE HYDROCHLORIDE) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-mitoxantrone-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for MITOXANTRONE INJECTION (DIN 02286300), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Mitoxantrone Injection, USP is indicated for:
>  chemotherapy in patients with metastatic carcinoma of the breast;

Source: [MITOXANTRONE INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00036608.PDF), section 1 INDICATIONS; DIN 02286300; product monograph date 2016-09-28; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-mitoxantrone-1 -->

<!-- review:begin ca-lsmpcfr-20261225-mitoxantrone-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for MITOXANTRONE INJECTION (DIN 02286300), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> La Mitoxantrone injectable, USP est destinée aux indications suivantes :
>  comme agent chimiothérapeutique chez des patients atteints d'un cancer du sein métastatique;

Source: [MITOXANTRONE INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00036651.PDF), section 1 INDICATIONS (French product monograph); DIN 02286300; product monograph date 2016-09-28; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-mitoxantrone-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Conventional cytotoxic (anthracenedione, topoisomerase II inhibitor) |
| Myelosuppression Risk | High (leukopenia and thrombocytopenia are the main toxicities reported in head and neck Phase II trials) |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | CBC with differential, liver function, and cardiac function (cardiotoxicity is a documented concern) |
| Handling Protection | Must follow cytotoxic drug handling regulations |

---

## Safety Considerations

- **Contraindications flagged in the knowledge graph** (these come from graph relationships, not label text): liver failure, liver disease, gallbladder disease, heart failure, thrombocytopenia, neutropenia, agranulocytosis, leukopenia, anaemia, macrocytic anaemia, epilepsy, infectious disease, fungal infectious disease, dermatophytosis.
- **Drug Interactions** (100 interactions recorded):
  - Major: dolasetron.
  - Moderate: clarithromycin, eliglustat, rolapitant.
  - Minor: levofloxacin.
  - Many others are of unknown severity, including metformin, amphotericin B, hydrocortisone, and several proton pump inhibitors.

Package insert warnings and contraindications were not available. Please refer to the Health Canada package insert for authoritative safety information.

---

## Other Predicted Indications

| Predicted Indication | Score | Evidence Level | Summary |
|------|------|------|------|
| Upper aerodigestive tract neoplasm | 0.9978 | L5 | No linked trials. Literature is indirect, consisting of reviews, pharmacokinetics, and small studies in nasopharyngeal and salivary gland cancers. |
| Small cell lung carcinoma | 0.9943 | L4 | No linked trials. Literature is preclinical or pharmacokinetic, and ABC transporter-mediated resistance is a concern. |
| Primary pulmonary lymphoma | 0.9941 | L4 | No dedicated trials. Only a small series of fludarabine plus mitoxantrone regimens in lung marginal zone lymphoma. |
| Well-differentiated fetal adenocarcinoma of the lung | 0.9937 | L5 | Model prediction only; no trials or literature. |
| Pulmonary blastoma | 0.9935 | L5 | Model prediction only; no trials or literature. |
| Bladder exstrophy-epispadias-cloacal exstrophy complex | 0.9900 | L5 | A congenital malformation with no plausible antineoplastic mechanism, so this is likely a prediction artifact. |

---

## Conclusion and Next Steps

**Decision: Proceed with Guardrails (head and neck cancer); Hold for the remaining predictions**

**Rationale:**
Head and neck cancer, particularly nasopharyngeal carcinoma, has the strongest repurposing signal. It has a completed Phase Ib study, a 2025 publication, and ongoing Phase II and Phase III trials of liposomal mitoxantrone. However, older Phase II trials showed low response rates, and the Phase III trial has not yet reported. The other predictions lack direct clinical evidence or are implausible.

**To proceed, the following is needed:**
- Results from the liposomal mitoxantrone Phase Ib study and the Phase III nasopharyngeal carcinoma trial
- Clarification of whether the liposomal formulation is available in Canada, since the Canadian product in the data (DIN 02286300) is a standard injection with no indication or dosage form recorded
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Detailed mechanism of action data
- A cardiac and haematological monitoring plan, given the knowledge graph contraindications for heart failure and cytopenias

<!-- review:begin ca-lic-20261201s-mitoxantrone-1 -->

> **Review correction (2026-12-01)**: Originally stated: "since the only Canadian product (DIN 02286300) is a standard injection" Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-mitoxantrone-1 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: mitoxantrone prescribing information, Meitheal Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1634528a-30c5-4309-acc8-4c0293ae14ae) |
| 2026-12-01 | „since the only Canadian product (DIN 02286300) is a standard injection“ → „since the Canadian product in the data (DIN 02286300) is a standard injection“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for MITOXANTRONE INJECTION added as a quotation | Added a sourced section | [MITOXANTRONE INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00036608.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for MITOXANTRONE INJECTION added as a quotation | Added a sourced section | [MITOXANTRONE INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00036651.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

