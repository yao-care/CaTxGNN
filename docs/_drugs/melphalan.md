---
layout: default
title: Melphalan
parent: Model Prediction Only (L5)
nav_order: 582
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
monitor_inn: "MELPHALAN"
predicted_indications: ["female breast carcinoma", "rectum mucinous adenocarcinoma", "colon mucinous adenocarcinoma", "gallbladder mucinous adenocarcinoma", "cervical mucinous adenocarcinoma", "endometrial mucinous adenocarcinoma"]
description: "Melphalan: predicted new indication Female breast carcinoma (evidence level L5). In Canada: 4 DINs (4 marketed)"
---

# Melphalan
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

## Melphalan: Female breast carcinoma
{: .text-alpha }

## One-Sentence Summary

Melphalan is an alkylating chemotherapy drug, originally used to treat ovarian cancer.
The TxGNN model predicts it may be effective for **female breast carcinoma**.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Female breast carcinoma |
| TxGNN Prediction Score | 0.9967 |
| Evidence Level | L5 (as assessed in the data compiled for this report; see note below) |
| Canada Market Status | Marketed (marketed DINs: 4 of 4) |
| Number of DINs | 4 (marketed: 4) |
| Recommended Decision | Hold |

*Note on evidence level:* No trial for this indication is a randomized Phase 2/3 study. The strongest evidence is one completed Phase 2 study (n=64) of a multi-drug high-dose regimen. Under the stricter reading of the level rules, the evidence is closer to L3 to L4. The L2 label should be treated as an upper bound.

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for melphalan: "Melphalan is an alkylating agent of the bischloroethylamine type. As a result, its cytotoxicity appears to be related to the extent of its interstrand cross-linking with DNA, probably by binding at the N 7 position of guanine." ([DailyMed: Evomela (melphalan) prescribing information, Acrotech Biopharma Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=69f55869-dc11-408e-8fc7-47634269a52c), label version 2026-09-15; accessed 2026-11-19.) Based on general pharmacology, melphalan is a DNA-alkylating agent. It forms interstrand crosslinks that block DNA replication and trigger cell death. Its efficacy in ovarian cancer is established.

Ovarian cancer and gonadal germ cell tumors are both gynaecological or gonadal malignancies, and germ cell tumors are typically chemosensitive. High-dose melphalan with autologous stem cell rescue is a rational salvage strategy for relapsed, poor-prognosis disease, which is the setting studied in the trials below.

Caveats: the TxGNN score is very high, but the model score alone does not show clinical benefit. Melphalan appears in the available trials mainly as one component of multi-drug regimens, so its individual contribution cannot be isolated.

---

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00936936](https://clinicaltrials.gov/study/NCT00936936) | Phase 2 | Completed | 64 | Two cycles of high-dose chemotherapy (gemcitabine, docetaxel, melphalan, carboplatin, then ifosfamide, carboplatin, etoposide) for relapsed, poor-prognosis germ-cell tumors; results not summarized in the data |
| [NCT00003425](https://clinicaltrials.gov/study/NCT00003425) | Phase 1/2 | Completed | 25 | Escalating-dose melphalan with autologous stem cell support and amifostine cytoprotection in cancer patients, including germ cell tumors |
| [NCT00060255](https://clinicaltrials.gov/study/NCT00060255) | Phase 2 | Completed | 451 | Eight high-dose chemotherapy regimens with autologous transplant across hematologic malignancies and selected solid tumors; germ cell tumors are a small subset |
| [NCT00638898](https://clinicaltrials.gov/study/NCT00638898) | Phase 1 | Completed | 25 | Busulfan, melphalan and topotecan with autologous transplant in advanced or recurrent tumors; melphalan's contribution cannot be isolated |
| [NCT00536601](https://clinicaltrials.gov/study/NCT00536601) | NA | Completed | 174 | Pilot of high-dose chemotherapy regimens with or without total-body irradiation before autologous transplant; mostly hematologic malignancies |
| [NCT00003926](https://clinicaltrials.gov/study/NCT00003926) | Phase 1 | Terminated | 13 | Amifostine as chemoprotectant with autologous transplant in pediatric solid and brain tumors; limited melphalan efficacy data |
| [NCT00002750](https://clinicaltrials.gov/study/NCT00002750) | Phase 1 | Completed | 6 | Intrathecal melphalan for recurrent neoplastic meningitis; different route and indication |

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [14151951](https://pubmed.ncbi.nlm.nih.gov/14151951/) | 1964 | Preclinical/Other | Acta - Unio Internationalis Contra Cancrum | Early study of hormonal and alkylating drugs and pituitary follicle-stimulating function; no abstract, and little relevance to clinical efficacy in germ cell tumors |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00004715 | ALKERAN | MELPHALAN | Marketed |
| 02087286 | ALKERAN | BUFFER SOLUTION; MELPHALAN (MELPHALAN HYDROCHLORIDE) | Marketed |
| 02473348 | MELPHALAN FOR INJECTION | BUFFER SOLUTION; MELPHALAN (MELPHALAN HYDROCHLORIDE) | Marketed |
| 02480026 | TARO-MELPHALAN | BUFFER SOLUTION; MELPHALAN (MELPHALAN HYDROCHLORIDE) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-melphalan-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for ALKERAN (DIN 00004715), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> ALKERAN® (melphalan) is indicated for:
> • the palliative treatment of multiple myeloma
> • the palliation of nonresectable epithelial carcinoma of the ovary.
> • ALKERAN® for injection has been administered by hyperthermic isolated limb perfusion as an adjuvant to surgery in the treatment of malignant melanoma. However, there have been no prospective controlled or uncontrolled trials evaluating dose and its relationship to disease response and/or toxicity.

Source: [ALKERAN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00076418.PDF), section 1 INDICATIONS; DIN 00004715; product monograph date 2024-07-23; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-melphalan-1 -->

<!-- review:begin ca-lsmpcfr-20261225-melphalan-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for ALKERAN (DIN 00004715), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> ALKERANMD (melphalan) est indiqué dans les cas suivants :
> • traitement palliatif du myélome multiple;
> • palliation du cancer de l’épithélium ovarien non résécable;
> • ALKERANMD pour injection a été administré par perfusion hyperthermique d’un membre isolé comme adjuvant à la chirurgie dans le traitement du mélanome malin. Cependant, aucune étude prospective contrôlée ou non contrôlée n’a été réalisée pour évaluer la posologie et son lien avec la maladie ou la toxicité.

Source: [ALKERAN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00076989.PDF), section 1 INDICATIONS (French product monograph); DIN 00004715; product monograph date 2024-07-23; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-melphalan-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Conventional cytotoxic (alkylating agent, nitrogen mustard class) |
| Myelosuppression Risk | High (the knowledge graph links melphalan with leukopenia, neutropenia, thrombocytopenia and anemia as contraindication-related conditions; high-dose use requires stem cell rescue) |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Complete blood count with differential, liver and renal function |
| Handling Protection | Must follow cytotoxic drug handling regulations |

---

## Safety Considerations

- **Contraindication-related conditions (from the knowledge graph, not label text):** kidney disease, thrombocytopenia, anemia (including macrocytic and hemolytic anemia), leukopenia, agranulocytosis, neutropenia (including congenital and idiopathic forms), interstitial lung disease, pulmonary fibrosis, drug-induced liver injury, vasculitis, and pyoureter.
- **Drug Interactions:** 100 interactions were found. Moderate-level interactions include amphotericin B (conventional, lipid complex, cholesteryl sulfate and liposomal forms). Minor-level interactions include cimetidine, levofloxacin, zinc sulfate and zinc gluconate. Others, such as lansoprazole, omeprazole, pantoprazole, famotidine, metformin, prednisone, simvastatin, morphine, vancomycin, granisetron and dolasetron, have an unclassified interaction level.
- Official label warnings and contraindications were not available in the data compiled for this report. Please refer to the package insert for full safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The TxGNN score is high, but the supporting trials are small, early-phase, and mostly use melphalan in multi-drug high-dose regimens, so its independent effect cannot be assessed. The only literature is a 1964 non-clinical paper. Chemotherapy for germ cell tumors is well established with other agents, and this drug carries high myelosuppression risk. Other predicted indications (the mucinous adenocarcinomas of rectum, colon, gallbladder, cervix and endometrium) rest on model prediction alone and are also on hold.

**To proceed, the following is needed:**
- Full results of NCT00936936 and NCT00003425, with germ-cell-specific outcomes
- Comparison against standard salvage regimens for relapsed germ cell tumors
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Mechanism of action data (for example from DrugBank)
- Approved indication text for each Canadian DIN
- A safety monitoring plan for high-dose use, including stem cell support, renal function and pulmonary toxicity

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Evomela (melphalan) prescribing information, Acrotech Biopharma Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=69f55869-dc11-408e-8fc7-47634269a52c) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for ALKERAN added as a quotation | Added a sourced section | [ALKERAN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00076418.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for ALKERAN added as a quotation | Added a sourced section | [ALKERAN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00076989.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

