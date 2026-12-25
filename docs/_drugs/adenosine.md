---
layout: default
title: Adenosine
parent: Model Prediction Only (L5)
nav_order: 27
evidence_level: L5
indication_count: 1
monitor_inn: "ADENOSINE"
predicted_indications: ["obsolete bundle branch block"]
last_modified_at: 2026-11-24
description: "Adenosine: predicted new indication obsolete bundle branch block (evidence level L5). In Canada: 3 DINs (3 marketed)"
---

# Adenosine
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

## Adenosine: adenosine receptor agonist (antiarrhythmic) → obsolete bundle branch block
{: .text-alpha }

## One-Sentence Summary

Adenosine is an injectable drug that acts on adenosine receptors and slows conduction through the heart's atrioventricular node.
The TxGNN model predicts it may be effective for **obsolete bundle branch block**, but **no clinical trials and no publications** currently support this direction.
The term "obsolete" marks a deprecated disease label, so this prediction may be an artifact of the disease ontology rather than a genuine therapeutic signal.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | obsolete bundle branch block |
| TxGNN Prediction Score | 0.9994 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 3 of 3) |
| Number of DINs | 3 (marketed: 3) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for adenosine: "Adenosine Injection slows conduction time through the A-V node, can interrupt the reentry pathways through the A-V node, and can restore normal sinus rhythm in patients with paroxysmal supraventricular tachycardia (PSVT), including PSVT associated with Wolff-Parkinson-White Syndrome. Adenosine Injection is antagonized competitively by methylxanthines such as caffeine and theophylline, and potentiated by blockers of nucleoside transport such as dipyridamole." ([DailyMed: adenosine prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9508caf5-0e3a-4d32-909d-bff7ea40ec30), label version 2026-08-31; accessed 2026-11-19.) In general, adenosine is known to slow conduction through the atrioventricular (AV) node and is used diagnostically and therapeutically in rhythm disturbances involving rapid heart rates.

The model gives this prediction a very high score (0.9994), but the score reflects a computational pattern only. No clinical trial or publication was found that studies adenosine in bundle branch block. Because the disease term is flagged as obsolete, the prediction may reflect a deprecated ontology entry. No direct therapeutic rationale is evident, and a drug that slows cardiac conduction could even worsen conduction disturbances. The mechanistic link is therefore weak and should not be treated as support for use.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02267659 | ADENOSINE INJECTION | ADENOSINE | Marketed |
| 02457474 | ADENOSINE INJECTION | ADENOSINE | Marketed |
| 02457482 | ADENOSINE INJECTION | ADENOSINE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-adenosine-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for ADENOSINE INJECTION (DIN 02267659), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Adenosine Injection is indicated for the conversion to sinus rhythm of paroxysmal supraventricular tachycardia (PSVT), including that associated with accessory bypass tracts (Wolff-Parkinson-White syndrome). When clinically advisable, appropriate vagal maneuvers (e.g., Valsalva maneuver) should be attempted prior to Adenosine Injection administration.

Source: [ADENOSINE INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00036358.PDF), section 1 INDICATIONS; DIN 02267659; product monograph date 2016-09-06; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-adenosine-1 -->

<!-- review:begin ca-lsmpcfr-20261225-adenosine-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for ADENOSINE INJECTION (DIN 02267659), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> L’Adénosine injectable est indiquée pour le rétablissement du rythme sinusal dans la tachycardie paroxystique supraventriculaire (TPSV), y compris la TPSV associée aux voies de réentrée accessoires (syndrome de Wolff-Parkinson-White). Dans les cas opportuns en situations cliniques, on pourra tenter toute manœuvre pouvant avoir un effet favorable sur le tonus vagal (p.

Source: [ADENOSINE INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00036369.PDF), section 1 INDICATIONS (French product monograph); DIN 02267659; product monograph date 2016-09-06; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-adenosine-1 -->

## Safety Considerations

- **Drug Interactions**: 100 interactions were found in the interaction screening. Examples of those rated Major: cisapride, dolasetron and papaverine. Examples rated Moderate: famotidine, clarithromycin, granisetron, levofloxacin, ondansetron and palonosetron. Several of these (cisapride, dolasetron, granisetron, ondansetron, palonosetron, clarithromycin, levofloxacin) are agents that can affect cardiac rhythm, which deserves particular attention in a conduction-disorder setting.
- Please also refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a model score alone, with no supporting trials or publications, and the disease term is obsolete. Adenosine's effect on cardiac conduction raises a plausible safety concern rather than a benefit in bundle branch block.

**To proceed, the following is needed:**
- Confirmation of whether the disease term maps to a current, clinically meaningful condition
- A clear mechanistic rationale and preclinical or clinical evidence in the relevant condition
- Package insert warnings and contraindications from Health Canada for safety screening
- Mechanism of action data for adenosine

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: adenosine prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9508caf5-0e3a-4d32-909d-bff7ea40ec30) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for ADENOSINE INJECTION added as a quotation | Added a sourced section | [ADENOSINE INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00036358.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for ADENOSINE INJECTION added as a quotation | Added a sourced section | [ADENOSINE INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00036369.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

