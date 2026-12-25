---
layout: default
title: Temsirolimus
parent: Model Prediction Only (L5)
nav_order: 889
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
description: "Temsirolimus: predicted new indication Liposarcoma (evidence level L5). Approved use: Mantle cell lymphoma, B-cell neoplasm…"
monitor_inn: "TEMSIROLIMUS"
predicted_indications: ["liposarcoma", "ovarian myxoid liposarcoma", "vulva sarcoma"]
---

# Temsirolimus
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

## Temsirolimus: From Renal Cell Carcinoma and Mantle Cell Lymphoma to Liposarcoma
{: .text-alpha }

## One-Sentence Summary

Temsirolimus was originally used to treat renal cell carcinoma and mantle cell lymphoma.
The TxGNN model predicts it may be effective for **liposarcoma**,
with **2 clinical trials** (both combination regimens in sarcoma populations) and **1 publication** (a narrative review) currently supporting this direction. Direct evidence is still limited.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Mantle cell lymphoma, B-cell neoplasm, renal cell carcinoma (including clear cell and non-papillary types) |
| Predicted New Indication | Liposarcoma |
| TxGNN Prediction Score | 0.9954 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

*Note: The Canadian licence record has no approved-indication text, so the original indications above come from the indication data compiled for this report.*

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for temsirolimus: "Temsirolimus is an inhibitor of mTOR (mammalian target of rapamycin). Temsirolimus binds to an intracellular protein (FKBP-12), and the protein-drug complex inhibits the activity of mTOR that controls cell division. Inhibition of mTOR activity resulted in a G1 growth arrest in treated tumor cells." ([DailyMed: temsirolimus prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1c207bed-10e3-46f0-ad2c-69d5e5c97736), label version 2020-03-30; accessed 2026-11-19.) Based on established pharmacology, temsirolimus is an mTOR inhibitor. It blocks a central signalling pathway that controls tumour cell growth, proliferation and survival.

The PI3K/AKT/mTOR pathway is frequently activated in soft tissue sarcomas. Well-differentiated and dedifferentiated liposarcomas, which are often driven by MDM2/CDK4 amplification, commonly show dysregulated mTOR signalling. This gives a plausible biological reason to test mTOR inhibition in liposarcoma.

The very high TxGNN score reflects this link, but it is a computational prediction, not clinical proof. Temsirolimus has proven activity in renal cell carcinoma and mantle cell lymphoma, which are different tumour types from sarcoma. Its benefit in liposarcoma has not been shown by the data available here.

Two other predicted indications, ovarian myxoid liposarcoma (score 0.9947) and vulva sarcoma (score 0.9909), have no supporting trials or literature. They are very rare, and evidence for them is unlikely to be generated on its own.

---

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00949325](https://clinicaltrials.gov/study/NCT00949325) | Phase 1/2 | Completed | 24 | Temsirolimus plus liposomal doxorubicin in recurrent soft tissue and bone sarcoma. It aims to find a safe dose and assess efficacy. No liposarcoma-specific results were available, and the contribution of temsirolimus alone cannot be separated. (Relevance: B) |
| [NCT01614795](https://clinicaltrials.gov/study/NCT01614795) | Phase 2 | Completed | 46 | Cixutumumab plus temsirolimus in pediatric patients with recurrent or refractory solid tumours, including sarcoma. Liposarcoma is rare in this age group, so direct relevance to adult liposarcoma is low. (Relevance: C) |

Both trials are early-phase studies of combination regimens. Neither is a Phase 3 randomised trial.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [20497911](https://pubmed.ncbi.nlm.nih.gov/20497911/) | 2010 | Review | Bulletin du Cancer | A review of targeted treatment for rare connective tissue tumours and sarcomas. It describes six molecularly defined sarcoma subgroups and their targeted therapies. It is general in scope and does not provide direct liposarcoma efficacy data for temsirolimus. |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02304104 | TORISEL | TEMSIROLIMUS | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-temsirolimus-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for TORISEL (DIN 02304104), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> TORISEL (temsirolimus for injection) is indicated for the treatment of metastatic renal cell carcinoma.

Source: [TORISEL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00066854.PDF), section 1 INDICATIONS; DIN 02304104; product monograph date 2022-07-28; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-temsirolimus-1 -->

<!-- review:begin ca-lsmpcfr-20261225-temsirolimus-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for TORISEL (DIN 02304104), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> TORISEL (temsirolimus pour injection) est indiqué dans le traitement de l’adénocarcinome rénal métastatique.

Source: [TORISEL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00066974.PDF), section 1 INDICATIONS (French product monograph); DIN 02304104; product monograph date 2022-07-28; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-temsirolimus-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (mTOR inhibitor) |
| Myelosuppression Risk | Please refer to the package insert warnings and precautions |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Haematological parameters (CBC), liver and renal function, blood glucose and lipids |
| Handling Protection | Please refer to the package insert warnings and precautions |

The monitoring items are suggested from the knowledge-graph contraindication signals below (kidney, liver, glucose and lipid disorders). They are not taken from label text.

---

## Safety Considerations

**Contraindication signals from the knowledge graph** (these come from knowledge-graph drug-disease edges, not from package insert text):
- Metabolic: hyperglycaemia, diabetes mellitus, diabetic ketoacidosis, hyperlipidaemia (including familial)
- Organ function: kidney disease, liver disease, gallbladder disease, hyperbilirubinaemia (including Gilbert syndrome)
- Cerebrovascular: stroke, cerebrovascular disorder, cerebral infarction
- Pulmonary: interstitial lung disease
- Brain tumours: brain cancer and several astrocytoma and glioma subtypes

**Drug Interactions** (100 interactions recorded; examples shown):
- **Major**: amphotericin B (including the lipid complex), dexamethasone, clarithromycin
- **Moderate**: antidiabetic drugs (metformin, pioglitazone, acarbose, alogliptin, albiglutide, canagliflozin, dapagliflozin, chlorpropamide), corticosteroids (hydrocortisone, triamcinolone, betamethasone, budesonide), aprepitant, cimetidine, mesalazine, balsalazide

Package insert warnings and contraindications from Health Canada were not available. Please refer to the package insert for the full safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The mTOR rationale is biologically plausible and the TxGNN score is very high. However, the only trials are early-phase combination studies in mixed sarcoma populations, with no liposarcoma-specific results. The one publication is a general review. Official safety label data are also missing, so the evidence does not yet support moving forward.

**To proceed, the following is needed:**
- Download and review the Health Canada package insert for warnings and contraindications, and add the approved-indication text and dosage form for DIN 02304104
- Confirm the mechanism of action in DrugBank
- Obtain liposarcoma-specific results from NCT00949325 and other sarcoma studies, including subgroup data
- Search for temsirolimus monotherapy or mTOR-inhibitor data in well-differentiated and dedifferentiated liposarcoma
- Develop a safety monitoring plan covering metabolic risk (glucose and lipids), interstitial lung disease, and the major drug interactions listed above

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: temsirolimus prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1c207bed-10e3-46f0-ad2c-69d5e5c97736) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for TORISEL added as a quotation | Added a sourced section | [TORISEL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00066854.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for TORISEL added as a quotation | Added a sourced section | [TORISEL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00066974.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

