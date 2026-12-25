---
layout: default
title: Belimumab
parent: Model Prediction Only (L5)
nav_order: 97
evidence_level: L5
indication_count: 6
monitor_inn: "BELIMUMAB"
predicted_indications: ["primary release disorder of platelets", "pseudo-von Willebrand disease", "Glanzmann thrombasthenia", "fetal and neonatal alloimmune thrombocytopenia", "severe nonproliferative diabetic retinopathy", "autosomal dominant macrothrombocytopenia"]
last_modified_at: 2026-11-24
description: "Belimumab: predicted new indication primary release disorder of platelets (evidence level L5). In Canada: 3 DINs (3 marketed)"
---

# Belimumab
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **6** 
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

## Belimumab: BLyS (BAFF)-neutralizing monoclonal antibody → primary release disorder of platelets
{: .text-alpha }

## One-Sentence Summary

Belimumab is a monoclonal antibody that neutralizes BLyS (BAFF), a B-cell survival factor, and is marketed in Canada under the brand name BENLYSTA.
The TxGNN model predicts it may be effective for **primary release disorder of platelets**, but **no clinical trials and no publications** currently support this prediction.
The prediction rests on the model score alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | primary release disorder of platelets |
| TxGNN Prediction Score | 0.9996 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 3 of 3) |
| Number of DINs | 3 (marketed: 3) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Belimumab neutralizes soluble BLyS (BAFF). This reduces B-cell survival and autoantibody production. This description relies on the drug's known class. According to the Mechanism of Action section of the US FDA-approved prescribing information for belimumab: "BENLYSTA is a BLyS-specific inhibitor that blocks the binding of soluble BLyS, a B-cell survival factor, to its receptors on B cells. BENLYSTA does not bind B cells directly, but by binding BLyS, BENLYSTA inhibits the survival of B cells, including autoreactive B cells, and reduces the differentiation of B cells into immunoglobulin-producing plasma cells." ([DailyMed: Benlysta (belimumab) prescribing information, GlaxoSmithKline LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2fa3c528-1777-4628-8a55-a69dae2381a3), label version 2026-10-30; accessed 2026-11-19.)

Primary platelet release disorders are typically inherited, qualitative platelet function defects, involving granule secretion or signaling abnormalities. They are not primarily driven by B cells or autoantibodies. No plausible mechanistic link between BAFF inhibition and this condition was identified. The very high score (0.9996) is a model output only, and no trial or publication supports it. The prediction should be treated as a hypothesis, not as a finding.

Other predictions in the data are also unsupported by evidence. Fetal and neonatal alloimmune thrombocytopenia has the most conceptual plausibility, because it is antibody-mediated. Even so, it remains hypothetical, and pregnancy safety is a major concern.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02370050 | BENLYSTA | BELIMUMAB | Marketed |
| 02370069 | BENLYSTA | BELIMUMAB | Marketed |
| 02470489 | BENLYSTA | BELIMUMAB | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The DINs in the table above are single-ingredient products; the table shows the current status of each in the DPD.

<!-- review:begin ca-lic-20261201s-belimumab-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All three licences are valid single-ingredient products." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-belimumab-1 -->

<!-- review:begin ca-lsmpc-20261225-belimumab-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for BENLYSTA (DIN 02370050), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> BENLYSTA is indicated in addition to standard therapy for:
> • reducing disease activity in adult and pediatric patients aged 5 years and older with active, autoantibody-positive, systemic lupus erythematosus (SLE).
> • treatment of active lupus nephritis in adult and pediatric patients aged 5 years and older.

Source: [BENLYSTA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00083088.PDF), section 1 INDICATIONS; DIN 02370050; product monograph date 2025-12-23; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-belimumab-1 -->

<!-- review:begin ca-lsmpcfr-20261225-belimumab-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for BENLYSTA (DIN 02370050), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> BENLYSTA est indiqué en appoint au traitement standard :
>  pour réduire l’activité pathologique chez les patients adultes et les enfants âgés de 5 ans et plus atteints de lupus érythémateux disséminé (LED) évolutif avec expression d’autoanticorps;

Source: [BENLYSTA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00083254.PDF), section 1 INDICATIONS (French product monograph); DIN 02370050; product monograph date 2025-12-23; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-belimumab-1 -->

## Safety Considerations

- **Drug Interactions**: 69 interactions were found in total. The list reviewed here includes the following main ones:
  - **Major**: adalimumab, baricitinib, certolizumab pegol, and live BCG vaccine (Bacillus Calmette-Guérin, Tice strain). Combining belimumab with other immunosuppressive or biologic agents, or with live vaccines, may raise the risk of infection.
  - **Moderate**: roflumilast, azathioprine, anakinra, canakinumab, alemtuzumab, alefacept, and several vaccines or live antigens, including anthrax, tetanus toxoid, and cholera vaccines.
  - **Minor**: zinc salts (acetate, gluconate, sulfate, chloride).

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a high model score but no clinical trials or publications, and no plausible mechanistic link between BAFF inhibition and inherited platelet function defects. The evidence level is L5.

**To proceed, the following is needed:**
- Any preclinical or clinical study that directly addresses primary release disorder of platelets
- Detailed mechanism-of-action data
- Package insert warnings and contraindications from Health Canada
- A mechanistic rationale showing how B-cell or BAFF modulation could affect platelet secretion defects

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-20 | "Detailed mechanism-of-action data was not available in the data compiled for this report, so this description relies on the drug's known class" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt (revised 2026-11-20; earlier version kept in the record) | [DailyMed: Benlysta (belimumab) prescribing information, GlaxoSmithKline LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2fa3c528-1777-4628-8a55-a69dae2381a3) |
| 2026-12-01 | „All three licences are valid single-ingredient products.“ → „The DINs in the table above are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for BENLYSTA added as a quotation | Added a sourced section | [BENLYSTA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00083088.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for BENLYSTA added as a quotation | Added a sourced section | [BENLYSTA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00083254.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

