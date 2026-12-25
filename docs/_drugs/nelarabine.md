---
layout: default
title: Nelarabine
parent: Model Prediction Only (L5)
nav_order: 646
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "NELARABINE"
predicted_indications: ["relapsing-remitting multiple sclerosis"]
description: "Nelarabine: predicted new indication Relapsing-remitting multiple sclerosis (evidence level L5). In Canada: 1 DIN (1 marketed)"
---

# Nelarabine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **1** 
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

## Nelarabine: Relapsing-remitting multiple sclerosis
{: .text-alpha }

## One-Sentence Summary

Nelarabine was originally used to treat T-cell acute lymphoblastic leukemia and T-lymphoblastic lymphoma.
The TxGNN model predicts it may be effective for **relapsing-remitting multiple sclerosis**,
but currently there are **0 clinical trials** and **0 publications** supporting this direction. The prediction rests on the model output alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Relapsing-remitting multiple sclerosis |
| TxGNN Prediction Score | 0.9943 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for nelarabine: "Nelarabine is a prodrug of the deoxyguanosine analogue 9-β- D -arabinofuranosylguanine (ara-G), a nucleoside metabolic inhibitor. Nelarabine is demethylated by ADA to ara-G, mono-phosphorylated by deoxyguanosine kinase and deoxycytidine kinase, and subsequently converted to the active 5’-triphosphate, ara-GTP." ([DailyMed: Arranon (nelarabine) prescribing information, Sandoz Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0f9051de-5c4d-4c0f-8c19-e15214498cca), label version 2025-03-31; accessed 2026-11-19.) Based on known pharmacology, nelarabine is a prodrug of ara-G, a deoxyguanosine analogue. Ara-G is converted intracellularly to ara-GTP, which is incorporated into DNA and causes selective cytotoxicity in lymphocytes, especially T cells. This mechanism has not been independently verified here.

Relapsing-remitting multiple sclerosis is driven largely by autoreactive T cells (and B cells). A drug that depletes lymphocytes is therefore conceptually relevant. Cladribine, another purine analogue, is already approved for MS, which gives this idea some precedent.

However, the link is hypothetical. Nelarabine carries a well-known boxed warning for severe neurotoxicity, including somnolence, confusion, seizures, peripheral neuropathy, and demyelination or Guillain-Barré-like syndromes. In a demyelinating disease of the central nervous system, this is a serious conflict that may outweigh any theoretical benefit. The very high TxGNN score (0.9943) is a model output only and has not been validated.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02299925 | ATRIANCE | NELARABINE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-nelarabine-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for ATRIANCE (DIN 02299925), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> ATRIANCE® (nelarabine) is indicated for the treatment of patients with T-cell acute lymphoblastic leukemia and T-cell lymphoblastic lymphoma whose disease has not responded to or has relapsed following treatment with at least two chemotherapy regimens.

Source: [ATRIANCE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00068601.PDF), section 1 INDICATIONS; DIN 02299925; product monograph date 2022-11-30; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-nelarabine-1 -->

<!-- review:begin ca-lsmpcfr-20261225-nelarabine-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for ATRIANCE (DIN 02299925), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> ATRIANCEMD (nélarabine) est indiqué pour le traitement de patients atteints d’une leucémie lymphoblastique aiguë à cellules T ou d’un lymphome lymphoblastique à cellules T n’ayant pas répondu à au moins deux chimiothérapies ou ayant eu une rechute après au moins deux chimiothérapies.

Source: [ATRIANCE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00068602.PDF), section 1 INDICATIONS (French product monograph); DIN 02299925; product monograph date 2022-11-30; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-nelarabine-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Conventional cytotoxic (purine nucleoside analogue) |
| Myelosuppression Risk | Medium to high (neutropenia, thrombocytopenia and anaemia are listed among the knowledge-graph contraindication associations) |
| Emetogenicity Classification | Low |
| Monitoring Items | CBC with differential, liver and renal function, bilirubin, and regular neurological assessment |
| Handling Protection | Must follow cytotoxic drug handling regulations |

Please also refer to the package insert warnings and precautions.

## Safety Considerations

- **Contraindication-related conditions (from the knowledge graph, not label text)**: liver failure, epilepsy, thrombocytopenia, neutropenia, agranulocytosis, peripheral nervous system disease, peripheral neuropathy, anaemia, macrocytic anaemia, hyperbilirubinaemia, hereditary hyperbilirubinaemia, Gilbert syndrome, impaired renal function, learning disability, intellectual disability, demyelinating disease, and inflammatory demyelinating polyradiculoneuropathy. The demyelinating disease association is especially relevant to multiple sclerosis.
- **Drug Interactions**: 100 interactions were found in total. Examples of **Major** interactions are:
  - Bupropion
  - Deferiprone
  - Iopamidol
  - Iohexol
  - Samarium (153Sm) lexidronam

  Examples of **Moderate** interactions are:
  - Metronidazole
  - Tinidazole
  - Rosuvastatin
  - Simvastatin
  - Chloroquine
  - Hydroxychloroquine
  - Disulfiram
  - Palifermin

Label warnings and contraindications from the Health Canada package insert were not available, so please refer to the package insert for the full safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by the model score, with no clinical trials or publications. In addition, nelarabine's neurotoxicity and demyelination warnings directly conflict with a demyelinating disease such as multiple sclerosis. Under the evidence level rules this is L5.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Verified mechanism of action data from DrugBank
- Preclinical or mechanistic evidence in MS models, such as experimental autoimmune encephalomyelitis
- A neurotoxicity risk-benefit assessment specific to demyelinating disease
- Approved indication text and dosage form details for the Canadian licence

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Arranon (nelarabine) prescribing information, Sandoz Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0f9051de-5c4d-4c0f-8c19-e15214498cca) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for ATRIANCE added as a quotation | Added a sourced section | [ATRIANCE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00068601.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for ATRIANCE added as a quotation | Added a sourced section | [ATRIANCE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00068602.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

