---
layout: default
title: Rocuronium
parent: Model Prediction Only (L5)
nav_order: 820
drugbank_id: DB00728
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Rocuronium: predicted new indication Migraine disorder (evidence level L5). Approved use: Not stated in the licence data compiled for this report"
monitor_inn: "Rocuronium"
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "cauda equina syndrome", "atrophoderma vermiculata", "ulerythema ophryogenesis", "obsolete neurogenic bladder (disease)", "irritable bowel syndrome", "sciatic neuropathy", "headache disorder"]
---

# Rocuronium
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **9** 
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

## Rocuronium: From Neuromuscular Blockade in Anaesthesia to Migraine Disorder
{: .text-alpha }

## One-Sentence Summary

Rocuronium is a non-depolarizing neuromuscular blocker given by injection. It is used in anaesthesia for muscle relaxation. The TxGNN model predicts it may be effective for **migraine disorder**, but the evidence is very weak: only **1 registered clinical trial** (a general pharmacokinetics study not designed to test migraine) and **no publications** directly support this prediction.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the licence data compiled for this report |
| Predicted New Indication | Migraine disorder |
| TxGNN Prediction Score | 0.9990 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 6 of 6) |
| Number of DINs | 6 (marketed: 6) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for rocuronium: "Rocuronium bromide injection is a nondepolarizing neuromuscular blocking agent with a rapid to intermediate onset depending on dose and intermediate duration. It acts by competing for cholinergic receptors at the motor end-plate." ([DailyMed: rocuronium bromide prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a18fce42-0f3d-4354-845e-57c37ac3a147), label version 2026-10-01; accessed 2026-11-19.) Based on general pharmacology, rocuronium is a non-depolarizing neuromuscular blocker. It competitively blocks nicotinic acetylcholine receptors at the motor endplate, producing skeletal muscle relaxation.

No established mechanism links this action to migraine. Migraine involves CGRP signalling, trigeminovascular activation and cortical spreading depression, none of which rocuronium is known to act on. The very high TxGNN score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. The same applies to the other predicted indications (migraine with brainstem aura, cauda equina syndrome, irritable bowel syndrome, sciatic neuropathy and others), which also have no supporting trials or literature.

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT01431326](https://clinicaltrials.gov/study/NCT01431326) | N/A | Completed | 3520 | Pharmacokinetics of understudied drugs given to children per standard of care. Not designed to test efficacy in migraine; the link is nonspecific (relevance grade C). |

## Literature Evidence

Currently no related literature available for migraine disorder.

For the related prediction "headache disorder", two publications were retrieved. Both are indirect:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [23812022](https://pubmed.ncbi.nlm.nih.gov/23812022/) | 2014 | Clinical study | The journal of ECT | Compared succinylcholine with rocuronium-sugammadex for myalgia and headache after electroconvulsive therapy. Headache is a peri-procedural outcome, not a treatment target. |
| [24196089](https://pubmed.ncbi.nlm.nih.gov/24196089/) | 2013 | Case report | Pediatric emergency care | Propofol and remifentanil for rapid sequence intubation in a child at risk of aspiration with raised intracranial pressure. Not related to headache treatment. |

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02318415 | ROCURONIUM BROMIDE INJECTION | ROCURONIUM BROMIDE | Marketed |
| 02469774 | ROCURONIUM BROMIDE INJECTION | ROCURONIUM BROMIDE | Marketed |
| 02498820 | ROCURONIUM BROMIDE INJECTION | ROCURONIUM BROMIDE | Marketed |
| 02517744 | ROCURONIUM BROMIDE INJECTION | ROCURONIUM BROMIDE | Marketed |
| 02528657 | ROCURONIUM BROMIDE INJECTION | ROCURONIUM BROMIDE | Marketed |
| 02529831 | ROCURONIUM BROMIDE INJECTION | ROCURONIUM BROMIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The DINs in the table above are single-ingredient products; the table shows the current status of each in the DPD.

<!-- review:begin ca-lic-20261201s-rocuronium-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Six valid single-ingredient licences are registered in total." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-rocuronium-1 -->

<!-- review:begin ca-lsmpc-20261225-rocuronium-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for ROCURONIUM BROMIDE INJECTION (DIN 02318415), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Rocuronium Bromide Injection (rocuronium bromide) is indicated as an adjunct to general anesthesia to facilitate routine endotracheal intubation or rapid sequence (initiated at 60-90 seconds post-administration) intubation to provide skeletal muscle relaxation during surgery or mechanical ventilation.
> Rocuronium bromide Injection is a non-depolarizing neuromuscular blocking agent with a rapid to intermediate onset and an intermediate duration of action depending on dose.

Source: [ROCURONIUM BROMIDE INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00050263.PDF), section 1 INDICATIONS; DIN 02318415; product monograph date 2019-03-20; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-rocuronium-1 -->

<!-- review:begin ca-lsmpcfr-20261225-rocuronium-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for ROCURONIUM BROMIDE INJECTION (DIN 02318415), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Injection de bromure de rocuronium (injection de bromure de rocuronium) est indiqué comme traitement d’appoint lors d’une anesthésie générale, dans le but de faciliter l’intubation endotrachéale normale ou l’intubation endotrachéale à séquence rapide (commencée 60 à 90 secondes après l’administration), afin de procurer un relâchement des muscles squelettiques pendant une intervention chirurgicale ou une ventilation mécanique.
> Le bromure de rocuronium est un bloqueur neuromusculaire non dépolarisant doté d’un début d’action rapide à intermédiaire et d’une durée d’action intermédiaire, selon la dose.

Source: [ROCURONIUM BROMIDE INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00050516.PDF), section 1 INDICATIONS (French product monograph); DIN 02318415; product monograph date 2019-03-20; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-rocuronium-1 -->

## Safety Considerations

- **Drug Interactions**: 73 interactions were identified in total. Examples from the first 20 reviewed:
  - **Major**: paromomycin, kanamycin, neomycin. Aminoglycosides can enhance neuromuscular blockade.
  - **Moderate**: magnesium sulfate, magnesium chloride, vancomycin, amphotericin B, tetracyclines (doxycycline, tetracycline, minocycline), corticosteroids (hydrocortisone, dexamethasone, betamethasone, triamcinolone, prednisone), mannitol, metoclopramide.
  - **Minor**: ranitidine.

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no plausible mechanistic basis and is supported only by a nonspecific pharmacokinetics study. Rocuronium is given intravenously in monitored settings and causes paralysis, so it is not a realistic candidate for migraine. The high TxGNN score is likely a TxGNN model (deep learning) artifact.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from Health Canada
- Mechanism of action data (for example from DrugBank)
- Any mechanistic or clinical evidence linking neuromuscular blockade to migraine
- Assessment of route and setting compatibility with a migraine treatment context

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: rocuronium bromide prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a18fce42-0f3d-4354-845e-57c37ac3a147) |
| 2026-12-01 | „Six valid single-ingredient licences are registered in total.“ → „The DINs in the table above are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for ROCURONIUM BROMIDE INJECTION added as a quotation | Added a sourced section | [ROCURONIUM BROMIDE INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00050263.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for ROCURONIUM BROMIDE INJECTION added as a quotation | Added a sourced section | [ROCURONIUM BROMIDE INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00050516.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

