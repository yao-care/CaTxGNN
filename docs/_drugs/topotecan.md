---
layout: default
title: Topotecan
parent: Model Prediction Only (L5)
nav_order: 924
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Topotecan: predicted new indication Female breast carcinoma (evidence level L5). Approved use: Ovarian cancer (including several ovarian subtypes such as germ cell…"
monitor_inn: "TOPOTECAN"
predicted_indications: ["female breast carcinoma", "adult germ cell tumor"]
---

# Topotecan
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

## Topotecan: From Ovarian Cancer to Female Breast Carcinoma
{: .text-alpha }

## One-Sentence Summary

Topotecan is a chemotherapy drug originally used to treat ovarian cancer.
The TxGNN model predicts it may be effective for **female breast carcinoma**,
with **3 registered clinical trials** and **20 publications** currently supporting this direction. Most of these are early-phase, terminated or indirect, so the evidence is limited.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Ovarian cancer (including several ovarian subtypes such as germ cell tumour and yolk sac tumour) |
| Predicted New Indication | Female breast carcinoma |
| TxGNN Prediction Score | 0.9992 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 4 of 4) |
| Number of DINs | 4 (marketed: 4) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for topotecan: "Topoisomerase I relieves torsional strain in DNA by inducing reversible single-strand breaks. Topotecan binds to the topoisomerase I-DNA complex and prevents re-ligation of these single-strand breaks. The cytotoxicity of topotecan is thought to be due to double-strand DNA damage produced during DNA synthesis, when replication enzymes interact with the ternary complex formed by topotecan, topoisomerase I, and DNA." ([DailyMed: Hycamtin (topotecan) prescribing information, Sandoz Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b23b46f5-c276-47f5-8bbd-940680b3f579), label version 2023-09-18; accessed 2026-11-19.) Based on known pharmacology, topotecan is a topoisomerase I inhibitor. It causes DNA damage in rapidly dividing cells, and its efficacy in ovarian cancer has been established.

Preclinical work suggests that topoisomerase I inhibition can produce synthetic lethality in MYC-driven cancers through abnormal accumulation of R-loops. This is relevant to MYC-amplified breast cancer subtypes such as triple-negative disease. Topotecan is also a substrate of the BCRP/ABCG2 efflux transporter, which is expressed in breast cancer and may drive drug resistance.

The very high TxGNN score supports biological plausibility, but it is a model prediction and not clinical evidence.

---

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00006032](https://clinicaltrials.gov/study/NCT00006032) | Phase 2 | Terminated | Not reported | Intensive-dose topotecan, ifosfamide/mesna and etoposide followed by autologous stem cell rescue in metastatic breast cancer; the multi-agent, high-dose regimen means topotecan's own contribution cannot be isolated |
| [NCT02419495](https://clinicaltrials.gov/study/NCT02419495) | Phase 1 | Terminated | 221 | Safety of selinexor combined with several standard chemotherapies in advanced solid tumours; no breast-specific topotecan signal |
| [NCT06840886](https://clinicaltrials.gov/study/NCT06840886) | Phase 1 | Recruiting | 426 | First-in-human dose escalation and expansion study of PHST001 in advanced solid tumours; topotecan's role is unclear and no efficacy results exist |

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [9413954](https://pubmed.ncbi.nlm.nih.gov/9413954/) | 1997 | Phase 2 trial | Br J Cancer | Continuous infusional topotecan in advanced breast cancer and NSCLC showed no evidence of increased efficacy |
| [11455218](https://pubmed.ncbi.nlm.nih.gov/11455218/) | 2001 | Pilot study | Onkologie | Topotecan as primary chemotherapy for brain metastases in metastatic breast cancer |
| [9425961](https://pubmed.ncbi.nlm.nih.gov/9425961/) | 1997 | Review | Semin Oncol | Potential role of topotecan in advanced breast cancer |
| [9445630](https://pubmed.ncbi.nlm.nih.gov/9445630/) | 1997 | Review | Gynakol Geburtshilfliche Rundsch | New drugs in breast carcinoma therapy: status and outlook |
| [7910993](https://pubmed.ncbi.nlm.nih.gov/7910993/) | 1994 | Review | World J Surg | Overview of metastatic breast cancer management |
| [25236865](https://pubmed.ncbi.nlm.nih.gov/25236865/) | 2015 | Review | AAPS J | BCRP/ABCG2 drug transport; topotecan is a substrate, relevant to resistance |
| [37987734](https://pubmed.ncbi.nlm.nih.gov/37987734/) | 2023 | Preclinical | Cancer Res | TOP1 inhibition causes synthetic lethality in MYC-driven breast cancer cells via R-loop accumulation |
| [10930538](https://pubmed.ncbi.nlm.nih.gov/10930538/) | 2000 | Preclinical | Biochem Pharmacol | BCRP expression in topotecan-resistant breast carcinoma cells |
| [10472342](https://pubmed.ncbi.nlm.nih.gov/10472342/) | 1999 | Preclinical | Anticancer Res | Xenograft sensitivity to doxorubicin, cisplatin, irinotecan and topotecan, including breast lines |
| [39657238](https://pubmed.ncbi.nlm.nih.gov/39657238/) | 2024 | Preclinical | ACS Appl Mater Interfaces | Topotecan-loaded nanoparticle drug-gene therapy for metastatic breast cancer |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02379422 | TOPOTECAN HYDROCHLORIDE FOR INJECTION | TOPOTECAN (TOPOTECAN HYDROCHLORIDE) | Marketed |
| 02390981 | TOPOTECAN INJECTION | TOPOTECAN (TOPOTECAN HYDROCHLORIDE) | Marketed |
| 02396378 | TOPOTECAN HYDROCHLORIDE FOR INJECTION | TOPOTECAN (TOPOTECAN HYDROCHLORIDE) | Marketed |
| 02441071 | TEVA-TOPOTECAN | TOPOTECAN (TOPOTECAN HYDROCHLORIDE) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-topotecan-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for TOPOTECAN HYDROCHLORIDE FOR INJECTION (DIN 02379422), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Adults
> Topotecan Hydrochloride for Injection (topotecan hydrochloride) is indicated for the treatment of:
>  metastatic carcinoma of the ovary after failure of initial or subsequent therapy.

Source: [TOPOTECAN HYDROCHLORIDE FOR INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00060717.PDF), section 1 INDICATIONS; DIN 02379422; product monograph date 2021-04-09; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-topotecan-1 -->

<!-- review:begin ca-lsmpcfr-20261225-topotecan-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for TOPOTECAN HYDROCHLORIDE FOR INJECTION (DIN 02379422), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Adultes
> Chlorhydrate de topotécan pour injection (chlorhydrate de topotécan) est indiqué pour le traitement :
> • du cancer métastatique de l’ovaire après l’échec du premier ou du deuxième traitement.
> • des cas sensibles de cancer du poumon à petites cellules après l'échec d'une chimiothérapie de première intention (défini comme une récurrence au moins 60 jours suivant la chimiothérapie de première intention).

Source: [TOPOTECAN HYDROCHLORIDE FOR INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00061698.PDF), section 1 INDICATIONS (French product monograph); DIN 02379422; product monograph date 2021-04-09; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-topotecan-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Conventional cytotoxic (topoisomerase I inhibitor, camptothecin class) |
| Myelosuppression Risk | High (neutropenia, thrombocytopenia and anaemia are consistent with the contraindication-related conditions listed in the knowledge graph) |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Complete blood count with differential, liver and renal function |
| Handling Protection | Must follow cytotoxic drug handling regulations |

---

## Safety Considerations

- **Contraindication-related conditions (from the knowledge graph, not label text)**: thrombocytopenia, neutropenia, agranulocytosis, anaemia, macrocytic anaemia, interstitial lung disease, diarrhoeal disease, impaired renal function, pulmonary fibrosis, postinflammatory pulmonary fibrosis.
- **Drug interactions**: 100 interactions were recorded. The more significant ones include:
  - **Major**: deferiprone, samarium (153Sm) lexidronam
  - **Moderate**: eliglustat, rolapitant, iobenguane (I-131), palifermin, strontium chloride Sr-89, ibritumomab tiuxetan
  - **Minor**: levofloxacin, caffeine

Official package insert warnings and contraindications were not available in the data compiled for this report. Please refer to the package insert for complete safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is very high, but the supporting clinical evidence for breast cancer is weak: the only breast-specific Phase 2 study was terminated, one infusional Phase 2 study showed no increased efficacy, and the rest is preclinical, review or indirect material. Package insert safety data are also missing, so safety screening cannot proceed yet.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (currently a blocking gap)
- Mechanism of action data from DrugBank
- Clinical data specific to topotecan in breast cancer, particularly triple-negative or MYC-driven subtypes
- A review of the myelosuppression, pulmonary and renal risks listed above before any further study

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Hycamtin (topotecan) prescribing information, Sandoz Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b23b46f5-c276-47f5-8bbd-940680b3f579) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for TOPOTECAN HYDROCHLORIDE FOR INJECTION added as a quotation | Added a sourced section | [TOPOTECAN HYDROCHLORIDE FOR INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00060717.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for TOPOTECAN HYDROCHLORIDE FOR INJECTION added as a quotation | Added a sourced section | [TOPOTECAN HYDROCHLORIDE FOR INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00061698.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

