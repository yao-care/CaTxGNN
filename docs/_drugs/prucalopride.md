---
layout: default
title: Prucalopride
parent: Model Prediction Only (L5)
nav_order: 782
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "Prucalopride"
predicted_indications: ["hypoalphalipoproteinemia", "homozygous familial hypercholesterolemia", "duodenal ulcer (disease)", "oral candidiasis", "obsolete familial combined hyperlipidemia", "amyloidosis (disease)", "strongyloidiasis", "HIV infectious disease", "primary amyloidosis", "acquired amyloid peripheral neuropathy"]
description: "Prucalopride: predicted new indication Hypoalphalipoproteinemia (evidence level L5). In Canada: 10 DINs (10 marketed)"
---

# Prucalopride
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

## Prucalopride: Hypoalphalipoproteinemia
{: .text-alpha }

## One-Sentence Summary

Prucalopride is a selective 5-HT4 receptor agonist (prokinetic) originally used to treat chronic constipation.
The TxGNN model predicts it may be effective for **hypoalphalipoproteinemia** (low HDL cholesterol), but this is a computational prediction only, with **0 clinical trials** and **0 publications** currently supporting it.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Hypoalphalipoproteinemia |
| TxGNN Prediction Score | 0.9982 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 10 of 10) |
| Number of DINs | 10 (marketed: 10) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for prucalopride: "Prucalopride, a selective serotonin type 4 (5-HT 4 ) receptor agonist, is a gastrointestinal (GI) prokinetic agent that stimulates colonic peristalsis (high-amplitude propagating contractions [HAPCs]), which increases bowel motility. Prucalopride was devoid of effects mediated via 5-HT 2A, 5-HT 2B, 5-HT 3, motilin or CCK-A receptors in vitro at concentrations exceeding 5-HT 4 receptor affinity by 150-fold or greater." ([DailyMed: Motegrity (prucalopride) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bca1e4c6-4b2b-4876-8ab3-654629c4ff1b), label version 2025-07-17; accessed 2026-11-19.) Based on known information, prucalopride is a selective 5-HT4 receptor agonist that stimulates gastrointestinal motility, and its efficacy in constipation is established.

Mechanistically, there is no known pathway connecting 5-HT4 agonism to HDL metabolism, so the prediction does not have a plausible biological explanation at present. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence or pharmacological reasoning, and no trials or publications support it.

Other top-ranked predictions show the same pattern. Most are also unsupported (homozygous familial hypercholesterolemia, oral candidiasis, strongyloidiasis, HIV infection). The only partly plausible group is amyloidosis (including primary amyloidosis and amyloid neuropathy). In these, gut involvement can cause dysmotility or chronic intestinal pseudo-obstruction, where a prokinetic might relieve symptoms. This would treat GI symptoms rather than the underlying disease, and no efficacy data exist. These are better framed as research questions than as repurposing candidates for the top-ranked indication.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for hypoalphalipoproteinemia.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02377012 | RESOTRAN | PRUCALOPRIDE (PRUCALOPRIDE SUCCINATE) | Marketed |
| 02377020 | RESOTRAN | PRUCALOPRIDE (PRUCALOPRIDE SUCCINATE) | Marketed |
| 02491591 | APO-PRUCALOPRIDE | PRUCALOPRIDE (PRUCALOPRIDE SUCCINATE) | Marketed |
| 02491605 | APO-PRUCALOPRIDE | PRUCALOPRIDE (PRUCALOPRIDE SUCCINATE) | Marketed |
| 02493489 | JAMP PRUCALOPRIDE | PRUCALOPRIDE (PRUCALOPRIDE SUCCINATE) | Marketed |
| 02493497 | JAMP PRUCALOPRIDE | PRUCALOPRIDE (PRUCALOPRIDE SUCCINATE) | Marketed |
| 02550377 | NRA-PRUCALOPRIDE | PRUCALOPRIDE (PRUCALOPRIDE SUCCINATE) | Marketed |
| 02550385 | NRA-PRUCALOPRIDE | PRUCALOPRIDE (PRUCALOPRIDE SUCCINATE) | Marketed |
| 02559005 | PRUCALOPRIDE | PRUCALOPRIDE (PRUCALOPRIDE SUCCINATE) | Marketed |
| 02559013 | PRUCALOPRIDE | PRUCALOPRIDE (PRUCALOPRIDE SUCCINATE) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The table above lists each DIN with its current status in the DPD.

<!-- review:begin ca-lic-20261201s-prucalopride-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All 10 are valid, and none are cancelled." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-prucalopride-1 -->

<!-- review:begin ca-lsmpc-20261225-prucalopride-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for RESOTRAN (DIN 02377012), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> RESOTRAN® (prucalopride succinate tablets) is indicated for:
> • The treatment of chronic idiopathic constipation in adult female patients in whom laxatives failed to provide adequate relief.

Source: [RESOTRAN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00073288.PDF), section 1 INDICATIONS; DIN 02377012; product monograph date 2023-11-08; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-prucalopride-1 -->

<!-- review:begin ca-lsmpcfr-20261225-prucalopride-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for RESOTRAN (DIN 02377012), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> (mg/kg) contraire)

Source: [RESOTRAN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00073480.PDF), section 1 INDICATIONS (French product monograph); DIN 02377012; product monograph date 2023-11-08; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-prucalopride-1 -->

## Safety Considerations

- **Contraindications (knowledge graph, not label text)**: ulcerative colitis, inflammatory bowel disease, intestinal perforation.
- **Drug Interactions**: 98 interactions were found. Examples of moderate-level interactions include:
  - anticholinergics (aclidinium, atropine, hyoscyamine, glycopyrronium, clidinium, benzatropine, biperiden)
  - hormonal contraceptives (levonorgestrel, norethisterone, ethinylestradiol)

  Minor-level examples include nifedipine, afatinib, alpelisib, amiodarone, cobicistat, captopril, diltiazem, spironolactone, carvedilol and conivaptan.

Package insert warnings and contraindications were not available, so please refer to the Health Canada package insert for full safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a model score alone (L5). There is no mechanistic link, trial or publication for hypoalphalipoproteinemia, and the safety review cannot proceed without label data.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from Health Canada
- Mechanism of action data (for example from DrugBank)
- A credible biological hypothesis linking 5-HT4 agonism to HDL metabolism, with preclinical or observational support
- Approved indication text and dosage forms for the Canadian licences
- Optionally, evaluation of the amyloidosis-related GI dysmotility indications as a separate research question, since they have the most plausible (though indirect) rationale

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Motegrity (prucalopride) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bca1e4c6-4b2b-4876-8ab3-654629c4ff1b) |
| 2026-12-01 | „All 10 are valid, and none are cancelled.“ → „The table above lists each DIN with its current status in the DPD.“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for RESOTRAN added as a quotation | Added a sourced section | [RESOTRAN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00073288.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for RESOTRAN added as a quotation | Added a sourced section | [RESOTRAN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00073480.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

