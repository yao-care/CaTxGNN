---
layout: default
title: Ponatinib
parent: Model Prediction Only (L5)
nav_order: 753
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Ponatinib: predicted new indication Fibromatosis, gingival (evidence level L5). Approved use: Chronic myelogenous leukemia, BCR-ABL1 positive"
monitor_inn: "PONATINIB"
predicted_indications: ["fibromatosis, gingival", "liposarcoma"]
---

# Ponatinib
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

## Ponatinib: From BCR-ABL1-Positive Chronic Myelogenous Leukemia to Fibromatosis, Gingival
{: .text-alpha }

## One-Sentence Summary

Ponatinib was originally used to treat BCR-ABL1-positive chronic myelogenous leukemia.
The TxGNN model predicts it may be effective for **gingival fibromatosis** (top-ranked prediction), but there are currently **0 clinical trials** and **0 publications** supporting this direction.
A second prediction, **liposarcoma**, has **0 clinical trials** and **1 preclinical publication**.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Chronic myelogenous leukemia, BCR-ABL1 positive |
| Predicted New Indication | Fibromatosis, gingival |
| TxGNN Prediction Score | 0.9904 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for ponatinib: "Ponatinib is a kinase inhibitor. Ponatinib inhibited the in vitro tyrosine kinase activity of ABL and T315I mutant ABL with IC 50 concentrations of 0.4 nM and 2.0 nM, respectively. Ponatinib inhibited the in vitro activity of additional kinases with IC 50 concentrations between 0.1 nM and 20 nM, including members of the VEGFR, PDGFR, FGFR, EPH receptors and SRC families of kinases, and KIT, RET, TIE2, and FLT3." ([DailyMed: Iclusig (ponatinib hydrochloride) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=16d804b6-4957-43ee-b18c-3b36ec37c5ac), label version 2026-08-14; accessed 2026-11-19.) Based on known information, ponatinib is a multi-targeted tyrosine kinase inhibitor (targeting BCR-ABL, FGFR, PDGFR, VEGFR, SRC and KIT). Its efficacy in BCR-ABL1-positive chronic myelogenous leukemia has been established, and mechanistically it may be applicable to conditions driven by kinase signaling.

For **gingival fibromatosis**, the only support is the high TxGNN score (0.9904). Kinase signaling in fibroblast proliferation and extracellular matrix deposition could plausibly relate to fibrotic overgrowth, but this link is speculative and not backed by clinical or literature evidence. Gingival fibromatosis is a rare and mostly benign condition, and ponatinib's cardiovascular and vascular occlusive toxicity would be hard to justify for it.

**Secondary prediction: liposarcoma** (score 0.9900). Ponatinib inhibits several receptor tyrosine kinases (FGFR, PDGFR, KIT, SRC, RET) that may drive sarcoma biology. One 2017 preclinical study identified druggable kinase targets in liposarcoma. From the available information, I cannot confirm that ponatinib itself was tested or found active, so this evidence is indirect and preclinical (L4).

---

## Clinical Trial Evidence

Currently no related clinical trials registered, for either gingival fibromatosis or liposarcoma.

---

## Literature Evidence

For gingival fibromatosis, currently no related literature available.

For liposarcoma (secondary prediction), one publication is available:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [29132397](https://pubmed.ncbi.nlm.nih.gov/29132397/) | 2017 | Preclinical (kinase profiling / RNAi and drug screening) | Journal of Hematology & Oncology | Kinase profiling of liposarcomas identified druggable kinase targets; liposarcoma is an understudied cancer with limited progress in treating metastatic disease |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02437333 | ICLUSIG | PONATINIB (PONATINIB HYDROCHLORIDE) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-ponatinib-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for ICLUSIG (DIN 02437333), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> ICLUSIG (ponatinib tablets) is indicated for:
> • the treatment of adult patients with chronic phase (CP), accelerated phase (AP), or blast phase (BP) chronic myeloid leukemia (CML) or Philadelphia chromosome positive acute lymphoblastic leukemia (Ph+ ALL) for whom other tyrosine kinase inhibitor (TKI) therapy is not appropriate, including CML or Ph+ ALL that is T315I mutation positive or where there is prior TKI resistance or intolerance.

Source: [ICLUSIG — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00078669.PDF), section 1 INDICATIONS; DIN 02437333; product monograph date 2025-02-24; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-ponatinib-1 -->

<!-- review:begin ca-lsmpcfr-20261225-ponatinib-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for ICLUSIG (DIN 02437333), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> ICLUSIG (comprimés de ponatinib) est indiqué pour :
> • le traitement de patients adultes atteints de leucémie myéloïde chronique (LMC) en phase chronique (PC), accélérée (PA) ou blastique (PB) ou de leucémie lymphoblastique aiguë (LLA) à chromosome Philadelphie positif (Ph+) et pour qui un autre traitement avec inhibiteurs de la tyrosine-kinase (ITK) ne convient pas, y compris les cas de LMC ou de LLA Ph+ avec présence de la mutation T315I ou les cas associés à une résistance ou une intolérance à l’ITK.

Source: [ICLUSIG — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00078920.PDF), section 1 INDICATIONS (French product monograph); DIN 02437333; product monograph date 2025-02-24; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-ponatinib-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (multi-targeted tyrosine kinase inhibitor) |
| Myelosuppression Risk | Please refer to the package insert warnings and precautions |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Please refer to the package insert; routine monitoring typically includes CBC, liver function and cardiovascular status |
| Handling Protection | Please refer to the package insert warnings and precautions |

---

## Safety Considerations

**Drug Interactions** (100 interactions recorded; examples from the first 20 reviewed):
- **Major**: Acetylsalicylic acid, Clarithromycin
- **Moderate**: Loperamide, Aprepitant, Dexamethasone, Naldemedine, Naltrexone, Metronidazole, Miconazole
- **Minor**: Famotidine, Ranitidine, Cimetidine, Nizatidine, Rabeprazole, Omeprazole, Lansoprazole, Dexlansoprazole, Pantoprazole, Magnesium oxide, Naloxegol

Warnings and contraindications from the Canadian package insert were not available in the data compiled for this report. Please refer to the package insert for them.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The gingival fibromatosis prediction rests only on a model score, with no clinical trials or literature (L5). Ponatinib's vascular occlusive and cardiovascular toxicity makes the risk-benefit profile unfavourable for a mostly benign condition. Liposarcoma is a more plausible research question (L4, preclinical only) but does not yet justify clinical advancement.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Detailed mechanism of action data (MOA)
- Confirmation of whether ponatinib was specifically tested in the liposarcoma kinase screening study
- Preclinical evidence (e.g., fibroblast or cell-line studies) for gingival fibromatosis
- Approved indication text and dosage form for DIN 02437333
- A risk-benefit assessment of cardiovascular and vascular occlusive toxicity for the proposed indications

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Iclusig (ponatinib hydrochloride) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=16d804b6-4957-43ee-b18c-3b36ec37c5ac) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for ICLUSIG added as a quotation | Added a sourced section | [ICLUSIG — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00078669.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for ICLUSIG added as a quotation | Added a sourced section | [ICLUSIG — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00078920.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

