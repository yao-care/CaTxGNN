---
layout: default
title: Tropicamide
parent: Model Prediction Only (L5)
nav_order: 953
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
monitor_inn: "TROPICAMIDE"
predicted_indications: ["cauda equina syndrome", "obsolete neurogenic bladder (disease)", "irritable bowel syndrome"]
description: "Tropicamide: predicted new indication Cauda equina syndrome (evidence level L5). In Canada: 4 DINs (4 marketed)"
---

# Tropicamide
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **3** 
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

## Tropicamide: Cauda equina syndrome
{: .text-alpha }

## One-Sentence Summary

Tropicamide is a short-acting antimuscarinic eye drop, originally used for cycloplegia and pupil dilation during eye examinations.
The TxGNN model predicts it may be effective for **cauda equina syndrome**,
but **no clinical trials and no publications** currently support this direction, so the prediction rests on the model score alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Cauda equina syndrome |
| TxGNN Prediction Score | 0.9953 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 4 of 4) |
| Number of DINs | 4 (marketed: 4) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for tropicamide: "This anticholinergic preparation blocks the responses of the sphincter muscle of the iris and the ciliary muscle to cholinergic stimulation, dilating the pupil (mydriasis). The stronger preparation (1%) also paralyzes accommodation." ([DailyMed: Mydriacyl (tropicamide) prescribing information, Alcon Laboratories, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0d4f4a2e-eb00-4c65-b3fa-baf5738d468d), label version 2023-02-15; accessed 2026-11-19.) Based on known information, tropicamide is a muscarinic antagonist (anticholinergic). Pharmacology records list it as acting on the M2, M3, M4 and M5 muscarinic receptors. It is used as a short-acting mydriatic to allow better examination of the lens, vitreous humor and retina.

Cauda equina syndrome often causes bladder and bowel dysfunction. Anticholinergic drugs can reduce detrusor (bladder muscle) overactivity, which gives a theoretical, class-level link between tropicamide and the symptoms of this condition. This link is inferred from the drug class, not from tropicamide-specific data.

There are important limits to this rationale. The main treatment for cauda equina syndrome is urgent surgical decompression, not medication. Tropicamide is marketed only as a topical ophthalmic product with minimal systemic exposure. The high score of 0.9953 is a computational prediction only.

Two other predictions were also generated, and neither has trial or literature support:
- **Obsolete neurogenic bladder (score 0.9913):** Antimuscarinics are an established class for neurogenic detrusor overactivity. Better-characterized agents such as oxybutynin and solifenacin already cover this use, and the disease term is flagged as obsolete in the ontology.
- **Irritable bowel syndrome (score 0.9912):** Antispasmodic anticholinergics such as dicyclomine and hyoscyamine are used for IBS cramping. The ophthalmic route gives negligible gut exposure, and established antispasmodics already fill this niche.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00000981 | MYDRIACYL | TROPICAMIDE | Marketed |
| 00001007 | MYDRIACYL | TROPICAMIDE | Marketed |
| 00622885 | ODAN-TROPICAMIDE | TROPICAMIDE | Marketed |
| 02148536 | MINIMS TROPICAMIDE | TROPICAMIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The DINs in the table above are single-ingredient products; the table shows the current status of each in the DPD.

<!-- review:begin ca-lic-20261201s-tropicamide-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All four authorizations are valid single-ingredient products." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-tropicamide-1 -->

<!-- review:begin ca-lsmpc-20261225-tropicamide-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for MYDRIACYL (DIN 00000981), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> MYDRIACYL® (tropicamide ophthalmic solution, USP) is a cycloplegic and mydriatic agent indicated for refraction.
> Pediatrics: Tropicamide may cause central nervous system disturbances, which may be dangerous in infants and children.

Source: [MYDRIACYL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00059672.PDF), section 1 INDICATIONS; DIN 00000981; product monograph date 2018-05-16; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-tropicamide-1 -->

<!-- review:begin ca-lsmpcfr-20261225-tropicamide-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for MYDRIACYL (DIN 00000981), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> MYDRIACYLMD (solution ophtalmique de tropicamide, USP) est un agent cycloplégique et mydriatique indiqué pour l’examen de la réfraction.
> Pédiatrie : Le tropicamide peut causer des perturbations du système nerveux central, qui peuvent être dangereuses chez les nourrissons et les enfants.

Source: [MYDRIACYL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00045345.PDF), section 1 INDICATIONS (French product monograph); DIN 00000981; product monograph date 2018-05-16; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-tropicamide-1 -->

## Safety Considerations

- **Disease associations flagged in the knowledge graph (not label text):** The TxGNN knowledge graph lists the following conditions as contraindication links for tropicamide:
  - Eye conditions: open-angle glaucoma, angle-closure glaucoma, closed-angle glaucoma, ocular hypertension
  - Cardiovascular conditions: hypertension, hypertensive disorder, sudden cardiac arrest, heart conduction disease, myocardial ischemia, coronary artery disease
  - Metabolic and endocrine conditions: diabetes mellitus, diabetic ketoacidosis, hyperthyroidism, Graves disease, thyrotoxicosis
- **Drug Interactions:** 10 interaction records were found in the DDInter database. The severity level is unclassified for all of them. The interacting drugs are atropine, potassium chloride, vancomycin, simvastatin, prednisolone, famotidine, warfarin, lidocaine, fluconazole and brimonidine. Pharmacology records also show binding to muscarinic receptors M2 to M5.

Please refer to the package insert for label warnings and contraindications, as these were not available in the data compiled for this report.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a model score (Evidence Level L5) and class-level pharmacology. No trials or publications exist for tropicamide in any of the three predicted indications. The drug is available only as a topical eye product with minimal systemic exposure, and better-characterized antimuscarinics already cover the related uses.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Detailed mechanism of action data
- Evidence that a formulation with suitable systemic or local exposure for the new indication is feasible
- Preclinical or clinical data showing tropicamide itself has activity in the predicted indication
- Review of the knowledge-graph contraindication links against the label

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available for this drug in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Mydriacyl (tropicamide) prescribing information, Alcon Laboratories, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0d4f4a2e-eb00-4c65-b3fa-baf5738d468d) |
| 2026-12-01 | „All four authorizations are valid single-ingredient products.“ → „The DINs in the table above are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for MYDRIACYL added as a quotation | Added a sourced section | [MYDRIACYL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00059672.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for MYDRIACYL added as a quotation | Added a sourced section | [MYDRIACYL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00045345.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

