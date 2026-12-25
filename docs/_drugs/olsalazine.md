---
layout: default
title: Olsalazine
parent: Model Prediction Only (L5)
nav_order: 684
drugbank_id: DB01250
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Olsalazine: predicted new indication Myelodysplastic syndrome (evidence level L5). Approved use: Not stated in the Canadian licence data"
monitor_inn: "Olsalazine"
predicted_indications: ["myelodysplastic syndrome", "hypotrichosis simplex of the scalp", "congenital hypotrichosis milia", "alopecia", "diffuse alopecia areata", "partial deletion of the long arm of chromosome 5", "unclassified myelodysplastic syndrome", "refractory cytopenia of childhood", "aregenerative anemia", "severe congenital hypochromic anemia with ringed sideroblasts"]
---

# Olsalazine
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

## Olsalazine: From Inflammatory Bowel Disease Therapy to Myelodysplastic Syndrome
{: .text-alpha }

## One-Sentence Summary

Olsalazine is a dimer of 5-aminosalicylic acid (5-ASA), an anti-inflammatory agent that acts locally in the colon. The TxGNN model predicts it may be effective for **myelodysplastic syndrome**, but **no clinical trials and no publications** currently support this direction, so it is a model prediction only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the Canadian licence data |
| Predicted New Indication | Myelodysplastic syndrome |
| TxGNN Prediction Score | 0.9991 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for olsalazine: "Upon reaching the colon, colonic bacteria convert olsalazine into 5‑aminosalicylic acid (5-ASA or mesalazine). The mechanism of action of 5-ASA (mesalamine) is not fully understood, but appears to be a topical anti-inflammatory effect on colonic epithelial cells." ([DailyMed: Dipentum (olsalazine sodium) prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8512d0c6-db4e-4673-b3b4-28975c18413f), label version 2026-05-15; accessed 2026-11-19.) Based on general pharmacology, olsalazine is a 5-ASA dimer that colonic bacteria cleave into two active molecules. Its anti-inflammatory effects (local COX and lipoxygenase inhibition, NF-kB and PPAR-gamma modulation) act mainly on the gut lining, and very little of the drug is absorbed into the bloodstream.

The review found no plausible mechanistic link between this action and myelodysplastic syndrome, a clonal bone marrow disorder. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. The other top predictions point the same way:

- **Bone marrow and blood disorders:** unclassified myelodysplastic syndrome, refractory cytopenia of childhood, aregenerative anemia, severe congenital hypochromic anemia with ringed sideroblasts, and partial deletion of the long arm of chromosome 5. The del(5q) abnormality is a cytogenetic finding rather than a treatable disease, and it likely reflects the same cluster of predictions as myelodysplastic syndrome.
- **Hair disorders:** hypotrichosis simplex of the scalp, congenital hypotrichosis milia, alopecia, and diffuse alopecia areata. Alopecia areata is T-cell-mediated autoimmunity, which olsalazine's local mucosal action does not target.

For aregenerative anemia, the relationship may point toward harm instead of benefit. Drugs in the 5-ASA class have rare reports of blood disorders, including aplastic anemia, as adverse effects.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02063808 | DIPENTUM | OLSALAZINE SODIUM | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-olsalazine-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for DIPENTUM (DIN 02063808), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> DIPENTUM (olsalazine sodium capsule) is indicated for:
> • Long-term maintenance of patients with ulcerative colitis in remission.
> • Treatment of acute ulcerative colitis of mild to moderate severity, with or without the concomitant use of steroids.

Source: [DIPENTUM — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080174.PDF), section 1 INDICATIONS; DIN 02063808; product monograph date 2025-04-08; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-olsalazine-1 -->

<!-- review:begin ca-lsmpcfr-20261225-olsalazine-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for DIPENTUM (DIN 02063808), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> DIPENTUM (capsules d’olsalazine sodique) est indiqué pour:
> • Le traitement d’entretien prolongé des patients dont la rectocolite hémorragique est en rémission.
> • Le traitement de la rectocolite hémorragique aiguë, d’intensité faible à modérée, avec ou sans administration concomitante de stéroïdes.

Source: [DIPENTUM — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080175.PDF), section 1 INDICATIONS (French product monograph); DIN 02063808; product monograph date 2025-04-08; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-olsalazine-1 -->

## Safety Considerations

Package insert warnings and contraindications were not available in the data compiled for this report. Please refer to the package insert for these.

**Drug Interactions:** The interaction screening returned 100 potential interactions. The first 20 are summarised below.

- **Major:**
  - Human immunoglobulin G (intravenous)
  - Human botulinum neurotoxin A/B immune globulin
  - Cidofovir
  - Iothalamic acid
- **Moderate:**
  - NSAIDs: ketorolac, ibuprofen, celecoxib, diclofenac
  - Antimicrobials and antivirals: acyclovir, amikacin, bacitracin, capreomycin, colistimethate
  - Amphotericin B (including the lipid complex)
  - Azathioprine
  - Ibandronate
  - Chlorpropamide
  - Cisplatin
  - Clofarabine

Many of these are nephrotoxic agents, so kidney function would need attention if any are combined with olsalazine.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on the TxGNN model (deep learning), whose score may reflect similarities the model learned between related diseases, not biological evidence. There are no clinical trials or publications, and no mechanistic link exists between a locally acting gut anti-inflammatory drug with minimal systemic absorption and a bone marrow disorder. The safety data also has gaps.

**To proceed, the following is needed:**
- Mechanism of action data for olsalazine
- Package insert warnings and contraindications from Health Canada
- Preclinical or mechanistic evidence linking 5-ASA to haematopoietic or myelodysplastic biology
- A literature and trial search specific to olsalazine or 5-ASA in myelodysplastic syndrome
- A review of the haematological safety signals associated with 5-ASA-class drugs

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Dipentum (olsalazine sodium) prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8512d0c6-db4e-4673-b3b4-28975c18413f) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for DIPENTUM added as a quotation | Added a sourced section | [DIPENTUM — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080174.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for DIPENTUM added as a quotation | Added a sourced section | [DIPENTUM — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080175.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

