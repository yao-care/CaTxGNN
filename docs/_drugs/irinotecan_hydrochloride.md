---
layout: default
title: Irinotecan Hydrochloride
parent: Model Prediction Only (L5)
nav_order: 581
evidence_level: L5
indication_count: 1
drugbank_id: DB00762
monitor_inn: "Irinotecan"
predicted_indications: ["female breast carcinoma"]
last_modified_at: 2026-12-22
description: "Irinotecan Hydrochloride: predicted new indication Female breast carcinoma (evidence level L5). In Canada: 9 DINs (5 marketed, 3 dormant)"
---

# Irinotecan Hydrochloride
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **1** 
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

## Irinotecan Hydrochloride: Female breast carcinoma
{: .text-alpha }

## One-Sentence Summary

Irinotecan hydrochloride is a topoisomerase I-inhibiting chemotherapy drug (a camptothecin derivative) marketed in Canada as an injection.
The TxGNN model predicts it may be useful for **female breast carcinoma** (女性乳癌 / female breast carcinoma).
The data compiled for this report include **9 clinical trials** and **20 publications** that touch on this direction, but most are early-phase, multi-tumour studies or concern related drugs rather than irinotecan itself in breast cancer.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Female breast carcinoma |
| TxGNN Prediction Score | 0.9908 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 5 of 9; dormant: 3; cancelled: 1) |
| Number of DINs | 9 (marketed: 5) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for irinotecan hydrochloride: "Irinotecan is a derivative of camptothecin. Camptothecins interact specifically with the enzyme topoisomerase I, which relieves torsional strain in DNA by inducing reversible single-strand breaks. Irinotecan and its active metabolite SN-38 bind to the topoisomerase I-DNA complex and prevent religation of these single-strand breaks." ([DailyMed: Camptosar (irinotecan hydrochloride) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e518dfc6-7e93-4fee-a66c-51e1ab71c056), label version 2026-05-12; accessed 2026-12-21.) From the literature, irinotecan is a camptothecin that inhibits nuclear topoisomerase I, causing double-stranded DNA breaks in cells during the S-phase of mitosis. Cells that divide rapidly are therefore more vulnerable, which is a plausible basis for activity in a solid tumour such as breast cancer.

Several publications support the biological rationale. A 2003 review discusses a sequential mitomycin and irinotecan approach in advanced breast cancer, noting that both drugs have only marginal single-agent activity. A 1998 review describes irinotecan's broad antitumour activity across many tumour types, including breast cancer. The active metabolite of irinotecan, SN-38, is also the payload of the antibody-drug conjugate sacituzumab govitecan, which is used in triple-negative breast cancer. That is evidence for the SN-38 mechanism in breast cancer, but it is not direct evidence for irinotecan itself.

None of the cited studies is a completed randomised trial testing irinotecan alone in breast cancer, so the link remains a hypothesis. The evidence level is therefore L5.

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00004095](https://clinicaltrials.gov/study/NCT00004095) | Phase 1 | Completed | 38 | Irinotecan plus gemcitabine in unresectable or metastatic solid tumours |
| [NCT00031681](https://clinicaltrials.gov/study/NCT00031681) | Phase 1 | Completed | 41 | UCN-01 plus irinotecan in resistant solid tumours and recurrent triple-negative breast cancer |
| [NCT00083148](https://clinicaltrials.gov/study/NCT00083148) | Phase 1 | Completed | 12 | Irinotecan followed by capecitabine in advanced breast carcinoma; side effects and best dose |
| [NCT05453825](https://clinicaltrials.gov/study/NCT05453825) | Phase 2 | Unknown | 180 | Navicixizumab alone or with paclitaxel or irinotecan in advanced solid tumours, including a triple-negative breast cancer cohort |
| [NCT03678883](https://clinicaltrials.gov/study/NCT03678883) | Phase 2 | Active, not recruiting | 350 | GSK-3β inhibitor 9-ING-41 alone or with chemotherapy in refractory cancers |
| [NCT02419495](https://clinicaltrials.gov/study/NCT02419495) | Phase 1 | Terminated | 221 | Selinexor with standard chemotherapy or immunotherapy regimens in advanced malignancies |
| [NCT06840886](https://clinicaltrials.gov/study/NCT06840886) | Phase 1 | Recruiting | 426 | PHST001 alone or in combination in advanced solid tumours |
| [NCT06769425](https://clinicaltrials.gov/study/NCT06769425) | Phase 1 | Recruiting | 157 | PARP1 inhibitor HS-10502 combination treatment in advanced solid tumours |
| [NCT05238831](https://clinicaltrials.gov/study/NCT05238831) | Early Phase 1 | Withdrawn | 0 | Precision-medicine feasibility pilot (SMMART-ACT); withdrawn before enrolment |

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [41371050](https://pubmed.ncbi.nlm.nih.gov/41371050/) | 2026 | Phase 2 study | Eur J Cancer | Liposomal irinotecan in HER2-negative breast cancer with brain metastases (PHENOMENAL) |
| [12800602](https://pubmed.ncbi.nlm.nih.gov/12800602/) | 2003 | Review | Oncology (Williston Park) | Rationale for sequential mitomycin and irinotecan in advanced breast cancer; marginal single-agent activity |
| [9726101](https://pubmed.ncbi.nlm.nih.gov/9726101/) | 1998 | Review | Oncology (Williston Park) | Irinotecan activity across lymphoma, leukaemia, and breast, pancreatic, ovarian and lung cancers |
| [32223649](https://pubmed.ncbi.nlm.nih.gov/32223649/) | 2020 | Phase 3 study design | Future Oncol | TROPiCS-02: sacituzumab govitecan (SN-38 conjugate) in HR+/HER2- metastatic breast cancer |
| [25944802](https://pubmed.ncbi.nlm.nih.gov/25944802/) | 2015 | Phase 1 trial | Clin Cancer Res | First-in-human trial of sacituzumab govitecan in diverse metastatic solid tumours |
| [28558150](https://pubmed.ncbi.nlm.nih.gov/28558150/) | 2017 | Clinical study | Cancer | Safety and pharmacokinetics of sacituzumab govitecan over multiple cycles |
| [31398063](https://pubmed.ncbi.nlm.nih.gov/31398063/) | 2019 | Review | Expert Rev Anticancer Ther | Sacituzumab govitecan for triple-negative breast cancer |
| [39768216](https://pubmed.ncbi.nlm.nih.gov/39768216/) | 2024 | Review | Cells | Sacituzumab govitecan in refractory triple-negative breast cancer |
| [41931218](https://pubmed.ncbi.nlm.nih.gov/41931218/) | 2026 | Review | Drugs | Sequential use of trastuzumab deruxtecan and sacituzumab govitecan in breast cancer |
| [31208270](https://pubmed.ncbi.nlm.nih.gov/31208270/) | 2019 | Review | mAbs | ADCs carrying SN-38, the active metabolite of irinotecan, with sacituzumab govitecan as a case study |

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02258218 | IRINOTECAN HYDROCHLORIDE INJECTION USP | IRINOTECAN HYDROCHLORIDE | Marketed |
| 02357585 | IRINOTECAN HYDROCHLORIDE INJECTION USP | IRINOTECAN HYDROCHLORIDE (IRINOTECAN HYDROCHLORIDE TRIHYDRATE) | Marketed |
| 02452421 | IRINOTECAN HYDROCHLORIDE INJECTION, USP | IRINOTECAN HYDROCHLORIDE (IRINOTECAN HYDROCHLORIDE TRIHYDRATE) | Marketed |
| 02528789 | IRINOTECAN HYDROCHLORIDE INJECTION | IRINOTECAN HYDROCHLORIDE | Marketed |
| 02528800 | IRINOTECAN HYDROCHLORIDE INJECTION | IRINOTECAN HYDROCHLORIDE | Marketed |
| 02312409 | IRINOTECAN FOR INJECTION | IRINOTECAN HYDROCHLORIDE | Dormant |
| 02501279 | IRINOTECAN HYDROCHLORIDE INJECTION | IRINOTECAN HYDROCHLORIDE | Dormant |
| 02501295 | IRINOTECAN HYDROCHLORIDE INJECTION | IRINOTECAN HYDROCHLORIDE | Dormant |
| 02467135 | ONIVYDE | IRINOTECAN (IRINOTECAN SUCROSE OCTASULFATE) | Cancelled post market |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Conventional cytotoxic (camptothecin-class topoisomerase I inhibitor) |
| Myelosuppression Risk | Please refer to the package insert warnings and precautions |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Please refer to the package insert warnings and precautions; at minimum, blood counts and liver and renal function |
| Handling Protection | Follow institutional cytotoxic drug handling regulations |

## Safety Considerations

Please refer to the package insert for safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The TxGNN score is high (0.9908), but no cited study directly tests irinotecan as a treatment for breast cancer in a completed controlled trial. The available trials are early-phase and multi-tumour, and much of the literature concerns sacituzumab govitecan, a different product. The package insert safety data are also missing, which blocks safety screening.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (safety screening is blocked without them)
- Mechanism of action data from DrugBank
- Review of the PHENOMENAL phase 2 study and the breast cancer cohorts in the early-phase trials for irinotecan-specific efficacy and safety
- Assessment of whether a controlled trial of irinotecan in breast cancer is feasible

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Camptosar (irinotecan hydrochloride) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e518dfc6-7e93-4fee-a66c-51e1ab71c056) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

