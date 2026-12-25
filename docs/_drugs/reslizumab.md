---
layout: default
title: Reslizumab
parent: Model Prediction Only (L5)
nav_order: 802
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
monitor_inn: "RESLIZUMAB"
predicted_indications: ["thrombocytopenia due to immune destruction", "primary release disorder of platelets"]
description: "Reslizumab: predicted new indication Thrombocytopenia due to immune destruction (evidence level L5). In Canada: 1 DIN (1 marketed)"
---

# Reslizumab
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

## Reslizumab: Thrombocytopenia due to immune destruction
{: .text-alpha }

## One-Sentence Summary

Reslizumab is an anti-IL-5 antibody originally associated with eosinophilic lung conditions (eosinophilic pneumonia and pulmonary eosinophilia).
The TxGNN model predicts it may be effective for **thrombocytopenia due to immune destruction**, but there are currently **0 clinical trials** and **0 publications** supporting this direction. This is a model prediction only.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Thrombocytopenia due to immune destruction |
| TxGNN Prediction Score | 0.9953 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

A second prediction, **primary release disorder of platelets** (score 0.9925), was also generated. It is also evidence level L5 with a Hold recommendation, and is covered in the sections below.

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for reslizumab: "Reslizumab is an interleukin-5 antagonist (IgG4, kappa). IL-5 is the major cytokine responsible for the growth and differentiation, recruitment, activation, and survival of eosinophils. Reslizumab binds to IL-5 with a dissociation constant of 81 pM, inhibiting the bioactivity of IL-5 by blocking its binding to the alpha chain of the IL-5 receptor complex expressed on the eosinophil surface." ([DailyMed: Cinqair (reslizumab) prescribing information, Teva Respiratory, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=053b9158-2a5b-48b9-bf47-5fa78a35ec33), label version 2020-02-29; accessed 2026-11-19.) Based on general knowledge, reslizumab is an anti-IL-5 monoclonal antibody that reduces eosinophils by blocking IL-5 signalling. This is consistent with its use in eosinophil-driven lung disease.

For the predicted new indication, the mechanistic link is weak. Immune-mediated thrombocytopenia (such as ITP) is driven mainly by autoantibody-mediated platelet destruction and impaired platelet production. No established connection to IL-5 or eosinophils has been identified. A speculative link might exist through Th2/eosinophil-associated immune dysregulation, but no data in this report supports it.

The second prediction, primary release disorder of platelets, is a qualitative platelet function defect (impaired granule secretion). It has no known IL-5 or eosinophil-dependent pathway. The one linked publication is a review of hypereosinophilic syndrome, which concerns eosinophilic disease rather than platelet disorders, so it is likely a spurious association. The high TxGNN scores (0.9953 and 0.9925) are computational predictions only and are not corroborated by clinical or literature evidence.

---

## Clinical Trial Evidence

Currently no related clinical trials registered, for either predicted indication.

---

## Literature Evidence

For thrombocytopenia due to immune destruction (the top prediction), currently no related literature available.

For the second prediction (primary release disorder of platelets), one publication is linked, though its relevance is low:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [20565230](https://pubmed.ncbi.nlm.nih.gov/20565230/) | 2010 | Review | Current Medical Research and Opinion | Review of hypereosinophilic syndrome management, including the anti-IL-5 agent mepolizumab. It addresses eosinophilic disease, not platelet disorders. |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02456419 | CINQAIR | RESLIZUMAB | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-reslizumab-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for CINQAIR (DIN 02456419), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> CINQAIR™ (reslizumab) is indicated as an add-on maintenance treatment of adult patients with severe eosinophilic asthma who:
>  are inadequately controlled with medium-to-high-dose inhaled corticosteroids and an additional asthma controller(s) (eg, LABA) and

Source: [CINQAIR — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00038484.PDF), section 1 INDICATIONS; DIN 02456419; product monograph date 2017-03-16; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-reslizumab-1 -->

<!-- review:begin ca-lsmpcfr-20261225-reslizumab-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for CINQAIR (DIN 02456419), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> CINQAIR (reslizumab) est indiqué comme appoint au traitement de l’asthme éosinophile sévère chez l’adulte :
>  dont l’asthme n’est pas bien maîtrisé malgré l’administration de corticostéroïdes pour inhalation en doses intermédiaires ou élevées et d’un ou de plusieurs autres antiasthmatiques d’appoint (p. ex., bêta2-agoniste à longue durée d’action \[BALA\]), et

Source: [CINQAIR — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00038529.PDF), section 1 INDICATIONS (French product monograph); DIN 02456419; product monograph date 2017-03-16; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-reslizumab-1 -->

## Safety Considerations

Please refer to the package insert for safety information. No warnings, contraindications or drug interaction data were available for this report.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
Both predictions rest only on model scores, with no clinical trials and no supporting literature. The mechanistic link between IL-5 blockade and immune-mediated platelet destruction or platelet release defects is weak. The one linked publication is not relevant to the predicted indications.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications, which are currently missing and block safety screening
- Mechanism of action data (for example, from DrugBank)
- Literature or preclinical evidence linking IL-5/eosinophil biology to immune thrombocytopenia
- Approved indication text and dosage form for the Canadian license (DIN 02456419)
- Route-of-administration compatibility assessment

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Cinqair (reslizumab) prescribing information, Teva Respiratory, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=053b9158-2a5b-48b9-bf47-5fa78a35ec33) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for CINQAIR added as a quotation | Added a sourced section | [CINQAIR — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00038484.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for CINQAIR added as a quotation | Added a sourced section | [CINQAIR — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00038529.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

