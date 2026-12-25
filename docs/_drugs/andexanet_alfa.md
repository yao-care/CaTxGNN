---
layout: default
title: Andexanet Alfa
parent: Model Prediction Only (L5)
nav_order: 61
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
description: "Andexanet Alfa: predicted new indication Glanzmann thrombasthenia (evidence level L5). Approved use: Not available in the compiled data"
monitor_inn: "ANDEXANET ALFA"
predicted_indications: ["Glanzmann thrombasthenia", "primary release disorder of platelets", "pseudo-von Willebrand disease", "hemophilia"]
---

# Andexanet Alfa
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

## Andexanet Alfa: From DOAC-Associated Bleeding Reversal to Glanzmann Thrombasthenia
{: .text-alpha }

## One-Sentence Summary

Andexanet alfa is a recombinant factor Xa (FXa) decoy protein. Its approved indication text is not available in the data compiled for this report, but it is known to be used to reverse FXa-inhibitor anticoagulation.
The TxGNN model predicts it may be effective for **Glanzmann thrombasthenia** with a very high score, but there are **0 clinical trials** and **0 publications** supporting this specific indication. The evidence rests on model prediction alone.

<!-- review:begin ca-lic-20261105-andexanet_alfa-1 -->

> **Review correction (2026-11-05)**: Originally stated: "Andexanet alfa is a recombinant factor Xa (FXa) decoy protein marketed in Canada as ONDEXXYA. Its approved indication text is not available in the data compiled for this report, but it is known to be used to reverse FXa-inhibitor anticoagulation. The TxGNN model predicts it may be effective for **Glanzmann thrombasthenia** with a very high score, but there are **0 clinical trials** and **0 publications** supporting this specific indication." Removed: its description of the Canadian products did not match the Health Canada DPD data (the Health Canada Drug Product Database as of 2026-11-05). The Quick Overview and the table under Canada Market Information show the current number and status of DINs. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261105-andexanet_alfa-1 -->

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not available in the compiled data (the Canadian license has no indication text) |
| Predicted New Indication | Glanzmann thrombasthenia |
| TxGNN Prediction Score | 0.9977 |
| Evidence Level | L5 |
| Canada Market Status | Not marketed (licenses canceled: 1 of 1) |
| Number of DINs | 1 (marketed: 0) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for andexanet alfa: "Coagulation factor Xa (recombinant), inactivated-zhzo exerts its procoagulant effect by binding and sequestering the FXa inhibitors, rivaroxaban and apixaban. Another observed procoagulant effect of the ANDEXXA protein is its ability to bind to, and inhibit the activity of, Tissue Factor Pathway Inhibitor (TFPI)." ([DailyMed: Andexxa (andexanet alfa) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2d9d90a6-63e6-46ef-96ff-dd6519ae7b6c), label version 2025-05-23; accessed 2026-11-19.) From known pharmacology, andexanet alfa is a catalytically inactive recombinant FXa decoy. It binds and sequesters direct FXa inhibitors (and the antithrombin-heparin complex), restoring normal FXa activity.

Glanzmann thrombasthenia is an inherited platelet disorder caused by deficiency or dysfunction of integrin αIIbβ3 (GPIIb/IIIa), which impairs platelet aggregation. Andexanet alfa acts on the coagulation cascade, not on platelet aggregation, so **no plausible mechanistic link** was identified. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

The other predicted indications show the same pattern:

- **Primary release disorder of platelets** (score 0.9976): this involves defective platelet granule secretion or signalling, which andexanet alfa does not correct. There are no trials or literature.
- **Pseudo-von Willebrand disease** (score 0.9965): this is a gain-of-function defect in platelet GPIb-α, and andexanet alfa has no known effect on the VWF–GPIb axis. There are no trials or literature.
- **Hemophilia** (score 0.9910): this is a deficiency of factor VIII or IX. Andexanet alfa does not replace the missing factors. The retrieved publications concern DOAC reversal or laboratory interference, not hemophilia treatment (see Literature Evidence).

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

No literature was found for Glanzmann thrombasthenia. The only literature retrieved was for the fourth-ranked prediction, hemophilia. These publications concern andexanet alfa in DOAC reversal or DOAC laboratory interference, **not** treatment of hemophilia, so the keyword match is incidental.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [38620086](https://pubmed.ncbi.nlm.nih.gov/38620086/) | 2024 | Cohort (ANNEXA-4 subanalysis) | Circulation | Efficacy and safety of andexanet alfa in acute gastrointestinal bleeding on FXa inhibitors |
| [31962376](https://pubmed.ncbi.nlm.nih.gov/31962376/) | 2020 | Laboratory comparison | Haemophilia | Andexanet alfa or DOAC Stop used to neutralize rivaroxaban interference in FVIII/FIX assays |
| [33742436](https://pubmed.ncbi.nlm.nih.gov/33742436/) | 2021 | Guideline | Thromb Haemost | ICSH recommendations for laboratory measurement of DOACs, including the reversal agent |
| [42033142](https://pubmed.ncbi.nlm.nih.gov/42033142/) | 2026 | Position statement | Br J Haematol | British Society for Haematology position on andexanet alfa use |
| [36819179](https://pubmed.ncbi.nlm.nih.gov/36819179/) | 2023 | Review | EJHaem | Review of UK hospital protocols for andexanet alfa |
| [30309890](https://pubmed.ncbi.nlm.nih.gov/30309890/) | 2018 | Review | Blood | Reversal of anti-FXa agents and unmet needs in trauma patients |
| [31298165](https://pubmed.ncbi.nlm.nih.gov/31298165/) | 2019 | Review | Curr Pharm Des | New hemostatic agents and perioperative anaesthetic considerations |
| [26519420](https://pubmed.ncbi.nlm.nih.gov/26519420/) | 2016 | Review | Drug Saf | NOAC reversal strategies: development status and future perspectives |
| [27254626](https://pubmed.ncbi.nlm.nih.gov/27254626/) | 2016 | Review | Dtsch Med Wochenschr | Coagulation disorders in intensive care, including NOAC antidotes |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02538539 | ONDEXXYA | ANDEXANET ALFA | Cancelled post market |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-andexanet_alfa-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for ONDEXXYA (DIN 02538539), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> ONDEXXYA (andexanet alfa) is indicated for:
> • adult patients treated with FXa inhibitors (rivaroxaban or apixaban) when rapid reversal of anticoagulation is needed due to life-threatening or uncontrolled bleeding.

Source: [ONDEXXYA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00071399.PDF), section 1 INDICATIONS; DIN 02538539; product monograph date 2023-06-16; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-andexanet_alfa-1 -->

<!-- review:begin ca-lsmpcfr-20261225-andexanet_alfa-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for ONDEXXYA (DIN 02538539), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> ONDEXXYA (andexanet alfa) est indiqué chez :
>  les patients adultes traités par des inhibiteurs du FXa (rivaroxaban ou apixaban) lorsque la neutralisation rapide de l’anticoagulation est nécessaire en raison d’une hémorragie non maîtrisée ou mettant la vie en danger.

Source: [ONDEXXYA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00071601.PDF), section 1 INDICATIONS (French product monograph); DIN 02538539; product monograph date 2023-06-16; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-andexanet_alfa-1 -->

## Safety Considerations

Please refer to the package insert for safety information. No drug interaction records were found in the compiled data.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction for Glanzmann thrombasthenia is supported only by a score from the TxGNN model (deep learning), which may reflect similarities the model learned between related diseases, not biological evidence. There are no clinical trials and no relevant literature, and the drug's mechanism (neutralizing FXa inhibitors) does not address the platelet aggregation defect. The same applies to the other three predicted indications.

**To proceed, the following is needed:**
- The Health Canada package insert (approved indication, warnings, and contraindications), which is required before any safety screening
- Mechanism-of-action data from DrugBank to complete the mechanistic analysis
- Preclinical or mechanistic evidence showing a biological link between FXa-decoy activity and platelet function in Glanzmann thrombasthenia
- Consideration of whether the predicted indications are better treated as model artefacts than as repurposing candidates

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "marketed in Canada as ONDEXXYA" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-11-19 | "Detailed mechanism-of-action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Andexxa (andexanet alfa) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2d9d90a6-63e6-46ef-96ff-dd6519ae7b6c) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for ONDEXXYA added as a quotation | Added a sourced section | [ONDEXXYA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00071399.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for ONDEXXYA added as a quotation | Added a sourced section | [ONDEXXYA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00071601.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

