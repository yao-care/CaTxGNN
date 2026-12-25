---
layout: default
title: Bendamustine
parent: High Evidence (L1-L2)
nav_order: 100
drugbank_id: DB06769
evidence_level: L1
indication_count: 10
monitor_inn: "Bendamustine"
predicted_indications: ["mantle cell lymphoma", "chronic myelogenous leukemia, BCR-ABL1 positive", "Hodgkins lymphoma", "small intestinal Burkitt lymphoma", "small intestinal mucosa-associated lymphoid tissue lymphoma", "thyroid gland mucosa-associated lymphoid tissue lymphoma", "breast mucosa-associated lymphoid tissue lymphoma", "tonsillar lymphoma", "MALT lymphoma", "relapsing-remitting multiple sclerosis"]
last_modified_at: 2026-11-24
description: "Bendamustine: predicted new indication Mantle cell lymphoma (evidence level L1). In Canada: 11 DINs (9 marketed, 2 dormant)"
---

# Bendamustine
{: .fs-9 }

Evidence Level: **L1** | Predicted Indications: **10** 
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

## Bendamustine: alkylating cytotoxic agent → mantle cell lymphoma
{: .text-alpha }

## One-Sentence Summary

Bendamustine is an alkylating chemotherapy drug that damages DNA in B-cell cancers and is listed in the Health Canada Drug Product Database (DPD).
The TxGNN model predicts it may be effective for **mantle cell lymphoma**, with a score of 0.9963.
The data compiled for this report include **40 clinical trials** and **20 publications** on this disease, including large randomized Phase 3 studies.

<!-- review:begin ca-lic-20261201s-bendamustine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Bendamustine is an alkylating chemotherapy drug that damages DNA in B-cell cancers and is marketed in Canada under 11 valid licences." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-bendamustine-1 -->

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Mantle cell lymphoma |
| TxGNN Prediction Score | 0.9963 |
| Evidence Level | L1 |
| Canada Market Status | Marketed (marketed DINs: 9 of 11; dormant: 2) |
| Number of DINs | 11 (marketed: 9) |
| Recommended Decision | Proceed with Guardrails |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for bendamustine: "Bendamustine is a bifunctional mechlorethamine derivative containing a purine-like benzimidazole ring. Mechlorethamine and its derivatives form electrophilic alkyl groups. These groups form covalent bonds with electron-rich nucleophilic moieties, resulting in interstrand DNA crosslinks." ([DailyMed: Vivimusta (bendamustine hydrochloride) prescribing information, Azurity Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bf0e08b3-50ab-48e0-a52b-89c04787a75f), label version 2026-10-28; accessed 2026-11-19.) Bendamustine is generally described as an alkylating agent with purine-analog-like properties: it cross-links DNA and triggers apoptosis in B-cell malignancies.

Mantle cell lymphoma is a mature B-cell neoplasm, biologically close to the B-cell lymphomas in which bendamustine is already used, so the cytotoxic mechanism plausibly applies directly. Bendamustine plus rituximab is already an established backbone regimen in mantle cell lymphoma, and it serves as the comparator or backbone in several large Phase 3 trials.

## Clinical Trial Evidence

Of the 40 trials listed, the most relevant are shown below (selected from those directly addressing mantle cell lymphoma).

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00991211](https://clinicaltrials.gov/study/NCT00991211) | Phase 3 | Completed | 549 | First-line bendamustine + rituximab vs CHOP + rituximab in indolent lymphoma and MCL (non-inferiority on PFS) |
| [NCT00877006](https://clinicaltrials.gov/study/NCT00877006) | Phase 3 | Completed | 447 | BRIGHT: bendamustine + rituximab vs R-CHOP/R-CVP in first-line indolent NHL or MCL |
| [NCT01776840](https://clinicaltrials.gov/study/NCT01776840) | Phase 3 | Completed | 523 | Ibrutinib added to bendamustine + rituximab in newly diagnosed MCL, age 65+ |
| [NCT02972840](https://clinicaltrials.gov/study/NCT02972840) | Phase 3 | Active, not recruiting | 635 | Acalabrutinib + bendamustine + rituximab vs placebo + BR in untreated MCL |
| [NCT06363994](https://clinicaltrials.gov/study/NCT06363994) | Phase 3 | Recruiting | 476 | Orelabrutinib + BR vs BR in treatment-naive MCL |
| [NCT06084936](https://clinicaltrials.gov/study/NCT06084936) | Phase 3 | Recruiting | 182 | Glofitamab vs investigator's choice (BR or R-lenalidomide) in relapsed/refractory MCL |
| [NCT00891839](https://clinicaltrials.gov/study/NCT00891839) | Phase 2 | Completed | 45 | Bendamustine + rituximab in relapsed/refractory MCL |
| [NCT00612183](https://clinicaltrials.gov/study/NCT00612183) | Phase 2 | Completed | 56 | Bendamustine (SyB L-0501) in indolent B-cell NHL or MCL |
| [NCT03834688](https://clinicaltrials.gov/study/NCT03834688) | Phase 2 | Completed | 33 | Venetoclax + bendamustine + rituximab in untreated MCL, age over 60 |
| [NCT01662050](https://clinicaltrials.gov/study/NCT01662050) | Phase 2 | Completed | 57 | Age-adjusted rituximab-bendamustine-cytarabine in older MCL patients |

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [23433739](https://pubmed.ncbi.nlm.nih.gov/23433739/) | 2013 | RCT | Lancet | Bendamustine + rituximab vs R-CHOP as first-line treatment in indolent and mantle-cell lymphomas (Phase 3 non-inferiority) |
| [30811293](https://pubmed.ncbi.nlm.nih.gov/30811293/) | 2019 | RCT | J Clin Oncol | BRIGHT 5-year follow-up of BR vs R-CHOP/R-CVP |
| [35657079](https://pubmed.ncbi.nlm.nih.gov/35657079/) | 2022 | RCT | N Engl J Med | Ibrutinib added to BR in untreated MCL |
| [40311141](https://pubmed.ncbi.nlm.nih.gov/40311141/) | 2025 | RCT | J Clin Oncol | Acalabrutinib added to BR in untreated MCL |
| [41052510](https://pubmed.ncbi.nlm.nih.gov/41052510/) | 2025 | RCT | Lancet | ENRICH: ibrutinib-rituximab vs immunochemotherapy (R-CHOP or BR) in older untreated MCL |
| [32985902](https://pubmed.ncbi.nlm.nih.gov/32985902/) | 2021 | RCT | Future Oncol | Phase 3 design of zanubrutinib + rituximab vs BR in transplant-ineligible MCL |
| [32126141](https://pubmed.ncbi.nlm.nih.gov/32126141/) | 2020 | Cohort | Blood Adv | Rituximab/bendamustine and rituximab/cytarabine induction before transplant in MCL |
| [41132246](https://pubmed.ncbi.nlm.nih.gov/41132246/) | 2025 | Guideline | HemaSphere | EHA-EU MCL network guidelines for diagnosis and treatment |
| [40975105](https://pubmed.ncbi.nlm.nih.gov/40975105/) | 2025 | Phase 2 | Lancet Haematol | Rituximab, bendamustine, cytarabine followed by venetoclax in older high-risk MCL |
| [26755518](https://pubmed.ncbi.nlm.nih.gov/26755518/) | 2016 | Review | J Clin Oncol | Mantle cell lymphoma review, including the role of bendamustine in older patients |

## Canada Market Information

The DINs in the table below are single-ingredient products; the table shows the current status of each in the DPD. The local records do not include dosage forms or approved-indication text.

<!-- review:begin ca-lic-20261201s-bendamustine-2 -->

> **Review correction (2026-12-01)**: Originally stated: "Bendamustine has 11 valid single-ingredient licences in Canada." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-bendamustine-2 -->

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02392550 | TREANDA | BENDAMUSTINE HYDROCHLORIDE | Marketed |
| 02392569 | TREANDA | BENDAMUSTINE HYDROCHLORIDE | Marketed |
| 02496852 | BENDAMUSTINE HYDROCHLORIDE FOR INJECTION | BENDAMUSTINE HYDROCHLORIDE | Marketed |
| 02496860 | BENDAMUSTINE HYDROCHLORIDE FOR INJECTION | BENDAMUSTINE HYDROCHLORIDE | Marketed |
| 02496887 | NAT-BENDAMUSTINE | BENDAMUSTINE HYDROCHLORIDE | Marketed |
| 02496895 | NAT-BENDAMUSTINE | BENDAMUSTINE HYDROCHLORIDE | Marketed |
| 02524309 | BENVYON | BENDAMUSTINE HYDROCHLORIDE | Marketed |
| 02541998 | BENDAMUSTINE HYDROCHLORIDE FOR INJECTION | BENDAMUSTINE HYDROCHLORIDE | Marketed |
| 02542005 | BENDAMUSTINE HYDROCHLORIDE FOR INJECTION | BENDAMUSTINE HYDROCHLORIDE | Marketed |
| 02509253 | BENDAMUSTINE HYDROCHLORIDE FOR INJECTION | BENDAMUSTINE HYDROCHLORIDE | Dormant |
| 02509261 | BENDAMUSTINE HYDROCHLORIDE FOR INJECTION | BENDAMUSTINE HYDROCHLORIDE | Dormant |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-bendamustine-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for TREANDA (DIN 02392550), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> TREANDA (bendamustine hydrochloride for injection) is indicated for treatment of patients with:
> • Relapsed indolent B-cell non-Hodgkin lymphoma (NHL) who did not respond to or progressed during or shortly following treatment with a rituximab regimen.

Source: [TREANDA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00069312.PDF), section 1 INDICATIONS; DIN 02392550; product monograph date 2023-01-25; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-bendamustine-1 -->

<!-- review:begin ca-lsmpcfr-20261225-bendamustine-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for TREANDA (DIN 02392550), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> TREANDA (chlorhydrate de bendamustine pour injection) est indiqué pour le traitement d’un(e) :
> • Lymphome non hodgkinien (LNH) à cellules B indolent récidivant n'ayant pas répondu à un traitement à base de rituximab ou ayant progressé durant le traitement à base de rituximab ou peu de temps après.

Source: [TREANDA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00071648.PDF), section 1 INDICATIONS (French product monograph); DIN 02392550; product monograph date 2023-01-25; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-bendamustine-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Conventional cytotoxic (alkylating agent) |
| Myelosuppression Risk | High. Neutropenia, thrombocytopenia and anaemia are listed among the compiled contraindicated conditions. |
| Emetogenicity Classification | Low to moderate |
| Monitoring Items | Complete blood count with differential, liver and renal function |
| Handling Protection | Follow cytotoxic drug handling regulations |

Please refer to the package insert warnings and precautions for full details.

## Safety Considerations

- **Conditions flagged as contraindications in the compiled data:** liver failure, kidney disease, liver disease, gallbladder disease, pyoureter, thrombocytopenia, neutropenia, agranulocytosis, anaemia and macrocytic anaemia. These are not label text and should be checked against the package insert.
- **Drug Interactions:** 100 interactions were recorded. Major-level interactions include deferiprone and samarium (153Sm) lexidronam, both of which carry added bone-marrow suppression concerns. Moderate-level examples include omeprazole, esomeprazole, cimetidine, caffeine, mercaptopurine and ticlopidine.

Please refer to the package insert for complete safety information.

## Conclusion and Next Steps

**Decision: Proceed with Guardrails**

**Rationale:**
Several completed randomized Phase 3 trials (including BRIGHT and the Lancet non-inferiority study) and many Phase 2 studies directly study bendamustine-based therapy in mantle cell lymphoma, and the mechanism is plausible. Haematological toxicity and organ-function limits require guardrails.

**To proceed, the following is needed:**
- Review of Health Canada package insert warnings and contraindications, and of the approved indication text
- Detailed mechanism-of-action data
- Confirmation of whether mantle cell lymphoma is within the currently licensed indications in Canada
- A monitoring plan for myelosuppression, infection risk and renal or hepatic impairment

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data are not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Vivimusta (bendamustine hydrochloride) prescribing information, Azurity Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bf0e08b3-50ab-48e0-a52b-89c04787a75f) |
| 2026-12-01 | „Bendamustine is an alkylating chemotherapy drug that damages DNA in B-cell cancers and is…“ → „Bendamustine is an alkylating chemotherapy drug that damages DNA in B-cell cancers and is…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-01 | „Bendamustine has 11 valid single-ingredient licences in Canada.“ → „The DINs in the table below are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for TREANDA added as a quotation | Added a sourced section | [TREANDA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00069312.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for TREANDA added as a quotation | Added a sourced section | [TREANDA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00071648.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

