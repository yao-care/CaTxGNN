---
layout: default
title: Pemetrexed
parent: Model Prediction Only (L5)
nav_order: 718
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-15
monitor_inn: "PEMETREXED"
predicted_indications: ["pleural adenomatoid tumor", "pericardium cancer", "iminoglycinuria"]
description: "Pemetrexed: predicted new indication Pleural adenomatoid tumor (evidence level L5). In Canada: 14 DINs (11 marketed, 3 dormant)"
---

# Pemetrexed
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **3** 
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

## Pemetrexed: Pleural adenomatoid tumor
{: .text-alpha }

## One-Sentence Summary

Pemetrexed is an antifolate chemotherapy originally used for non-small cell lung cancer and malignant pleural mesothelioma.
with **7 clinical trials** and **20 publications** currently supporting this direction. Most of the evidence is early-phase trials, retrospective series and reviews.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Pleural adenomatoid tumor |
| TxGNN Prediction Score | 0.9999 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 11 of 14; dormant: 3) |
| Number of DINs | 14 (marketed: 11) |
| Recommended Decision | Proceed with Guardrails |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for pemetrexed: "Pemetrexed is a folate analog metabolic inhibitor that disrupts folate-dependent metabolic processes essential for cell replication. In vitro studies show that pemetrexed inhibits thymidylate synthase (TS), dihydrofolate reductase (DHFR), and glycinamide ribonucleotide formyltransferase (GARFT), which are folate-dependent enzymes involved in the de novo biosynthesis of thymidine and purine nucleotides." ([DailyMed: Pemfexy (pemetrexed) prescribing information, Acacia Pharma, Ltd.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=caef07ce-066b-4c48-98dc-974b05ebbbe0), label version 2026-06-18; accessed 2026-11-19.) Based on the analysis compiled for this report, pemetrexed is a multitargeted antifolate. It inhibits thymidylate synthase, dihydrofolate reductase (DHFR) and glycinamide ribonucleotide formyltransferase (GARFT). This blocks folate-dependent nucleotide synthesis in rapidly dividing cells.

Peritoneal and pleural mesothelioma share the same histology and much of the same biology. Pemetrexed plus platinum is the established standard for pleural mesothelioma, so extending it to the peritoneal site is mechanistically plausible. Peritoneal disease is rare, so few trials are specific to it. Current systemic therapy recommendations are largely extrapolated from pleural mesothelioma studies, and pemetrexed-platinum is among the recommended first-line options.

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00061477](https://clinicaltrials.gov/study/NCT00061477) | Phase 2 | Completed | 48 | Pemetrexed plus gemcitabine as front-line therapy in pleural or peritoneal mesothelioma. It directly includes the peritoneal population. |
| [NCT05001880](https://clinicaltrials.gov/study/NCT05001880) | Phase 2 | Recruiting | 66 | Carboplatin, pemetrexed and bevacizumab with or without atezolizumab in peritoneal mesothelioma. No results yet. |
| [NCT03875144](https://clinicaltrials.gov/study/NCT03875144) | Phase 2 | Suspended | 66 | Pressurized intraperitoneal aerosol chemotherapy (PIPAC) plus cisplatin-pemetrexed versus systemic chemotherapy alone as first-line treatment. |
| [NCT06543069](https://clinicaltrials.gov/study/NCT06543069) | Phase 2 | Recruiting | 28 | Single-arm trial of sintilimab and bevacizumab with pemetrexed and cisplatin in unresectable disease. |
| [NCT06057935](https://clinicaltrials.gov/study/NCT06057935) | Phase 2 | Recruiting | 64 | ICARuS II compares intraperitoneal and intravenous chemotherapy after cytoreductive surgery and HIPEC. Pemetrexed's role is indirect. |
| [NCT02535312](https://clinicaltrials.gov/study/NCT02535312) | Phase 1/2 | Active, not recruiting | 30 | TRC102 with cisplatin and pemetrexed in advanced solid tumours and mesothelioma. It is mainly a safety study. |
| [NCT00402766](https://clinicaltrials.gov/study/NCT00402766) | Phase 1 | Completed | 19 | Cisplatin, pemetrexed and imatinib in malignant mesothelioma. A small safety study. |

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [39413826](https://pubmed.ncbi.nlm.nih.gov/39413826/) | 2024 | Review | J Natl Compr Canc Netw | Systemic therapy recommendations for peritoneal mesothelioma are mostly extrapolated from pleural trials. First-line options include nivolumab plus ipilimumab or pemetrexed-platinum. |
| [31287877](https://pubmed.ncbi.nlm.nih.gov/31287877/) | 2019 | Retrospective study | Jpn J Clin Oncol | Efficacy and safety of pemetrexed plus cisplatin as first-line therapy in advanced peritoneal mesothelioma. |
| [28594258](https://pubmed.ncbi.nlm.nih.gov/28594258/) | 2017 | Retrospective study | Expert Rev Anticancer Ther | Retrospective evaluation of first-line pemetrexed-cisplatin. Outcomes varied widely, in part because of borderline malignant variants. |
| [21528659](https://pubmed.ncbi.nlm.nih.gov/21528659/) | 2011 | Single-institution study | Tumori | Pemetrexed-cisplatin in chemotherapy-naïve patients, evaluated for efficacy and safety. |
| [41133016](https://pubmed.ncbi.nlm.nih.gov/41133016/) | 2025 | Retrospective study | Clin Med Insights Oncol | Compares first-line pemetrexed-platinum with gemcitabine-platinum regimens. Pemetrexed-platinum is at the forefront of first-line systemic treatment. |
| [38806763](https://pubmed.ncbi.nlm.nih.gov/38806763/) | 2024 | Multi-centre cohort | Ann Surg Oncol | Treatment strategies and outcomes in a rare, heterogeneous peritoneal mesothelioma population. |
| [36765620](https://pubmed.ncbi.nlm.nih.gov/36765620/) | 2023 | Review | Cancers | Diagnostic and therapeutic pathway. Median overall survival ranges from 34 to 92 months in patients suitable for cytoreductive surgery with HIPEC. |
| [35407498](https://pubmed.ncbi.nlm.nih.gov/35407498/) | 2022 | Review | J Clin Med | Surgical cytoreduction with HIPEC is the preferred initial treatment in selected patients. |
| [30450291](https://pubmed.ncbi.nlm.nih.gov/30450291/) | 2018 | Review | Transl Lung Cancer Res | Overview of this very rare malignancy, which has a poor prognosis. |
| [26941986](https://pubmed.ncbi.nlm.nih.gov/26941986/) | 2016 | Review | J Gastrointest Oncol | Diagnosis and management of peritoneal mesothelioma. |

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02394227 | PEMETREXED DISODIUM FOR INJECTION | PEMETREXED (PEMETREXED DISODIUM) | Marketed |
| 02429195 | TARO-PEMETREXED | PEMETREXED (PEMETREXED DISODIUM) | Marketed |
| 02429209 | TARO-PEMETREXED | PEMETREXED (PEMETREXED DISODIUM) | Marketed |
| 02438682 | PEMETREXED DISODIUM FOR INJECTION | PEMETREXED (PEMETREXED DISODIUM HEMIPENTAHYDRATE) | Marketed |
| 02459434 | PEMETREXED DISODIUM FOR INJECTION | PEMETREXED (PEMETREXED DISODIUM) | Marketed |
| 02463083 | PEMETREXED FOR INJECTION, USP | PEMETREXED (PEMETREXED DISODIUM) | Marketed |
| 02463091 | PEMETREXED FOR INJECTION, USP | PEMETREXED (PEMETREXED DISODIUM) | Marketed |
| 02480492 | TARO-PEMETREXED | PEMETREXED (PEMETREXED DISODIUM) | Marketed |
| 02515423 | PEMETREXED FOR INJECTION | PEMETREXED (PEMETREXED DISODIUM HEMIPENTAHYDRATE) | Marketed |
| 02528746 | PEMETREXED DISODIUM FOR INJECTION | PEMETREXED (PEMETREXED DISODIUM) | Marketed |
| 02528754 | PEMETREXED DISODIUM FOR INJECTION | PEMETREXED (PEMETREXED DISODIUM) | Marketed |
| 02438674 | PEMETREXED DISODIUM FOR INJECTION | PEMETREXED (PEMETREXED DISODIUM HEMIPENTAHYDRATE) | Dormant |
| 02517639 | PEMETREXED DISODIUM FOR INJECTION | PEMETREXED (PEMETREXED DISODIUM) | Dormant |
| 02517647 | PEMETREXED DISODIUM FOR INJECTION | PEMETREXED (PEMETREXED DISODIUM) | Dormant |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The DINs in the table above are single-ingredient products; the table shows the current status of each in the DPD.

<!-- review:begin ca-lic-20261201s-pemetrexed-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Fourteen valid single-ingredient licences are on record in total." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-pemetrexed-1 -->

<!-- review:begin ca-lsmpc-20261225-pemetrexed-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for PEMETREXED DISODIUM FOR INJECTION (DIN 02394227), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Malignant Pleural Mesothelioma
> PEMETREXED DISODIUM FOR INJECTION (pemetrexed disodium) in combination with cisplatin is indicated for the first-line treatment of patients with malignant pleural mesothelioma whose disease is unresectable or who are otherwise not candidates for curative surgery.

Source: [PEMETREXED DISODIUM FOR INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00037290.PDF), section 1 INDICATIONS; DIN 02394227; product monograph date 2016-12-01; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-pemetrexed-1 -->

<!-- review:begin ca-lsmpcfr-20261225-pemetrexed-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for TARO-PEMETREXED (DIN 02429195), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Mésothéliome pleural malin
> TARO-PEMETREXED (pemetrexed disodique) en association avec le cisplatine est indiqué comme traitement de première intention du mésothéliome pleural malin chez les sujets qui ont une tumeur non résécable ou qui ne peuvent subir une chirurgie à visée curative.

Source: [TARO-PEMETREXED — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00047512.PDF), section 1 INDICATIONS (French product monograph); DIN 02429195; product monograph date 2018-08-30; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-pemetrexed-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Conventional cytotoxic (antifolate / antimetabolite) |
| Myelosuppression Risk | High. The knowledge-graph contraindications include thrombocytopenia, neutropenia, agranulocytosis and anaemia. |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Complete blood count with differential, renal function (the knowledge-graph contraindications include impaired renal function and kidney disease), liver function |
| Handling Protection | Must follow cytotoxic drug handling regulations |

## Safety Considerations

- **Drug Interactions**: 100 interactions were found, and the 20 reviewed are all rated Moderate. They include:
  - H2 blockers: famotidine, ranitidine, cimetidine.
  - Metformin.
  - Nephrotoxic agents: amphotericin B (including lipid, liposomal and cholesteryl sulfate forms), vancomycin, kanamycin, neomycin, polymyxin B.
  - Salicylates and aminosalicylates: acetylsalicylic acid, mesalazine, balsalazide, olsalazine.
  - Others: amoxicillin, levofloxacin, sapropterin.

Many of these interacting drugs are renally cleared or nephrotoxic. Renal function should be considered when they are co-administered.

Label warnings and contraindications from the Health Canada package insert were not available for this report. Please refer to the package insert for full safety information.

## Conclusion and Next Steps

**Decision: Proceed with Guardrails**

**Rationale:**
Pemetrexed-platinum is the established standard for pleural mesothelioma. It is a recommended first-line option for peritoneal mesothelioma, supported by a completed Phase 2 trial that included peritoneal patients, several ongoing Phase 2 trials and multiple retrospective series. No dedicated Phase 3 trial exists for the peritoneal site, so the evidence is moderate (L2).

**To proceed, the following is needed:**
- The Health Canada package insert warnings and contraindications, which were not available for this report
- Detailed mechanism of action data from DrugBank
- Approved indication text and dosage forms for the Canadian licences
- Results from the ongoing randomised Phase 2 trials in peritoneal mesothelioma (NCT05001880, NCT03875144, NCT06057935)
- A monitoring plan for myelosuppression and renal function, including review of nephrotoxic co-medications

**Other predictions in the ranked list:**
- **Established indications:** pleural mesothelioma, including its epithelioid, sarcomatoid and biphasic subtypes, is already labelled. Those results confirm the drug's activity rather than representing true repurposing.
- **Research question:** pericardial mesothelioma has only case reports and one pooled review.
- **Hold:** pleural adenomatoid tumour, well-differentiated papillary mesothelioma, lymphohistiocytoid mesothelioma and iminoglycinuria. These are benign or indolent conditions, or have no mechanistic or clinical support.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the source record" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Pemfexy (pemetrexed) prescribing information, Acacia Pharma, Ltd.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=caef07ce-066b-4c48-98dc-974b05ebbbe0) |
| 2026-12-01 | „Fourteen valid single-ingredient licences are on record in total.“ → „The DINs in the table above are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for PEMETREXED DISODIUM FOR INJECTION added as a quotation | Added a sourced section | [PEMETREXED DISODIUM FOR INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00037290.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for TARO-PEMETREXED added as a quotation | Added a sourced section | [TARO-PEMETREXED — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00047512.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

