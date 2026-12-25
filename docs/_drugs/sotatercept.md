---
layout: default
title: Sotatercept
parent: Model Prediction Only (L5)
nav_order: 866
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Sotatercept: predicted new indication Acute lymphoblastic leukemia (evidence level L5). Approved use: Not available in the compiled data"
monitor_inn: "Sotatercept"
predicted_indications: ["acute lymphoblastic leukemia (disease)", "severe nonproliferative diabetic retinopathy", "diabetic retinopathy", "drug-induced osteoporosis", "diabetic cataract", "HER2 positive breast carcinoma", "transitional cell carcinoma", "prostatic urethra urothelial carcinoma", "kidney pelvis sarcomatoid transitional cell carcinoma", "infiltrating bladder urothelial carcinoma sarcomatoid variant"]
---

# Sotatercept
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

## Sotatercept: From an Approved Canadian Product (Indication Not Specified) to Acute Lymphoblastic Leukemia
{: .text-alpha }

## One-Sentence Summary

Sotatercept is an activin receptor type IIA-Fc fusion protein that is currently marketed in Canada as WINREVAIR, although the approved indication text is not available in the data compiled for this report.
The TxGNN model predicts it may be effective for **acute lymphoblastic leukemia**, but there are currently **0 clinical trials** and **0 publications** supporting this prediction.
This is a computational prediction only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not available in the compiled data |
| Predicted New Indication | Acute lymphoblastic leukemia |
| TxGNN Prediction Score | 0.9978 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for sotatercept: "Sotatercept-csrk, a recombinant activin receptor type IIA-Fc (ActRIIA-Fc) fusion protein, is an activin signaling inhibitor that binds to activin A and other TGF- β superfamily ligands. As a result, sotatercept-csrk improves the balance between the pro-proliferative (ActRIIA/Smad2/3-mediated) and anti-proliferative (BMPRII/Smad1/5/8-mediated) signaling to modulate vascular proliferation." ([DailyMed: Winrevair (sotatercept-csrk) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=21693ee2-cd23-4137-ac67-066bb3a4a9b7), label version 2026-09-21; accessed 2026-11-19.) Based on the available description, sotatercept is an activin receptor type IIA-Fc fusion protein. It traps activin and related TGF-beta superfamily ligands, such as activins and GDF8/11.

Activin signaling has been implicated in the regulation of blood cell formation, which is the only loose biological connection to acute lymphoblastic leukemia (ALL). However, the data compiled for this report show no direct mechanistic or clinical link to ALL. The high TxGNN score is a computational prediction from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

Because the original indication is not available, the relationship between the original and new indications cannot be assessed.

### Other Predicted Indications (All L5, Hold)

The model also ranked the following diseases highly. None has any trial or literature support in the compiled data.

| Rank | Predicted Indication | TxGNN Score | Comment |
|------|------|------|------|
| 2 | Severe nonproliferative diabetic retinopathy | 0.9977 | Speculative link through retinal vascular remodeling. Ocular and vascular safety of a systemic activin trap is unaddressed. |
| 3 | Diabetic retinopathy | 0.9972 | Same rationale as rank 2. |
| 4 | Drug-induced osteoporosis | 0.9965 | Activin inhibition is biologically plausible in bone, and preclinical work has shown bone-anabolic effects. This is the most mechanistically coherent candidate, but no clinical evidence was supplied. |
| 5 | Diabetic cataract | 0.9949 | TGF-beta signaling is involved in lens epithelial-mesenchymal transition, but there is no evidence linking sotatercept to this condition. |
| 6 | HER2 positive breast carcinoma | 0.9943 | Activin and TGF-beta roles in breast cancer are context-dependent, so the direction of effect is uncertain. |
| 7 | Transitional cell carcinoma | 0.9939 | No direct rationale. The effect could be beneficial or detrimental. |
| 8 | Prostatic urethra urothelial carcinoma | 0.9936 | Likely driven by similarity to related urothelial cancer nodes. |
| 9 | Kidney pelvis sarcomatoid transitional cell carcinoma | 0.9936 | The score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. |
| 10 | Infiltrating bladder urothelial carcinoma, sarcomatoid variant | 0.9934 | The near-identical scores across urothelial subtypes come from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. |

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02551306 | WINREVAIR | SOTATERCEPT | Marketed |
| 02551314 | WINREVAIR | SOTATERCEPT | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The DINs in the table above are single-ingredient products; the table shows the current status of each in the DPD.

<!-- review:begin ca-lic-20261201s-sotatercept-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Both licenses are single-ingredient products with valid status." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-sotatercept-1 -->

<!-- review:begin ca-lsmpc-20261225-sotatercept-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for WINREVAIR (DIN 02551306), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> WINREVAIR® (sotatercept) is indicated:
> • In combination with standard pulmonary arterial hypertension (PAH) therapy, for the treatment of adults with World Health Organization \[WHO\] Group 1 PAH and Functional Class (FC) II, III or IV (see 14 Clinical Trials).

Source: [WINREVAIR — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086764.PDF), section 1 INDICATIONS; DIN 02551306; product monograph date 2026-11-19; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-sotatercept-1 -->

<!-- review:begin ca-lsmpcfr-20261225-sotatercept-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for WINREVAIR (DIN 02551306), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> WINREVAIR® (sotatercept) est indiqué :
> • en association avec le traitement standard de l’hypertension artérielle pulmonaire (HTAP), pour le traitement des adultes atteints d’HTAP appartenant au groupe 1 et à la classe fonctionnelle (CF) II, III ou IV de l’Organisation mondiale de la Santé (OMS) \[voir 14 Études cliniques\].

Source: [WINREVAIR — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00087052.PDF), section 1 INDICATIONS (French product monograph); DIN 02551306; product monograph date 2026-11-19; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-sotatercept-1 -->

## Safety Considerations

Please refer to the package insert for safety information.

No drug-drug interaction records were found. A systemic activin trap in the proposed new indications also raises unaddressed questions, particularly ocular and vascular safety for the diabetic eye conditions, and an uncertain direction of effect in cancers.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a computational score, with no clinical trials, no publications, and no confirmed mechanistic link to acute lymphoblastic leukemia. Safety and label information are also missing, so the candidate cannot move beyond initial screening.

**To proceed, the following is needed:**
- The Health Canada package insert (warnings, contraindications, and approved indication) to enable safety screening
- Detailed mechanism of action data from DrugBank
- Preclinical or mechanistic studies supporting an activin-pathway role in ALL
- If prioritizing among the predictions, a focused literature and trial review for drug-induced osteoporosis, the most mechanistically coherent candidate
- Assessment of dosage form and route compatibility with any proposed new indication

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the compiled records" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Winrevair (sotatercept-csrk) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=21693ee2-cd23-4137-ac67-066bb3a4a9b7) |
| 2026-12-01 | „Both licenses are single-ingredient products with valid status.“ → „The DINs in the table above are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for WINREVAIR added as a quotation | Added a sourced section | [WINREVAIR — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086764.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for WINREVAIR added as a quotation | Added a sourced section | [WINREVAIR — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00087052.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

