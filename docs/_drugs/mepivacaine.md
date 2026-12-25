---
layout: default
title: Mepivacaine
parent: Model Prediction Only (L5)
nav_order: 589
drugbank_id: DB00961
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Mepivacaine: predicted new indication Gastroduodenitis (evidence level L5). Approved use: Not stated in the licence data compiled for this report (the product…"
monitor_inn: "Mepivacaine"
predicted_indications: ["gastroduodenitis", "peptic ulcer disease"]
---

# Mepivacaine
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

## Mepivacaine: From Local Anaesthesia to Gastroduodenitis
{: .text-alpha }

## One-Sentence Summary

Mepivacaine is an amide-type local anaesthetic, marketed in Canada mainly in dental and local anaesthetic injection products.
The TxGNN model predicts it may be effective for **gastroduodenitis**,
but **no clinical trials and no relevant publications** currently support this direction, so the prediction rests on the computational model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the licence data compiled for this report (the product names suggest local and dental anaesthesia) |
| Predicted New Indication | Gastroduodenitis |
| TxGNN Prediction Score | 0.9949 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 7 of 7) |
| Number of DINs | 7 (marketed: 7) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for mepivacaine: "Local anesthetics block the generation and the conduction of nerve impulses, presumably by increasing the threshold for electrical excitation in the nerve, by slowing the propagation of the nerve impulse, and by reducing the rate of rise of the action potential. In general, the progression of anesthesia is related to the diameter, myelination, and conduction velocity of affected nerve fibers." ([DailyMed: Polocaine-Mpf (mepivacaine hydrochloride) prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a27d0815-ae6b-4a21-a8f5-564c01e83814), label version 2022-10-01; accessed 2026-11-19.) Based on general pharmacology, mepivacaine is an amide-type local anaesthetic that blocks voltage-gated sodium channels and thereby reduces nerve signal conduction.

A theoretical link to gastroduodenitis, such as reduced visceral pain signalling or local mucosal anaesthesia, is possible but speculative. Blocking sodium channels does not address the underlying causes of gastroduodenal inflammation, such as acid injury, *H. pylori* infection or impaired mucosal defence. No gastrointestinal indication has been established for this injected anaesthetic.

The high TxGNN score is a computational prediction only. No clinical or literature evidence supports it.

A second predicted indication, **peptic ulcer disease** (score 0.9941), has the same limitations. Its only retrieved publication is an animal safety pharmacology study of lofexidine, a different drug, and it was treated as an irrelevant retrieval.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for gastroduodenitis.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00364304 | ISOCAINE HCL INJ 3% | MEPIVACAINE HYDROCHLORIDE | Marketed |
| 00479934 | SCANDONEST 3% PLAIN INJ | MEPIVACAINE HYDROCHLORIDE | Marketed |
| 02241999 | CARBOCAINE 1% | MEPIVACAINE HYDROCHLORIDE | Marketed |
| 02242000 | CARBOCAINE 1% | MEPIVACAINE HYDROCHLORIDE | Marketed |
| 02242001 | CARBOCAINE 2% | MEPIVACAINE HYDROCHLORIDE | Marketed |
| 02330733 | 3% POLOCAINE DENTAL | MEPIVACAINE HYDROCHLORIDE | Marketed |
| 02474174 | CARBOCAINE 3% | MEPIVACAINE HYDROCHLORIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lic-20261124b-mepivacaine-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Two further single-ingredient licences (CARBOCAINE 1% and CARBOCAINE 2%) are also valid, for 7 in total." Removed: it referred to the earlier licence table, which showed only some of the DINs (for example "the sixth", "the remaining …", "shown here"). The table under Canada Market Information is now generated from the Health Canada DPD data and lists every DIN in the data with its current status. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261124b-mepivacaine-1 -->

<!-- review:begin ca-lsmpc-20261225-mepivacaine-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for CARBOCAINE 1% (DIN 02241999), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> CARBOCAINE is indicated for production of local or regional analgesia and/or anesthesia by local infiltration, peripheral nerve block techniques, and central neural techniques including

Source: [CARBOCAINE 1% — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082232.PDF), section 1 INDICATIONS; DIN 02241999; product monograph date 2025-10-21; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-mepivacaine-1 -->

<!-- review:begin ca-lsmpcfr-20261225-mepivacaine-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for CARBOCAINE 1% (DIN 02241999), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> CARBOCAINE est indiqué pour produire une analgésie locale ou régionale et/ou une anesthésie par infiltration locale, bloc nerveux périphérique et bloc central, y compris des blocs péridural et caudal. Des concentrations et présentations précises de CARBOCAINE sont recommandées pour chaque type de bloc indiqué pour la production d’une anesthésie ou analgésie locale ou régionale.

Source: [CARBOCAINE 1% — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082858.PDF), section 1 INDICATIONS (French product monograph); DIN 02241999; product monograph date 2025-10-21; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-mepivacaine-1 -->

## Safety Considerations

- **Disease associations in the knowledge graph** (not taken from label text): the TxGNN knowledge graph links mepivacaine to contraindications in kidney disease, liver disease, gallbladder disease, pyoureter, myasthenia gravis (including adult-onset), neuromuscular junction disease, butyrylcholinesterase deficiency, cardiovascular disease and heart disease. These should be verified against the official labelling.
- **Drug Interactions**: 11 interactions were identified, 10 rated Moderate and 1 Minor.
  - Moderate: other local anaesthetics and related agents, including topical and ophthalmic lidocaine, topical benzocaine, topical and nasal cocaine, ophthalmic and topical tetracaine, ophthalmic oxybuprocaine and topical cinchocaine. Liposomal morphine is also rated Moderate.
  - Minor: hyaluronidase.

Please refer to the package insert for the full warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by the TxGNN score (evidence level L5). There are no clinical trials, no relevant literature and no established mechanistic link to gastroduodenitis. Mepivacaine is also an injected local anaesthetic, so its route of administration may not suit a gastroduodenal condition.

**To proceed, the following is needed:**
- Mechanism of action data for mepivacaine
- Package insert warnings and contraindications from Health Canada, which is required before any safety screening
- Approved indication text and dosage forms for each Canadian licence
- A targeted literature search for local anaesthetics in gastroduodenal inflammation or pain
- An assessment of route compatibility, since no required or available routes have been defined
- Preclinical or early exploratory evidence before any clinical development is considered

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Polocaine-Mpf (mepivacaine hydrochloride) prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a27d0815-ae6b-4a21-a8f5-564c01e83814) |
| 2026-11-24 | Removed: "Two further single-ingredient licences (CARBOCAINE 1% and CARBOCAINE 2%) are also valid, for 7 in total." | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for CARBOCAINE 1% added as a quotation | Added a sourced section | [CARBOCAINE 1% — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082232.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for CARBOCAINE 1% added as a quotation | Added a sourced section | [CARBOCAINE 1% — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082858.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

