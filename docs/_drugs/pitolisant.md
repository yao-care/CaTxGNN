---
layout: default
title: Pitolisant
parent: Model Prediction Only (L5)
nav_order: 744
drugbank_id: DB11642
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
monitor_inn: "Pitolisant"
predicted_indications: ["insomnia (disease)", "attention deficit-hyperactivity disorder", "faciodigitogenital syndrome"]
description: "Pitolisant: predicted new indication Insomnia (disease) (evidence level L5). In Canada: 2 DINs (2 marketed)"
---

# Pitolisant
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

## Pitolisant: Insomnia (disease)
{: .text-alpha }

## One-Sentence Summary

Pitolisant is a histamine H3 receptor inverse agonist, originally used to treat narcolepsy (with or without cataplexy).
The TxGNN model predicts it may be effective for **insomnia**, but there are **no registered clinical trials** and the **10 publications** compiled concern narcolepsy and related sleep disorders rather than insomnia itself.
The prediction is mechanistically questionable, because pitolisant is a wake-promoting drug and insomnia is a known adverse effect of it.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Insomnia (disease) |
| TxGNN Prediction Score | 0.9971 |
| Evidence Level | L5 (no trials; mechanism and review-level literature only) |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for pitolisant: "The mechanism of action of pitolisant in excessive daytime sleepiness (EDS) or cataplexy in patients 6 years and older with narcolepsy is unclear. However, its efficacy could be mediated through its activity as an antagonist/inverse agonist at histamine-3 (H3) receptors." ([DailyMed: Wakix (pitolisant hydrochloride) prescribing information, Harmony Biosciences, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8daa5562-824e-476c-9652-26ceef3d4b0e), label version 2026-02-13; accessed 2026-11-19.) From the literature, pitolisant is a selective histamine H3 receptor antagonist/inverse agonist. By blocking the H3 autoreceptor, it increases histamine release in the brain and promotes wakefulness. That is why it works for excessive daytime sleepiness in narcolepsy.

The relationship between the original and predicted indications is weak. Both are sleep-wake disorders, which is likely why the TxGNN model (deep learning) links them. However, they call for opposite pharmacological effects. Narcolepsy treatment needs more arousal, while insomnia treatment needs less. Enhancing histaminergic signaling would more plausibly worsen insomnia, and insomnia is a recognized side effect of pitolisant. The high score (0.9971) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence, so it is not a true therapeutic rationale. Any benefit would probably be limited to indirect situations, such as residual daytime sleepiness in related sleep disorders.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

None of the publications below tests pitolisant in insomnia. They are included as the closest available evidence on pitolisant and sleep-wake disorders.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [36931805](https://pubmed.ncbi.nlm.nih.gov/36931805/) | 2023 | RCT | The Lancet. Neurology | Phase 3 double-blind, placebo-controlled trial of pitolisant in children aged 6 and older with narcolepsy, with or without cataplexy |
| [33121980](https://pubmed.ncbi.nlm.nih.gov/33121980/) | 2021 | RCT | Chest | Pitolisant for residual excessive daytime sleepiness in sleep apnoea patients adherent to CPAP |
| [31917607](https://pubmed.ncbi.nlm.nih.gov/31917607/) | 2020 | RCT | Am J Respir Crit Care Med | Pitolisant for daytime sleepiness in moderate to severe sleep apnoea patients who refuse CPAP |
| [36169322](https://pubmed.ncbi.nlm.nih.gov/36169322/) | 2022 | Cohort | Revista de neurologia | Real-life WAKE study of pitolisant in type 1 narcolepsy patients unresponsive to previous treatments |
| [41588264](https://pubmed.ncbi.nlm.nih.gov/41588264/) | 2026 | Cohort | Neurological Sciences | Real-world study of pitolisant in 40 Chinese children with narcolepsy |
| [30214155](https://pubmed.ncbi.nlm.nih.gov/30214155/) | 2018 | Review | Drug Des Devel Ther | Profile of pitolisant in narcolepsy management: design, development and place in therapy |
| [34521328](https://pubmed.ncbi.nlm.nih.gov/34521328/) | 2022 | Review | Current Neuropharmacology | Histaminergic system changes in neuropsychiatric disorders; pitolisant for narcolepsy sleepiness, doxepin (an H1 antagonist) for insomnia |
| [42525367](https://pubmed.ncbi.nlm.nih.gov/42525367/) | 2026 | Review | Neurology and Therapy | Current and emerging therapies for paediatric sleep disorders, including insomnia and narcolepsy |
| [34225942](https://pubmed.ncbi.nlm.nih.gov/34225942/) | 2021 | Review | Handbook of Clinical Neurology | Overview of histamine receptors, agonists and antagonists in health and disease |
| [22356925](https://pubmed.ncbi.nlm.nih.gov/22356925/) | 2012 | Review | Clinical Neuropharmacology | Pitolisant as an alternative stimulant for teenagers with narcolepsy-cataplexy and refractory sleepiness |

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

<!-- review:begin ca-lsmpc-20261225-pitolisant-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for WAKIX (DIN 02516241), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> WAKIX® (pitolisant hydrochloride tablets) is indicated for:
> • the treatment of excessive daytime sleepiness (EDS) or cataplexy in patients with narcolepsy in adults and in pediatric patients (aged 6 years and older and weighing at least 30 kg).

Source: [WAKIX — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084666.PDF), section 1 INDICATIONS; DIN 02516241; product monograph date 2026-05-12; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-pitolisant-1 -->

<!-- review:begin ca-lsmpcfr-20261225-pitolisant-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for WAKIX (DIN 02516241), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> WAKIX® (comprimés de chlorhydrate de pitolisant) est indiqué pour :
> • le traitement de la somnolence diurne excessive (SDE) ou de la cataplexie chez les patients atteints de narcolepsie chez les adultes et chez les patients pédiatriques (âgés de 6 ans et plus et pesant au moins 30 kg).

Source: [WAKIX — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084667.PDF), section 1 INDICATIONS (French product monograph); DIN 02516241; product monograph date 2026-05-12; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-pitolisant-1 -->

## Safety Considerations

- **Drug Interactions**: 100 potential interactions were identified in the interaction screening. Examples of **Major** interactions are **bupropion** and **dolasetron**. Examples of **Moderate** interactions include famotidine, cimetidine, hydrocortisone, dexamethasone, betamethasone, budesonide, triamcinolone, metformin, morphine, acetylsalicylic acid, clarithromycin, loperamide, empagliflozin and eliglustat.
- **Insomnia as an adverse effect**: The mechanistic assessment notes that insomnia is a known adverse effect of pitolisant. This is directly relevant to the proposed indication.

Please refer to the package insert for warnings and contraindications, which were not available in the data compiled for this report.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no clinical trial support and no insomnia-specific literature. Pitolisant's wake-promoting mechanism runs opposite to what insomnia treatment requires, and insomnia is a known side effect. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence or a therapeutic rationale.

**To proceed, the following is needed:**
- A clear mechanistic argument for why H3 inverse agonism would help insomnia, or evidence that it would not worsen it
- Preclinical or early clinical data in insomnia populations
- Health Canada package insert warnings and contraindications, which are required before safety screening
- Mechanism of action data confirmed from DrugBank
- Review of the major interactions (bupropion, dolasetron) for any proposed use

**Other predicted indications (for reference):**
- **Attention deficit-hyperactivity disorder (score 0.9936, L4, research question):** H3 antagonism increases release of histamine, acetylcholine, norepinephrine and dopamine in the prefrontal cortex, which is a plausible basis for improving attention. Support is limited to preclinical and review-level literature, with no ADHD-specific pitolisant trials. Pediatric narcolepsy data show tolerability in children. This is a reasonable hypothesis worth a dedicated study.
- **Faciodigitogenital syndrome (score 0.9929, L5, Hold):** This rare X-linked developmental disorder (caused by FGD1 mutations) has no plausible link to H3 receptor modulation. There are no trials or literature, so this is likely a prediction artifact.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Wakix (pitolisant hydrochloride) prescribing information, Harmony Biosciences, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8daa5562-824e-476c-9652-26ceef3d4b0e) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for WAKIX added as a quotation | Added a sourced section | [WAKIX — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084666.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for WAKIX added as a quotation | Added a sourced section | [WAKIX — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084667.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

