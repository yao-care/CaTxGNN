---
layout: default
title: Ipilimumab
parent: Model Prediction Only (L5)
nav_order: 493
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Ipilimumab: predicted new indication Choroideremia (evidence level L5). Approved use: Metastatic melanoma"
monitor_inn: "IPILIMUMAB"
predicted_indications: ["choroideremia"]
---

# Ipilimumab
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

## Ipilimumab: From Metastatic Melanoma to Choroideremia
{: .text-alpha }

## One-Sentence Summary

Ipilimumab is an immune checkpoint antibody (anti-CTLA-4) originally used to treat metastatic melanoma.
The TxGNN model predicts it may be effective for **choroideremia** (a rare inherited retinal degeneration), but **no clinical trials and no publications** currently support this direction.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Metastatic melanoma |
| Predicted New Indication | Choroideremia |
| TxGNN Prediction Score | 0.9906 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for ipilimumab: "CTLA-4 is a negative regulator of T-cell activity. Ipilimumab is a monoclonal antibody that binds to CTLA-4 and blocks the interaction of CTLA-4 with its ligands, CD80/CD86. Blockade of CTLA-4 has been shown to augment T-cell activation and proliferation, including the activation and proliferation of tumor infiltrating T-effector cells." ([DailyMed: Yervoy (ipilimumab) prescribing information, E.R. Squibb & Sons, L.L.C.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2265ef30-253e-11df-8a39-0800200c9a66), label version 2026-08-20; accessed 2026-11-19.) Ipilimumab is known to block CTLA-4, which enhances T-cell priming and activation. This is the basis of its use in melanoma, where it helps the immune system attack tumour cells.

Choroideremia is a different kind of disease. It is an X-linked inherited retinal degeneration caused by loss of function of the *CHM* gene (REP1 protein). It is not driven by tumor immune evasion, so there is no plausible biological reason why CTLA-4 blockade would help. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

Systemic checkpoint blockade can also cause immune-related eye adverse events such as uveitis. These would be undesirable in an already degenerating retina.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available.

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02379384 | YERVOY | IPILIMUMAB | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

Dosage form and approved indication text were not available for this licence.

---

<!-- review:begin ca-lsmpc-20261225-ipilimumab-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for YERVOY (DIN 02379384), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Pr
> YERVOY® (ipilimumab for injection) is indicated for:
> Unresectable or Metastatic Melanoma:
> • Yervoy as a single agent is indicated for the treatment of unresectable or metastatic melanoma.
> • Yervoy in combination with nivolumab is indicated for the treatment of adult patients with unresectable or metastatic melanoma who have not received prior systemic therapy for unresectable or metastatic melanoma.

Source: [YERVOY — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086142.PDF), section 1 INDICATIONS; DIN 02379384; product monograph date 2026-09-16; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-ipilimumab-1 -->

<!-- review:begin ca-lsmpcfr-20261225-ipilimumab-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for YERVOY (DIN 02379384), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> YERVOY (Ipilimumab pour injec on) est indiqué pour :
> Mélanome non résécable ou métasta que :
> • Yervoy est indiqué en monothérapie dans le traitement du mélanome non résécable ou métasta que.
> • Yervoy est indiqué en associa on avec le nivolumab pour le traitement des adultes a eints de mélanome non résécable ou métasta que qui n’ont reçu aucun traitement à ac on générale antérieur contre le mélanome non résécable ou métasta que.

Source: [YERVOY — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086424.PDF), section 1 INDICATIONS (French product monograph); DIN 02379384; product monograph date 2026-09-16; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-ipilimumab-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Immunotherapy (anti-CTLA-4 monoclonal antibody), not a conventional cytotoxic agent |
| Myelosuppression Risk | Please refer to the package insert warnings and precautions |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Immune-related adverse events: liver function, thyroid function, and signs of colitis, dermatitis and ocular inflammation. Please also refer to the package insert. |
| Handling Protection | Please refer to the package insert and local institutional handling policies |

---

## Safety Considerations

- **Drug Interactions**: 100 interactions were identified. The 20 listed in the compiled data include:
  - **Major**: anticoagulants, including apixaban, betrixaban, bivalirudin, dalteparin, desirudin, edoxaban, argatroban and danaparoid.
  - **Moderate**: corticosteroids (hydrocortisone, triamcinolone, dexamethasone, betamethasone, budesonide, prednisolone, prednisone), metronidazole, tinidazole, naltrexone, rosuvastatin and simvastatin.
- **Ocular risk**: Immune-related eye inflammation, such as uveitis, is a recognised risk of checkpoint blockade. This is a particular concern in a retinal disease.

Please refer to the package insert for warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is very high, but there are no trials or publications for choroideremia. The disease mechanism (inherited loss of *CHM* function) has no plausible link to CTLA-4 blockade. Immune-related eye toxicity adds a safety concern.

**To proceed, the following is needed:**
- Mechanistic or preclinical evidence linking CTLA-4 blockade to retinal degeneration in choroideremia
- Package insert warnings and contraindications, particularly for ocular adverse events
- Detailed mechanism of action data
- Confirmation that the high score is not a TxGNN model (deep learning) artefact

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Yervoy (ipilimumab) prescribing information, E.R. Squibb & Sons, L.L.C.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2265ef30-253e-11df-8a39-0800200c9a66) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for YERVOY added as a quotation | Added a sourced section | [YERVOY — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086142.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for YERVOY added as a quotation | Added a sourced section | [YERVOY — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086424.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

