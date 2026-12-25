---
layout: default
title: Enfortumab Vedotin
parent: Model Prediction Only (L5)
nav_order: 329
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "Enfortumab vedotin"
predicted_indications: ["leprosy", "multiple endocrine neoplasia", "cytomegalovirus infection", "candidiasis", "cerebral infarction", "HIV infectious disease", "homozygous familial hypercholesterolemia", "infectious bovine rhinotracheitis", "malignant catarrh"]
description: "Enfortumab Vedotin: predicted new indication Leprosy (evidence level L5). In Canada: 2 DINs (2 marketed)"
---

# Enfortumab Vedotin
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **9** 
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

## Enfortumab Vedotin: Leprosy (rank 1); HER2 positive breast carcinoma (rank 10) is the only prediction with trial evidence (leprosy)
{: .text-alpha }

## One-Sentence Summary

Enfortumab vedotin is a Nectin-4-directed antibody-drug conjugate (ADC) carrying an MMAE microtubule-disrupting payload. It is marketed in Canada as PADCEV, but the data compiled for this report do not list an approved indication text.
The TxGNN model's top prediction is **leprosy**, but there are **0 clinical trials** and **0 publications** for it, and no plausible mechanistic link exists.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Leprosy (rank 1); HER2 positive breast carcinoma (rank 10) is the only prediction with trial evidence (leprosy) |
| TxGNN Prediction Score | 0.9953 |
| Evidence Level | L5 (leprosy); L3 (HER2 positive breast carcinoma) |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for enfortumab vedotin: "Enfortumab vedotin-ejfv is an ADC. The antibody is a human IgG1 kappa directed against Nectin-4, an adhesion protein located on the surface of cells. The small molecule, MMAE, is a microtubule-disrupting agent, attached to the antibody via a protease-cleavable linker." ([DailyMed: Padcev Ejfv (enfortumab vedotin) prescribing information, SEAGEN INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b5631d3e-4604-4363-8f20-11dfc5a4a8ed), label version 2026-08-04; accessed 2026-11-19.) Enfortumab vedotin is known to be a Nectin-4-directed ADC: the antibody delivers the MMAE cytotoxic payload to Nectin-4-expressing cells, where it disrupts microtubules and kills them.

**Leprosy (rank 1):** There is no identifiable mechanistic link. Leprosy is a *Mycobacterium leprae* infection, and a cytotoxic ADC has no known role in treating it. The high score appears to be a TxGNN model (deep learning) artifact. The same conclusion applies to the other top-ranked predictions with no evidence: multiple endocrine neoplasia, cerebral infarction, HIV infection, homozygous familial hypercholesterolemia, and the two veterinary diseases (infectious bovine rhinotracheitis and malignant catarrh).

**Cytomegalovirus infection and candidiasis (ranks 3-4):** The only publications are an adverse-event case report (severe ulcerative esophagitis after enfortumab vedotin plus pembrolizumab) and a pharmacovigilance study of ADC risk signals. These are safety observations, not efficacy evidence, and the drug has no known antiviral or antifungal activity.

---

## Clinical Trial Evidence

No clinical trials are registered for the top-ranked prediction, leprosy.

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT04225117](https://clinicaltrials.gov/study/NCT04225117) | Phase 2 | Active, not recruiting | 329 | EV-202: open-label, multicohort study of enfortumab vedotin in locally advanced or metastatic solid tumors. The primary endpoint is confirmed objective response rate. It may include a breast cancer cohort, but is not specific to HER2-positive disease and is non-randomized. Estimated completion is March 2027. |

---

## Literature Evidence

No publications were found for leprosy. For the other predictions, the relevant items are below.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [41384708](https://pubmed.ncbi.nlm.nih.gov/41384708/) | 2026 | Review | Histopathology | Molecular pathology of bladder cancer; background on genetic drivers (KMT2D, KDM6A, TP53, PIK3CA, FGFR3, RB1) |
| [42480966](https://pubmed.ncbi.nlm.nih.gov/42480966/) | 2026 | Review | Cancer Letters | ADCs against multidrug-resistant cancers: biomarker-guided selection, payloads, linkers, bystander effects |
| [41654096](https://pubmed.ncbi.nlm.nih.gov/41654096/) | 2026 | Narrative review | Crit Rev Oncol Hematol | Real-world evidence synthesis for 10 recently approved oncology drugs |
| [32315240](https://pubmed.ncbi.nlm.nih.gov/32315240/) | 2020 | Review | ASCO Educational Book | Resurgence of ADCs in cancer therapy: novel targets and payloads |
| [40614854](https://pubmed.ncbi.nlm.nih.gov/40614854/) | 2025 | Preclinical study | Cancer Letters | Polyploid giant cancer cells mediate resistance to HER2-targeting ADCs; does not demonstrate enfortumab vedotin efficacy |

**Cytomegalovirus infection (rank 3) and candidiasis (rank 4):**

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [42647281](https://pubmed.ncbi.nlm.nih.gov/42647281/) | 2026 | Case report | Reports (MDPI) | Severe diffuse ulcerative esophagitis after enfortumab vedotin plus pembrolizumab in metastatic urothelial carcinoma; an adverse event, not evidence of efficacy |
| [41341429](https://pubmed.ncbi.nlm.nih.gov/41341429/) | 2025 | Pharmacovigilance (FAERS) | Clinical Epidemiology | Real-world risk signals of ADCs in bladder cancer; a safety signal, not efficacy |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02521903 | PADCEV | ENFORTUMAB VEDOTIN | Marketed |
| 02521911 | PADCEV | ENFORTUMAB VEDOTIN | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-enfortumab_vedotin-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for PADCEV (DIN 02521903), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> PADCEV (enfortumab vedotin for injection), in combination with pembrolizumab, as neoadjuvant treatment and then continued after radical cystectomy as adjuvant treatment, is indicated for the treatment of adult patients with muscle invasive bladder cancer (MIBC) who are ineligible for cisplatin- containing chemotherapy.
> PADCEV (enfortumab vedotin for injection), in combination with pembrolizumab, is indicated for the treatment of adult patients with unresectable locally advanced or metastatic urothelial cancer (mUC) with no prior systemic therapy for mUC.

Source: [PADCEV — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085161.PDF), section 1 INDICATIONS; DIN 02521903; product monograph date 2026-06-26; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-enfortumab_vedotin-1 -->

<!-- review:begin ca-lsmpcfr-20261225-enfortumab_vedotin-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for PADCEV (DIN 02521903), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> PADCEV (enfortumab védotine pour injection), en association avec le pembrolizumab à titre de traitement néoadjuvant et poursuivi en tant que traitement adjuvant après une cystectomie radicale, est indiqué pour le traitement des adultes atteints d’un cancer de la vessie avec envahissement musculaire (CVEM) qui ne sont pas admissibles à une chimiothérapie contenant du cisplatine.
> PADCEV (enfortumab védotine pour injection), en association avec le pembrolizumab, est indiqué pour le traitement des adultes atteints d’un cancer urothélial non résécable localement avancé ou métastatique n’ayant jamais reçu de traitement à action générale contre un cancer urothélial métastatique.

Source: [PADCEV — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085549.PDF), section 1 INDICATIONS (French product monograph); DIN 02521903; product monograph date 2026-06-26; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-enfortumab_vedotin-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (antibody-drug conjugate with MMAE, a microtubule-disrupting payload) |
| Myelosuppression Risk | Please refer to the package insert warnings and precautions |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Please refer to the package insert; typically CBC, liver and renal function, and blood glucose |
| Handling Protection | Must follow cytotoxic drug handling regulations |

---

## Safety Considerations

- **Drug Interactions:** The interaction screen returned 100 interactions in total. Of those listed, most are rated Moderate and mainly involve antidiabetic agents (for example metformin, pioglitazone, glimepiride, glipizide, glyburide, and the gliptin, gliflozin and GLP-1 agonist classes), plus aprepitant. **Clarithromycin** is the one Major interaction listed.
- **Clinical safety signals in the literature:** A case report describes severe ulcerative esophagitis with enfortumab vedotin plus pembrolizumab, and a pharmacovigilance study describes ADC risk signals in bladder cancer.

Please refer to the package insert for warnings and contraindications, which were not available in the compiled data.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The top-ranked predictions, including leprosy, have no clinical or literature support and no plausible mechanism. They appear to be TxGNN model (deep learning) artifacts.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from Health Canada, which are currently missing and block safety screening
- Approved indication text and dosage form for the two PADCEV DINs
- Mechanism of action data from DrugBank
- For any other prediction: target expression data and a plausible mechanistic rationale before further evaluation

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Padcev Ejfv (enfortumab vedotin) prescribing information, SEAGEN INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b5631d3e-4604-4363-8f20-11dfc5a4a8ed) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for PADCEV added as a quotation | Added a sourced section | [PADCEV — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085161.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for PADCEV added as a quotation | Added a sourced section | [PADCEV — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085549.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

