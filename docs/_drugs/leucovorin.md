---
layout: default
title: Leucovorin
parent: Model Prediction Only (L5)
nav_order: 539
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Leucovorin: predicted new indication Primary hyperoxaluria (evidence level L5). Approved use: Megaloblastic anemia"
monitor_inn: "LEUCOVORIN"
predicted_indications: ["primary hyperoxaluria", "congenital intrinsic factor deficiency"]
---

# Leucovorin
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **2** 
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

## Leucovorin: From Megaloblastic Anemia to Primary Hyperoxaluria
{: .text-alpha }

## One-Sentence Summary

Leucovorin (folinic acid) is a reduced form of folate, originally used to treat megaloblastic anemia.
The TxGNN model predicts it may be effective for **primary hyperoxaluria**,
but currently there are **0 clinical trials** and **0 publications** supporting this direction, so it is a model prediction only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Megaloblastic anemia |
| Predicted New Indication | Primary hyperoxaluria |
| TxGNN Prediction Score | 0.9941 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 9 of 9) |
| Number of DINs | 9 (marketed: 9) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for leucovorin: "High-Dose Methotrexate Therapy Leucovorin is a mixture of the diastereoisomers of the 5-formyl derivative of tetrahydrofolic acid (THF). The biologically active compound of the mixture is the (-)- l isomer, known as Citrovorum factor or (-)-folinic acid." ([DailyMed: Vykoura (leucovorin calcium) prescribing information, Avyxa Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d122b875-435e-4e00-b945-7a0546df95c2), label version 2026-03-12; accessed 2026-11-19.) Based on known information, leucovorin is a reduced folate that bypasses dihydrofolate reductase and supports one-carbon metabolism, purine and thymidine synthesis, and homocysteine remethylation. Its efficacy in megaloblastic anemia is established.

Primary hyperoxaluria, however, arises from inherited defects in glyoxylate metabolism (AGXT, GRHPR, HOGA1) that cause oxalate overproduction. Folate-dependent pathways are not known to be central to this process, so **no direct mechanistic link is established**. A speculative connection might involve folate or B-vitamin cofactor roles in glyoxylate or one-carbon metabolism, or hyperhomocysteinemia associated with oxalate-related kidney impairment, but no supporting data is available.

The high TxGNN score (0.9941) is a model-derived prediction and is not corroborated by any trial or publication in the compiled data.

**A second prediction worth noting:** the model also ranks **congenital intrinsic factor deficiency** (score 0.9934, also L5, Hold). There is a plausible rationale: this condition impairs vitamin B12 absorption and causes secondary functional folate deficiency, which presents as megaloblastic anemia, and leucovorin can bypass that folate block. However, it does not correct the underlying B12 deficiency and may mask the anemia while neurological damage progresses. Parenteral vitamin B12 remains the necessary standard therapy, so leucovorin would at most be an adjunct. The high score is likely driven by overlap with the approved megaloblastic anemia indication.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02087316 | LEUCOVORIN CALCIUM INJECTION | LEUCOVORIN (LEUCOVORIN CALCIUM) | Marketed |
| 02170493 | LEDERLE LEUCOVORIN | LEUCOVORIN (LEUCOVORIN CALCIUM) | Marketed |
| 02182998 | LEUCOVORIN CALCIUM INJECTION USP | LEUCOVORIN (LEUCOVORIN CALCIUM) | Marketed |
| 02183005 | LEUCOVORIN CALCIUM INJECTION USP | LEUCOVORIN (LEUCOVORIN CALCIUM) | Marketed |
| 02480042 | LEUCOVORIN CALCIUM INJECTION | LEUCOVORIN (LEUCOVORIN CALCIUM) | Marketed |
| 02493357 | RIVA LEUCOVORIN | LEUCOVORIN (LEUCOVORIN CALCIUM) | Marketed |
| 02496828 | MINT-LEUCOVORIN | LEUCOVORIN (LEUCOVORIN CALCIUM) | Marketed |
| 02496925 | LEUCOVORIN CALCIUM INJECTION | LEUCOVORIN (LEUCOVORIN CALCIUM) | Marketed |
| 02548208 | JAMP LEUCOVORIN | LEUCOVORIN (LEUCOVORIN CALCIUM) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The DINs in the table above are single-ingredient products; the table shows the current status of each in the DPD. Indication text and dosage form were not available in the compiled data.

<!-- review:begin ca-lic-20261201s-leucovorin-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Nine valid single-ingredient authorizations are listed in total." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-leucovorin-1 -->

<!-- review:begin ca-lsmpc-20261225-leucovorin-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for LEUCOVORIN CALCIUM INJECTION (DIN 02087316), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> LEUCOVORIN CALCIUM INJECTION (leucovorin calcium) is indicated:
> • To diminish the toxicity and counteract the effect of impaired methotrexate elimination, and of accidental overdosages of folic acid antagonist
> • To treat megaloblastic anemias due to folate deficiency, as in sprue and other nutritional deficiencies; and megaloblastic anemias of pregnancy and infancy (see 2

Source: [LEUCOVORIN CALCIUM INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080522.PDF), section 1 INDICATIONS; DIN 02087316; product monograph date 2025-05-13; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-leucovorin-1 -->

<!-- review:begin ca-lsmpcfr-20261225-leucovorin-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for LEUCOVORIN CALCIUM INJECTION (DIN 02087316), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> LEUCOVORINE CALCIQUE INJECTABLE (leucovorine calcique) est indiqué :
> • Pour réduire la toxicité et contrecarrer l’effet d’une élimination déficiente du méthotrexate ou d’un surdosage accidentel d’un antagoniste de l’acide folique.
> • Pour traiter les anémies mégaloblastiques dues à une carence en folates, comme en présence de sprue et d’autres carences nutritionnelles, ainsi que les anémies mégaloblastiques de la grossesse et de l’enfance (voir 2 CONTRE-INDICATIONS).
> • Comme traitement préalable, suivi de fluorouracile, pour prolonger la survie pendant le traitement palliatif des patients atteints de cancer colorectal avancé.

Source: [LEUCOVORIN CALCIUM INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080685.PDF), section 1 INDICATIONS (French product monograph); DIN 02087316; product monograph date 2025-05-13; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-leucovorin-1 -->

## Safety Considerations

- **Contraindications (from knowledge-graph disease associations, not label text):** vitamin B12 deficiency and pernicious anemia. This is consistent with the risk that leucovorin can mask megaloblastic anemia while neurological damage from B12 deficiency progresses.
- **Drug Interactions:** 100 interactions were identified in total. The only ones with a graded severity are:
  - Pancrelipase: Moderate
  - Sulfasalazine: Minor

  Many others (e.g., metformin, omeprazole, pantoprazole, doxycycline, morphine, vancomycin) have no assigned severity level.

Please refer to the package insert for warnings and full safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
Both predictions rest on model output alone (L5), with no clinical trials or literature. For primary hyperoxaluria, no mechanistic link is established. For congenital intrinsic factor deficiency, the rationale is plausible, but B12 replacement is required and leucovorin could mask neurological harm.

**To proceed, the following is needed:**
- Detailed mechanism of action data
- Health Canada package insert warnings and contraindications (currently a blocking gap for safety screening)
- Literature and trial searches for folate/folinic acid in primary hyperoxaluria and in B12-malabsorption disorders
- Mechanistic evidence for folate or one-carbon metabolism involvement in glyoxylate/oxalate handling
- Route and formulation compatibility assessment for the proposed indications

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Vykoura (leucovorin calcium) prescribing information, Avyxa Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d122b875-435e-4e00-b945-7a0546df95c2) |
| 2026-12-01 | „Nine valid single-ingredient authorizations are listed in total.“ → „The DINs in the table above are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for LEUCOVORIN CALCIUM INJECTION added as a quotation | Added a sourced section | [LEUCOVORIN CALCIUM INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080522.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for LEUCOVORIN CALCIUM INJECTION added as a quotation | Added a sourced section | [LEUCOVORIN CALCIUM INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080685.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

