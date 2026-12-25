---
layout: default
title: Felodipine
parent: Model Prediction Only (L5)
nav_order: 379
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
description: "Felodipine: predicted new indication Pulmonary hypertension owing to lung disease and/or hypoxia (evidence level L5). Approved use: Hypertension (hypertensive disorder)"
monitor_inn: "FELODIPINE"
predicted_indications: ["pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "malignant hypertensive renal disease", "Braddock syndrome", "chronic pulmonary heart disease"]
---

# Felodipine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **5** 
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

## Felodipine: From Hypertension to Pulmonary Hypertension Owing to Lung Disease and/or Hypoxia
{: .text-alpha }

## One-Sentence Summary

Felodipine is a calcium channel blocker originally used to treat hypertension.
The TxGNN model predicts it may be effective for **pulmonary hypertension owing to lung disease and/or hypoxia**, but there are **0 registered clinical trials** and only **9 publications**, all preclinical or non-pulmonary models, so this prediction rests mainly on the model score.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Hypertension (hypertensive disorder) |
| Predicted New Indication | Pulmonary hypertension owing to lung disease and/or hypoxia |
| TxGNN Prediction Score | 0.9991 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 8 of 8) |
| Number of DINs | 8 (marketed: 8) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

Felodipine is a dihydropyridine L-type calcium channel blocker. It relaxes arterial smooth muscle and causes vasodilation, which is how it lowers blood pressure. This description comes from its known drug class. According to the Mechanism of Action section of the US FDA-approved prescribing information for felodipine: "Felodipine is a member of the dihydropyridine class of calcium channel antagonists (calcium channel blockers). It reversibly competes with nitrendipine and/or other calcium channel blockers for dihydropyridine binding sites, blocks voltage-dependent Ca ++ currents in vascular smooth muscle and cultured rabbit atrial cells, and blocks potassium-induced contracture of the rat portal vein." ([DailyMed: Felopdipine (felodipine) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=129c48eb-29f2-462b-ad8a-b3bf1b193115), label version 2024-08-07; accessed 2026-11-19.)

Hypoxic pulmonary vasoconstriction depends on calcium, so blocking calcium channels could in theory reduce pulmonary vascular tone. This gives the prediction a plausible mechanistic link.

However, the supporting literature has serious limits:
- The retrieved studies use rat kidney tubules, cerebral arteries, human atrial muscle, neutrophils and animal behaviour models. None studies pulmonary hypertension in patients.
- Guidelines generally discourage calcium channel blockers in pulmonary hypertension due to lung disease. They can inhibit protective hypoxic vasoconstriction and worsen gas exchange through ventilation-perfusion mismatch.

The mechanistic rationale is therefore plausible in theory but not supported by direct evidence, and it carries a real safety concern.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [8160846](https://pubmed.ncbi.nlm.nih.gov/8160846/) | 1994 | Preclinical (vascular) | Am J Physiol | A prior anoxia episode reduced the vasorelaxation response to a later anoxia episode in rat aortic rings |
| [8584414](https://pubmed.ncbi.nlm.nih.gov/8584414/) | 1995 | Preclinical (rat tubules) | Pflugers Arch | Felodipine protected rat proximal tubules from hypoxic injury through a calcium-independent mechanism |
| [9431863](https://pubmed.ncbi.nlm.nih.gov/9431863/) | 1997 | Ex vivo (human atrial muscle) | Int J Cardiol | Felodipine pretreatment protected human atrial muscle from hypoxia-reoxygenation dysfunction in a stunning model |
| [3961832](https://pubmed.ncbi.nlm.nih.gov/3961832/) | 1986 | Preclinical (cerebral blood flow) | Stroke | Felodipine and nifedipine blunted the rise in rat cerebral blood flow during anoxia |
| [3343292](https://pubmed.ncbi.nlm.nih.gov/3343292/) | 1988 | Preclinical (rat cerebral cortex) | J Cereb Blood Flow Metab | Both drugs suppressed hypoxia-evoked adenosine and inosine release |
| [3142891](https://pubmed.ncbi.nlm.nih.gov/3142891/) | 1988 | Preclinical (cerebral arteries) | J Cereb Blood Flow Metab | Vasodilators affected reoxygenation- and calcium-induced contractions in dog cerebral arteries |
| [8394565](https://pubmed.ncbi.nlm.nih.gov/8394565/) | 1993 | Preclinical (cellular calcium) | Pflugers Arch | L-type calcium channel blockers, including felodipine, affected anoxia-induced rises in intracellular calcium in rabbit tubule cells |
| [8110031](https://pubmed.ncbi.nlm.nih.gov/8110031/) | 1993 | Preclinical (animal behaviour) | Arch Int Pharmacodyn Ther | Nicardipine, felodipine and nifedipine were tested on passive-avoidance learning in intact and hypoxia-exposed rats |
| [9864178](https://pubmed.ncbi.nlm.nih.gov/9864178/) | 1999 | Preclinical (neutrophils) | Blood | Nitric oxide modulated free radical generation by rat neutrophils after hypoxia-reoxygenation |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00851779 | PLENDIL | FELODIPINE | Marketed |
| 00851787 | PLENDIL | FELODIPINE | Marketed |
| 02057778 | PLENDIL | FELODIPINE | Marketed |
| 02280264 | SANDOZ FELODIPINE | FELODIPINE | Marketed |
| 02280272 | SANDOZ FELODIPINE | FELODIPINE | Marketed |
| 02452367 | APO-FELODIPINE | FELODIPINE | Marketed |
| 02452375 | APO-FELODIPINE | FELODIPINE | Marketed |
| 02452383 | APO-FELODIPINE | FELODIPINE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The DINs in the table above are single-ingredient products; the table shows the current status of each in the DPD.

<!-- review:begin ca-lic-20261201s-felodipine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "There are 8 valid single-ingredient licences in total (all currently valid, none cancelled)." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-felodipine-1 -->

---

<!-- review:begin ca-lsmpc-20261225-felodipine-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for PLENDIL (DIN 00851779), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> PLENDIL (felodipine) is indicated for:
> • the treatment of mild to moderate essential hypertension.

Source: [PLENDIL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082730.PDF), section 1 INDICATIONS; DIN 00851779; product monograph date 2025-12-09; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-felodipine-1 -->

<!-- review:begin ca-lsmpcfr-20261225-felodipine-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for PLENDIL (DIN 00851779), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> PLENDIL (félodipine) est indiqué pour :
> • le traitement de l’hypertension artérielle essentielle légère ou modérée.

Source: [PLENDIL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00083175.PDF), section 1 INDICATIONS (French product monograph); DIN 00851779; product monograph date 2025-12-09; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-felodipine-1 -->

## Safety Considerations

- **Contraindication signals from the knowledge graph** (these come from drug-disease relationships in the TxGNN knowledge graph, not from label text): kidney disease, liver disease, gallbladder disease, angioedema (several forms), neutropenia/agranulocytosis, aortic stenosis, hypotensive disorder, hypertrophic cardiomyopathy, renal artery obstruction, myocardial infarction, coronary artery disease/atherosclerosis, and others.
- **Drug interactions:** 100 interactions were found. The only one rated **Major** is dolasetron. **Moderate** ones include:
  - corticosteroids (hydrocortisone, dexamethasone, betamethasone, triamcinolone, budesonide)
  - CYP3A4-related drugs (clarithromycin, cimetidine, aprepitant)
  - bupropion, morphine, acetylsalicylic acid
  - SGLT2 inhibitors (canagliflozin, dapagliflozin, empagliflozin)
  - calcium salts, magnesium sulfate, dronabinol, nabilone
- **Indication-specific concern:** calcium channel blockers may worsen oxygenation in pulmonary hypertension due to lung disease (see above).

Package insert warnings and contraindications for the Canadian products were not available. Please refer to the package insert for label safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The TxGNN score is very high (0.9991), but there are no clinical trials and no patient studies in pulmonary hypertension. All literature is preclinical or from non-pulmonary models, and guidelines raise a gas-exchange safety concern for this class in this setting.

**To proceed, the following is needed:**
- Clinical evidence in pulmonary hypertension due to lung disease or hypoxia, ideally controlled studies with oxygenation and outcome endpoints
- Mechanism-of-action data and the Canadian package insert warnings and contraindications, to complete safety screening
- A review of the lower-ranked predictions from the same analysis. **Prinzmetal angina** (L2, Proceed with Guardrails) has the strongest evidence, with several small clinical studies from 1989–1995 including comparisons with nifedipine. **Chronic pulmonary heart disease** (L3) has small hemodynamic studies. Either may be a better candidate for further evaluation than the top-ranked prediction.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-20 | "Detailed mechanism-of-action data are not available in the data compiled for this report, so this description comes from its known drug class" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt (revised 2026-11-20; earlier version kept in the record) | [DailyMed: Felopdipine (felodipine) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=129c48eb-29f2-462b-ad8a-b3bf1b193115) |
| 2026-12-01 | „There are 8 valid single-ingredient licences in total (all currently valid, none cancelle…“ → „The DINs in the table above are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for PLENDIL added as a quotation | Added a sourced section | [PLENDIL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082730.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for PLENDIL added as a quotation | Added a sourced section | [PLENDIL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00083175.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

