---
layout: default
title: Degarelix
parent: Model Prediction Only (L5)
nav_order: 258
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Degarelix: predicted new indication Hypertrichosis (disease) (evidence level L5). Approved use: Not available in the compiled data"
monitor_inn: "DEGARELIX"
predicted_indications: ["hypertrichosis (disease)", "Ambras type hypertrichosis universalis congenita", "syndrome with a Dandy-Walker malformation as major feature", "malformation syndrome with odontal and/or periodontal component", "isolated genetic hair shaft abnormality", "allergic urticaria", "cold urticaria", "familial male-limited precocious puberty", "centra precocious puberty 1", "familial isolated trichomegaly"]
---

# Degarelix
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **10** 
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

## Degarelix: From Its Approved Use to Hypertrichosis (Prediction Only)
{: .text-alpha }

## One-Sentence Summary

Degarelix is a GnRH receptor antagonist marketed in Canada as FIRMAGON. The approved indication text was not available in the data compiled for this report.
The TxGNN model predicts it may be effective for **hypertrichosis**, but **no clinical trials and no publications** currently support this prediction, so it rests on the TxGNN model (deep learning) score alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not available in the compiled data |
| Predicted New Indication | Hypertrichosis (disease) |
| TxGNN Prediction Score | 0.9999 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

Degarelix is a GnRH receptor antagonist. It suppresses LH and FSH, which lowers gonadal androgen and estrogen levels. This description is based on the drug's known class. According to the Mechanism of Action section of the US FDA-approved prescribing information for degarelix: "Degarelix is a GnRH receptor antagonist. It binds reversibly to the pituitary GnRH receptors, thereby reducing the release of gonadotropins and consequently testosterone." ([DailyMed: Firmagon (degarelix) prescribing information, Ferring Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ab11dd8a-0fd9-4013-89ab-e114557c7e4b), label version 2024-01-30; accessed 2026-11-19.)

In theory, suppressing androgens could reduce androgen-dependent hair growth, such as hirsutism-type hypertrichosis. However, most forms of hypertrichosis are not androgen-dependent: they are congenital, drug-induced, or part of a syndrome. The mechanistic link is therefore weak. The very high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. It is not backed by clinical or literature evidence.

**Other predicted indications (all L5, no trials or literature):**

| Rank | Predicted Indication | Score | Assessment |
|---|---|---|---|
| 2 | Ambras type hypertrichosis universalis congenita | 0.9998 | Not driven by gonadal androgens (TRPS1 regulation); no clear rationale |
| 3 | Syndrome with Dandy-Walker malformation | 0.9998 | Structural developmental disorder; no plausible mechanism |
| 4 | Malformation syndrome with odontal/periodontal component | 0.9998 | Likely a similarity the model learned between related diseases, not biological evidence |
| 5 | Isolated genetic hair shaft abnormality | 0.9998 | Structural, not hormonally mediated |
| 6 | Allergic urticaria | 0.9997 | Urticaria is a known adverse event of the drug, so this is more likely a safety signal |
| 7 | Cold urticaria | 0.9986 | No mechanistic pathway; histamine-releasing potential argues against use |
| 8 | Familial male-limited precocious puberty | 0.9984 | Driven by activating LHCGR mutations downstream of the pituitary, so GnRH antagonism is not expected to help |
| 9 | Central precocious puberty 1 | 0.9967 | Most biologically plausible, since GnRH-axis suppression is the established principle; remains a research question only |
| 10 | Familial isolated trichomegaly | 0.9965 | Not known to be androgen-driven |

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
| 02337029 | FIRMAGON | DEGARELIX (DEGARELIX ACETATE) | Marketed |
| 02337037 | FIRMAGON | DEGARELIX (DEGARELIX ACETATE) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-degarelix-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for FIRMAGON (DIN 02337029), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> FIRMAGON® (degarelix) is a gonadotropin-releasing hormone (GnRH) receptor antagonist (blocker) indicated for testosterone suppression in patients with advanced hormone-dependent prostate cancer in whom androgen deprivation is warranted.
> Approval of FIRMAGON for prostate cancer is based on testosterone suppression to castrate levels. Evidence of palliation or prolongation of survival has not been established for FIRMAGON in prostate cancer.

Source: [FIRMAGON — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00034229.PDF), section 1 INDICATIONS; DIN 02337029; product monograph date 2016-03-18; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-degarelix-1 -->

<!-- review:begin ca-lsmpcfr-20261225-degarelix-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for FIRMAGON (DIN 02337029), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> FIRMAGON® (degarelix) est un antagoniste (inhibiteur) du récepteur de la gonadolibérine (GnRH) ; son utilisation est indiquée pour la suppression de la testostérone chez les patients atteints d'un cancer avancé et hormono-dépendant de la prostate pour qui un traitement antiandrogène est indiqué.
> L’approbation de l’utilisation de FIRMAGON pour le cancer de la prostate est basée sur la suppression de la testostérone à des niveaux équivalents à ceux obtenus par la castration. On n’a pas établi de preuves cliniques de palliation ou de prolongation de la survie par l'utilisation de FIRMAGON dans le cancer de la prostate.

Source: [FIRMAGON — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00034842.PDF), section 1 INDICATIONS (French product monograph); DIN 02337029; product monograph date 2016-03-18; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-degarelix-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Hormonal therapy (GnRH antagonist), not a conventional cytotoxic agent |
| Myelosuppression Risk | Please refer to the package insert warnings and precautions |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Please refer to the package insert warnings and precautions |
| Handling Protection | Please refer to the package insert warnings and precautions |

---

## Safety Considerations

- **Contraindication signals from the knowledge graph** (these come from drug-disease graph edges, not from label text): long QT syndrome, familial long QT syndrome, torsades de pointes, liver disease, gallbladder disease, potassium deficiency disease.
- **Drug Interactions** (100 interactions found; examples shown):
  - **Major:** cisapride, dolasetron
  - **Moderate:** clarithromycin, levofloxacin, ondansetron, granisetron, palonosetron, famotidine, loperamide, and several laxatives and bowel-preparation agents (bisacodyl, picosulfuric acid, polyethylene glycol, lactulose, magnesium citrate, magnesium hydroxide)
  - **Minor:** metronidazole
  - Many of these interactions are likely related to QT prolongation and electrolyte disturbance.
- **Adverse-event signal:** urticaria and injection-site reactions have been associated with degarelix, which argues against the urticaria predictions.

Package insert warnings and contraindications were not available. Please refer to the package insert for full safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The top prediction has no clinical trials or literature (Evidence Level L5), and its mechanistic link is weak because most hypertrichosis is not androgen-driven. Of all the predictions, only central precocious puberty is mechanistically coherent, and it is already treated with established GnRH agonists. It should be handled as a research question, not a development candidate.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Approved indication text and dosage form for the two DINs
- Mechanism of action data from DrugBank
- A literature and trial search focused on central precocious puberty and androgen-dependent hirsutism
- Pediatric safety data, plus a QT and electrolyte risk assessment, before any new-population use is considered

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-20 | "Detailed mechanism-of-action data were not available in the compiled data, so this description is based on the drug's known class" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt (revised 2026-11-20; earlier version kept in the record) | [DailyMed: Firmagon (degarelix) prescribing information, Ferring Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ab11dd8a-0fd9-4013-89ab-e114557c7e4b) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for FIRMAGON added as a quotation | Added a sourced section | [FIRMAGON — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00034229.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for FIRMAGON added as a quotation | Added a sourced section | [FIRMAGON — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00034842.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

