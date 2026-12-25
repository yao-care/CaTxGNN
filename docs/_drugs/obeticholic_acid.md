---
layout: default
title: Obeticholic Acid
parent: Model Prediction Only (L5)
nav_order: 672
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
description: "Obeticholic Acid: predicted new indication Rheumatoid arthritis (evidence level L5). Approved use: Not available in the data compiled for this report"
monitor_inn: "OBETICHOLIC ACID"
predicted_indications: ["rheumatoid arthritis", "conjunctivitis", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "brachydactyly-syndactyly syndrome", "brain small vessel disease 1 with or without ocular anomalies", "autosomal dominant familial hematuria-retinal arteriolar tortuosity-contractures syndrome"]
---

# Obeticholic Acid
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

## Obeticholic Acid: From Its Approved Use to Rheumatoid Arthritis
{: .text-alpha }

## One-Sentence Summary

Obeticholic acid is a farnesoid X receptor (FXR) agonist marketed in Canada as OCALIVA. The TxGNN model predicts it may be effective for **rheumatoid arthritis**, but the support is thin: **no registered clinical trials** and **1 preclinical animal study** directly on this question, plus 3 indirect or background publications.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not available in the data compiled for this report (the license records contain no indication text) |
| Predicted New Indication | Rheumatoid arthritis |
| TxGNN Prediction Score | 0.9967 |
| Evidence Level | L5 (preclinical only) |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of obeticholic acid as: Bile acid receptor FXR agonist ([ChEMBL CHEMBL566315 (obeticholic acid): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL566315), CC BY-SA 3.0; accessed 2026-11-19.) Based on known information, obeticholic acid is a potent FXR agonist. FXR activation has been linked to anti-inflammatory effects, including suppression of NF-κB signaling and lower production of pro-inflammatory cytokines such as TNF-α and IL-6. These pathways are also central to rheumatoid arthritis (RA), a chronic autoimmune disease with synovial inflammation, oxidative stress and joint damage.

The strongest supporting signal is a 2026 study in rats. In a complete Freund's adjuvant-induced arthritis model, obeticholic acid attenuated arthritis through FXR-mediated modulation of the TGF-β/TAK1/MKK3/p38 MAPK pathway, inflammation and oxidative stress. This is a single animal model and has not been confirmed in humans.

The other literature is only indirect. One paper shows FXR activation protecting against liver injury caused by Tripterygium wilfordii, an herbal RA treatment. That concerns liver protection, not RA efficacy. The remaining two papers are reviews of autoimmune liver disease and are not RA-specific.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [42758264](https://pubmed.ncbi.nlm.nih.gov/42758264/) | 2026 | Preclinical animal study | Inflammopharmacology | Obeticholic acid attenuated CFA-induced arthritis in rats via FXR-mediated modulation of TGF-β/TAK1/MKK3/p38 MAPK signaling, inflammation and oxidative stress |
| [33704005](https://pubmed.ncbi.nlm.nih.gov/33704005/) | 2021 | Preclinical study | Xenobiotica | FXR activation prevented liver injury from Tripterygium wilfordii preparations in mice (indirect; liver protection, not RA efficacy) |
| [32299307](https://pubmed.ncbi.nlm.nih.gov/32299307/) | 2020 | Review | United European Gastroenterology Journal | Diagnosis and treatment of primary biliary cholangitis (not RA-specific) |
| [35903109](https://pubmed.ncbi.nlm.nih.gov/35903109/) | 2022 | Review | Frontiers in Immunology | Animal models of autoimmune hepatitis (not RA-specific) |

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02463121 | OCALIVA | OBETICHOLIC ACID | Marketed |
| 02463148 | OCALIVA | OBETICHOLIC ACID | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-obeticholic_acid-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for OCALIVA (DIN 02463121), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> OCALIVA® (obeticholic acid) is indicated for:
>  the treatment of primary biliary cholangitis (PBC) in combination with ursodeoxycholic acid (UDCA) in adults with an inadequate response to UDCA, or

Source: [OCALIVA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00068244.PDF), section 1 INDICATIONS; DIN 02463121; product monograph date 2022-11-16; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-obeticholic_acid-1 -->

<!-- review:begin ca-lsmpcfr-20261225-obeticholic_acid-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for OCALIVA (DIN 02463121), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> OCALIVAMD (acide obéticholique) est indiqué pour :
> • le traitement de la cholangite biliaire primitive (CBP) en association avec l’acide ursodésoxycholique (AUDC) chez les adultes présentant une réponse insuffisante à l’AUDC, ou
> • en monothérapie chez les adultes présentant une intolérance à l’AUDC.

Source: [OCALIVA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00068245.PDF), section 1 INDICATIONS (French product monograph); DIN 02463121; product monograph date 2022-11-16; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-obeticholic_acid-1 -->

## Safety Considerations

- **Drug Interactions**: 50 potential interactions were identified. Those listed below are from the first 20 reviewed:
  - **Major**: Grazoprevir.
  - **Moderate**: Lidocaine, caffeine, theophylline, aminophylline, alosetron, anagrelide, asenapine, bendamustine, clomipramine, clozapine, cyclobenzaprine, duloxetine, flutamide, anisindione and dicoumarol. Bile acid sequestrants (cholestyramine, colesevelam, colestipol) are also in this group.
  - **Minor**: Esomeprazole.
- **Hepatic risk in the RA setting**: Obeticholic acid carries a boxed warning for hepatic decompensation in patients with cirrhosis and primary biliary cholangitis. RA patients commonly take hepatotoxic drugs such as methotrexate and leflunomide, so additive liver risk would need careful evaluation.

Please refer to the package insert for other warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is high, but the evidence is limited to one preclinical rat study with no human trials. The known hepatic safety concern overlaps with common RA therapies. The package insert data has also not been obtained, so safety screening cannot proceed.

**To proceed, the following is needed:**
- Health Canada package insert warnings, contraindications and approved indication text
- Detailed mechanism-of-action data (e.g., from DrugBank)
- Confirmation of the anti-arthritic effect in additional animal models
- A hepatic safety assessment for combination with methotrexate and leflunomide
- Early-phase human data before any clinical consideration

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL566315 (obeticholic acid): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL566315) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for OCALIVA added as a quotation | Added a sourced section | [OCALIVA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00068244.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for OCALIVA added as a quotation | Added a sourced section | [OCALIVA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00068245.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

