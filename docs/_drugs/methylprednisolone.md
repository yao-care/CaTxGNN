---
layout: default
title: Methylprednisolone
parent: Model Prediction Only (L5)
nav_order: 606
drugbank_id: DB00959
evidence_level: L5
indication_count: 8
last_modified_at: 2026-11-24
monitor_inn: "METHYLPREDNISOLONE"
predicted_indications: ["alopecia mucinosa", "telogen effluvium", "Quinquaud's folliculitis decalvans", "alopecia antibody deficiency", "hereditary hypotrichosis with recurrent skin vesicles", "alopecia-intellectual disability-hypergonadotropic hypogonadism syndrome", "atrichia with papular lesions", "alopecia universalis onychodystrophy vitiligo"]
description: "Methylprednisolone: predicted new indication Alopecia mucinosa (evidence level L5). In Canada: 14 DINs (14 marketed)"
---

# Methylprednisolone
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **8** 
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

## Methylprednisolone: Alopecia mucinosa
{: .text-alpha }

## One-Sentence Summary

Methylprednisolone is a systemic and injectable corticosteroid with an anti-inflammatory and immunosuppressive action, and it is marketed in Canada.
The TxGNN model predicts it may be effective for **alopecia mucinosa**, with a score of 0.9999.
**No clinical trials and no publications** directly support this prediction, so it rests on model output alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Alopecia mucinosa |
| TxGNN Prediction Score | 0.9999 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 14 of 14) |
| Number of DINs | 14 (marketed: 14) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for methylprednisolone: "Naturally occurring glucocorticoids (hydrocortisone and cortisone), which also have salt-retaining properties, are used as replacement therapy in adrenocortical deficiency states. Their synthetic analogs are primarily used for their potent anti-inflammatory effects in disorders of many organ systems." ([DailyMed: methylprednisolone prescribing information, American Health Packaging](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=97256c7e-5694-4148-926f-594b9d5c34f4), label version 2026-07-01; accessed 2026-11-19.) Based on general knowledge, methylprednisolone is a glucocorticoid, a class that suppresses inflammatory and immune activity. Mechanistically it may be applicable to inflammatory skin and hair-follicle conditions.

For alopecia mucinosa (also called follicular mucinosis), a plausible rationale is an anti-inflammatory effect on the inflammatory infiltrate around the hair follicle. The data compiled for this report do not test or confirm this idea.

The very high score appears to reflect the model's recognition that this condition resembles other hair-loss disorders. It is not backed by trial or literature evidence. The prediction should therefore be treated as a hypothesis to examine, not as an established benefit.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available.

---

## Canada Market Information

Methylprednisolone is listed in the Health Canada Drug Product Database (DPD); the table above shows the current status of each DIN.

<!-- review:begin ca-lic-20261106-methylprednisolone-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Methylprednisolone is currently marketed in Canada, and all recorded licences are valid single-ingredient products." Removed: it described the products as single-ingredient or combination products in a way that did not match the Health Canada DPD data (the Health Canada Drug Product Database as of 2026-11-06). Updated 2026-12-01: fixed licence counts and statuses were removed; the current state is shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261106-methylprednisolone-1 -->

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00030678 | SOLU-MEDROL | METHYLPREDNISOLONE (METHYLPREDNISOLONE SODIUM SUCCINATE) | Marketed |
| 00030759 | DEPO-MEDROL | METHYLPREDNISOLONE ACETATE | Marketed |
| 00030767 | DEPO-MEDROL | METHYLPREDNISOLONE ACETATE | Marketed |
| 00030988 | MEDROL | METHYLPREDNISOLONE | Marketed |
| 00036129 | MEDROL | METHYLPREDNISOLONE | Marketed |
| 00036137 | SOLU-MEDROL | METHYLPREDNISOLONE (METHYLPREDNISOLONE SODIUM SUCCINATE) | Marketed |
| 00260428 | DEPO-MEDROL WITH LIDOCAINE | LIDOCAINE HYDROCHLORIDE; METHYLPREDNISOLONE ACETATE | Marketed |
| 01934325 | DEPO-MEDROL | METHYLPREDNISOLONE ACETATE | Marketed |
| 01934333 | DEPO-MEDROL | METHYLPREDNISOLONE ACETATE | Marketed |
| 01934341 | DEPO-MEDROL | METHYLPREDNISOLONE ACETATE | Marketed |
| 02367947 | SOLU-MEDROL | METHYLPREDNISOLONE (METHYLPREDNISOLONE SODIUM SUCCINATE) | Marketed |
| 02367955 | SOLU-MEDROL | METHYLPREDNISOLONE (METHYLPREDNISOLONE SODIUM SUCCINATE) | Marketed |
| 02367963 | SOLU-MEDROL | METHYLPREDNISOLONE (METHYLPREDNISOLONE SODIUM SUCCINATE) | Marketed |
| 02367971 | SOLU-MEDROL | METHYLPREDNISOLONE (METHYLPREDNISOLONE SODIUM SUCCINATE) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-methylprednisolone-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for SOLU-MEDROL (DIN 00030678), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Intravenous administration of SOLU-MEDROL (methylprednisolone sodium succinate) is indicated in situations in which a rapid and intense hormonal effect is required.
> SOLU-MEDROL (methylprednisolone sodium succinate) is indicated for:
> • Hypersensitivity and dermatologic conditions
> - Status asthmaticus
> - Anaphylactic reactions
> - Drug reactions
> - Contact dermatitis
> - Urticaria

Source: [SOLU-MEDROL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080841.PDF), section 1 INDICATIONS; DIN 00030678; product monograph date 2025-06-19; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-methylprednisolone-1 -->

<!-- review:begin ca-lsmpcfr-20261225-methylprednisolone-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for SOLU-MEDROL (DIN 00030678), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> L’administration intraveineuse de SOLU-MEDROL (succinate sodique de méthylprednisolone) est indiquée dans les situations requérant un effet hormonal rapide et intense.
> SOLU-MEDROL (succinate sodique de méthylprednisolone) est indiqué pour :
>  États d’hypersensibilité et dermatoses
> - État de mal asthmatique
> - Réactions anaphylactiques
> - Réactions médicamenteuses
> - Eczéma de contact
> - Urticaire

Source: [SOLU-MEDROL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00081103.PDF), section 1 INDICATIONS (French product monograph); DIN 00030678; product monograph date 2025-06-19; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-methylprednisolone-1 -->

## Safety Considerations

**Drug Interactions**: Interaction screening returned 100 recorded interactions. The two classified as Major are:
- Bupropion
- Clarithromycin

Many Moderate interactions were also recorded, notably with antidiabetic agents (for example metformin, pioglitazone, acarbose, alogliptin, canagliflozin, dapagliflozin, empagliflozin, dulaglutide, saxagliptin and chlorpropamide). Other Moderate interactions include amphotericin B, aprepitant, acetylsalicylic acid and bisacodyl. Zinc sulfate is classified as Minor.

Please refer to the package insert for warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is very high, but no clinical trials or publications address alopecia mucinosa. The evidence level is therefore L5, model prediction only.

**To proceed, the following is needed:**
- Published clinical studies or case series on corticosteroid use in alopecia mucinosa
- Mechanism of action data for methylprednisolone
- Package insert warnings and contraindications to complete the safety review
- Assessment of which route of administration would suit the condition (for example systemic, intralesional or topical) against the marketed products
- A review of the drug interactions and long-term systemic steroid risks for the likely patient population

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | Removed: "single-ingredient" | Corrected (revised 2026-12-01; earlier version kept in the record) | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: methylprednisolone prescribing information, American Health Packaging](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=97256c7e-5694-4148-926f-594b9d5c34f4) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for SOLU-MEDROL added as a quotation | Added a sourced section | [SOLU-MEDROL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080841.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for SOLU-MEDROL added as a quotation | Added a sourced section | [SOLU-MEDROL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00081103.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

