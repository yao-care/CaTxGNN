---
layout: default
title: Loperamide
parent: Model Prediction Only (L5)
nav_order: 557
drugbank_id: DB00836
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-25
monitor_inn: "Loperamide"
predicted_indications: ["acute contagious conjunctivitis", "amebic dysentery", "conjunctivitis", "gastroduodenitis", "pseudomembranous conjunctivitis", "serous conjunctivitis except viral", "parasitic conjunctivitis", "chronic follicular conjunctivitis", "conjunctival folliculosis", "Angelucci syndrome"]
description: "Loperamide: predicted new indication Acute contagious conjunctivitis (evidence level L5). In Canada: 15 DINs (15 marketed)"
---

# Loperamide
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

## Loperamide: Acute contagious conjunctivitis
{: .text-alpha }

## One-Sentence Summary

Loperamide is an anti-diarrhoeal medicine, originally used for diarrheal disease and dysentery symptoms.
The TxGNN model predicts it may be effective for **acute contagious conjunctivitis**, but there are currently **0 clinical trials** and **0 publications** supporting this prediction.
The high score appears to be a TxGNN model (deep learning) artifact rather than a biological signal.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Acute contagious conjunctivitis |
| TxGNN Prediction Score | 0.9997 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 15 of 15) |
| Number of DINs | 15 (marketed: 15) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for loperamide: "In vitro and animal studies show that loperamide hydrochloride capsules act by slowing intestinal motility and by affecting water and electrolyte movement through the bowel. Loperamide binds to the opiate receptor in the gut wall." ([DailyMed: loperamide hydrochloride prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=74b9893a-18c3-4117-85c2-edab8e7b3b3b), label version 2026-07-09; accessed 2026-11-19.) Based on general pharmacological knowledge, loperamide is a peripheral mu-opioid receptor agonist that acts on the myenteric neurons of the gut to slow motility. This is how it reduces diarrhoea.

That mechanism has no plausible connection to an infectious condition of the ocular surface. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, such as diarrhea- and infection-related conditions, not biological evidence. Opioid receptors exist in ocular tissue, but nothing shows a therapeutic effect in conjunctival disease.

The other top-ranked predictions follow the same pattern. Seven of the top ten are conjunctival conditions (conjunctivitis, pseudomembranous, serous, parasitic and chronic follicular conjunctivitis, conjunctival folliculosis, Angelucci syndrome). None has any clinical evidence. The two gastrointestinal predictions (amebic dysentery and gastroduodenitis) have only literature that points to harm.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

No publications are available for acute contagious conjunctivitis.

Literature exists only for two other predicted indications, and both raise safety concerns rather than efficacy:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [17241255](https://pubmed.ncbi.nlm.nih.gov/17241255/) | 2007 | Case report | J Travel Med | Fulminant amoebic colitis and toxic megacolon in a patient with heavy loperamide use (amebic dysentery prediction) |
| [3893119](https://pubmed.ncbi.nlm.nih.gov/3893119/) | 1985 | Review | Am J Med | Non-fluid therapy for acute diarrhoea, including antimotility agents and bismuth subsalicylate (amebic dysentery prediction) |
| [41924411](https://pubmed.ncbi.nlm.nih.gov/41924411/) | 2026 | Case report | Cureus | Loperamide-induced respiratory depression in severe chemotherapy-related gastrointestinal inflammation (gastroduodenitis prediction) |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02016095 | PMS-LOPERAMIDE HYDROCHLORIDE SOLUTION.2MG/ML | LOPERAMIDE HYDROCHLORIDE | Marketed |
| 02132591 | TEVA-LOPERAMIDE | LOPERAMIDE HYDROCHLORIDE | Marketed |
| 02225182 | LOPERAMIDE-2 | LOPERAMIDE HYDROCHLORIDE | Marketed |
| 02228351 | PMS-LOPERAMIDE - CAPLET 2MG | LOPERAMIDE HYDROCHLORIDE | Marketed |
| 02230542 | IMODIUM QUICK DISSOLVE | LOPERAMIDE HYDROCHLORIDE | Marketed |
| 02238211 | RIVA-LOPERAMIDE | LOPERAMIDE HYDROCHLORIDE | Marketed |
| 02245185 | IMODIUM COMPLETE | LOPERAMIDE HYDROCHLORIDE; SIMETHICONE | Marketed |
| 02248994 | DIARRHEA RELIEF | LOPERAMIDE HYDROCHLORIDE | Marketed |
| 02256452 | DIARRHEA RELIEF | LOPERAMIDE HYDROCHLORIDE | Marketed |
| 02291800 | IMODIUM CALMING LIQUID | LOPERAMIDE HYDROCHLORIDE | Marketed |
| 02376016 | IMODIUM LIQUI-GELS | LOPERAMIDE HYDROCHLORIDE | Marketed |
| 02499517 | DIARRHEA RELIEF FAST DISSOLVE | LOPERAMIDE HYDROCHLORIDE | Marketed |
| 02544989 | JAMP LOPERAMIDE | LOPERAMIDE HYDROCHLORIDE | Marketed |
| 02552337 | DIARRHEA RELIEF LIQUID GELS | LOPERAMIDE HYDROCHLORIDE | Marketed |
| 02553139 | DIARRHEA RELIEF LIQUID GELS | LOPERAMIDE HYDROCHLORIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The table above lists each DIN with its current status in the DPD.

<!-- review:begin ca-lic-20261106-loperamide-1 -->

> **Review correction (2026-11-24)**: Originally stated: "There are 14 valid single-ingredient licences in total. None is cancelled, and none is a combination product." Removed: it described the products as single-ingredient or combination products in a way that did not match the Health Canada DPD data (the Health Canada Drug Product Database as of 2026-11-06). Revised 2026-11-24: the number of DINs and any reference to the earlier licence table, which showed only some of the DINs, were removed from the corrected sentence; the Quick Overview and the table under Canada Market Information show the current number and status of DINs. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261106-loperamide-1 -->

---

<!-- review:begin ca-lsmpc-20261225-loperamide-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for PMS-LOPERAMIDE HYDROCHLORIDE SOLUTION.2MG/ML (DIN 02016095), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> pms-LOPERAMIDE and pms-LOPERAMIDE HYDROCHLORIDE SOLUTION (loperamide hydrochloride) are indicated:
> • as an adjunct to rehydration therapy for the symptomatic control of acute non-specific diarrhea
> • for chronic diarrhea associated with inflammatory bowel disease
> • for reducing the volume of discharge for ileostomies, colostomies and other intestinal resections

Source: [PMS-LOPERAMIDE HYDROCHLORIDE SOLUTION.2MG/ML — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00074325.PDF), section 1 INDICATIONS; DIN 02016095; product monograph date 2023-06-26; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-loperamide-1 -->

<!-- review:begin ca-lsmpcfr-20261225-loperamide-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for PMS-LOPERAMIDE HYDROCHLORIDE SOLUTION.2MG/ML (DIN 02016095), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> pms-LOPERAMIDE et pms-LOPERAMIDE HYDROCHLORIDE SOLUTION (chlorhydrate de lopéramide) sont indiqués :
> • comme traitement adjuvant à la réhydratation pour la maîtrise symptomatique de la diarrhée aiguë non spécifique;
> • pour la diarrhée chronique associée aux maladies inflammatoires de l’intestin;
> • pour réduire le volume des selles à la suite d’une iléostomie, d’une colostomie ou d’un autre type de résection intestinale.

Source: [PMS-LOPERAMIDE HYDROCHLORIDE SOLUTION.2MG/ML — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00074326.PDF), section 1 INDICATIONS (French product monograph); DIN 02016095; product monograph date 2023-06-26; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-loperamide-1 -->

## Safety Considerations

- **Contraindications (from the knowledge graph, not label text)**: liver disease, gallbladder disease, paralytic ileus, intestinal obstruction, familial visceral myopathy, dysentery, diarrheal disease, infectious diarrheal disease, intestinal infectious disease.
- **Drug Interactions**: 100 interactions were found. Examples of **Major** interactions are abiraterone, ranitidine, fosamprenavir and gemfibrozil. **Moderate** interactions include codeine, dihydrocodeine, tramadol, ethanol, chlorpheniramine, cetirizine, salbutamol, galantamine and gemifloxacin.
- **Related safety signals in the literature**: toxic megacolon in invasive amoebic colitis, and respiratory depression when the gut is severely inflamed and absorption increases.

Please refer to the package insert for the full warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a model score. It has no mechanistic link, no clinical trials and no literature (Evidence Level L5). The other predictions with literature show safety signals, not therapeutic benefit.

**To proceed, the following is needed:**
- Documented mechanistic evidence that loperamide acts on conjunctival disease, plus preclinical data in an ocular model
- Package insert warnings and contraindications from Health Canada, and mechanism of action data from DrugBank
- A route and formulation assessment, since all current products are oral and an ocular use would need a new formulation
- A review of whether the TxGNN model (deep learning) score reflects similarities the model learned between related diseases (for example, shared infection-related conditions), not biological evidence

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "single-ingredient , and none is a combination product"; revised 2026-11-24 to remove the DIN count and the reference to the earlier licence table | Corrected (revised 2026-11-24; earlier version kept in the record) | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: loperamide hydrochloride prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=74b9893a-18c3-4117-85c2-edab8e7b3b3b) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for PMS-LOPERAMIDE HYDROCHLORIDE SOLUTION.2MG/ML added as a quotation | Added a sourced section | [PMS-LOPERAMIDE HYDROCHLORIDE SOLUTION.2MG/ML — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00074325.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for PMS-LOPERAMIDE HYDROCHLORIDE SOLUTION.2MG/ML added as a quotation | Added a sourced section | [PMS-LOPERAMIDE HYDROCHLORIDE SOLUTION.2MG/ML — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00074326.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

