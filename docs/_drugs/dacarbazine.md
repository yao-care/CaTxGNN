---
layout: default
title: Dacarbazine
parent: Model Prediction Only (L5)
nav_order: 241
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Dacarbazine: predicted new indication Upper aerodigestive tract neoplasm (evidence level L5). Approved use: Metastatic melanoma"
monitor_inn: "DACARBAZINE"
predicted_indications: ["upper aerodigestive tract neoplasm"]
---

# Dacarbazine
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

## Dacarbazine: From Hodgkin Lymphoma and Metastatic Melanoma to Upper Aerodigestive Tract Neoplasm
{: .text-alpha }

## One-Sentence Summary

Dacarbazine is an alkylating chemotherapy drug originally used for metastatic melanoma and Hodgkin lymphoma.
The TxGNN model predicts it may be effective for **upper aerodigestive tract neoplasm**,
but **no clinical trials** are registered for this indication, and the **20 publications** compiled are mostly indirect: reviews, case reports, and studies of related tumours.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Metastatic melanoma; Hodgkin lymphoma (including classic Hodgkin lymphoma) |
| Predicted New Indication | Upper aerodigestive tract neoplasm |
| TxGNN Prediction Score | 0.9926 |
| Evidence Level | L5 (no direct clinical studies; the data's preliminary grading was L4, but only indirect and mechanistic-adjacent literature exists) |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of dacarbazine as: DNA inhibitor ([ChEMBL CHEMBL476 (dacarbazine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL476), CC BY-SA 3.0; accessed 2026-11-19.) Based on general knowledge, dacarbazine is an alkylating agent. It is converted to an active metabolite (MTIC) that methylates DNA, and its efficacy in metastatic melanoma and Hodgkin lymphoma is established.

Melanoma and Hodgkin lymphoma can both involve the head and neck or upper aerodigestive mucosa. Examples include mucosal melanoma metastases and extranodal or nodal head and neck Hodgkin lymphoma. The high TxGNN score likely reflects these shared disease neighbourhoods rather than proven activity against primary upper aerodigestive tract carcinomas such as squamous cell carcinoma.

Indirect signals also come from dacarbazine-containing regimens in other neuroendocrine or neural-crest tumours, such as medullary thyroid carcinoma and malignant paraganglioma. No direct mechanistic evidence supports efficacy in primary upper aerodigestive tract neoplasms.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

The publications below were retrieved for this prediction. None is a trial of dacarbazine in primary upper aerodigestive tract cancer. Their relevance has not yet been reviewed.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [41481311](https://pubmed.ncbi.nlm.nih.gov/41481311/) | 2026 | RCT (Phase 3) | JAMA Oncol | Toripalimab vs dacarbazine as first-line therapy in advanced acral melanoma. Dacarbazine is the on-label comparator, so this is not the target indication. |
| [7826911](https://pubmed.ncbi.nlm.nih.gov/7826911/) | 1994 | Clinical study | Ann Oncol | Small study of dacarbazine plus 5-FU in advanced medullary thyroid cancer, a neuroendocrine tumour. |
| [20564093](https://pubmed.ncbi.nlm.nih.gov/20564093/) | 2010 | Retrospective cohort | Cancer | Characteristics and outcomes of Hodgkin lymphoma involving head and neck sites. |
| [31621203](https://pubmed.ncbi.nlm.nih.gov/31621203/) | 2019 | Prospective observational | Cancer Med | Carbon-ion radiotherapy plus dacarbazine, nimustine and vincristine (DAV) in 21 patients with head and neck mucosal melanoma. |
| [34654328](https://pubmed.ncbi.nlm.nih.gov/34654328/) | 2024 | Cohort | Ear Nose Throat J | Six patients with head and neck malignant paragangliomas; clinical, genetic and treatment features. |
| [11815960](https://pubmed.ncbi.nlm.nih.gov/11815960/) | 2002 | Preclinical | Cancer | In mouse xenografts of medullary thyroid carcinoma, dacarbazine was effective alone and combined with radioimmunotherapy. |
| [20627492](https://pubmed.ncbi.nlm.nih.gov/20627492/) | 2010 | Review | Clin Oncol | Review of medullary thyroid carcinoma. |
| [20138008](https://pubmed.ncbi.nlm.nih.gov/20138008/) | 2010 | Review | Transfus Apher Sci | Review of HIV-associated Hodgkin lymphoma. |
| [12113649](https://pubmed.ncbi.nlm.nih.gov/12113649/) | 2002 | Review | Am J Clin Dermatol | Review of current melanoma management. |
| [12845209](https://pubmed.ncbi.nlm.nih.gov/12845209/) | 2003 | Case report | Onkologie | Stage IV melanoma with mucosal metastases to the oesophagus, stomach, bladder and tonsil. |

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02241445 | DACARBAZINE FOR INJECTION BP | DACARBAZINE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpcfr-20261225-dacarbazine-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for DACARBAZINE FOR INJECTION BP (DIN 02241445), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Traitement palliatif du mélanome malin métastatique.

Source: [DACARBAZINE FOR INJECTION BP — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00049893.PDF), section 1 INDICATIONS (French product monograph); DIN 02241445; product monograph date 2019-01-25; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-dacarbazine-1 -->

<!-- review:begin ca-lsmpc-20261225-dacarbazine-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for DACARBAZINE FOR INJECTION BP (DIN 02241445), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Palliative therapy of metastatic malignant melanoma.

Source: [DACARBAZINE FOR INJECTION BP — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00049393.PDF), section 1 INDICATIONS; DIN 02241445; product monograph date 2019-01-25; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-dacarbazine-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Conventional cytotoxic (alkylating agent) |
| Myelosuppression Risk | High. Knowledge-graph contraindications include thrombocytopenia, leukopenia and anaemia, which indicate haematological toxicity. |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | CBC with differential, liver function, renal function |
| Handling Protection | Must follow cytotoxic drug handling regulations |

## Safety Considerations

- **Disease-level cautions (knowledge graph, not label text)**: Kidney disease, liver disease, gallbladder disease, hepatic vein thrombosis, Budd-Chiari syndrome, pyoureter, thrombocytopenia, anaemia, macrocytic anaemia and leukopenia.
- **Drug Interactions**: 100 interactions were identified. Only the two with a graded level are listed here: naltrexone (Moderate) and levofloxacin (Minor). Other listed drugs, such as pantoprazole, morphine, metformin, omeprazole, prednisone, simvastatin, ondansetron, aprepitant and palonosetron, have an unknown severity level.

For warnings and contraindications from the label, please refer to the package insert.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is high, but there are no clinical trials and no direct evidence in primary upper aerodigestive tract cancers. The literature is indirect, drawn from melanoma, Hodgkin lymphoma and neuroendocrine tumours, and the label-based safety review cannot proceed without the Health Canada package insert.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (blocking for safety screening)
- Mechanism of action data from DrugBank
- Clarification of which upper aerodigestive tract tumour types are meant (for example, mucosal melanoma versus squamous cell carcinoma)
- Relevance review of the retrieved literature and a search for direct clinical data in the target population
- Approved indication text and dosage form for DIN 02241445

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not currently available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL476 (dacarbazine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL476) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for DACARBAZINE FOR INJECTION BP added as a quotation | Added a sourced section | [DACARBAZINE FOR INJECTION BP — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00049893.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for DACARBAZINE FOR INJECTION BP added as a quotation | Added a sourced section | [DACARBAZINE FOR INJECTION BP — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00049393.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

