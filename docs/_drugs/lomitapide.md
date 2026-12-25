---
layout: default
title: Lomitapide
parent: Model Prediction Only (L5)
nav_order: 555
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "LOMITAPIDE"
predicted_indications: ["marcothrombocytopenia with mitral valve insufficiency", "hereditary thrombocytopenia with normal platelets", "dense granule disease", "transient neonatal thrombocytopenia", "thrombocytopenia", "primary release disorder of platelets", "pseudo-von Willebrand disease", "Glanzmann thrombasthenia", "platelet storage pool deficiency"]
description: "Lomitapide: predicted new indication Marcothrombocytopenia with mitral valve insufficiency (evidence level L5). In Canada: 3 DINs (3 marketed)"
---

# Lomitapide
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **9** 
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

## Lomitapide: Marcothrombocytopenia with mitral valve insufficiency
{: .text-alpha }

## One-Sentence Summary

Lomitapide is an oral drug approved for homozygous familial hypercholesterolemia (HoFH), a severe inherited form of high LDL cholesterol.
The TxGNN model predicts it may be effective for **macrothrombocytopenia with mitral valve insufficiency**, with a very high score (0.9992).
However, there are **0 clinical trials** and **0 publications** for this prediction, and no plausible mechanistic link, so it is a model-only signal.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Marcothrombocytopenia with mitral valve insufficiency |
| TxGNN Prediction Score | 0.9992 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 3 of 3) |
| Number of DINs | 3 (marketed: 3) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

Currently, detailed mechanism of action data is not formally available in the compiled data. From known pharmacology, lomitapide inhibits microsomal triglyceride transfer protein (MTP). MTP is needed in liver and intestinal cells to assemble ApoB-containing lipoproteins (VLDL and chylomicrons). Blocking it lowers LDL cholesterol, which is why the drug works in HoFH.

This mechanism has **no known relationship** to macrothrombocytopenia (a platelet-count and platelet-size disorder) or to mitral valve pathology. Nothing in the data suggests lomitapide acts on platelet production or valve disease. The score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related platelet disorders, not biological evidence.

This is not an isolated result. The other top-ranked predictions are mostly platelet or bleeding disorders, including hereditary thrombocytopenia with normal platelets, dense granule disease, Glanzmann thrombasthenia and pseudo-von Willebrand disease. They share the same weakness: no trials, no literature and no mechanistic rationale. This pattern suggests the TxGNN model (deep learning) is picking up similarities it learned between related diseases, not independent signals.

---

## Clinical Trial Evidence

Currently no related clinical trials registered for this predicted indication.

---

## Literature Evidence

Currently no related literature available for this predicted indication.

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02420341 | JUXTAPID | LOMITAPIDE (LOMITAPIDE MESYLATE) | Marketed |
| 02420376 | JUXTAPID | LOMITAPIDE (LOMITAPIDE MESYLATE) | Marketed |
| 02420384 | JUXTAPID | LOMITAPIDE (LOMITAPIDE MESYLATE) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

Approved indication text and dosage form details were not available in the compiled data.

---

<!-- review:begin ca-lsmpc-20261225-lomitapide-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for JUXTAPID (DIN 02420341), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> JUXTAPID® (lomitapide capsules) is indicated as an adjunct to a low-fat diet and other lipid- lowering drugs, with or without LDL apheresis, to reduce low-density lipoprotein cholesterol (LDL-C) in adult patients with homozygous familial hypercholesterolemia (HoFH).
> Due to its benefit-risk profile, the prescribing of JUXTAPID should be limited to physicians experienced in the diagnosis and treatment of familial hypercholesterolemia.

Source: [JUXTAPID — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00074705.PDF), section 1 INDICATIONS; DIN 02420341; product monograph date 2024-02-23; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-lomitapide-1 -->

<!-- review:begin ca-lsmpcfr-20261225-lomitapide-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for JUXTAPID (DIN 02420341), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> JUXTAPIDMD (capsules de lomitapide) est indiqué comme traitement d’appoint à un régime alimentaire faible en graisses et à d’autres médicaments hypolipidémiants, avec ou sans aphérèse des LDL, pour réduire le cholestérol des lipoprotéines de basse densité (C-LDL) chez les patients adultes atteints d’hypercholestérolémie familiale homozygote (HFHo).
> En raison de son profil bienfait-risque, JUXTAPID ne doit être prescrit que par des médecins expérimentés dans le diagnostic et le traitement de l’hypercholestérolémie familiale.

Source: [JUXTAPID — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00074706.PDF), section 1 INDICATIONS (French product monograph); DIN 02420341; product monograph date 2024-02-23; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-lomitapide-1 -->

## Safety Considerations

- **Drug Interactions**: The data lists 100 potential interactions. Examples flagged as **Major** include:
  - Acarbose
  - Pioglitazone
  - Doxycycline, minocycline and tetracycline
  - Clarithromycin
  - Aprepitant
  - Bupropion
  - Naltrexone
  - Chenodeoxycholic acid
  - Oxandrolone and oxymetholone

  Moderate interactions include ranitidine, cimetidine, loperamide, budesonide, saxagliptin, linagliptin and eliglustat.
- **Known class concerns** (from general pharmacology, not from the label data compiled here): liver fat accumulation and transaminase elevation, gastrointestinal side effects, CYP3A4-related interactions, and teratogenicity precautions.

Please refer to the package insert for full warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a TxGNN model (deep learning) score. There are no trials, no publications and no plausible mechanism linking MTP inhibition to platelet or valve disease. Lomitapide's liver toxicity and interaction burden make it hard to justify exposing patients without supporting evidence.

**To proceed, the following is needed:**
- A credible mechanistic hypothesis linking MTP inhibition to platelet production or function
- Preclinical or in vitro data supporting such a link
- Retrieval of the Canadian package insert warnings and contraindications
- Formal mechanism of action data
- A risk-benefit assessment for any non-lipid population, given the hepatic and interaction risks

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for JUXTAPID added as a quotation | Added a sourced section | [JUXTAPID — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00074705.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for JUXTAPID added as a quotation | Added a sourced section | [JUXTAPID — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00074706.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

