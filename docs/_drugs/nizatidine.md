---
layout: default
title: Nizatidine
parent: Model Prediction Only (L5)
nav_order: 663
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
monitor_inn: "NIZATIDINE"
predicted_indications: ["duodenal obstruction", "gastroduodenitis", "multiple endocrine neoplasia"]
description: "Nizatidine: predicted new indication Duodenal obstruction (evidence level L5). In Canada: 1 DIN (1 marketed)"
---

# Nizatidine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **3** 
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

## Nizatidine: Duodenal obstruction
{: .text-alpha }

## One-Sentence Summary

Nizatidine is an H2-receptor antagonist originally used for gastric ulcer, duodenal ulcer, peptic ulcer disease, gastroesophageal reflux disease, esophagitis and dyspepsia.
The TxGNN model predicts it may be effective for **duodenal obstruction**, with **0 registered clinical trials** and **20 publications** currently supporting this direction.
Note that this prediction largely confirms an existing use rather than a true new indication.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Duodenal obstruction |
| TxGNN Prediction Score | 0.9986 |
| Evidence Level | L5 (based on published randomized placebo-controlled trials; study designs were not verified beyond titles and abstracts) |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Proceed with Guardrails |

---

## Why is This Prediction Reasonable?

Nizatidine blocks histamine H2 receptors on gastric parietal cells and so suppresses basal, nocturnal and stimulated gastric acid secretion. According to the Clinical Pharmacology section of the US FDA-approved prescribing information for nizatidine: "Nizatidine is a competitive, reversible inhibitor of histamine at the histamine H 2 -receptors, particularly those in the gastric parietal cells. Antisecretory Activity Effects on Acid Secretion Nizatidine significantly inhibited nocturnal gastric acid secretion for up to 12 hours." ([DailyMed: nizatidine prescribing information, Epic Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e9957997-8b85-48a0-9bb3-b878cb223236), label version 2025-01-02; accessed 2026-11-19.) This class effect is well described in the retrieved literature.

Scores from the TxGNN model (deep learning) may reflect similarities the model learned between related diseases, not biological evidence.

Several lower-ranked predictions are weaker and mostly extrapolations from ulcer disease:
- Evidence level L4, a research question only.
- **Gastroduodenitis** (0.9958): indirect support from NSAID-induced lesion prevention studies and an in vitro antioxidant study. Evidence level L3, a research question only.
- **Peptic ulcer perforation, duodenal obstruction, duodenogastric reflux and multiple endocrine neoplasia**: no direct evidence and a weak mechanistic fit. Evidence level L5, hold.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [1526089](https://pubmed.ncbi.nlm.nih.gov/1526089/) | 1992 | RCT | Clin Pharmacol Ther | 8-week multicentre, double-blind comparison of nizatidine 150 mg twice daily or 300 mg at bedtime versus placebo in active benign gastric ulcer |
| [2570656](https://pubmed.ncbi.nlm.nih.gov/2570656/) | 1989 | RCT | Clin Pharmacol Ther | Two-phase, placebo-controlled trial of nizatidine 150 mg twice daily for healing and recurrence of active duodenal ulcer |
| [2892259](https://pubmed.ncbi.nlm.nih.gov/2892259/) | 1987 | RCT | Scand J Gastroenterol Suppl | One-year maintenance trial in 513 patients; ulcer recurrence at 12 months was 34% with nizatidine versus 64% with placebo |
| [7960687](https://pubmed.ncbi.nlm.nih.gov/7960687/) | 1994 | RCT | Isr J Med Sci | Placebo-controlled trial in 55 patients with active duodenal ulcer, nizatidine 300 mg nightly for 4 weeks, assessing healing and mucosal inflammatory mediators |
| [1977089](https://pubmed.ncbi.nlm.nih.gov/1977089/) | 1990 | RCT | Neth J Med | Nizatidine versus ranitidine in 230 patients with gastric or duodenal ulcers (Dutch part of a European multicentre trial) |
| [1982108](https://pubmed.ncbi.nlm.nih.gov/1982108/) | 1990 | RCT | Hepatogastroenterology | 8-week double-blind comparison of nizatidine (two regimens) and ranitidine in 101 gastric ulcer patients |
| [2892253](https://pubmed.ncbi.nlm.nih.gov/2892253/) | 1987 | Safety analysis | Scand J Gastroenterol Suppl | Safety review of 3,800 nizatidine-treated patients in US and European ulcer trials |
| [2905640](https://pubmed.ncbi.nlm.nih.gov/2905640/) | 1988 | Review | Drugs | Review of pharmacology and therapeutic use of nizatidine in peptic ulcer disease |
| [2184124](https://pubmed.ncbi.nlm.nih.gov/2184124/) | 1990 | Review | Gastroenterol Clin North Am | Overview of medical therapy of peptic ulcer; nizatidine described as safe and effective |
| [8429117](https://pubmed.ncbi.nlm.nih.gov/8429117/) | 1993 | Pharmacodynamic study | J Clin Pharmacol | 24-hour intragastric pH control with nizatidine 150 mg and 300 mg versus ranitidine and placebo |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00778338 | AXID | NIZATIDINE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-nizatidine-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for AXID (DIN 00778338), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> AXID (nizatidine capsules) is indicated for:
>  the treatment of conditions where a controlled reduction of gastric acid secretion is required such as for ulcer healing and/or pain relief: acute duodenal ulcer, acute benign gastric ulcer, gastroesophageal reflux disease and prophylactic use in duodenal ulcer.

Source: [AXID — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00062205.PDF), section 1 INDICATIONS; DIN 00778338; product monograph date 2021-07-20; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-nizatidine-1 -->

<!-- review:begin ca-lsmpcfr-20261225-nizatidine-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for AXID (DIN 00778338), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> AXID (capsules de nizatidine) est indiqué pour :
> • traiter les affections qui exigent une réduction contrôlée de la sécrétion d’acide gastrique, notamment pour la guérison des ulcères et/ou le soulagement des douleurs : ulcère duodénal aigu, ulcère gastrique bénin aigu, reflux gastroœsophagien et prévention des ulcères duodénaux.

Source: [AXID — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00062499.PDF), section 1 INDICATIONS (French product monograph); DIN 00778338; product monograph date 2021-07-20; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-nizatidine-1 -->

## Safety Considerations

- **Disease-related contraindications flagged in the knowledge graph** (not label text): liver disease, gallbladder disease, impaired renal function, and gastric cancer and its subtypes (gastric neoplasm, diffuse gastric adenocarcinoma, linitis plastica, gastric carcinoma). Acid suppression can mask symptoms of gastric malignancy, so cancer should be excluded before treatment.
- **Drug interactions**: 100 interactions were identified. Those listed include:
  - **Major**: atazanavir, dasatinib
  - **Moderate**: acalabrutinib, bosutinib, brigatinib, cefditoren, cefpodoxime, cefuroxime, ceritinib, chlorpropamide, dabrafenib, dacomitinib
  - **Minor**: ketorolac, ibuprofen, alendronic acid, axitinib, cyanocobalamin, diclofenac, magnesium oxide, oxaprozin

  Many of the major and moderate interactions involve drugs whose absorption depends on gastric acidity.
- Please also refer to the package insert for the full warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Proceed with Guardrails**

**Rationale:**
The predicted indications lack direct evidence and should be treated as research questions or held.

**To proceed, the following is needed:**
- The Canadian package insert (warnings, contraindications, approved indications and dosage form), which is a blocking gap for safety screening
- Detailed mechanism of action data
- Verification of the trial designs and results beyond titles and abstracts
- Direct evidence before pursuing gastrojejunal ulcer or gastroduodenitis, with comparison against proton pump inhibitors
- A review of clinically significant interactions, especially with drugs that need gastric acid for absorption

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data were not available in the data compiled for this report, but t" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: nizatidine prescribing information, Epic Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e9957997-8b85-48a0-9bb3-b878cb223236) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for AXID added as a quotation | Added a sourced section | [AXID — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00062205.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for AXID added as a quotation | Added a sourced section | [AXID — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00062499.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

