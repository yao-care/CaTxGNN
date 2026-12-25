---
layout: default
title: Olmesartan
parent: Model Prediction Only (L5)
nav_order: 681
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-01
description: "Olmesartan: predicted new indication Prinzmetal angina (evidence level L5). Approved use: Not available in the data compiled for this report"
monitor_inn: "Olmesartan"
predicted_indications: ["Prinzmetal angina", "hypotrichosis simplex of the scalp", "migraine disorder", "alopecia", "pulmonary hypertension", "congenital hypotrichosis milia", "diffuse alopecia areata", "migraine with brainstem aura", "kyphoscoliotic heart disease", "open-angle glaucoma"]
---

# Olmesartan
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

## Olmesartan: From Hypertension to Prinzmetal Angina
{: .text-alpha }

## One-Sentence Summary

Olmesartan is an angiotensin II receptor blocker marketed in Canada in single-ingredient form. The TxGNN model predicts it may be effective for **Prinzmetal angina**, but this is a model prediction only, with **0 clinical trials** and **0 publications** supporting this specific indication. Among the other predicted indications, migraine disorder and pulmonary hypertension have the most supporting material, and they are summarised below for context.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not available in the data compiled for this report (the Canadian license records contain no indication text) |
| Predicted New Indication | Prinzmetal angina |
| TxGNN Prediction Score | 0.9984 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs on record: at least 20) |
| Number of DINs | at least 20 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for olmesartan: "Angiotensin II is formed from angiotensin I in a reaction catalyzed by angiotensin converting enzyme (ACE, kininase II). Angiotensin II is the principal pressor agent of the renin-angiotensin system, with effects that include vasoconstriction, stimulation of synthesis and release of aldosterone, cardiac stimulation and renal reabsorption of sodium. […] Olmesartan blocks the vasoconstrictor effects of angiotensin II by selectively blocking the binding of angiotensin II to the AT 1 receptor in vascular smooth muscle." ([DailyMed: Benicar (olmesartan medoxomil) prescribing information, Cosette Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dc3f1fd4-5578-4c5d-be7b-12e3f8f3e7df), label version 2025-09-23; accessed 2026-12-01.) Based on general pharmacological knowledge, olmesartan is an angiotensin II type 1 (AT1) receptor blocker. Blocking this receptor may improve endothelial function and reduce vascular tone.

For Prinzmetal angina, which is caused by coronary vasospasm, this is only a plausible indirect link. No trials or publications support it, and calcium channel blockers remain the standard of care. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

For context, the other top predictions vary widely in plausibility:
- **Migraine disorder (score 0.9964, L3):** Some literature supports modulation of the renin-angiotensin system for migraine prevention, but the evidence is limited.
- **Pulmonary hypertension (score 0.9961, L4):** Preclinical rat studies suggest olmesartan reduces pulmonary vascular remodelling. No human efficacy data are available.
- **Hair-related conditions (hypotrichosis, alopecia, alopecia areata) and rare congenital conditions:** No mechanistic rationale is evident. These high scores come from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.
- **Open-angle glaucoma (L4):** Only an indirect review is available, with no olmesartan-specific data.

---

## Clinical Trial Evidence

Currently no related clinical trials registered for Prinzmetal angina.

For reference, the only trial found among the other predicted indications was linked to pulmonary hypertension, and it is only indirectly relevant:

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT04330300](https://clinicaltrials.gov/study/NCT04330300) | Phase 4 | Suspended | 2414 | CORONACION trial of continuing ACE inhibitors/ARBs in COVID-19 patients. It does not target pulmonary hypertension. |

---

## Literature Evidence

Currently no related literature available for Prinzmetal angina.

For reference, the most relevant publications for the other predicted indications are:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [31515634](https://pubmed.ncbi.nlm.nih.gov/31515634/) | 2019 | Systematic review | Curr Pain Headache Rep | ACE inhibitors and ARBs for preventing episodic migraine in adults, with a focus on research gaps (migraine) |
| [16618270](https://pubmed.ncbi.nlm.nih.gov/16618270/) | 2006 | Clinical study (design to be verified) | Headache | Effect of olmesartan on migraine frequency and severity in patients with hypertension or prehypertension (migraine) |
| [16942482](https://pubmed.ncbi.nlm.nih.gov/16942482/) | 2006 | Commentary | Headache | Commentary on olmesartan, migraine and blood pressure (migraine) |
| [18209564](https://pubmed.ncbi.nlm.nih.gov/18209564/) | 2008 | Preclinical | J Cardiovasc Pharmacol | Olmesartan tested in the rat monocrotaline model of pulmonary hypertension (pulmonary hypertension) |
| [16336959](https://pubmed.ncbi.nlm.nih.gov/16336959/) | 2005 | Preclinical | Eur J Pharmacol | Olmesartan in chronic hypoxic rats, assessing hypoxic pulmonary hypertension (pulmonary hypertension) |
| [17089097](https://pubmed.ncbi.nlm.nih.gov/17089097/) | 2006 | Preclinical (mechanistic) | Naunyn-Schmiedeberg's Arch Pharmacol | Olmesartan and hypoxia-induced ERK1/2 activation and pro-inflammatory signals in mouse lung (pulmonary hypertension) |
| [19902393](https://pubmed.ncbi.nlm.nih.gov/19902393/) | 2009 | Review | Arch Soc Esp Oftalmol | General review of glaucoma medical treatment, with no olmesartan-specific data evident (open-angle glaucoma) |

---

## Canada Market Information

The DINs in the table below are single-ingredient products; the table shows the current status of each in the DPD. The records compiled for this report do not include dosage forms or approved indication text.

<!-- review:begin ca-lic-20261201s-olmesartan-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Olmesartan has 20 valid single-ingredient licenses in Canada." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-olmesartan-1 -->

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02318660 | OLMETEC | OLMESARTAN MEDOXOMIL | Marketed |
| 02318679 | OLMETEC | OLMESARTAN MEDOXOMIL | Marketed |
| 02442205 | TEVA-OLMESARTAN | OLMESARTAN MEDOXOMIL | Marketed |
| 02443414 | SANDOZ OLMESARTAN | OLMESARTAN MEDOXOMIL | Marketed |
| 02443864 | AURO-OLMESARTAN | OLMESARTAN MEDOXOMIL | Marketed |
| 02443872 | AURO-OLMESARTAN | OLMESARTAN MEDOXOMIL | Marketed |
| 02456311 | ACH-OLMESARTAN | OLMESARTAN MEDOXOMIL | Marketed |
| 02456338 | ACH-OLMESARTAN | OLMESARTAN MEDOXOMIL | Marketed |
| 02461307 | PMS-OLMESARTAN | OLMESARTAN MEDOXOMIL | Marketed |
| 02461315 | PMS-OLMESARTAN | OLMESARTAN MEDOXOMIL | Marketed |
| 02461641 | JAMP OLMESARTAN | OLMESARTAN MEDOXOMIL | Marketed |
| 02461668 | JAMP OLMESARTAN | OLMESARTAN MEDOXOMIL | Marketed |
| 02469812 | GLN-OLMESARTAN | OLMESARTAN MEDOXOMIL | Marketed |
| 02469820 | GLN-OLMESARTAN | OLMESARTAN MEDOXOMIL | Marketed |
| 02481057 | OLMESARTAN | OLMESARTAN MEDOXOMIL | Marketed |
| 02481065 | OLMESARTAN | OLMESARTAN MEDOXOMIL | Marketed |
| 02488744 | OLMESARTAN | OLMESARTAN MEDOXOMIL | Marketed |
| 02488752 | OLMESARTAN | OLMESARTAN MEDOXOMIL | Marketed |
| 02499258 | NRA-OLMESARTAN | OLMESARTAN MEDOXOMIL | Marketed |
| 02499266 | NRA-OLMESARTAN | OLMESARTAN MEDOXOMIL | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

The data contain only part of the DINs for this ingredient; the list may be incomplete.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-olmesartan-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for OLMETEC (DIN 02318660), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> OLMETEC® (olmesartan medoxomil) is indicated for the treatment of mild to moderate essential hypertension.
> OLMETEC® may be used alone or in combination with thiazide diuretic.

Source: [OLMETEC — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00060869.PDF), section 1 INDICATIONS; DIN 02318660; product monograph date 2021-04-28; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-olmesartan-1 -->

<!-- review:begin ca-lsmpcfr-20261225-olmesartan-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for OLMETEC (DIN 02318660), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> OLMETEC® (olmésartan médoxomil) est indiqué dans le traitement de l’hypertension essentielle légère ou modérée.
> OLMETEC® peut être administré seul ou en association avec un diurétique thiazidique.

Source: [OLMETEC — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00060870.PDF), section 1 INDICATIONS (French product monograph); DIN 02318660; product monograph date 2021-04-28; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-olmesartan-1 -->

## Safety Considerations

**Drug Interactions:** The interaction screening found 94 interacting drugs in total. Two interactions are rated **Major**:
- Potassium bicarbonate
- Potassium chloride

This is consistent with the risk of high potassium levels with angiotensin receptor blockers.

Many **Moderate** interactions were also identified, including:
- Hydrocortisone
- Exenatide
- Eluxadoline
- Polyethylene glycol (3350 with electrolytes)
- Numerous insulin products (human, aspart, degludec, detemir, glargine, glulisine, lispro and others)

Please refer to the package insert for warnings and contraindications. That information was not available in the data compiled for this report.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The Prinzmetal angina prediction rests on the model score alone (L5), with no trials, literature or supporting mechanistic data. Calcium channel blockers remain the standard of care. Several other top predictions also lack support. Migraine is the most promising direction (L3), but it is still a research question given the small, mostly hypertensive study populations.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from Health Canada, which are required before safety screening can proceed
- Mechanism of action data for olmesartan
- Original indication, dosage form and approved indication text for the Canadian licenses
- For Prinzmetal angina: preclinical or clinical data on vasospasm, and comparison against calcium channel blockers
- Verification of the study design of the 2006 migraine study (PMID 16618270), and consideration of a prospective trial in migraine
- Human efficacy data for pulmonary hypertension, which currently has only animal evidence

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | „Olmesartan has 20 valid single-ingredient licenses in Canada.“ → „The DINs in the table below are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-01 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Benicar (olmesartan medoxomil) prescribing information, Cosette Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dc3f1fd4-5578-4c5d-be7b-12e3f8f3e7df) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for OLMETEC added as a quotation | Added a sourced section | [OLMETEC — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00060869.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for OLMETEC added as a quotation | Added a sourced section | [OLMETEC — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00060870.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

