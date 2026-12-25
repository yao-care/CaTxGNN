---
layout: default
title: Cilazapril
parent: Model Prediction Only (L5)
nav_order: 194
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
description: "Cilazapril: predicted new indication Pulmonary hypertension owing to lung disease and/or hypoxia (evidence level L5). Approved use: Hypertension (hypertensive disorder)"
monitor_inn: "CILAZAPRIL"
predicted_indications: ["pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "malignant hypertensive renal disease"]
---

# Cilazapril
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

## Cilazapril: From Hypertension to Pulmonary Hypertension Owing to Lung Disease and/or Hypoxia
{: .text-alpha }

## One-Sentence Summary

Cilazapril is an ACE inhibitor originally used to treat hypertension.
The TxGNN model predicts it may be effective for **pulmonary hypertension owing to lung disease and/or hypoxia**,
but the support is limited to **4 preclinical publications** (animal and cell studies) and **no registered clinical trials**.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Hypertension (hypertensive disorder) |
| Predicted New Indication | Pulmonary hypertension owing to lung disease and/or hypoxia |
| TxGNN Prediction Score | 0.9920 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 8 of 8) |
| Number of DINs | 8 (marketed: 8) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of cilazapril as: Angiotensin-converting enzyme inhibitor ([ChEMBL CHEMBL515606 (cilazapril): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL515606), CC BY-SA 3.0; accessed 2026-11-19.) Based on known information, cilazapril is an ACE inhibitor: it blocks angiotensin-converting enzyme, reducing angiotensin II formation and the vasoconstriction it causes. Its efficacy in hypertension is established.

Hypoxic pulmonary hypertension involves pulmonary arterial ACE activity, angiotensin II-mediated vasoconstriction, and remodelling of the pulmonary vessel wall. This gives a plausible biological link to the drug's original use, since both conditions involve the renin-angiotensin system and vascular tone.

However, all supporting evidence comes from rats or cultured cells. There is no human clinical data, and ACE inhibitors have not shown established benefit in human pulmonary hypertension. In patients with lung disease, hypotension and worsened gas exchange (from loss of hypoxic vasoconstriction) are potential concerns.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [1708054](https://pubmed.ncbi.nlm.nih.gov/1708054/) | 1991 | Preclinical (rat) | J Cardiovasc Pharmacol | Cilazapril, a long-acting ACE inhibitor, was tested for preventing thickening of pulmonary artery walls in rats exposed to chronic hypoxia for 4 weeks |
| [7712584](https://pubmed.ncbi.nlm.nih.gov/7712584/) | 1994 | Preclinical (rat) | Zhonghua Jie He He Hu Xi Za Zhi | Cilazapril protected against increased mean pulmonary arterial pressure and decreased PaO2 in a chronic hypoxic pulmonary hypertension model |
| [10072805](https://pubmed.ncbi.nlm.nih.gov/10072805/) | 1997 | Preclinical (animal mechanistic) | Zhonghua Jie He He Hu Xi Za Zhi | Studied the role of local pulmonary arterial renin-angiotensin system in hypoxic pulmonary hypertension |
| [1378120](https://pubmed.ncbi.nlm.nih.gov/1378120/) | 1992 | In vitro | J Cardiovasc Pharmacol | Cilazapril and captopril accelerated recovery from hypoxia in cultured myocardial cell aggregates |

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 01911481 | INHIBACE | CILAZAPRIL (CILAZAPRIL MONOHYDRATE) | Marketed |
| 02181479 | INHIBACE PLUS | CILAZAPRIL (CILAZAPRIL MONOHYDRATE); HYDROCHLOROTHIAZIDE | Marketed |
| 02283778 | MYLAN-CILAZAPRIL | CILAZAPRIL (CILAZAPRIL MONOHYDRATE) | Marketed |
| 02283786 | MYLAN-CILAZAPRIL | CILAZAPRIL (CILAZAPRIL MONOHYDRATE) | Marketed |
| 02283794 | MYLAN-CILAZAPRIL | CILAZAPRIL (CILAZAPRIL MONOHYDRATE) | Marketed |
| 02284987 | APO-CILAZAPRIL/HCTZ | CILAZAPRIL (CILAZAPRIL MONOHYDRATE); HYDROCHLOROTHIAZIDE | Marketed |
| 02291142 | APO-CILAZAPRIL | CILAZAPRIL (CILAZAPRIL MONOHYDRATE) | Marketed |
| 02291150 | APO-CILAZAPRIL | CILAZAPRIL (CILAZAPRIL MONOHYDRATE) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lic-20261124b-cilazapril-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The others include APO-CILAZAPRIL (02291150), INHIBACE PLUS (02181479) and APO-CILAZAPRIL/HCTZ (02284987)." Removed: it referred to the earlier licence table, which showed only some of the DINs (for example "the sixth", "the remaining …", "shown here"). The table under Canada Market Information is now generated from the Health Canada DPD data and lists every DIN in the data with its current status. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261124b-cilazapril-1 -->

The table above lists each DIN with its current status in the DPD.

<!-- review:begin ca-lic-20261106-cilazapril-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Eight valid single-ingredient authorizations are on record in total; the five above are shown." Removed: it described the products as single-ingredient or combination products in a way that did not match the Health Canada DPD data (the Health Canada Drug Product Database as of 2026-11-06). Revised 2026-11-24: the number of DINs and any reference to the earlier licence table, which showed only some of the DINs, were removed from the corrected sentence; the Quick Overview and the table under Canada Market Information show the current number and status of DINs. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261106-cilazapril-1 -->

<!-- review:begin ca-lsmpc-20261225-cilazapril-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for INHIBACE (DIN 01911481), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> INHIBACE (cilazapril) is indicated in the treatment of mild to moderate essential hypertension.
> INHIBACE may be used alone or in combination with thiazide-type diuretics. INHIBACE is also indicated in the treatment of congestive heart failure as an adjunctive therapy with digitalis and/or diuretics.

Source: [INHIBACE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00056636.PDF), section 1 INDICATIONS; DIN 01911481; product monograph date 2020-06-02; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-cilazapril-1 -->

<!-- review:begin ca-lsmpcfr-20261225-cilazapril-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for INHIBACE (DIN 01911481), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> INHIBACE (cilazapril) est indiqué dans le traitement de l’hypertension essentielle légère ou modérée.
> INHIBACE peut être administré seul ou en association avec des diurétiques thiazidiques. INHIBACE est aussi indiqué comme traitement d’appoint avec des digitaliques ou des diurétiques, voire les deux, chez les patients atteints d’insuffisance cardiaque congestive.

Source: [INHIBACE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00057582.PDF), section 1 INDICATIONS (French product monograph); DIN 01911481; product monograph date 2020-06-02; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-cilazapril-1 -->

## Safety Considerations

- **Drug Interactions**: The only interaction record is the pharmacological target relationship, which confirms cilazapril acts on angiotensin-converting enzyme (ACE). No drug-drug interaction details with severity levels are available.
- **Indication-specific concerns**: In patients with lung disease, ACE inhibition may cause hypotension and worsen gas exchange by removing hypoxic pulmonary vasoconstriction.

For full warnings and contraindications, please refer to the package insert.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is high, but the evidence is limited to four animal or in vitro studies from the 1990s, with no human data and no registered trials. ACE inhibitors have not shown established benefit in human pulmonary hypertension, and there are physiological safety concerns in patients with lung disease.

**To proceed, the following is needed:**
- Human clinical data (at least a well-designed Phase 2 study in hypoxic pulmonary hypertension)
- Detailed mechanism of action data
- Health Canada package insert warnings and contraindications, reviewed for the lung disease population
- Safety plan covering blood pressure, gas exchange, renal function and potassium monitoring

**Other predicted indications (for reference):**
- Pulmonary hypertension with unclear multifactorial mechanism (score 0.9920): L5, no trials or literature; Hold.
- Malignant renovascular hypertension (score 0.9912): L5, mechanistically plausible but largely overlaps the existing hypertension indication; carries a risk of acute renal failure in bilateral renal artery stenosis or solitary kidney; Hold.
- Malignant hypertensive renal disease (score 0.9912): L5, prediction only, an extension of the existing indication; would need renal function and potassium monitoring; Hold.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "single-ingredient"; revised 2026-11-24 to remove the DIN count and the reference to the earlier licence table | Corrected (revised 2026-11-24; earlier version kept in the record) | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL515606 (cilazapril): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL515606) |
| 2026-11-24 | Removed: "The others include APO-CILAZAPRIL (02291150), INHIBACE PLUS (02181479) and APO-CILAZAPRIL/HCTZ (02284987)." | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for INHIBACE added as a quotation | Added a sourced section | [INHIBACE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00056636.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for INHIBACE added as a quotation | Added a sourced section | [INHIBACE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00057582.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

