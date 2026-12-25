---
layout: default
title: Capmatinib
parent: Model Prediction Only (L5)
nav_order: 154
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Capmatinib: predicted new indication Rheumatoid arthritis (evidence level L5). Approved use: Not available in the compiled data (Health Canada indication text is…"
monitor_inn: "Capmatinib"
predicted_indications: ["rheumatoid arthritis", "brachydactyly-syndactyly syndrome"]
---

# Capmatinib
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **2** 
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

## Capmatinib: From an Unspecified Original Indication to Rheumatoid Arthritis
{: .text-alpha }

## One-Sentence Summary

Capmatinib is a selective MET tyrosine kinase inhibitor marketed in Canada as TABRECTA. The approved indication text was not available in the data compiled for this report.
The TxGNN model predicts it may be effective for **rheumatoid arthritis**, but there are **0 clinical trials** and only **1 general review article** behind this prediction, so it is currently a computational hypothesis only.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not available in the compiled data (Health Canada indication text is empty) |
| Predicted New Indication | Rheumatoid arthritis |
| TxGNN Prediction Score | 0.9945 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for capmatinib: "Capmatinib is a kinase inhibitor that targets MET, including the mutant variant produced by exon 14 skipping. MET exon 14 skipping results in a protein with a missing regulatory domain that reduces its negative regulation leading to increased downstream MET signaling." ([DailyMed: Tabrecta (capmatinib) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=455892c3-d144-4ba8-9ab4-79cabff9876d), label version 2026-10-26; accessed 2026-11-19.) Based on the drug's known class, capmatinib is a selective inhibitor of the MET receptor tyrosine kinase.

MET signaling has been implicated in synovial inflammation and angiogenesis in rheumatoid arthritis, so a biologically plausible link exists. However, it is unproven. The only linked publication is a general review of FDA-approved kinase inhibitors, and it contains no RA-specific data. The high TxGNN score reflects a computational prediction, not clinical or experimental confirmation.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [33513356](https://pubmed.ncbi.nlm.nih.gov/33513356/) | 2021 | Review | Pharmacological Research | 2021 update on the properties of FDA-approved small-molecule protein kinase inhibitors; general overview with no RA-specific data |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02527391 | TABRECTA | CAPMATINIB (CAPMATINIB HYDROCHLORIDE) | Marketed |
| 02527405 | TABRECTA | CAPMATINIB (CAPMATINIB HYDROCHLORIDE) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-capmatinib-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for TABRECTA (DIN 02527391), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> TABRECTA® (capmatinib tablets) is indicated for:
> • the treatment of adult patients with locally advanced unresectable or metastatic non-small cell lung cancer (NSCLC) harbouring mesenchymal-epithelial transition (MET) exon 14 skipping alterations.

Source: [TABRECTA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00071417.PDF), section 1 INDICATIONS; DIN 02527391; product monograph date 2023-06-26; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-capmatinib-1 -->

<!-- review:begin ca-lsmpcfr-20261225-capmatinib-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for TABRECTA (DIN 02527391), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> TABRECTAMD (comprimés de capmatinib) est indiqué pour :
>  le traitement des patients adultes atteints d’un cancer du poumon non à petites cellules (CPNPC) localement avancé, inopérable ou métastatique et porteurs d’altérations causant l’omission de l’exon 14 du gène lié à la transition mésenchymateuse-épithéliale (mesenchymal-epithelial transition ou MET).

Source: [TABRECTA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00071701.PDF), section 1 INDICATIONS (French product monograph); DIN 02527391; product monograph date 2023-06-26; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-capmatinib-1 -->

## Cytotoxicity

Capmatinib is a targeted anticancer therapy (MET kinase inhibitor), but no cytotoxicity data are available in the compiled data. Please refer to the package insert warnings and precautions.

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (MET tyrosine kinase inhibitor) |
| Myelosuppression Risk | Please refer to the package insert warnings and precautions |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Please refer to the package insert warnings and precautions |
| Handling Protection | Please refer to the package insert warnings and precautions |

---

## Safety Considerations

- **Drug Interactions**: 100 interactions were identified in the DDInter database; 20 are listed in the compiled data. Notable ones:
  - **Major**: Dexamethasone, Clarithromycin
  - **Moderate**: Metformin, Alosetron, Loperamide, Aprepitant, Empagliflozin, Glycerol phenylbutyrate, Methylnaltrexone, Metreleptin, Naldemedine, Naltrexone
  - **Minor**: Rabeprazole, Dexlansoprazole, Esomeprazole, Fidaxomicin, Lansoprazole, Naloxegol, Omeprazole, Pantoprazole

Warnings and contraindications from the package insert were not available. Please refer to the package insert for the full safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a model score alone. There are no clinical trials, and the single linked publication is a general kinase inhibitor review with no RA-specific data. Package insert safety data and mechanism of action data are also missing.

**To proceed, the following is needed:**
- Health Canada package insert warnings, contraindications, and approved indications (currently blocking safety screening)
- Mechanism of action data to support the MET–RA link
- Preclinical studies of MET inhibition in RA models (e.g., synovial inflammation, angiogenesis)
- A safety assessment for use in a non-oncology chronic inflammatory setting

---

### Other Predictions (for reference)

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Tabrecta (capmatinib) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=455892c3-d144-4ba8-9ab4-79cabff9876d) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for TABRECTA added as a quotation | Added a sourced section | [TABRECTA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00071417.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for TABRECTA added as a quotation | Added a sourced section | [TABRECTA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00071701.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

