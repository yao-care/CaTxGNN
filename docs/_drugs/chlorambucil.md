---
layout: default
title: Chlorambucil
parent: Model Prediction Only (L5)
nav_order: 180
evidence_level: L5
indication_count: 5
monitor_inn: "CHLORAMBUCIL"
predicted_indications: ["ALK-positive large B-cell lymphoma", "primary pulmonary lymphoma", "well-differentiated fetal adenocarcinoma of the lung", "pulmonary blastoma", "small cell lung carcinoma"]
last_modified_at: 2026-11-24
description: "Chlorambucil: predicted new indication ALK-positive large B-cell lymphoma (evidence level L5). In Canada: 1 DIN (1 marketed)"
---

# Chlorambucil
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **5** 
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

## Chlorambucil: ALK-positive large B-cell lymphoma
{: .text-alpha }

## One-Sentence Summary

Chlorambucil is an oral DNA-alkylating chemotherapy drug that has long been used in B-cell blood cancers.
Evidence is thin: **no registered clinical trials** and **1 publication** (a 2003 review that is not specific to this subtype) were found.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | ALK-positive large B-cell lymphoma |
| TxGNN Prediction Score | 0.9961 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for chlorambucil: "Chlorambucil, an aromatic nitrogen mustard derivative, is an alkylating agent. Chlorambucil interferes with DNA replication and induces cellular apoptosis via the accumulation of cytosolic p53 and subsequent activation of Bax, an apoptosis promoter." ([DailyMed: Leukeran (chlorambucil) prescribing information, Waylis Therapeutics LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=58a3c995-5ad6-465d-8437-5970c9088213), label version 2025-01-08; accessed 2026-11-19.) Chlorambucil is a nitrogen mustard-type alkylating agent: it damages the DNA of rapidly dividing cells and can kill malignant lymphocytes. Alkylators have been used for many years against slowly growing B-cell cancers.

The predicted disease is a subtype of chronic lymphocytic leukemia/small lymphocytic lymphoma (CLL/SLL), a mature B-cell cancer. Biologically, the link is plausible, and the prediction looks more like a refinement of a known disease group than a true shift to a new area.

There are important limits. The only retrieved publication is a 2003 Dutch-language review on risk-adapted management of CLL. It describes two CLL subtypes but gives no subtype-specific data on chlorambucil. It is a general review rather than a study of this disease, so the evidence level is held at L5. Modern practice also favours targeted agents (BTK inhibitors, venetoclax, anti-CD20 antibodies) over chlorambucil, especially in high-risk disease.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [12577769](https://pubmed.ncbi.nlm.nih.gov/12577769/) | 2003 | Review | Nederlands tijdschrift voor geneeskunde | CLL is the most common leukemia in the Western world and not truly indolent. Two subtypes exist (pre-germinal centre with unmutated immunoglobulin genes, and a post-germinal type), which supports a risk-adapted treatment approach. |

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00004626 | LEUKERAN | CHLORAMBUCIL | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-chlorambucil-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for LEUKERAN (DIN 00004626), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> LEUKERAN® (chlorambucil) is indicated as monotherapy in the treatment of chronic lymphocytic leukemia. It is also indicated as monotherapy or in combination with other agents in non-Hodgkin’s lymphomas including follicular lymphoma, indolent lymphoma, MALT-lymphoma, mantle-cell lymphoma; Waldenström’s macroglobulinemia and Hodgkin's disease. It is not curative but produces remissions.

Source: [LEUKERAN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00052423.PDF), section 1 INDICATIONS; DIN 00004626; product monograph date 2019-07-03; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-chlorambucil-1 -->

<!-- review:begin ca-lsmpcfr-20261225-chlorambucil-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for LEUKERAN (DIN 00004626), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> LEUKERANMD (chlorambucil) est indiqué en monothérapie dans le traitement de la leucémie lymphoïde chronique. Il est également indiqué en monothérapie ou en association avec d’autres agents dans le traitement de lymphomes non hodgkiniens, y compris le lymphome folliculaire, le lymphome indolent, le lymphome de MALT, le lymphome à cellule du manteau, et dans le traitement de la macroglobulinémie de Waldenström et de la maladie de Hodgkin. Bien qu’il ne guérisse pas, il produit néanmoins une rémission.

Source: [LEUKERAN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00057088.PDF), section 1 INDICATIONS (French product monograph); DIN 00004626; product monograph date 2019-07-03; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-chlorambucil-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Conventional cytotoxic (alkylating agent, nitrogen mustard class) |
| Myelosuppression Risk | High. Bone marrow suppression (low white cells, platelets and red cells) is a recognised effect of this class |
| Emetogenicity Classification | Low to moderate |
| Monitoring Items | Complete blood count with differential, liver and renal function |
| Handling Protection | Follow cytotoxic drug handling regulations. Please refer to the package insert warnings and precautions |

## Safety Considerations

- **Conditions flagged as contraindicated or cautioned in drug-disease relationship data (not label text):** thrombocytopenia, neutropenia, agranulocytosis, leukopenia, lymphopenia, anemia, interstitial lung disease, pulmonary fibrosis, drug-induced liver injury, nephrotic syndrome, epilepsy, and acute leukemias (including mixed phenotype acute leukemia).
- **Drug Interactions:** 100 interactions were recorded. Those classed as Major are:
  - Deferiprone
  - Samarium (153Sm) lexidronam

  Moderate interactions include amphotericin B products, palifermin, strontium chloride Sr-89, mercaptopurine, roflumilast and chloramphenicol. Levofloxacin is minor. Others, such as prednisone, warfarin, omeprazole and simvastatin, are unclassified.

Please refer to the package insert for full warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The model score is very high, but no trial or study directly examines chlorambucil in this subtype. The one publication is a general 2003 review, and current practice has largely moved to targeted therapies.

**To proceed, the following is needed:**
- Subtype-specific clinical data on chlorambucil, ideally comparison against current standard therapies
- Health Canada package insert warnings and contraindications, which are currently missing
- Mechanism-of-action data
- A review of how the hematologic and organ toxicities listed above apply to the target population

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Leukeran (chlorambucil) prescribing information, Waylis Therapeutics LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=58a3c995-5ad6-465d-8437-5970c9088213) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for LEUKERAN added as a quotation | Added a sourced section | [LEUKERAN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00052423.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for LEUKERAN added as a quotation | Added a sourced section | [LEUKERAN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00057088.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

