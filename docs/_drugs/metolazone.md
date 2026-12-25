---
layout: default
title: Metolazone
parent: Model Prediction Only (L5)
nav_order: 608
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
monitor_inn: "METOLAZONE"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "Braddock syndrome"]
description: "Metolazone: predicted new indication Malignant hypertensive renal disease (evidence level L5). In Canada: 1 DIN (1 marketed)"
---

# Metolazone
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **4** 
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

## Metolazone: Malignant hypertensive renal disease
{: .text-alpha }

## One-Sentence Summary

Metolazone is a thiazide-like diuretic originally used to treat hypertension.
The TxGNN model predicts it may be effective for **malignant hypertensive renal disease**,
but there are currently **0 clinical trials** and **0 relevant publications** supporting this direction, so the prediction rests on model output alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Malignant hypertensive renal disease |
| TxGNN Prediction Score | 0.9984 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of metolazone as: Thiazide-sensitive sodium-chloride cotransporter inhibitor ([ChEMBL CHEMBL878 (metolazone): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL878), CC BY-SA 3.0; accessed 2026-11-19.) Based on known pharmacology, metolazone is a thiazide-like diuretic that inhibits the sodium-chloride cotransporter in the distal convoluted tubule. This reduces sodium and fluid volume, and its efficacy in hypertension is established.

Reducing volume and sodium load is plausibly relevant to renovascular hypertension. However, malignant renovascular hypertension is driven mainly by activation of the renin-angiotensin system due to renal artery stenosis, and thiazide-type diuretics can further stimulate renin release. This is a mechanistic concern rather than a supporting argument.

The very high score (0.9984) most likely reflects the close ontology relationship between this condition and the already approved hypertension indication, not independent evidence of benefit.

Other predicted indications show the same pattern. Their scores are all above 0.9978, and none has supporting trials:

| Predicted Indication | Score | Comment |
|------|------|------|
| Malignant hypertensive renal disease | 0.9984 | Indirect link. Metolazone retains efficacy at reduced GFR, but malignant hypertension is an emergency needing rapid titratable parenteral therapy, so an oral diuretic is not suitable as primary treatment. |
| Pulmonary hypertension, unclear multifactorial mechanism | 0.9983 | Diuretics may relieve volume overload (supportive care only). Metolazone does not act on pulmonary vascular pathways. |
| Pulmonary hypertension owing to lung disease and/or hypoxia | 0.9983 | Possible symptomatic benefit for edema. One preclinical paper retrieved, judged non-informative. |
| Braddock syndrome | 0.9978 | No mechanistic rationale identified. Likely a TxGNN model (deep learning) artifact. |

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available for the top predicted indication.

For reference, one publication was retrieved for a lower-ranked prediction (pulmonary hypertension owing to lung disease and/or hypoxia). It is a preclinical study and is not informative for the top prediction:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [2916665](https://pubmed.ncbi.nlm.nih.gov/2916665/) | 1989 | Preclinical | Am J Physiol | In rats, thiazide diuretic receptors (measured by [3H]metolazone binding) in the kidney were rapidly and reversibly reduced after acute renal ischemia. It describes receptor biology only, with no demonstrated relevance to pulmonary hypertension. |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00888400 | ZAROXOLYN | METOLAZONE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-metolazone-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for ZAROXOLYN (DIN 00888400), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> ZAROXOLYN (metolazone tablets) is indicated for:
>  the treatment of edema accompanying congestive heart failure and edema accompanying renal diseases including the nephrotic syndrome, and states of diminished renal function.

Source: [ZAROXOLYN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00069105.PDF), section 1 INDICATIONS; DIN 00888400; product monograph date 2022-12-30; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-metolazone-1 -->

<!-- review:begin ca-lsmpcfr-20261225-metolazone-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for ZAROXOLYN (DIN 00888400), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> ZAROXOLYN (comprimés de métolazone) est indiqué pour :
> • le traitement de l’œdème associé à l’insuffisance cardiaque congestive, et de l’œdème associé aux maladies rénales – incluant le syndrome néphrotique – et aux états d’altération de la fonction rénale.
> • maîtriser l’hypertension artérielle essentielle légère ou modérée, en monothérapie ou en traitement d’association avec des antihypertenseurs d’autres classes.

Source: [ZAROXOLYN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00069349.PDF), section 1 INDICATIONS (French product monograph); DIN 00888400; product monograph date 2022-12-30; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-metolazone-1 -->

## Safety Considerations

**Contraindication-related conditions (from the knowledge graph, not label text):**
The drug-disease contraindication links in the knowledge graph include:
- Liver and metabolic: liver failure, hepatic coma, hepatic encephalopathy, pancreatitis, diabetes mellitus, diabetic ketoacidosis, gout
- Electrolyte and mineral: potassium deficiency disease, hypercalcemia, nephrocalcinosis, phosphorus metabolism disease
- Renal: anuria
- Blood pressure regulation: orthostatic hypotension, multiple system atrophy, postural orthostatic tachycardia syndrome
- Autoimmune and pregnancy-related: systemic lupus erythematosus (including pediatric), HELLP syndrome

**Drug Interactions:** The interaction screening returned 100 interacting drugs in total. The 20 listed in the compiled data were mostly Moderate, with a few Minor. Examples:
- **Moderate:** acarbose, alogliptin, albiglutide (possible effect on glucose control); hydrocortisone, dexamethasone, betamethasone, triamcinolone, beclomethasone (corticosteroids); amphotericin B; rabeprazole, omeprazole; bupropion; morphine; bisacodyl; cholecalciferol; calcium phosphate
- **Minor:** doxycycline, hyoscyamine, atropine

Please refer to the package insert for key warnings and label contraindications, which are not available in the data compiled for this report.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by the model score, with no clinical trials or relevant publications (Evidence Level L5). There are also mechanistic concerns: thiazide-type diuretics may increase renin release, and malignant hypertension needs rapid parenteral therapy.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Mechanism of action data for metolazone
- A literature and trial search specific to renovascular and malignant hypertension
- Expert review of whether the high score reflects true biology or only ontology proximity to hypertension
- Approved indication text and dosage form for the Canadian licence (DIN 00888400)

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL878 (metolazone): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL878) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for ZAROXOLYN added as a quotation | Added a sourced section | [ZAROXOLYN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00069105.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for ZAROXOLYN added as a quotation | Added a sourced section | [ZAROXOLYN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00069349.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

