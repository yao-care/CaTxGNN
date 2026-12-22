---
layout: default
title: Pitolisant Hydrochloride
parent: Model Prediction Only (L5)
nav_order: 884
evidence_level: L5
indication_count: 3
drugbank_id: DB11642
monitor_inn: "Pitolisant"
predicted_indications: ["insomnia (disease)", "attention deficit-hyperactivity disorder", "faciodigitogenital syndrome"]
last_modified_at: 2026-12-22
description: "Pitolisant Hydrochloride: predicted new indication Insomnia (disease) (evidence level L5). In Canada: 2 DINs (2 marketed)"
---

# Pitolisant Hydrochloride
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

## Pitolisant Hydrochloride: Insomnia (disease)
{: .text-alpha }

## One-Sentence Summary

Pitolisant hydrochloride is a selective histamine H3 receptor inverse agonist with wake-promoting effects, marketed in Canada under the brand name WAKIX.
The TxGNN model predicts it may be relevant to **insomnia**, but **no clinical trials** are registered and **none of the retrieved publications study insomnia directly**.
The prediction runs against the drug's known pharmacological direction, so it should be treated as unsupported for now.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Insomnia (disease) |
| TxGNN Prediction Score | 0.9971 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for pitolisant hydrochloride: "The mechanism of action of pitolisant in excessive daytime sleepiness (EDS) or cataplexy in patients 6 years and older with narcolepsy is unclear. However, its efficacy could be mediated through its activity as an antagonist/inverse agonist at histamine-3 (H3) receptors." ([DailyMed: Wakix (pitolisant hydrochloride) prescribing information, Harmony Biosciences, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8daa5562-824e-476c-9652-26ceef3d4b0e), label version 2026-02-13; accessed 2026-12-21.) From the published literature, pitolisant blocks histamine H3 autoreceptors and increases histaminergic neurotransmission in the brain, which promotes wakefulness.

Insomnia calls for the opposite effect: a drug that promotes or consolidates sleep. A wake-promoting agent is therefore mechanistically unlikely to treat insomnia, and insomnia is a plausible adverse effect of this drug. The high score (0.9971) most likely reflects the drug's proximity to other sleep-wake disorders rather than a true therapeutic fit. The prediction may be a false positive or a sign-reversed association.

The retrieved publications concern excessive daytime sleepiness in obstructive sleep apnea and narcolepsy, plus general reviews of the histaminergic system. None of them tests pitolisant in people with insomnia, so no cited study directly addresses this disease. For this reason the evidence level is L5.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

None of the publications below studies insomnia directly. They are listed for context only.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [33121980](https://pubmed.ncbi.nlm.nih.gov/33121980/) | 2021 | RCT | Chest | Pitolisant for residual excessive daytime sleepiness in sleep apnea patients already adhering to CPAP |
| [31917607](https://pubmed.ncbi.nlm.nih.gov/31917607/) | 2020 | RCT | Am J Respir Crit Care Med | Pitolisant for daytime sleepiness in moderate to severe sleep apnea patients who refuse CPAP |
| [36931805](https://pubmed.ncbi.nlm.nih.gov/36931805/) | 2023 | RCT | The Lancet Neurology | Phase 3 double-blind placebo-controlled trial of safety and efficacy in children aged 6 years or older with narcolepsy |
| [34521328](https://pubmed.ncbi.nlm.nih.gov/34521328/) | 2022 | Review | Current Neuropharmacology | Histaminergic system changes in neuropsychiatric disorders and potential treatment consequences |
| [34225942](https://pubmed.ncbi.nlm.nih.gov/34225942/) | 2021 | Review | Handbook of Clinical Neurology | Overview of histamine receptors, agonists and antagonists in health and disease |
| [30214155](https://pubmed.ncbi.nlm.nih.gov/30214155/) | 2018 | Review | Drug Des Devel Ther | Profile of pitolisant: design, development and place in therapy |
| [42525367](https://pubmed.ncbi.nlm.nih.gov/42525367/) | 2026 | Review | Neurology and Therapy | Narrative review of current and emerging therapies for pediatric sleep disorders |
| [43199226](https://pubmed.ncbi.nlm.nih.gov/43199226/) | 2026 | Cohort | Zhonghua Yi Xue Za Zhi | Efficacy and safety of pitolisant monotherapy in Chinese children with narcolepsy |
| [41588264](https://pubmed.ncbi.nlm.nih.gov/41588264/) | 2026 | Cohort | Neurological Sciences | Retrospective real-world study of 40 Chinese pediatric patients treated with pitolisant |
| [22356925](https://pubmed.ncbi.nlm.nih.gov/22356925/) | 2012 | Review | Clin Neuropharmacol | Pitolisant as an alternative stimulant in teenagers with refractory sleepiness |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02516241 | WAKIX | PITOLISANT HYDROCHLORIDE | Marketed |
| 02516268 | WAKIX | PITOLISANT HYDROCHLORIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

## Safety Considerations

Please refer to the package insert for safety information.

Insomnia is a plausible adverse effect of this wake-promoting drug, which is a safety concern in its own right for any use in sleep disorders.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The drug's wake-promoting mechanism points in the opposite direction from what insomnia treatment needs. No registered trial or publication studies pitolisant in insomnia, so the high model score is not backed by direct evidence.

**To proceed, the following is needed:**
- Direct clinical or preclinical data on pitolisant in insomnia, or an explanation of how a wake-promoting agent could benefit insomnia
- Detailed mechanism-of-action data to test the mechanistic link
- Review of the Canadian package insert for warnings and contraindications, including sleep-related adverse effects such as insomnia

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism-of-action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Wakix (pitolisant hydrochloride) prescribing information, Harmony Biosciences, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8daa5562-824e-476c-9652-26ceef3d4b0e) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

