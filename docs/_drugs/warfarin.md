---
layout: default
title: Warfarin
parent: Model Prediction Only (L5)
nav_order: 985
drugbank_id: DB00682
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
description: "Warfarin: predicted new indication Heparin cofactor 2 deficiency (evidence level L5). Approved use: Pulmonary embolism, thrombotic disease, intracranial embolism"
monitor_inn: "Warfarin"
predicted_indications: ["heparin cofactor 2 deficiency", "factor 5 excess with spontaneous thrombosis", "antithrombin deficiency type 2", "thrombophilia", "rheumatoid arthritis", "breast fibrocystic disease", "benign mammary dysplasia"]
---

# Warfarin
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **7** 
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

## Warfarin: From Thrombotic Disease to Heparin Cofactor 2 Deficiency
{: .text-alpha }

## One-Sentence Summary

Warfarin is an oral anticoagulant originally used to treat and prevent thrombotic disease, including pulmonary embolism and intracranial embolism.
The TxGNN model predicts it may be useful for **heparin cofactor 2 deficiency**, but support is thin: **no clinical trials** and only **3 case reports** (1990-2001) are currently available for this specific condition.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Pulmonary embolism, thrombotic disease, intracranial embolism (the Canadian licence records contain no indication text) |
| Predicted New Indication | Heparin cofactor 2 deficiency |
| TxGNN Prediction Score | 0.9987 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 16 of 16) |
| Number of DINs | 16 (marketed: 16) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for warfarin: "Warfarin acts by inhibiting the synthesis of vitamin K-dependent clotting factors, which include Factors II, VII, IX, and X, and the anticoagulant proteins C and S. Vitamin K is an essential cofactor for the post ribosomal synthesis of the vitamin K-dependent clotting factors. Vitamin K promotes the biosynthesis of γ-carboxyglutamic acid residues in the proteins that are essential for biological activity." ([DailyMed: Jantoven (warfarin sodium) prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=19a69a72-ac5d-45d5-a94d-a5aaecbe4730), label version 2026-10-28; accessed 2026-11-19.) Based on known pharmacology, warfarin is a vitamin K antagonist. It reduces the production of vitamin K-dependent clotting factors II, VII, IX and X, and its efficacy in thrombotic disease is well established.

Heparin cofactor II deficiency is an inherited condition that predisposes people to blood clots. Because warfarin works as a long-term antithrombotic, it is a plausible option for this kind of inherited thrombophilia. However, this is an extension of warfarin's existing thrombosis use, not an independent repurposing signal.

The other predictions in the list follow a similar pattern. Factor V excess, antithrombin deficiency type 2 and general thrombophilia are all clot-promoting states where anticoagulation makes biological sense. By contrast, rheumatoid arthritis, breast fibrocystic disease and benign mammary dysplasia have no plausible therapeutic link to warfarin. Their high scores appear to reflect co-prescription and drug-interaction associations rather than benefit.

---

## Clinical Trial Evidence

Currently no related clinical trials registered for heparin cofactor 2 deficiency.

For the broader thrombophilia prediction (rank 4), one Phase 3 trial exists:

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00895505](https://clinicaltrials.gov/study/NCT00895505) | Phase 3 | Unknown | 300 | D-dimer-guided strategy to decide how long to extend anticoagulation after an unprovoked deep vein thrombosis. Warfarin is part of the strategy, not the isolated test intervention. |

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [2214444](https://pubmed.ncbi.nlm.nih.gov/2214444/) | 1990 | Case report | Kyobu Geka | Right ventricular thrombus in a 14-year-old girl with familial heparin cofactor II deficiency |
| [2033902](https://pubmed.ncbi.nlm.nih.gov/2033902/) | 1991 | Case report | Nihon Kyobu Shikkan Gakkai Zasshi | Woman with congenital antithrombin deficiency, repeated thrombosis and pulmonary infarction, treated with warfarin for 7 years, then switched to low-dose heparin |
| [11570053](https://pubmed.ncbi.nlm.nih.gov/11570053/) | 2001 | Case report (family) | Journal of UOEH | Family with multiple thromboses from infancy; a child developed repeat deep vein thrombosis despite warfarin |

None of these provides controlled efficacy data. The first two are listed under heparin cofactor II deficiency, but the second concerns antithrombin deficiency and the third a thrombophilia in which known causes were excluded. They support the clinical context only loosely.

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02242680 | TARO-WARFARIN | WARFARIN SODIUM | Marketed |
| 02242681 | TARO-WARFARIN | WARFARIN SODIUM | Marketed |
| 02242682 | TARO-WARFARIN | WARFARIN SODIUM | Marketed |
| 02242683 | TARO-WARFARIN | WARFARIN SODIUM | Marketed |
| 02242684 | TARO-WARFARIN | WARFARIN SODIUM | Marketed |
| 02242685 | TARO-WARFARIN | WARFARIN SODIUM | Marketed |
| 02242686 | TARO-WARFARIN | WARFARIN SODIUM | Marketed |
| 02242687 | TARO-WARFARIN | WARFARIN SODIUM | Marketed |
| 02242697 | TARO-WARFARIN | WARFARIN SODIUM | Marketed |
| 02242924 | APO-WARFARIN | WARFARIN SODIUM | Marketed |
| 02242925 | APO-WARFARIN | WARFARIN SODIUM | Marketed |
| 02242926 | APO-WARFARIN | WARFARIN SODIUM | Marketed |
| 02242927 | APO-WARFARIN | WARFARIN SODIUM | Marketed |
| 02242928 | APO-WARFARIN | WARFARIN SODIUM | Marketed |
| 02242929 | APO-WARFARIN | WARFARIN SODIUM | Marketed |
| 02245618 | APO-WARFARIN | WARFARIN SODIUM | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The DINs in the table above are single-ingredient APO-WARFARIN and TARO-WARFARIN products; the table shows the current status of each in the DPD.

<!-- review:begin ca-lic-20261201s-warfarin-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Sixteen valid single-ingredient licences are held in total (APO-WARFARIN and TARO-WARFARIN products). No cancelled licences were found." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-warfarin-1 -->

---

<!-- review:begin ca-lsmpc-20261225-warfarin-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for TARO-WARFARIN (DIN 02242680), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> TARO-WARFARIN (warfarin sodium) tablets are indicated for:
> • Prophylaxis and/or treatment of venous thrombosis and its extension,
> • Pulmonary embolism,
> • Atrial fibrillation with embolization, and
> • As an adjunct in the prophylaxis of systemic embolism after myocardial infarction, including stroke and reinfarction.

Source: [TARO-WARFARIN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084195.PDF), section 1 INDICATIONS; DIN 02242680; product monograph date 2026-04-08; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-warfarin-1 -->

<!-- review:begin ca-lsmpcfr-20261225-warfarin-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for TARO-WARFARIN (DIN 02242680), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> TARO-WARFARIN (warfarine sodique) en comprimés est indiqué pour la prophylaxie et/ou le traitement :
> • de la thrombose veineuse et de sa dissémination,
> • de l’embolie pulmonaire,
> • de la fibrillation auriculaire accompagnée d’embolie, et
> • comme adjuvant dans la prévention de l’embolie généralisée à la suite d’un infarctus du myocarde, dont l’accident vasculaire cérébral et la récidive d’infarctus.

Source: [TARO-WARFARIN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084646.PDF), section 1 INDICATIONS (French product monograph); DIN 02242680; product monograph date 2026-04-08; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-warfarin-1 -->

## Safety Considerations

**Contraindications from the knowledge graph (not label text):** conditions linked to warfarin as contraindications include liver failure and liver disease, hypertension, congestive heart failure, blood coagulation disease, impaired renal function, nephrotic syndrome, cholestasis, hypothyroidism, anemia, hyperlipidemia, psychotic and other mental disorders, substance abuse or dependence, and chronic diarrheal disease. These should be checked against the official labelling.

**Drug Interactions:** 100 interactions were found in total. Notable ones include:
- **Major:** acetylsalicylic acid (aspirin), metronidazole
- **Moderate:** corticosteroids (hydrocortisone, dexamethasone, betamethasone, budesonide, triamcinolone), proton pump inhibitors and H2 blockers (rabeprazole, ranitidine), doxycycline, amoxicillin, metformin, bupropion, aprepitant, mesalazine, balsalazide, chenodeoxycholic acid

**Other considerations from the literature:**
- Warfarin-induced skin necrosis is a rare complication (0.01-0.1%) and is a particular concern in protein C or S deficiency.
- Danazol and leflunomide are reported to increase warfarin's effect, raising bleeding risk or requiring dose reduction.

Product warnings and contraindications from the Canadian package inserts were not available. Please refer to the package insert for full safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
For heparin cofactor 2 deficiency, evidence is limited to three old case reports, with no trials and no controlled efficacy data. The TxGNN score is high (0.9987), but it largely reflects the closeness of this condition to warfarin's existing thrombosis indications. The rheumatoid arthritis and breast-related predictions look like artifacts of drug interactions and should not be pursued.

**To proceed, the following is needed:**
- Canadian package insert warnings and contraindications (currently a blocking gap for safety screening)
- Mechanism of action data from DrugBank
- Controlled or registry data on warfarin in inherited thrombophilias such as heparin cofactor II deficiency
- Comparison against current standard anticoagulant options, including direct oral anticoagulants
- A monitoring plan covering INR, bleeding risk and key drug interactions
- Indication text for the Canadian licences, to confirm the approved scope

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Jantoven (warfarin sodium) prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=19a69a72-ac5d-45d5-a94d-a5aaecbe4730) |
| 2026-12-01 | „Sixteen valid single-ingredient licences are held in total (APO-WARFARIN and TARO-WARFARI…“ → „The DINs in the table above are single-ingredient APO-WARFARIN and TARO-WARFARIN products…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for TARO-WARFARIN added as a quotation | Added a sourced section | [TARO-WARFARIN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084195.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for TARO-WARFARIN added as a quotation | Added a sourced section | [TARO-WARFARIN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084646.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

