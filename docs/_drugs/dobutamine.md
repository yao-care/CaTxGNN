---
layout: default
title: Dobutamine
parent: Model Prediction Only (L5)
nav_order: 293
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Dobutamine: predicted new indication Alopecia (evidence level L5). Approved use: Not available in the data compiled for this report (Health Canada ind…"
monitor_inn: "DOBUTAMINE"
predicted_indications: ["alopecia", "hypotrichosis simplex of the scalp", "congenital hypotrichosis milia", "diffuse alopecia areata", "open-angle glaucoma", "Raynaud disease", "primary hereditary glaucoma", "headache disorder", "hypertrichosis (disease)", "migraine disorder"]
---

# Dobutamine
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

## Dobutamine: From Cardiac Inotropic Support to Alopecia (Prediction Only)
{: .text-alpha }

## One-Sentence Summary

Dobutamine is an injectable beta-1 adrenergic agonist (inotrope) marketed in Canada. The Health Canada records compiled for this report do not include approved indication text.
The TxGNN model predicts it may be effective for **alopecia**, but there are **0 clinical trials** and only **1 publication** (a veterinary case report about minoxidil toxicity, not a test of dobutamine), so this is a **model prediction without supporting evidence**.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not available in the data compiled for this report (Health Canada indication text is empty) |
| Predicted New Indication | Alopecia |
| TxGNN Prediction Score | 0.9985 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for dobutamine: "Dobutamine hydrochloride is a direct-acting inotropic agent whose primary activity results from stimulation of the beta-receptors of the heart while producing comparatively mild chronotropic, hypertensive, arrhythmogenic, and vasodilative effects. It does not cause the release of endogenous norepinephrine, as does dopamine." ([DailyMed: Dobutamine Hydrochloride In Dextrose (dobutamine hydrochloride) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6b17b98b-e06d-42ed-925f-69aa2699dead), label version 2023-09-08; accessed 2026-11-19.) Based on general pharmacology, dobutamine is a beta-1 adrenergic agonist used intravenously to increase cardiac contractility. It has no known action on hair follicle biology.

The one retrieved paper describes heart failure in a cat caused by minoxidil intoxication, in which dobutamine was used to treat hypotension. It documents an adverse cardiac effect of a hair-growth drug, not a therapeutic use of dobutamine for alopecia.

The high TxGNN score most likely reflects network proximity to minoxidil, a vasodilator that shares cardiovascular targets, rather than true efficacy. The link between the original use and the predicted indication is therefore weak.

Other predictions with similar scores were also reviewed and none has a credible mechanistic rationale: hypotrichosis simplex of the scalp, congenital hypotrichosis milia, diffuse alopecia areata, open-angle glaucoma, Raynaud disease, primary hereditary glaucoma, headache disorder, hypertrichosis and migraine. All are L5 (model prediction only) with a Hold recommendation.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [41046802](https://pubmed.ncbi.nlm.nih.gov/41046802/) | 2025 | Case report (veterinary) | Journal of Veterinary Cardiology | A young cat developed heart failure after minoxidil intoxication, and dobutamine was used for hypotension. This is not evidence of benefit in alopecia. |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02242010 | DOBUTAMINE INJECTION USP | DOBUTAMINE (DOBUTAMINE HYDROCHLORIDE) | Marketed |
| 02462729 | DOBUTAMINE INJECTION USP | DOBUTAMINE (DOBUTAMINE HYDROCHLORIDE) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-dobutamine-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for DOBUTAMINE INJECTION USP (DIN 02462729), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Dobutamine Injection USP is indicated in the treatment of adults with cardiac decompensation due to depressed contractility resulting from organic heart disease or following cardiac surgical procedures in which parenteral therapy is necessary for inotropic support.
> Most clinical experience with dobutamine is short-term - up to several hours in duration. In the limited number of patients who were studied for 24, 48 and 72 hours, a persistent increase in cardiac output occurred in some, whereas the output of others returned toward baseline values.

Source: [DOBUTAMINE INJECTION USP — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00066130.PDF), section 1 INDICATIONS; DIN 02462729; product monograph date 2022-06-01; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-dobutamine-1 -->

<!-- review:begin ca-lsmpcfr-20261225-dobutamine-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for DOBUTAMINE INJECTION USP (DIN 02462729), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Dobutamine Injection USP est indiqué pour le traitement des adultes souffrant de décompensation cardiaque entraînée par une diminution de la contractilité causée par une maladie cardiaque organique ou après une intervention chirurgicale cardiaque au cours de laquelle un agent inotrope à administrer par voie parentérale se révèle indispensable.
> L'expérience clinique avec la dobutamine se limite surtout à l'administration à court terme, c.-à- d. limitée en durée à quelques heures.

Source: [DOBUTAMINE INJECTION USP — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00066131.PDF), section 1 INDICATIONS (French product monograph); DIN 02462729; product monograph date 2022-06-01; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-dobutamine-1 -->

## Safety Considerations

- **Disease associations flagged in the knowledge graph (not label text):** hypertension and hypertensive disorder, potassium deficiency, atrial fibrillation, aortic stenosis (including aortic valve and supravalvular forms), myocardial infarction and coronary thrombosis, hemoglobinopathy, and hypertrophic cardiomyopathy (including the familial form).
- **Drug interactions:** 100 interactions were recorded. The 20 listed in the data are all rated Moderate, and most involve glucose-lowering drugs. These include acarbose, metformin, pioglitazone, repaglinide, insulin aspart, insulin degludec, and the GLP-1 and SGLT2 agents such as semaglutide, liraglutide, dulaglutide, albiglutide, canagliflozin, dapagliflozin and empagliflozin. DPP-4 inhibitors (alogliptin, linagliptin) and chlorpropamide are also listed. Others are cimetidine, vancomycin, and the appetite suppressants phentermine and diethylpropion.

Please also refer to the package insert for warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on model score alone. There are no clinical trials and no supportive literature, and no plausible mechanism links a cardiac inotrope to hair growth. The only paper retrieved concerns toxicity from a different drug, minoxidil. An intravenous cardiac drug also carries significant cardiovascular risks, as the knowledge-graph contraindications show.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications, which are currently missing and block safety screening
- Mechanism of action data (for example from DrugBank) to test any biological link to hair follicles
- Any preclinical or clinical evidence that dobutamine affects hair growth
- An assessment of whether a systemic IV inotrope is compatible with any realistic route for alopecia treatment

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Dobutamine Hydrochloride In Dextrose (dobutamine hydrochloride) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6b17b98b-e06d-42ed-925f-69aa2699dead) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for DOBUTAMINE INJECTION USP added as a quotation | Added a sourced section | [DOBUTAMINE INJECTION USP — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00066130.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for DOBUTAMINE INJECTION USP added as a quotation | Added a sourced section | [DOBUTAMINE INJECTION USP — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00066131.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

