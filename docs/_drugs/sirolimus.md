---
layout: default
title: Sirolimus
parent: Model Prediction Only (L5)
nav_order: 853
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
monitor_inn: "SIROLIMUS"
predicted_indications: ["liposarcoma", "ovarian myxoid liposarcoma", "uterine corpus perivascular epithelioid cell tumor", "benign PEComa", "lung PEComa", "vulva sarcoma"]
description: "Sirolimus: predicted new indication Liposarcoma (evidence level L5). In Canada: 2 DINs (2 marketed)"
---

# Sirolimus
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

## Sirolimus: Liposarcoma
{: .text-alpha }

## One-Sentence Summary

Sirolimus is an mTOR inhibitor marketed in Canada under the brand name RAPAMUNE.
The TxGNN model predicts it may be effective for **liposarcoma**, but the evidence level is **L5**: there is **1 registered clinical trial** (a single-arm Phase 2 study in myxoid liposarcoma and chondrosarcoma without posted results), and no published study directly tests sirolimus in liposarcoma.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Liposarcoma |
| TxGNN Prediction Score | 0.9989 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for sirolimus: "Sirolimus in FYARRO is an inhibitor of mechanistic target of rapamycin kinase (mTOR, previously known as mammalian target of rapamycin). mTOR, a serine threonine kinase, is downstream of the PI3K/AKT pathway, controls key cellular processes such as cell survival, growth, and proliferation, and is commonly dysregulated in several human cancers. In cells, sirolimus binds to the immunophilin, FK Binding Protein-12 (FKBP-12), to generate an immunosuppressive complex." ([DailyMed: Fyarro (sirolimus) prescribing information, Aadi Bioscience, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0f9bb784-53e2-46f9-a65d-1c6c2a230eaf), label version 2026-09-09; accessed 2026-11-19.) Based on what is known, sirolimus inhibits mTOR, a kinase that drives cell growth and survival through the PI3K/AKT/mTOR pathway.

This pathway is frequently activated in soft tissue sarcomas, including liposarcoma, for example in settings with MDM2/CDK4 amplification and PTEN loss. Preclinical mouse models also suggest that mTOR inhibition can slow tumour growth in sarcomas. This gives a plausible biological reason for the model's prediction.

However, this is a mechanistic argument only. The registered trial combines sirolimus with cyclophosphamide in a mixed sarcoma population, and no published results are available to show a liposarcoma-specific benefit.

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT02821507](https://clinicaltrials.gov/study/NCT02821507) | Phase 2 | Completed | 70 | Single-arm, multicentre trial of sirolimus plus cyclophosphamide in metastatic or unresectable myxoid liposarcoma and chondrosarcoma; no results are posted or published, and no liposarcoma-specific outcome can be drawn |

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [16434506](https://pubmed.ncbi.nlm.nih.gov/16434506/) | 2006 | RCT | J Am Soc Nephrol | In renal transplant patients, switching to sirolimus after early cyclosporine withdrawal reduced cancer risk; not a study in liposarcoma |
| [39796641](https://pubmed.ncbi.nlm.nih.gov/39796641/) | 2024 | Review | Cancers | Overview of novel therapies in soft tissue sarcoma |
| [37222206](https://pubmed.ncbi.nlm.nih.gov/37222206/) | 2023 | Review | Curr Opin Oncol | Review of molecular-targeted agents in advanced sarcomas |
| [20497911](https://pubmed.ncbi.nlm.nih.gov/20497911/) | 2010 | Review | Bull Cancer | Targeted treatments for rare connective tissue tumours and sarcomas |

None of these publications tests sirolimus as a treatment for liposarcoma. They provide background on sarcoma biology and on cancer risk in transplant patients.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02243237 | RAPAMUNE | SIROLIMUS | Marketed |
| 02247111 | RAPAMUNE | SIROLIMUS | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The DINs in the table above are single-ingredient products; the table shows the current status of each in the DPD.

<!-- review:begin ca-lic-20261201s-sirolimus-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Both authorizations are valid single-ingredient licences." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-sirolimus-1 -->

<!-- review:begin ca-lsmpc-20261225-sirolimus-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for RAPAMUNE (DIN 02243237), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Rapamune (sirolimus oral solution and tablets) is indicated for the prophylaxis of organ rejection in patients receiving allogeneic renal transplants:
> • In patients at low to moderate immunological risk, it is recommended that Rapamune be used initially in a regimen with cyclosporine and corticosteroids. Cyclosporine should be withdrawn 2 to 4 months after transplantation and the Rapamune dose should be increased to reach recommended blood concentrations (See 4 DOSAGE AND ADMINISTRATION).
> • In patients at high immunologic risk (defined as Black transplant recipients and/or repeat renal transplant recipients who lost a previous allograft for immunologic reason and/or patients with high-panel reactive antibodies (PRA; peak PRA level > 80%), it is recommended that Rapamune be used in combination with cyclosporine and corticosteroids for the first year following transplantation (See 4 DOSAGE AND ADMINISTRATION and 14 CLINICAL TRIALS). Thereafter, any adjustments to the immunosuppressive regimen should be considered on the basis of the clinical status of the patient.

Source: [RAPAMUNE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00081192.PDF), section 1 INDICATIONS; DIN 02243237; product monograph date 2025-07-25; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-sirolimus-1 -->

<!-- review:begin ca-lsmpcfr-20261225-sirolimus-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for RAPAMUNE (DIN 02243237), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Rapamune (solution orale et comprimés de sirolimus) est indiqué dans la prévention du rejet d’organe chez les receveurs d’allogreffe rénale :
>  Chez les patients à risque immunologique faible ou modéré, il est recommandé d’utiliser Rapamune en association avec la cyclosporine et un corticostéroïde pour commencer. La cyclosporine doit être retirée de 2 à 4 mois après la transplantation et la dose de Rapamune doit être augmentée pour que la concentration sanguine de sirolimus atteigne l’intervalle recommandé (voir 4 POSOLOGIE ET ADMINISTRATION).

Source: [RAPAMUNE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00081443.PDF), section 1 INDICATIONS (French product monograph); DIN 02243237; product monograph date 2025-07-25; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-sirolimus-1 -->

## Safety Considerations

- **Drug Interactions**: 100 interacting drugs were identified. Major-level interactions include amphotericin B (including the lipid complex), mesalazine, balsalazide and clarithromycin. Moderate-level interactions include several diabetes medicines (acarbose, metformin, pioglitazone, alogliptin, canagliflozin, dapagliflozin, chlorpropamide, albiglutide), corticosteroids (hydrocortisone, dexamethasone, betamethasone, budesonide, triamcinolone), aprepitant and cimetidine.

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The mTOR-pathway rationale is plausible, but the only trial in this setting is a single-arm study of a sirolimus–cyclophosphamide combination without posted results. No published study tests sirolimus in liposarcoma, so the evidence level is L5.

**To proceed, the following is needed:**
- Results of NCT02821507, ideally with a liposarcoma-specific subgroup analysis
- Detailed mechanism-of-action data
- Package insert warnings and contraindications from Health Canada
- A review of the many drug interactions, particularly the major-level ones, before any oncology use

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Fyarro (sirolimus) prescribing information, Aadi Bioscience, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0f9bb784-53e2-46f9-a65d-1c6c2a230eaf) |
| 2026-12-01 | „Both authorizations are valid single-ingredient licences.“ → „The DINs in the table above are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for RAPAMUNE added as a quotation | Added a sourced section | [RAPAMUNE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00081192.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for RAPAMUNE added as a quotation | Added a sourced section | [RAPAMUNE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00081443.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

