---
layout: default
title: Methylene Blue
parent: Model Prediction Only (L5)
nav_order: 604
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Methylene Blue: predicted new indication Bronchitis (evidence level L5). Approved use: Methemoglobinemia, sulfhemoglobinemia"
monitor_inn: "METHYLENE BLUE"
predicted_indications: ["bronchitis"]
---

# Methylene Blue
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

## Methylene Blue: From Methemoglobinemia to Bronchitis
{: .text-alpha }

## One-Sentence Summary

Methylene blue is an established treatment for methemoglobinemia and sulfhemoglobinemia.
The TxGNN model predicts it may be effective for **Bronchitis**, but this is a model-only prediction with **0 clinical trials** and **no publications that actually support therapeutic use** in this setting.
The data compiled for this report also list two other predictions (congenital methemoglobinemia forms) that largely overlap with the drug's existing use and are better supported mechanistically.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Methemoglobinemia, sulfhemoglobinemia (the Canadian licence records contain no indication text) |
| Predicted New Indication | Bronchitis |
| TxGNN Prediction Score | 0.9997 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 4 of 4) |
| Number of DINs | 4 (marketed: 4) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for methylene blue: "Methylene blue is a water soluble thiazine dye that promotes a non-enyzmatic redox conversion of metHb to hemoglobin. In situ, methylene blue is first converted to leucomethylene blue (LMB) via NADPH reductase. It is the LMB molecule which then reduces the ferric iron of metHb to the ferrous state of normal hemoglobin." ([DailyMed: Provayblue (methylene blue) prescribing information, American Regent, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4f6848e5-35ed-4046-b13c-3032b5ba3232), label version 2025-05-28; accessed 2026-11-19.) Based on general pharmacology, methylene blue is a redox-active dye. It is reduced to leucomethylene blue, which converts methemoglobin back to functional haemoglobin. This explains its original use. It is also known to affect nitric oxide signalling and to have antimicrobial and photosensitizing properties, but none of this is documented in the data compiled for this report.

No plausible mechanistic link to bronchitis is supported by the available data. The retrieved literature mentions methylene blue only as a diagnostic stain (for example, in bronchoscopy) or is unrelated (plant essential oils, biosensors, beta-blockers, an endocarditis case). The very high score therefore comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

None of the retrieved papers shows therapeutic efficacy of methylene blue in bronchitis. The most relevant items are listed below.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [9387672](https://pubmed.ncbi.nlm.nih.gov/9387672/) | 1996 | Diagnostic study | Zhonghua Wai Ke Za Zhi | Methylene blue staining during bronchoscopy: 97.14% of central malignant bronchial tumours stained versus 8.33% of bronchitis cases. Diagnostic use only. |
| [7313968](https://pubmed.ncbi.nlm.nih.gov/7313968/) | 1981 | Diagnostic study | Terapevticheskii Arkhiv | Chromoendoscopy with methylene blue to distinguish benign from malignant gastrointestinal and bronchial neoplasms. |
| [8420409](https://pubmed.ncbi.nlm.nih.gov/8420409/) | 1993 | Methodological study | Am Rev Respir Dis | Methylene blue used as a marker to quantify intraalveolar fluid in bronchoalveolar lavage. Not an efficacy study. |
| [6121761](https://pubmed.ncbi.nlm.nih.gov/6121761/) | 1982 | Clinical pharmacology | Int J Clin Pharmacol Ther Toxicol | Methylene blue used as an indicator-dilution tracer in a beta-blocker study. Unrelated. |
| [31419501](https://pubmed.ncbi.nlm.nih.gov/31419501/) | 2020 | Preclinical | J Ethnopharmacol | Plant essential oil relaxes guinea-pig trachea. Does not involve methylene blue therapy. |

The remaining retrieved papers (an electrochemical aptasensor, an Aloysia gratissima antidepressant study, a Moraxella endocarditis case report) are unrelated and not listed.

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00050466 | METHYLENE BLEU LIQ 1% | METHYLENE BLUE | Marketed |
| 00674354 | COLLYRE BLEU LAITER | METHYLENE BLUE; NAPHAZOLINE NITRATE | Marketed |
| 02230770 | METHYLENE BLUE INJECTION USP | METHYLENE BLUE | Marketed |
| 02487993 | METHYLENE BLUE INJECTION | METHYLENE BLUE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The table above lists each DIN with its current status in the DPD.

<!-- review:begin ca-lic-20261106-methylene_blue-1 -->

> **Review correction (2026-11-24)**: Originally stated: "All four licences are valid single-ingredient products." Removed: it described the products as single-ingredient or combination products in a way that did not match the Health Canada DPD data (the Health Canada Drug Product Database as of 2026-11-06). Revised 2026-11-24: the number of DINs and any reference to the earlier licence table, which showed only some of the DINs, were removed from the corrected sentence; the Quick Overview and the table under Canada Market Information show the current number and status of DINs. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261106-methylene_blue-1 -->

---

<!-- review:begin ca-lsmpc-20261225-methylene_blue-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for METHYLENE BLUE INJECTION USP (DIN 02230770), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Used in the treatment of methemoglobinemia. Also used as a bacteriological stain, as a dye in diagnostic procedures such as fistula detection, and for the delineation of certain body tissues during surgery.

Source: [METHYLENE BLUE INJECTION USP — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086611.PDF), section 1 INDICATIONS; DIN 02230770; product monograph date 2026-11-05; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-methylene_blue-1 -->

<!-- review:begin ca-lsmpcfr-20261225-methylene_blue-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for METHYLENE BLUE INJECTION USP (DIN 02230770), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Utilisé dans le traitement de la méthémoglobinémie. Également utilisé comme colorant en bactériologie, comme marqueur pour diagnostiquer par exemple une fistule, et pour délimiter certains tissus au cours d’une intervention chirurgicale.

Source: [METHYLENE BLUE INJECTION USP — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086612.PDF), section 1 INDICATIONS (French product monograph); DIN 02230770; product monograph date 2026-11-05; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-methylene_blue-1 -->

## Safety Considerations

- **Contraindications (from the knowledge graph, not label text):** The TxGNN knowledge graph links methylene blue to contraindications in G6PD deficiency, hypertension, liver failure and liver disease, kidney disease, congestive heart failure, coronary artery disease, anaemia, diabetes mellitus and diabetic ketoacidosis, blood coagulation disorders and haemophilia, myasthenia gravis, and heart conduction disease, among others. These need verification against the product monograph.
- **Drug Interactions:** 100 interactions are recorded. Many are rated Major, notably with serotonergic or sympathomimetic agents: bupropion, ondansetron, granisetron, dolasetron, palonosetron, morphine, opium, phentermine, fenfluramine, dexfenfluramine, lorcaserin, mazindol, diethylpropion, ephedrine and isometheptene. Epinephrine products are rated Moderate. Serotonin syndrome risk is the main concern.
- **Other considerations:** Haemolysis in G6PD deficiency and paradoxical methaemoglobin formation at high doses are known concerns. The Canadian package insert warnings and contraindications have not been retrieved, so a full safety screen cannot be completed.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The bronchitis prediction rests on a model score alone. There are no clinical trials, and the literature shows methylene blue only as a diagnostic stain or in unrelated contexts. The safety profile is also substantial, with many major interactions and several knowledge-graph contraindications.

**To proceed, the following is needed:**
- A plausible mechanistic rationale for bronchitis, supported by preclinical data (anti-inflammatory, antimicrobial or nitric oxide pathway effects in airways)
- Mechanism of action data for the drug
- Canadian package insert warnings and contraindications, including approved indications and dosage forms
- Route feasibility assessment (inhaled or systemic delivery has not been evaluated)
- Consideration of the congenital methemoglobinemia predictions as a separate, better-supported line of work. Evidence there is limited to human case reports and veterinary studies of oral long-term use, and it is essentially an extension of existing use.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "single-ingredient"; revised 2026-11-24 to remove the DIN count and the reference to the earlier licence table | Corrected (revised 2026-11-24; earlier version kept in the record) | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Provayblue (methylene blue) prescribing information, American Regent, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4f6848e5-35ed-4046-b13c-3032b5ba3232) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for METHYLENE BLUE INJECTION USP added as a quotation | Added a sourced section | [METHYLENE BLUE INJECTION USP — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086611.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for METHYLENE BLUE INJECTION USP added as a quotation | Added a sourced section | [METHYLENE BLUE INJECTION USP — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086612.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

