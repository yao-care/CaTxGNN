---
layout: default
title: Imatinib
parent: Model Prediction Only (L5)
nav_order: 471
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "Imatinib"
predicted_indications: ["heart fibrosarcoma", "fibroblastic neoplasm", "conventional fibrosarcoma", "kidney fibrosarcoma", "low grade fibromyxoid sarcoma", "liposarcoma", "liver fibrosarcoma", "autosomal recessive familial Mediterranean fever", "ovarian myxoid liposarcoma", "familial rhabdoid tumor"]
description: "Imatinib: predicted new indication Heart fibrosarcoma (evidence level L5). In Canada: 16 DINs (14 marketed, 2 dormant)"
---

# Imatinib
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

## Imatinib: Heart fibrosarcoma
{: .text-alpha }

## One-Sentence Summary

Imatinib is a tyrosine kinase inhibitor originally used for chronic myelogenous leukaemia, gastrointestinal stromal tumour (GIST), systemic mastocytosis, dermatofibrosarcoma protuberans and hypereosinophilic syndromes.
The TxGNN model predicts it may be effective for **heart fibrosarcoma** (top-ranked prediction), but **no clinical trials** are registered and only **1 publication** (a general drug commentary) is linked to this specific indication.
Evidence is therefore weak for the top prediction, and the stronger signal in this dataset is for **liposarcoma** (3 Phase 1/2 or Phase 2 sarcoma trials).

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Heart fibrosarcoma |
| TxGNN Prediction Score | 0.9994 |
| Evidence Level | L5 (preclinical or mechanism-level only) |
| Canada Market Status | Marketed (marketed DINs: 14 of 16; dormant: 2) |
| Number of DINs | 16 (marketed: 14) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for imatinib: "Imatinib mesylate is a protein-tyrosine kinase inhibitor that inhibits the BCR-ABL tyrosine kinase, the constitutive abnormal tyrosine kinase created by the Philadelphia chromosome abnormality in CML. Imatinib inhibits proliferation and induces apoptosis in BCR-ABL positive cell lines as well as fresh leukemic cells from Philadelphia chromosome positive chronic myeloid leukemia." ([DailyMed: Gleevec (imatinib mesylate) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=211ef2da-2868-4a77-8055-1cb2cd78e24b), label version 2026-07-13; accessed 2026-11-19.) Based on known pharmacology, imatinib inhibits the tyrosine kinases BCR-ABL, KIT and PDGFR. Its efficacy in GIST (KIT/PDGFRA-driven) and in dermatofibrosarcoma protuberans (COL1A1-PDGFB fusion driving constitutive PDGFRB activation) is established.

The link to heart fibrosarcoma is by analogy only: both are fibroblastic or mesenchymal tumours, and imatinib might work if the tumour depends on PDGFB/PDGFR signalling. No cardiac-specific data exist in the dataset. The single linked paper is a 2008 drug-bulletin commentary on new imatinib indications.

Other top-ranked predictions share this pattern. Several (fibroblastic neoplasm, conventional fibrosarcoma) are close relatives of dermatofibrosarcoma protuberans, which is already an approved indication. For fibroblastic neoplasm, the signal largely reflects the known original indication rather than a new opportunity. Other predictions (familial Mediterranean fever, familial rhabdoid tumour, ovarian myxoid liposarcoma) have no supporting evidence and weak mechanistic rationale.

---

## Clinical Trial Evidence

No clinical trials are registered for heart fibrosarcoma, the top prediction. The only trials in the dataset are linked to lower-ranked predictions, and they are the most informative clinical signal available. They are shown below for context.

**Liposarcoma (rank 6)**

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00031915](https://clinicaltrials.gov/study/NCT00031915) | Phase 2 | Completed | Not reported | Imatinib in metastatic or unresectable soft tissue and bone sarcomas; liposarcoma likely a subgroup, subtype results not available |
| [NCT00154388](https://clinicaltrials.gov/study/NCT00154388) | Phase 2 | Completed | 185 | Basket study in life-threatening rare malignancies; liposarcoma enrolment not confirmed |
| [NCT00006357](https://clinicaltrials.gov/study/NCT00006357) | Phase 1/2 | Completed | 91 | Dose-finding and efficacy in advanced soft tissue sarcoma; limited subtype-level efficacy data |

**Kidney fibrosarcoma (rank 4)**

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00154388](https://clinicaltrials.gov/study/NCT00154388) | Phase 2 | Completed | 185 | Same basket study; no evidence it enrolled kidney fibrosarcoma, so the link is indirect |

---

## Literature Evidence

**Heart fibrosarcoma (rank 1)**

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [18623899](https://pubmed.ncbi.nlm.nih.gov/18623899/) | 2008 | Review | Prescrire International | Commentary on new imatinib indications, noting the evidence is not robust; no cardiac-specific data |

**Related predictions (for context)**

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [39904126](https://pubmed.ncbi.nlm.nih.gov/39904126/) | 2025 | Guideline | Eur J Cancer | European interdisciplinary guideline update on dermatofibrosarcoma protuberans diagnosis and treatment (fibroblastic neoplasm) |
| [42062942](https://pubmed.ncbi.nlm.nih.gov/42062942/) | 2026 | Cohort | BMC Cancer | 153 Chinese patients with DFSP; Mohs surgery with postoperative imatinib (fibroblastic neoplasm / fibrosarcoma) |
| [40558511](https://pubmed.ncbi.nlm.nih.gov/40558511/) | 2025 | Preclinical | Cells | Patient-derived DFSP cell lines used to predict imatinib sensitivity; resistance arises in 10–50% of cases |
| [25852058](https://pubmed.ncbi.nlm.nih.gov/25852058/) | 2015 | Preclinical | Mol Cancer Ther | CDKN2A/p16 loss implicates CDK4 as a target in imatinib-resistant DFSP |
| [30901500](https://pubmed.ncbi.nlm.nih.gov/30901500/) | 2019 | Preclinical | Drug Dev Res | Liposomes and nanocochleates with imatinib plus dexketoprofen against fibrosarcoma |
| [19451433](https://pubmed.ncbi.nlm.nih.gov/19451433/) | 2009 | Phase 2 trial | J Clin Oncol | Imatinib in 10 sarcoma subtypes using a Bayesian hierarchical model (liposarcoma) |
| [12702540](https://pubmed.ncbi.nlm.nih.gov/12702540/) | 2003 | Report | Ann Oncol | Potential use of imatinib in ocular melanoma and liposarcoma expressing c-KIT |
| [16158966](https://pubmed.ncbi.nlm.nih.gov/16158966/) | 2005 | Report | Anticancer Res | c-kit expression in dedifferentiated and well-differentiated liposarcomas |
| [30096127](https://pubmed.ncbi.nlm.nih.gov/30096127/) | 2018 | Case report | Anti-Cancer Drugs | Imatinib-induced DRESS in a DFSP patient, with successful desensitization (safety signal) |

---

## Canada Market Information

The DINs in the table below are single-ingredient products; the table shows the current status of each in the DPD. Dosage form, manufacturer and approved-indication text are not available in the data compiled for this report.

<!-- review:begin ca-lic-20261201s-imatinib-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Sixteen valid single-ingredient licences are on record, and none is cancelled." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-imatinib-1 -->

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02253275 | GLEEVEC | IMATINIB (IMATINIB MESYLATE) | Marketed |
| 02253283 | GLEEVEC | IMATINIB (IMATINIB MESYLATE) | Marketed |
| 02355337 | APO-IMATINIB | IMATINIB (IMATINIB MESYLATE) | Marketed |
| 02355345 | APO-IMATINIB | IMATINIB (IMATINIB MESYLATE) | Marketed |
| 02397285 | NAT-IMATINIB | IMATINIB (IMATINIB MESYLATE) | Marketed |
| 02397293 | NAT-IMATINIB | IMATINIB (IMATINIB MESYLATE) | Marketed |
| 02399806 | TEVA-IMATINIB | IMATINIB (IMATINIB MESYLATE) | Marketed |
| 02399814 | TEVA-IMATINIB | IMATINIB (IMATINIB MESYLATE) | Marketed |
| 02492334 | MINT-IMATINIB | IMATINIB (IMATINIB MESYLATE) | Marketed |
| 02492342 | MINT-IMATINIB | IMATINIB (IMATINIB MESYLATE) | Marketed |
| 02504596 | IMATINIB | IMATINIB (IMATINIB MESYLATE) | Marketed |
| 02504618 | IMATINIB | IMATINIB (IMATINIB MESYLATE) | Marketed |
| 02521202 | IMATINIB | IMATINIB (IMATINIB MESYLATE) | Marketed |
| 02521210 | IMATINIB | IMATINIB (IMATINIB MESYLATE) | Marketed |
| 02490986 | ACH-IMATINIB | IMATINIB (IMATINIB MESYLATE) | Dormant |
| 02490994 | ACH-IMATINIB | IMATINIB (IMATINIB MESYLATE) | Dormant |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

Other licensed products include IMATINIB (generic), MINT-IMATINIB and ACH-IMATINIB.

---

<!-- review:begin ca-lsmpc-20261225-imatinib-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for GLEEVEC (DIN 02253275), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> GLEEVEC® (imatinib mesylate) is indicated for:
> • the treatment of adult patients with newly diagnosed, Philadelphia chromosome-positive, chronic myeloid leukemia (CML) in chronic phase (see 14 Clinical Trials ).
> • the treatment of adult patients with Philadelphia chromosome-positive chronic myeloid leukemia (CML) in blast crisis or accelerated phase, or in chronic phase after failure of interferon- alpha therapy (see 14 Clinical Trials ).
> • use as a single agent for induction phase therapy in adult patients with newly diagnosed Philadelphia chromosome-positive acute lymphoblastic leukemia (Ph+ALL) (see 14 Clinical Trials ).
> • the treatment of adult patients with relapsed or refractory Ph+ALL as monotherapy (see 14 Clinical Trials ).
> • the treatment of adult patients with myelodysplastic/myeloproliferative diseases (MDS/MPD) associated with platelet-derived growth factor receptor (PDGFR) gene re-arrangements (see 14 Clinical Trials ).

Source: [GLEEVEC — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086964.PDF), section 1 INDICATIONS; DIN 02253275; product monograph date 2026-12-09; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-imatinib-1 -->

<!-- review:begin ca-lsmpcfr-20261225-imatinib-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for APO-IMATINIB (DIN 02355337), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> APO-IMATINIB (mésylate d’imatinib) est indiqué :
> • Dans le traitement des patients adultes porteurs du chromosome de Philadelphie qui ont récemment reçu un diagnostic de leucémie myéloïde chronique (LMC) en phase chronique (voir 14 Études cliniques).
> • Dans le traitement des patients adultes porteurs du chromosome de Philadelphie atteints de LMC en crise blastique, en phase d’accélération ou en phase chronique après l’échec du traitement par l’interféron alfa (voir 14 Études cliniques).
> • Dans le traitement des patients adultes porteurs du chromosome de Philadelphie qui ont récemment reçu un diagnostic de leucémie lymphoblastique aiguë (LLA Ph+), comme agent seul en phase d’induction du traitement (voir 14 Études cliniques ).
> • Dans le traitement des patients adultes en rechute de la LLA Ph+ réfractaire ou en rechute, en monothérapie (voir 14 Études cliniques).

Source: [APO-IMATINIB — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084386.PDF), section 1 INDICATIONS (French product monograph); DIN 02355337; product monograph date 2026-04-01; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-imatinib-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (tyrosine kinase inhibitor) |
| Myelosuppression Risk | Please refer to the package insert; the knowledge graph lists neutropenia, thrombocytopenia, anaemia and agranulocytosis among its contraindication-related conditions |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Complete blood count, liver function, renal function, and fluid retention/cardiac status |
| Handling Protection | Please refer to the package insert and local handling regulations for antineoplastic agents |

---

## Safety Considerations

**Contraindication-related conditions (from the knowledge graph, not label text):** hypertension, liver failure and liver disease, kidney disease, congestive heart failure and heart failure, coronary artery disease, heart valve disease, congenital heart disease, pericardial effusion, pulmonary edema, brain edema, thrombocytopenia, neutropenia, agranulocytosis, anaemia, diabetes mellitus and diabetic ketoacidosis, hyperbilirubinaemia (including Gilbert syndrome), active peptic ulcer disease, hypophosphataemia, gallbladder disease, obesity disorder.

These come from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. They have not been verified against the Health Canada package insert. The cardiac conditions are particularly relevant to a cardiac tumor indication.

**Drug interactions:** The interaction search returned 100 records. Examples:
- **Major:** eliglustat, naloxegol
- **Moderate:** corticosteroids (hydrocortisone, dexamethasone, betamethasone, budesonide, triamcinolone), pioglitazone, glimepiride, saxagliptin, cimetidine, clarithromycin, aprepitant, morphine, naltrexone, naldemedine, lansoprazole, dexlansoprazole, metreleptin

**Other signal:** One case report describes imatinib-induced drug reaction with eosinophilia and systemic symptoms (DRESS) in a patient with dermatofibrosarcoma protuberans, which was managed with desensitization.

The package-insert warnings and contraindications for Canada have not yet been obtained.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The top prediction, heart fibrosarcoma (0.9994), has no registered trials and only one non-specific commentary, so the evidence level is L4. The high TxGNN scores (all between 0.9983 and 0.9994) do not separate well-supported predictions from unsupported ones. The best-supported item is liposarcoma (0.9988; L2 per the scoring, with three sarcoma trials), but its biology (MDM2/CDK4 amplification, FUS-DDIT3) is not KIT/PDGFR-driven, and subtype-specific results are not shown. The fibroblastic neoplasm signal (0.9994) largely reflects dermatofibrosarcoma protuberans, which is already an approved indication.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Detailed mechanism-of-action data from DrugBank
- Subtype-level results from NCT00031915, NCT00006357 and the published Phase 2 study (PMID 19451433), to determine whether any liposarcoma or fibrosarcoma responses occurred
- Evidence of PDGFB/PDGFR or KIT pathway dependence in cardiac or conventional fibrosarcoma
- Cardiac safety assessment, given the cardiac-related contraindication signals and the cardiac site of the predicted tumour
- Review of the drug interaction profile for likely co-medications

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Gleevec (imatinib mesylate) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=211ef2da-2868-4a77-8055-1cb2cd78e24b) |
| 2026-12-01 | „Sixteen valid single-ingredient licences are on record, and none is cancelled.“ → „The DINs in the table below are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for GLEEVEC added as a quotation | Added a sourced section | [GLEEVEC — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086964.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for APO-IMATINIB added as a quotation | Added a sourced section | [APO-IMATINIB — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084386.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

