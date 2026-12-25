---
layout: default
title: Zanubrutinib
parent: Model Prediction Only (L5)
nav_order: 989
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
description: "Zanubrutinib: predicted new indication Myeloid leukemia (evidence level L5). Approved use: Mantle cell lymphoma, B-cell neoplasm, lymphosarcoma"
monitor_inn: "ZANUBRUTINIB"
predicted_indications: ["myeloid leukemia", "vertebral anomalies and variable endocrine and T-cell dysfunction", "ganglioneuroblastoma (disease)", "retroperitoneal neoplasm", "Ewing sarcoma", "neuroblastoma"]
---

# Zanubrutinib
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **6** 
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

## Zanubrutinib: From Mantle Cell Lymphoma to Myeloid Leukemia
{: .text-alpha }

## One-Sentence Summary

Zanubrutinib is a BTK inhibitor originally used for B-cell malignancies such as mantle cell lymphoma.
The TxGNN model predicts it may be effective for **myeloid leukemia**, but this is mainly a computational prediction.
Only **1 clinical trial** (Phase 1, where zanubrutinib is a combination partner) and **10 publications**, mostly about B-cell diseases, are linked to it, so direct supporting evidence is very limited.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Mantle cell lymphoma, B-cell neoplasm, lymphosarcoma |
| Predicted New Indication | Myeloid leukemia |
| TxGNN Prediction Score | 0.9965 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for zanubrutinib: "Zanubrutinib is a small-molecule inhibitor of Bruton's tyrosine kinase (BTK). Zanubrutinib forms a covalent bond with a cysteine residue in the BTK active site, leading to inhibition of BTK activity. BTK is a signaling molecule of the B-cell antigen receptor (BCR) and cytokine receptor pathways." ([DailyMed: Brukinsa (zanubrutinib) prescribing information, BeOne Medicines USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3e08fe23-d70e-424c-bc51-1222e320f902), label version 2026-09-04; accessed 2026-11-19.) Based on known information, zanubrutinib is a next-generation Bruton tyrosine kinase (BTK) inhibitor. Its efficacy in B-cell malignancies has been established, and the data compiled for this report suggest that it may be mechanistically relevant to other blood cancers.

The link to myeloid leukemia is indirect. BTK is expressed in some myeloid cells and AML blasts and may contribute to survival signaling. However, there is no direct clinical evidence of benefit. The publications compiled for this report concern chronic lymphocytic leukemia/small lymphocytic lymphoma (CLL/SLL), Waldenström macroglobulinemia and BTK inhibitor safety. These are all B-cell diseases, not myeloid leukemia. The high score (0.9965) should be read as a model prediction, not as proof of efficacy.

---

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT05665530](https://clinicaltrials.gov/study/NCT05665530) | Phase 1 | Completed | 86 | Safety and efficacy of PRT2527 (a CDK9 inhibitor) alone and combined with zanubrutinib or venetoclax in relapsed/refractory hematologic malignancies. Zanubrutinib is only a combination partner, probably in a B-cell cohort, so this is not direct evidence in myeloid leukemia. |

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [39647999](https://pubmed.ncbi.nlm.nih.gov/39647999/) | 2025 | RCT | J Clin Oncol | SEQUOIA phase 3, 5-year follow-up: zanubrutinib vs bendamustine + rituximab in treatment-naïve CLL/SLL |
| [36400069](https://pubmed.ncbi.nlm.nih.gov/36400069/) | 2023 | Cohort | Lancet Haematol | Phase 2 single-arm study in B-cell malignancy patients intolerant of earlier BTK inhibitors |
| [40334067](https://pubmed.ncbi.nlm.nih.gov/40334067/) | 2025 | Cohort | Blood Adv | Updated results: zanubrutinib well tolerated and effective in CLL/SLL patients intolerant of ibrutinib/acalabrutinib |
| [40829104](https://pubmed.ncbi.nlm.nih.gov/40829104/) | 2026 | Cohort | Blood Adv | Pooled analysis across studies in CLL/SLL with del(17p) and/or TP53 mutations (N = 301) |
| [34959482](https://pubmed.ncbi.nlm.nih.gov/34959482/) | 2021 | Review | Pharmaceutics | Tyrosine kinase inhibitors in chronic leukemias (CML and CLL) |
| [36402930](https://pubmed.ncbi.nlm.nih.gov/36402930/) | 2023 | Review | Leukemia | Managing Waldenström macroglobulinemia with BTK inhibitors |
| [37150651](https://pubmed.ncbi.nlm.nih.gov/37150651/) | 2023 | Review | Clin Lymphoma Myeloma Leuk | Hepatitis B virus reactivation in patients receiving BTK inhibitors |
| [42192981](https://pubmed.ncbi.nlm.nih.gov/42192981/) | 2026 | Review | Cancers | BTK inhibitors in CLL: hypogammaglobulinemia and infection risk |
| [38288815](https://pubmed.ncbi.nlm.nih.gov/38288815/) | 2024 | Review | Anti-Cancer Agents Med Chem | Synthetic methods of FDA-approved anticancer drugs (2018–2021) |
| [36325357](https://pubmed.ncbi.nlm.nih.gov/36325357/) | 2022 | Case report | Front Immunol | Rare coexistence of Waldenström macroglobulinemia and B-cell ALL |

None of these studies tests zanubrutinib in myeloid leukemia.

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02512963 | BRUKINSA | ZANUBRUTINIB | Marketed |
| 02554267 | BRUKINSA | ZANUBRUTINIB | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-zanubrutinib-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for BRUKINSA (DIN 02512963), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> BRUKINSA (zanubrutinib) is indicated:
> • for the treatment of adult patients with Waldenström’s macroglobulinemia (WM).
> • for the treatment of adult patients with mantle cell lymphoma (MCL) who have received at least one prior therapy.
> • for the treatment of adult patients with marginal zone lymphoma (MZL) who have received at least one prior anti-CD20-based therapy.
> • for the treatment of adult patients with chronic lymphocytic leukemia (CLL).
> • in combination with obinutuzumab for the treatment of adult patients with relapsed or refractory grade 1, 2 or 3a follicular lymphoma (FL) who have received at least 2 prior systemic therapies.

Source: [BRUKINSA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084559.PDF), section 1 INDICATIONS; DIN 02512963; product monograph date 2026-05-01; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-zanubrutinib-1 -->

<!-- review:begin ca-lsmpcfr-20261225-zanubrutinib-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for BRUKINSA (DIN 02512963), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> BRUKINSA (zanubrutinib) est indiqué :
> • pour le traitement de patients adultes atteints de la macroglobulinémie de Waldenström (MW).
> • pour le traitement de patients adultes atteints du lymphome à cellules du manteau (LCM) ayant reçu au moins un traitement antérieur.
> • pour le traitement de patients adultes atteints du lymphome de la zone marginale (LZM) ayant reçu au moins un traitement antérieur à base d’anti-CD20.
> • pour le traitement de patients adultes atteints de leucémie lymphoïde chronique (LLC).
> • en association avec l’obinutuzumab pour le traitement de patients adultes atteints d'un lymphome folliculaire (LF) récidivant ou réfractaire de grade 1, 2 ou 3a ayant reçu au moins 2 traitements systémiques antérieurs.

Source: [BRUKINSA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084834.PDF), section 1 INDICATIONS (French product monograph); DIN 02512963; product monograph date 2026-05-01; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-zanubrutinib-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (BTK inhibitor), not a conventional cytotoxic agent |
| Myelosuppression Risk | Please refer to the package insert warnings and precautions |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Please refer to the package insert warnings and precautions. Complete blood count and liver function are commonly monitored for oncology drugs of this type. |
| Handling Protection | Please refer to the package insert warnings and precautions |

---

## Safety Considerations

- **Drug Interactions**: The interaction screening returned 100 interacting drugs. Major-level examples include aprepitant, acetylsalicylic acid, dexamethasone, clarithromycin, cobicistat, deferasirox, deferiprone, samarium (153Sm) lexidronam, ibritumomab tiuxetan and tositumomab (I-131). Moderate-level examples include cimetidine, miconazole, clotrimazole, fenfluramine, sibutramine and troglitazone.
- **Other safety signals from the literature**: Reports describe hepatitis B virus reactivation in patients on BTK inhibitors, and hypogammaglobulinemia with increased infection risk.

Package insert warnings and contraindications were not available for this report, so please refer to the package insert for them.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests mainly on the model score. The only linked trial is a Phase 1 combination study with no direct myeloid leukemia data, and the literature concerns B-cell diseases. Evidence level is L4, and the mechanistic link to myeloid leukemia is indirect.

**To proceed, the following is needed:**
- Mechanism of action data and a clearer analysis of BTK dependence in myeloid leukemia (AML)
- Preclinical studies or clinical data on zanubrutinib in myeloid leukemia
- Verification of the actual cohort composition of NCT05665530
- Package insert warnings and contraindications from Health Canada, which are required before safety screening
- Approved indication and dosage form details for the two Canadian DINs

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Brukinsa (zanubrutinib) prescribing information, BeOne Medicines USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3e08fe23-d70e-424c-bc51-1222e320f902) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for BRUKINSA added as a quotation | Added a sourced section | [BRUKINSA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084559.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for BRUKINSA added as a quotation | Added a sourced section | [BRUKINSA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084834.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

