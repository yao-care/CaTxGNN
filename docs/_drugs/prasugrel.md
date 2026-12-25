---
layout: default
title: Prasugrel
parent: Model Prediction Only (L5)
nav_order: 762
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Prasugrel: predicted new indication Pulmonary hypertension (evidence level L5). Approved use: Acute coronary syndrome"
monitor_inn: "Prasugrel"
predicted_indications: ["pulmonary hypertension", "migraine disorder", "migraine with brainstem aura", "kyphoscoliotic heart disease", "rheumatoid arthritis", "homozygous familial hypercholesterolemia", "hypoalphalipoproteinemia", "brachydactyly-syndactyly syndrome", "leprosy"]
---

# Prasugrel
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

## Prasugrel: From Acute Coronary Syndrome to Pulmonary Hypertension
{: .text-alpha }

## One-Sentence Summary

Prasugrel is an antiplatelet drug originally used to treat acute coronary syndrome.
The TxGNN model predicts it may be effective for **pulmonary hypertension**, but the evidence is thin: **0 clinical trials** and **2 publications**, neither of which studies prasugrel in this disease.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Acute coronary syndrome |
| Predicted New Indication | Pulmonary hypertension |
| TxGNN Prediction Score | 0.9988 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

Prasugrel is a P2Y12 antagonist that inhibits platelet aggregation. Platelet activation and microvascular thrombosis are thought to contribute to pulmonary vascular remodelling, so a theoretical link to pulmonary hypertension exists. This reasoning rests on the drug's known class. According to the Mechanism of Action section of the US FDA-approved prescribing information for prasugrel: "Prasugrel is an inhibitor of platelet activation and aggregation through the irreversible binding of its active metabolite to the P2Y 12 class of ADP receptors on platelets." ([DailyMed: Effient (prasugrel hydrochloride) prescribing information, Cosette Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=69ea2d58-5353-4222-b61f-cab976fa7e5e), label version 2022-09-07; accessed 2026-11-19.)

Prasugrel's benefit is established in acute coronary syndrome, where it prevents platelet-driven clot formation. The new indication is a vascular disease in which thrombosis may play a role. The link is plausible in principle, but no clinical evidence supports this use. The high TxGNN score is a computational prediction only.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [21241206](https://pubmed.ncbi.nlm.nih.gov/21241206/) | 2011 | Cohort | Current Medical Research and Opinion | Factors associated with clopidogrel use, adherence and persistence in ACS patients after percutaneous coronary intervention. Not about pulmonary hypertension. |
| [34713782](https://pubmed.ncbi.nlm.nih.gov/34713782/) | 2021 | Cohort | Kardiologiia | Registry analysis of how background drug therapy for comorbidities affects COVID-19 severity and outcome. Not about pulmonary hypertension. |

Both publications are only loosely related to the predicted indication. Neither tests prasugrel in pulmonary hypertension.

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02502429 | JAMP PRASUGREL | PRASUGREL (PRASUGREL HYDROCHLORIDE) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-prasugrel-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for JAMP PRASUGREL (DIN 02502429), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> JAMP Prasugrel (prasugrel hydrochloride), co-administered with acetylsalicylic acid (ASA), is indicated for the early and long-term secondary prevention of atherothrombotic events in patients with acute coronary syndrome (ACS) as follows:
> unstable angina (UA) or non-ST-segment elevation myocardial infarction (NSTEMI) managed with percutaneous coronary intervention (PCI) ST-segment elevation myocardial infarction (STEMI) managed with primary or delayed PCI.

Source: [JAMP PRASUGREL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00057073.PDF), section 1 INDICATIONS; DIN 02502429; product monograph date 2020-07-16; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-prasugrel-1 -->

<!-- review:begin ca-lsmpcfr-20261225-prasugrel-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for JAMP PRASUGREL (DIN 02502429), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> JAMP Prasugrel (chlorhydrate de prasugrel), administré en concomitance avec de l’acide acétylsalicylique (AAS), est indiqué dans la prévention secondaire précoce et à long terme des événements athérothrombotiques chez les patients qui présentent un syndrome coronarien aigu (SCA) se manifestant par :
> • une angine de poitrine instable (AI) ou un infarctus du myocarde sans sus-décalage du segment ST (NSTEMI) pris en charge par une intervention coronarienne percutanée (ICP);

Source: [JAMP PRASUGREL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00057293.PDF), section 1 INDICATIONS (French product monograph); DIN 02502429; product monograph date 2020-07-16; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-prasugrel-1 -->

## Safety Considerations

- **Contraindications (not label text)**: liver failure, hypotensive disorder, blood coagulation disease, stroke disorder, cerebrovascular disorder, susceptibility to ischemic stroke, cerebral infarction, injury, thrombocytopenic purpura, intracranial hemorrhage, transient ischemic attack, vertebrobasilar insufficiency.
- **Drug Interactions**: 100 interactions were recorded. The 20 reviewed include:
  - **Major**: deferasirox, ibritumomab tiuxetan.
  - **Moderate**: acetylsalicylic acid (aspirin), morphine, opium, fenfluramine, dexfenfluramine, sibutramine.
  - **Minor**: several acid-suppressing drugs (proton pump inhibitors and H2 blockers, including omeprazole, pantoprazole, famotidine and ranitidine) and bupropion.

Package insert warnings were not available in the data compiled for this report. Please refer to the Health Canada package insert for full safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on the model score and a theoretical mechanism alone. There are no relevant clinical trials or publications, and the bleeding risk of a potent antiplatelet drug is a concern. By comparison, migraine (particularly in patients with patent foramen ovale) is a better-supported prasugrel prediction. It has a Phase 3 trial of PFO-directed therapy that mentions prasugrel and class-level retrospective and pilot data, and it is worth evaluating as a research question.

**To proceed, the following is needed:**
- Preclinical or clinical evidence that prasugrel or other P2Y12 inhibitors benefit pulmonary hypertension
- Detailed mechanism-of-action data
- Health Canada package insert warnings and contraindications
- A benefit-risk assessment, especially bleeding risk, in the pulmonary hypertension population

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-20 | "Detailed mechanism-of-action data was not available in the data compiled for this report, so this reasoning rests on the drug's known class" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt (revised 2026-11-20; earlier version kept in the record) | [DailyMed: Effient (prasugrel hydrochloride) prescribing information, Cosette Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=69ea2d58-5353-4222-b61f-cab976fa7e5e) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for JAMP PRASUGREL added as a quotation | Added a sourced section | [JAMP PRASUGREL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00057073.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for JAMP PRASUGREL added as a quotation | Added a sourced section | [JAMP PRASUGREL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00057293.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

