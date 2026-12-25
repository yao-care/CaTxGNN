---
layout: default
title: Dalteparin
parent: Model Prediction Only (L5)
nav_order: 244
drugbank_id: DB06779
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
description: "Dalteparin: predicted new indication Thrombophilia due to protein C deficiency, autosomal recessive (evidence level L5). Approved use: Pulmonary embolism, disseminated intravascular coagulation…"
monitor_inn: "Dalteparin"
predicted_indications: ["thrombophilia due to protein C deficiency, autosomal recessive", "primary release disorder of platelets", "pseudo-von Willebrand disease", "atypical hemolytic-uremic syndrome with thrombomodulin anomaly", "neuropathy, painful"]
---

# Dalteparin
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

## Dalteparin: Thrombophilia due to Protein C Deficiency, Autosomal Recessive
{: .text-alpha }

## One-Sentence Summary

Dalteparin is a low-molecular-weight heparin, originally used for conditions such as pulmonary embolism, disseminated intravascular coagulation and purpura fulminans.
The TxGNN model predicts it may be useful for **thrombophilia due to protein C deficiency, autosomal recessive**,
but there are currently **0 clinical trials** and **0 publications** supporting this specific indication, so the prediction rests on the model score and mechanistic reasoning alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Pulmonary embolism, disseminated intravascular coagulation, purpura fulminans (the Canadian licence records contain no approved indication text) |
| Predicted New Indication | Thrombophilia due to protein C deficiency, autosomal recessive |
| TxGNN Prediction Score | 0.9988 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 10 of 10) |
| Number of DINs | 10 (marketed: 10) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for dalteparin: "Dalteparin is a low molecular weight heparin with antithrombotic properties. It acts by enhancing the inhibition of Factor Xa and thrombin by antithrombin. In humans, dalteparin potentiates preferentially the inhibition of coagulation Factor Xa, while only slightly affecting the activated partial thromboplastin time (APTT)." ([DailyMed: Fragmin (dalteparin sodium) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=23527b8b-9b28-4e6d-9751-33b143975ac7), label version 2025-09-30; accessed 2026-11-19.) Based on known pharmacology, dalteparin is a low-molecular-weight heparin that enhances antithrombin activity and inhibits factor Xa. This reduces clot formation.

Severe congenital protein C deficiency leaves the body without a key natural anticoagulant brake, creating a strongly clot-prone state. Purpura fulminans, one of dalteparin's original indications, is closely tied to severe protein C deficiency. Anticoagulation is therefore biologically plausible for this condition.

However, this link rests on the TxGNN prediction and mechanistic reasoning only. The data compiled for this report do not describe standard management of severe congenital protein C deficiency (such as protein C replacement), so dalteparin's role relative to established care cannot be judged.

---

## Clinical Trial Evidence

Currently no related clinical trials registered for this indication.

Note: one trial was linked to a lower-ranked prediction (painful neuropathy), [NCT00445328](https://clinicaltrials.gov/study/NCT00445328). It is a terminated Phase 4 comparison of dalteparin versus unfractionated heparin for VTE prevention (n=84) and is not relevant to protein C deficiency.

---

## Literature Evidence

Currently no related literature available.

---

## Canada Market Information

The DINs in the table below are single-ingredient FRAGMIN products; the table shows the current status of each in the DPD. The records do not include dosage form or approved indication text.

<!-- review:begin ca-lic-20261201s-dalteparin-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Dalteparin is marketed in Canada as FRAGMIN under 10 valid single-ingredient licences." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-dalteparin-1 -->

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02132621 | FRAGMIN | DALTEPARIN SODIUM | Marketed |
| 02132648 | FRAGMIN | DALTEPARIN SODIUM | Marketed |
| 02231171 | FRAGMIN | DALTEPARIN SODIUM | Marketed |
| 02352648 | FRAGMIN | DALTEPARIN SODIUM | Marketed |
| 02352656 | FRAGMIN | DALTEPARIN SODIUM | Marketed |
| 02352664 | FRAGMIN | DALTEPARIN SODIUM | Marketed |
| 02352672 | FRAGMIN | DALTEPARIN SODIUM | Marketed |
| 02352680 | FRAGMIN | DALTEPARIN SODIUM | Marketed |
| 02430789 | FRAGMIN | DALTEPARIN SODIUM | Marketed |
| 02494582 | FRAGMIN | DALTEPARIN SODIUM | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-dalteparin-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for FRAGMIN (DIN 02132621), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Fragmin (dalteparin sodium injection) is indicated for:
> • Thromboprophylaxis in conjunction with surgery
> • Treatment of acute deep venous thrombosis
> • Unstable coronary artery disease (UCAD), i.e., unstable angina and non-Q-wave myocardial infarction
> • Prevention of clotting in the extracorporeal system during hemodialysis and hemofiltration in connection with acute renal failure or chronic renal insufficiency
> • Extended treatment of symptomatic venous thromboembolism (VTE) to prevent recurrence of venous thromboembolism in patients with cancer
> • Reduction of deep vein thrombosis (DVT) in hospitalized patients with severely restricted mobility during acute illness. Decreased mortality due to thromboembolic events and complications has not been demonstrated.

Source: [FRAGMIN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00083068.PDF), section 1 INDICATIONS; DIN 02132621; product monograph date 2025-12-22; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-dalteparin-1 -->

<!-- review:begin ca-lsmpcfr-20261225-dalteparin-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for FRAGMIN (DIN 02132621), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Fragmin (daltéparine sodique injectable) est indiqué pour :
>  la thromboprophylaxie dans le cadre d’une intervention chirurgicale;

Source: [FRAGMIN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00083272.PDF), section 1 INDICATIONS (French product monograph); DIN 02132621; product monograph date 2025-12-22; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-dalteparin-1 -->

## Safety Considerations

**Contraindication signals from the knowledge graph (not label text):**
These come from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. They should be verified against the product monograph. They include:
- Bleeding and coagulation disorders: hemophilia, blood coagulation disease, thrombocytopenia (including heparin-induced), Glanzmann thrombasthenia, qualitative platelet defect, antithrombin III deficiency
- Haemorrhage risk: intracranial and intracerebral haemorrhage, placental abruption, active peptic ulcer disease, ulcerative colitis and inflammatory bowel disease
- Other: liver failure, biliary tract disease, obstructive jaundice, osteoporosis, infective endocarditis, and retinal diseases (diabetic and hypertensive retinopathy, retinitis)

**Drug Interactions:**
The interaction query returned 100 interactions. The first 20 shown include:
- **Major:** acetylsalicylic acid, ibuprofen, ketorolac, fondaparinux, abciximab, acalabrutinib, deferasirox, trastuzumab emtansine, ibritumomab tiuxetan, tositumomab (including I-131)
- **Moderate:** fluvoxamine, fosinopril, sugammadex, fenfluramine, dexfenfluramine, sibutramine, iodide I-123 and I-131, ketorolac (ophthalmic)

Most of the major interactions involve additive bleeding risk with antiplatelet, NSAID or other anticoagulant drugs.

For other predicted indications, anticoagulation could worsen bleeding in platelet-function disorders (primary release disorder of platelets, pseudo-von Willebrand disease). It also requires caution in atypical haemolytic-uremic syndrome because of platelet consumption and renal impairment, which affects LMWH clearance.

Please also refer to the package insert for full warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a high model score (0.9988) and a plausible mechanism, but there are no trials or publications for this indication (L5). Package insert safety data and the mechanism of action are missing, so the safety review cannot proceed. Treat this as a research question rather than an actionable candidate.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap)
- Detailed mechanism of action data
- A literature review of anticoagulant and LMWH use in severe congenital protein C deficiency and purpura fulminans, compared against protein C concentrate and other standard care
- Safety planning for bleeding risk, renal function and platelet monitoring, and interaction management with antiplatelet drugs and NSAIDs

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Fragmin (dalteparin sodium) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=23527b8b-9b28-4e6d-9751-33b143975ac7) |
| 2026-12-01 | „Dalteparin is marketed in Canada as FRAGMIN under 10 valid single-ingredient licences.“ → „The DINs in the table below are single-ingredient FRAGMIN products; the table shows the c…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for FRAGMIN added as a quotation | Added a sourced section | [FRAGMIN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00083068.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for FRAGMIN added as a quotation | Added a sourced section | [FRAGMIN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00083272.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

