---
layout: default
title: Carbamazepine
parent: Model Prediction Only (L5)
nav_order: 156
evidence_level: L5
indication_count: 3
monitor_inn: "CARBAMAZEPINE"
predicted_indications: ["trigeminal nerve neoplasm", "beta-ketothiolase deficiency", "Rett syndrome, congenital variant"]
last_modified_at: 2026-11-24
description: "Carbamazepine: predicted new indication trigeminal nerve neoplasm (evidence level L5). In Canada: 11 DINs (11 marketed)"
---

# Carbamazepine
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

## Carbamazepine: Voltage-gated sodium channel blocker → trigeminal nerve neoplasm
{: .text-alpha }

## One-Sentence Summary

Carbamazepine is a sodium channel–blocking anticonvulsant used for seizure and nerve-pain conditions.
The TxGNN model predicts it may be relevant to **trigeminal nerve neoplasm**, but **no clinical trials** and only **indirect publications** (mostly case reports of tumour-associated trigeminal neuralgia) are available, so the evidence is model-driven and weak.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | trigeminal nerve neoplasm |
| TxGNN Prediction Score | 1.0000 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 11 of 11) |
| Number of DINs | 11 (marketed: 11) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for carbamazepine: "Tegretol has demonstrated anticonvulsant properties in rats and mice with electrically and chemically induced seizures. It appears to act by reducing polysynaptic responses and blocking the post-tetanic potentiation. […] The principal metabolite of Tegretol, carbamazepine-10,11-epoxide, has anticonvulsant activity as demonstrated in several in vivo animal models of seizures." ([DailyMed: Tegretol (carbamazepine) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8d409411-aa9f-4f3a-a52c-fbcb0c3ec053), label version 2026-08-20; accessed 2026-11-19.) Carbamazepine is generally understood to block voltage-gated sodium channels, which reduces abnormal, repetitive neuronal firing. This is the basis for its well-established use in trigeminal neuralgia pain.

The retrieved literature describes patients whose trigeminal neuralgia was caused by a tumour or mass near the trigeminal nerve (venous angioma, lipoma, dermoid cyst, meningioma, schwannoma, lymphoma, melanoma, pituitary adenoma). In these reports carbamazepine was typically used for pain, and in several cases it eventually failed or lost effect as the underlying lesion progressed. This supports symptom control only, not any effect on the tumour itself. The high prediction score most likely reflects the closeness of this disease node to trigeminal neuralgia rather than antineoplastic activity. No evidence suggests the drug treats the neoplasm.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

None of these publications directly studies carbamazepine as a treatment for trigeminal nerve neoplasm. Reviews and case reports are listed below.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [36824641](https://pubmed.ncbi.nlm.nih.gov/36824641/) | 2022 | Review | Acta Clinica Croatica | Treatment options for trigeminal neuralgia, which may be caused by vascular compression or a tumour process |
| [17997704](https://pubmed.ncbi.nlm.nih.gov/17997704/) | 2007 | Review | Expert Review of Neurotherapeutics | Overview of medical and surgical treatments for trigeminal neuralgia |
| [30741017](https://pubmed.ncbi.nlm.nih.gov/30741017/) | 2023 | Case report | British Journal of Neurosurgery | Primary lymphoma of the trigeminal nerve; carbamazepine did not improve symptoms |
| [25142539](https://pubmed.ncbi.nlm.nih.gov/25142539/) | 2014 | Case report | Rinsho Shinkeigaku | Lymphoma spreading along the trigeminal nerve; pain initially improved with carbamazepine, then became ineffective |
| [15235745](https://pubmed.ncbi.nlm.nih.gov/15235745/) | 2004 | Case report | Arquivos de Neuro-Psiquiatria | Primary melanoma of Meckel's cave; pain not relieved by carbamazepine |
| [25433061](https://pubmed.ncbi.nlm.nih.gov/25433061/) | 2014 | Case report | No Shinkei Geka | Cerebellopontine angle lipoma; pain poorly controlled with carbamazepine because of side effects |
| [25968963](https://pubmed.ncbi.nlm.nih.gov/25968963/) | 2015 | Case report | World Neurosurgery | Trigeminal neuralgia caused by venous angioma |
| [33989821](https://pubmed.ncbi.nlm.nih.gov/33989821/) | 2021 | Case report | World Neurosurgery | Petroclival meningioma causing trigeminal neuralgia, treated surgically |
| [3181365](https://pubmed.ncbi.nlm.nih.gov/3181365/) | 1988 | Preclinical | Experimental Neurology | Carbamazepine inhibited spontaneous activity in experimental rat neuromas |
| [11286444](https://pubmed.ncbi.nlm.nih.gov/11286444/) | 2001 | Survey | Br J Oral Maxillofac Surg | Survey of how specialists investigate and medically manage trigeminal neuralgia |

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00010405 | TEGRETOL | CARBAMAZEPINE | Marketed |
| 00755583 | TEGRETOL CR | CARBAMAZEPINE | Marketed |
| 00773611 | TEGRETOL CR | CARBAMAZEPINE | Marketed |
| 00782718 | TEVA-CARBAMAZEPINE | CARBAMAZEPINE | Marketed |
| 02194333 | TEGRETOL SUSPENSION | CARBAMAZEPINE | Marketed |
| 02244403 | TARO-CARBAMAZEPINE CHEWABLE TABLETS | CARBAMAZEPINE | Marketed |
| 02244404 | TARO-CARBAMAZEPINE CHEWABLE TABLETS | CARBAMAZEPINE | Marketed |
| 02261839 | SANDOZ-CARBAMAZEPINE CR | CARBAMAZEPINE | Marketed |
| 02261847 | SANDOZ-CARBAMAZEPINE CR | CARBAMAZEPINE | Marketed |
| 02367394 | TARO-CARBAMAZEPINE | CARBAMAZEPINE | Marketed |
| 02541238 | MINT-CARBAMAZEPINE | CARBAMAZEPINE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-carbamazepine-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for TEGRETOL (DIN 00010405), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Epilepsy:
> Adults (> 18 years of age)
> TEGRETOL® (carbamazepine) is indicated for use as an anticonvulsant drug either alone or in combination with other anticonvulsant drugs.

Source: [TEGRETOL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085662.PDF), section 1 INDICATIONS; DIN 00010405; product monograph date 2026-07-31; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-carbamazepine-1 -->

<!-- review:begin ca-lsmpcfr-20261225-carbamazepine-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for TEGRETOL (DIN 00010405), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Épilepsie :
> Adultes (> 18 ans)
> TEGRETOLMD (carbamazépine) est indiqué comme anticonvulsivant administré seul ou en association avec d’autres anticonvulsivants.

Source: [TEGRETOL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086019.PDF), section 1 INDICATIONS (French product monograph); DIN 00010405; product monograph date 2026-07-31; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-carbamazepine-1 -->

## Safety Considerations

Package insert warnings and contraindications were not available in the data compiled for this report. Please refer to the package insert for safety information.

**Drug interactions:** 100 interactions were found in the interaction database. Examples:
- **Major:** clarithromycin, eliglustat
- **Moderate:** doxycycline, hydrocortisone, dexamethasone, bupropion, aprepitant, morphine, metronidazole, cimetidine, pioglitazone, canagliflozin, activated charcoal

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is very high, but no study evaluates carbamazepine against trigeminal nerve neoplasm itself. The literature only shows carbamazepine used for pain in tumour-related neuralgia, which is symptom control and not tumour treatment. Evidence is at the model-prediction level only.

**To proceed, the following is needed:**
- Any direct preclinical or clinical evidence of antitumour activity in trigeminal nerve tumours
- Mechanism of action data and a clear rationale for tumour-specific effect
- Package insert safety information (warnings, contraindications) from Health Canada
- Evaluation of whether the benefit is limited to symptomatic pain relief, which would not constitute a new indication

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Tegretol (carbamazepine) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8d409411-aa9f-4f3a-a52c-fbcb0c3ec053) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for TEGRETOL added as a quotation | Added a sourced section | [TEGRETOL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085662.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for TEGRETOL added as a quotation | Added a sourced section | [TEGRETOL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086019.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

