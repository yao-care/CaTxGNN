---
layout: default
title: Metoclopramide
parent: Model Prediction Only (L5)
nav_order: 607
drugbank_id: DB01233
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Metoclopramide: predicted new indication Gastroduodenitis (evidence level L5). Approved use: Gastroesophageal reflux disease"
monitor_inn: "Metoclopramide"
predicted_indications: ["gastroduodenitis", "peptic ulcer perforation"]
---

# Metoclopramide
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

## Metoclopramide: From Gastroesophageal Reflux Disease to Gastroduodenitis
{: .text-alpha }

## One-Sentence Summary

Metoclopramide is a prokinetic and antiemetic drug, originally used for gastroesophageal reflux disease and reflux esophagitis.
The TxGNN model predicts it may be effective for **gastric ulcer**,
but only **1 clinical trial** (indirect, on endoscopic visualization) and a body of mostly general review literature currently support this direction. Direct evidence is weak.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Gastroesophageal reflux disease; esophagitis; peptic esophagitis |
| Predicted New Indication | Gastric ulcer |
| TxGNN Prediction Score | 0.9990 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 9 of 9) |
| Number of DINs | 9 (marketed: 9) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for metoclopramide: "Metoclopramide stimulates motility of the upper gastrointestinal tract without stimulating gastric, biliary, or pancreatic secretions. The exact mechanism of action of metoclopramide in the treatment of gastroesophageal reflux and acute and recurrent diabetic gastroparesis has not been fully established." ([DailyMed: Reglan (metoclopramide hydrochloride) prescribing information, ANI Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de55c133-eb08-4a35-91a2-5dc093027397), label version 2026-02-09; accessed 2026-11-19.) Based on known pharmacology, metoclopramide acts as a dopamine D2 antagonist and a 5-HT4 agonist. It enhances gastric emptying and upper gastrointestinal motility. This is the basis of its use in reflux disease.

A prokinetic could plausibly reduce gastric stasis and bile or alkaline reflux, which can aggravate mucosal injury. However, metoclopramide does not suppress acid and has no established ulcer-healing effect, so any benefit in gastric ulcer would be indirect. The very high TxGNN score most likely reflects the drug's close network association with other upper gastrointestinal conditions (reflux disease, esophagitis) rather than ulcer-specific efficacy.

Other predicted indications follow the same pattern. Gastroduodenitis has the most plausible link through antroduodenal motility. Peptic ulcer disease and gastrojejunal ulcer rest on indirect reasoning only. Peptic ulcer perforation has no sound mechanistic rationale; it is an acute surgical emergency, and the high score appears to be a network artifact.

---

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT05746377](https://clinicaltrials.gov/study/NCT05746377) | Phase 4 | Unknown | 60 | Double-blind trial of metoclopramide premedication in upper GI bleeding. It tests whether endoscopic visualization improves and whether repeat endoscopy, interventional radiology or surgery is needed. It does not test ulcer healing, so it is indirect evidence only. |

---

## Literature Evidence

The most relevant publications retrieved for gastric ulcer are listed below. Most are general reviews, not studies of metoclopramide in gastric ulcer.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [786607](https://pubmed.ncbi.nlm.nih.gov/786607/) | 1976 | Review | Drugs | Pharmacology and clinical use of metoclopramide; mentions easing emergency endoscopy in upper GI haemorrhage |
| [12825960](https://pubmed.ncbi.nlm.nih.gov/12825960/) | 2003 | Review | Drugs | Diabetic gastroparesis and its limited treatment options |
| [19445547](https://pubmed.ncbi.nlm.nih.gov/19445547/) | 2009 | Systematic review | Paediatric Drugs | Pharmacological management of gastro-oesophageal reflux in children |
| [8095331](https://pubmed.ncbi.nlm.nih.gov/8095331/) | 1993 | Review | Postgraduate Medicine | Strategies for ulcers and reflux esophagitis that resist standard regimens |
| [7510617](https://pubmed.ncbi.nlm.nih.gov/7510617/) | 1994 | Review | Drugs | Cisapride (related prokinetic) improved healing in reflux oesophagitis |
| [6782467](https://pubmed.ncbi.nlm.nih.gov/6782467/) | 1981 | Randomized crossover study | MMW | In 12 healthy men, metoclopramide did not significantly change serum gastrin or gastric acid secretion |
| [579607](https://pubmed.ncbi.nlm.nih.gov/579607/) | 1978 | Review | Canadian Journal of Surgery | Symposium on medical treatment of peptic ulcer; notes metoclopramide hastens gastric emptying |
| [7017896](https://pubmed.ncbi.nlm.nih.gov/7017896/) | 1981 | Review | Scand J Gastroenterol Suppl | Therapeutic implications of duodeno-gastric reflux |
| [15259526](https://pubmed.ncbi.nlm.nih.gov/15259526/) | 2004 | Review | American Family Physician | Evaluation and management of nonulcer dyspepsia |
| [8686797](https://pubmed.ncbi.nlm.nih.gov/8686797/) | 1996 | Review | American Journal of Surgery | Delayed gastric emptying after gastric surgery, often after operations for peptic ulcer disease |

Two points are worth noting from the wider set of retrieved studies:
- A 2024 double-blind RCT ([38059896](https://pubmed.ncbi.nlm.nih.gov/38059896/)) and a 2026 triple-blind RCT ([42259699](https://pubmed.ncbi.nlm.nih.gov/42259699/)) examined metoclopramide for gastric visualization in acute upper GI bleeding. Both address endoscopic visualization, not ulcer treatment.
- A rat study ([2730234](https://pubmed.ncbi.nlm.nih.gov/2730234/), 1989) reported an ulcer-protective effect in aspirin-induced and pylorus-ligated models. This is preclinical only.

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02185431 | METOCLOPRAMIDE HYDROCHLORIDE INJECTION | METOCLOPRAMIDE HYDROCHLORIDE | Marketed |
| 02230431 | PMS-METOCLOPRAMIDE TABLETS | METOCLOPRAMIDE HYDROCHLORIDE | Marketed |
| 02230433 | PMS-METOCLOPRAMIDE ORAL SOLUTION | METOCLOPRAMIDE HYDROCHLORIDE | Marketed |
| 02243563 | METOCLOPRAMIDE INJECTION USP | METOCLOPRAMIDE HYDROCHLORIDE | Marketed |
| 02510790 | PMS-METOCLOPRAMIDE HYDROCHLORIDE INJECTION | METOCLOPRAMIDE HYDROCHLORIDE | Marketed |
| 02517795 | MAR-METOCLOPRAMIDE | METOCLOPRAMIDE HYDROCHLORIDE | Marketed |
| 02531747 | METOCLOPRAMIDE HYDROCHLORIDE INJECTION | METOCLOPRAMIDE HYDROCHLORIDE | Marketed |
| 02548747 | PRZ-METOCLOPRAMIDE | METOCLOPRAMIDE HYDROCHLORIDE | Marketed |
| 02548755 | PRZ-METOCLOPRAMIDE | METOCLOPRAMIDE HYDROCHLORIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lic-20261124b-metoclopramide-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The dosage form column is inferred from product names, as the compiled data lists no dosage form." Removed: it described the columns of the earlier licence table; the table under Canada Market Information is now generated from the Health Canada DPD data and shows each DIN's product name, active ingredients and status. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261124b-metoclopramide-1 -->

The DINs in the table above are single-ingredient products; the table shows the current status of each in the DPD.

<!-- review:begin ca-lic-20261201s-metoclopramide-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Nine valid single-ingredient DINs are registered in total." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-metoclopramide-1 -->

---

<!-- review:begin ca-lsmpc-20261225-metoclopramide-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for PMS-METOCLOPRAMIDE TABLETS (DIN 02230431), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> pms-METOCLOPRAMIDE TABLETS and pms-METOCLOPRAMIDE ORAL SOLUTION (metoclopramide hydrochloride) are indicated:
>  As an adjunct in the management of delayed gastric emptying associated with subacute and chronic gastritis or following vagotomy, pyloroplasty and other surgical procedures.

Source: [PMS-METOCLOPRAMIDE TABLETS — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00066018.PDF), section 1 INDICATIONS; DIN 02230431; product monograph date 2022-05-24; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-metoclopramide-1 -->

<!-- review:begin ca-lsmpcfr-20261225-metoclopramide-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for PMS-METOCLOPRAMIDE TABLETS (DIN 02230431), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> pms-METOCLOPRAMIDE TABLETS et pms-METOCLOPRAMIDE ORAL SOLUTION (chlorhydrate de métoclopramide) sont indiqués :
> • à titre d’adjuvant pour la prise en charge de la vidange gastrique retardée associée à une gastrite subaiguë et chronique ou suite à une vagotomie, à une pyloroplastie et à d’autres interventions chirurgicales.
> • en tant que complément pour faciliter l’intubation de l’intestin grêle.
> • en tant que complément pour faciliter l’évacuation gastro-duodénale des repas barytés et pour améliorer la visualisation radiologique de la région gastro-duodénale chez les patients atteints d’atonie gastrique, de pylorospasme, de spasme du bulbe duodénal ou d’obstruction mécanique de la vidange gastrique. Le métoclopramide a également démontré une capacité d’accélération du transit intestinal du repas baryté au niveau de l’intestin grêle et de facilitation de la radioscopie de l’iléon terminal.
> • pour réduire les vomissements postopératoires induits par les narcotiques lorsqu’ils sont utilisés de façon préopératoire par administration orale.

Source: [PMS-METOCLOPRAMIDE TABLETS — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00066069.PDF), section 1 INDICATIONS (French product monograph); DIN 02230431; product monograph date 2022-05-24; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-metoclopramide-1 -->

## Safety Considerations

Package insert warnings and contraindications were not available in the data compiled for this report. Please refer to the package insert for safety information.

**Contraindications and cautions from the knowledge graph** (these are drug-disease links, not label text):
- Neurological: epilepsy, Parkinson disease and parkinsonian disorders, tardive dyskinesia, torsion dystonia, neuroleptic malignant syndrome
- Cardiovascular and endocrine: hypertension, pheochromocytoma and related adrenal or paraganglioma tumours
- Gastrointestinal and organ function: active peptic ulcer disease, cirrhosis of liver, impaired renal function
- Psychiatric: anxiety disorder, dysthymic disorder
- Metabolic: porphyria, methemoglobinemia due to methemoglobin reductase deficiency

"Active peptic ulcer disease" appearing on this list deserves attention, since it is closely related to the predicted indication, gastroduodenitis.

**Drug interactions:** The query returned 100 interactions; the first 20 returned are summarized here.
- **Major:** tramadol, amisulpride
- **Moderate:** fentanyl, codeine, dihydrocodeine, alfentanil, alprazolam, amitriptyline, amantadine, cetirizine, chlorpheniramine, ethanol, and others
- **Minor:** acetaminophen

Many of the moderate interactions involve central nervous system depressants.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The TxGNN score is very high (0.9990), but the only clinical trial concerns endoscopic visualization in GI bleeding, not ulcer healing. Metoclopramide has no acid-suppressive or cytoprotective action, and the knowledge graph lists active peptic ulcer disease as a contraindication. Evidence is limited to the L4 level.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from Health Canada, which are currently missing
- Detailed mechanism of action data (MOA) from DrugBank
- Clinical studies that directly assess ulcer healing or ulcer outcomes, not only endoscopic visualization
- Clarification of the knowledge-graph contraindication for active peptic ulcer disease
- A closer look at gastroduodenitis as an alternative candidate, since it has the strongest mechanistic link (antroduodenal motility) among the predictions, though efficacy for the inflammatory condition itself remains unproven

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Reglan (metoclopramide hydrochloride) prescribing information, ANI Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de55c133-eb08-4a35-91a2-5dc093027397) |
| 2026-11-24 | Removed: "The dosage form column is inferred from product names, as the compiled data lists no dosage form." | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-01 | „Nine valid single-ingredient DINs are registered in total.“ → „The DINs in the table above are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for PMS-METOCLOPRAMIDE TABLETS added as a quotation | Added a sourced section | [PMS-METOCLOPRAMIDE TABLETS — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00066018.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for PMS-METOCLOPRAMIDE TABLETS added as a quotation | Added a sourced section | [PMS-METOCLOPRAMIDE TABLETS — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00066069.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

