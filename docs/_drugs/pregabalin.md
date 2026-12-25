---
layout: default
title: Pregabalin
parent: Model Prediction Only (L5)
nav_order: 768
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
monitor_inn: "PREGABALIN"
predicted_indications: ["tendinitis", "idiopathic granulomatous myositis", "myositis fibrosa", "inclusion body myositis", "migraine disorder", "migraine with brainstem aura"]
description: "Pregabalin: predicted new indication Tendinitis (evidence level L5). In Canada: at least 20 DINs"
---

# Pregabalin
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

## Pregabalin: Tendinitis
{: .text-alpha }

## One-Sentence Summary

Pregabalin is a gabapentinoid originally used for neuropathic and chronic pain conditions, including postherpetic neuralgia, fibromyalgia, myofascial pain syndrome and anxiety disorder.
The TxGNN model predicts it may be effective for **Migraine Disorder**, the best-supported of its top predictions.
Currently **2 clinical trials** (one withdrawn Phase 3, one completed Phase 4 that is only indirectly relevant) and **20 publications**, including several pediatric randomized trials, support this direction.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Tendinitis |
| TxGNN Prediction Score | 0.9971 |
| Evidence Level | L5 (provisional; see note below) |
| Canada Market Status | Marketed (marketed DINs on record: at least 20) |
| Number of DINs | at least 20 |
| Recommended Decision | Hold |

**Note on the prediction list:** Six indications were predicted. Tendinitis (0.9971), idiopathic granulomatous myositis (0.9971) and myositis fibrosa (0.9971) score highest, but the data compiled for this report show little or no supporting evidence for them (evidence levels L4 and L5). Inclusion body myositis (0.9952) is also L5. Migraine disorder (0.9947) has the strongest clinical evidence, so this report focuses on it. Migraine with brainstem aura (0.9943) is supported only by preclinical work (L4).

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for pregabalin: "Pregabalin binds with high affinity to the alpha 2 ‑delta site (an auxiliary subunit of voltage‑gated calcium channels) in central nervous system tissues. Although the mechanism of action of pregabalin has not been fully elucidated, results with genetically modified mice and with compounds structurally related to pregabalin (such as gabapentin) suggest that binding to the alpha 2 ‑delta subunit may be involved in pregabalin’s anti‑nociceptive and antiseizure effects in animals." ([DailyMed: Lyrica Cr (pregabalin) prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f280bbd8-2af2-444a-bd96-e409337ca6dd), label version 2026-03-12; accessed 2026-11-19.) Based on known pharmacology, pregabalin binds the alpha-2-delta subunit of voltage-gated calcium channels and reduces release of excitatory neurotransmitters such as glutamate. This is the basis of its use in neuropathic pain and fibromyalgia.

Migraine shares several features with these conditions, notably central sensitization and excess excitatory neurotransmission. Preclinical studies report that pregabalin raises the threshold for cortical spreading depression, the phenomenon behind migraine aura, and that chronic treatment protects against spreading depolarization in a familial hemiplegic migraine model. These findings provide a plausible mechanistic link.

The evidence is still indirect. The L1 grade is provisional and should be verified by reading the trials in full.

<!-- review:begin ca-lic-20261031-pregabalin-1 -->

> **Review correction (2026-10-31)**: Originally stated: "The evidence is still indirect. Clinical data come mostly from small pediatric trials, and the only Phase 3 trial was withdrawn." Removed: it said the DINs were cancelled, discontinued, or not current, which did not match the Health Canada DPD data (the Health Canada Drug Product Database as of 2026-10-31). Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261031-pregabalin-1 -->

---

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00447369](https://clinicaltrials.gov/study/NCT00447369) | Phase 3 | Withdrawn | 70 (planned) | Randomized blinded crossover comparison of pregabalin and sodium valproate for migraine prevention; withdrawn, so no efficacy data |
| [NCT02747940](https://clinicaltrials.gov/study/NCT02747940) | Phase 4 | Completed | 200 | Brain imaging signatures of chronic pain disorders (chronic migraine and fibromyalgia); not a migraine efficacy trial of pregabalin |

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [37637787](https://pubmed.ncbi.nlm.nih.gov/37637787/) | 2023 | RCT | Iran J Child Neurol | Pregabalin vs sodium valproate for pediatric migraine prophylaxis |
| [26024701](https://pubmed.ncbi.nlm.nih.gov/26024701/) | 2015 | RCT | Acta Med Iran | Propranolol vs pregabalin for childhood migraine prophylaxis (99 children) |
| [39388181](https://pubmed.ncbi.nlm.nih.gov/39388181/) | 2024 | Network meta-analysis | JAMA Netw Open | Efficacy and safety of preventive medications in pediatric migraine |
| [23797675](https://pubmed.ncbi.nlm.nih.gov/23797675/) | 2013 | Systematic review | Cochrane Database Syst Rev | Gabapentin or pregabalin for prophylaxis of episodic migraine in adults |
| [21479703](https://pubmed.ncbi.nlm.nih.gov/21479703/) | 2011 | Follow-up study | J Headache Pain | Efficacy and tolerability of pregabalin as migraine preventive over 3 months |
| [25669613](https://pubmed.ncbi.nlm.nih.gov/25669613/) | 2015 | Clinical study | Int J Clin Pharmacol Ther | Effects of pregabalin on central sensitization and allodynia in migraine |
| [37924146](https://pubmed.ncbi.nlm.nih.gov/37924146/) | 2023 | Preclinical | Mol Brain | Chronic pregabalin protects against spreading depolarization in a familial hemiplegic migraine model |
| [28223480](https://pubmed.ncbi.nlm.nih.gov/28223480/) | 2017 | Preclinical | PNAS | In vivo imaging shows pregabalin inhibits cortical spreading depression |
| [30880369](https://pubmed.ncbi.nlm.nih.gov/30880369/) | 2019 | Review | Curr Treat Options Neurol | Antiepileptic drugs as preventive migraine therapy |
| [30001248](https://pubmed.ncbi.nlm.nih.gov/30001248/) | 2018 | Review/Safety | Clin Neuropharmacol | Sexual dysfunction reported as an adverse effect of pregabalin |

---

## Canada Market Information

The DINs in the table below are single-ingredient products; the table shows the current status of each in the DPD. Dosage form and approved-indication text are not available in the compiled data.

<!-- review:begin ca-lic-20261201s-pregabalin-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Twenty single-ingredient licences are currently valid." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-pregabalin-1 -->

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02268418 | LYRICA | PREGABALIN | Marketed |
| 02361175 | TEVA-PREGABALIN | PREGABALIN | Marketed |
| 02361183 | TEVA-PREGABALIN | PREGABALIN | Marketed |
| 02377055 | RIVA-PREGABALIN | PREGABALIN | Marketed |
| 02396505 | PREGABALIN | PREGABALIN | Marketed |
| 02396548 | PREGABALIN | PREGABALIN | Marketed |
| 02423812 | MINT-PREGABALIN | PREGABALIN | Marketed |
| 02435977 | JAMP-PREGABALIN | PREGABALIN | Marketed |
| 02435985 | JAMP-PREGABALIN | PREGABALIN | Marketed |
| 02436019 | JAMP-PREGABALIN | PREGABALIN | Marketed |
| 02449838 | ACH-PREGABALIN | PREGABALIN | Marketed |
| 02474387 | PREGABALIN | PREGABALIN | Marketed |
| 02479117 | NRA-PREGABALIN | PREGABALIN | Marketed |
| 02479133 | NRA-PREGABALIN | PREGABALIN | Marketed |
| 02494876 | NAT-PREGABALIN | PREGABALIN | Marketed |
| 02494892 | NAT-PREGABALIN | PREGABALIN | Marketed |
| 02541130 | BIO-PREGABALIN | PREGABALIN | Marketed |
| 02541203 | BIO-PREGABALIN | PREGABALIN | Marketed |
| 02541963 | M-PREGABALIN | PREGABALIN | Marketed |
| 02554852 | NB-PREGABALIN | PREGABALIN | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

The data contain only part of the DINs for this ingredient; the list may be incomplete.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-pregabalin-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for LYRICA (DIN 02268418), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Adults
> LYRICA (pregabalin capsules) is indicated for the management of neuropathic pain associated with:
> • Diabetic peripheral neuropathy;
> • Postherpetic neuralgia;
> • Spinal cord injury

Source: [LYRICA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00087119.PDF), section 1 INDICATIONS; DIN 02268418; product monograph date 2026-12-21; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-pregabalin-1 -->

<!-- review:begin ca-lsmpcfr-20261225-pregabalin-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for TEVA-PREGABALIN (DIN 02361175), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Adultes
> Teva-Pregabalin (capsules de prégabaline) est indiqué pour le traitement de la douleur neuropathique associée :
> • à la neuropathie diabétique périphérique ;
> • aux névralgies postzostériennes ;
> • aux lésions de la moelle épinière.

Source: [TEVA-PREGABALIN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080330.PDF), section 1 INDICATIONS (French product monograph); DIN 02361175; product monograph date 2025-04-04; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-pregabalin-1 -->

## Safety Considerations

- **Knowledge-graph contraindication signals** (from the TxGNN knowledge graph, not label text): thrombocytopenia, angioedema (including hereditary and ACE/RAAS-blocker-induced forms), myopathy and rhabdomyolysis, impaired renal function, atrioventricular block, and some psychiatric entries (anxiety, neurotic and dysthymic disorders).
- **Drug interactions:** 100 interactions were found. Major ones include **morphine** (including liposomal morphine), which carries a risk of additive central nervous system and respiratory depression. Moderate ones include opioid-type agents (opium, diphenoxylate, difenoxin), cannabinoids (dronabinol, nabilone), metoclopramide, sibutramine and the thiazolidinediones (pioglitazone, rosiglitazone, troglitazone).
- **Reported adverse effects:** the literature notes sexual dysfunction, mainly at high doses.

Please refer to the package insert for the full warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The package insert warnings are also missing, which blocks safety screening.
- The three highest-scoring predictions (tendinitis, granulomatous myositis, myositis fibrosa) rest mainly on the computational score and have no direct clinical support.

<!-- review:begin ca-lic-20261031-pregabalin-2 -->

> **Review correction (2026-10-31)**: Originally stated: "The only Phase 3 migraine trial was withdrawn, and the supporting clinical evidence is mostly small pediatric trials, so the provisional L1 grade overstates the strength of evidence. The package insert warnings are also missing, which blocks safety screening." Removed: it said the DINs were cancelled, discontinued, or not current, which did not match the Health Canada DPD data (the Health Canada Drug Product Database as of 2026-10-31). Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261031-pregabalin-2 -->

**To proceed, the following is needed:**
- Obtain the Health Canada package insert warnings and contraindications to complete safety screening
- Obtain detailed mechanism-of-action data from DrugBank
- Review the full text of the pediatric RCTs and the Cochrane review (PMID 23797675) to confirm the evidence grade and adult applicability
- Define the target population (adult vs pediatric) and whether a new adult trial is needed
- Assess the interaction risks with opioids and other central nervous system depressants

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-10-31 | Removed: "Clinical data come mostly from small pediatric trials, and the only Phase 3 trial was withdrawn" | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-10-31 | Removed: "The only Phase 3 migraine trial was withdrawn, and the supporting clinical evidence is mostly small pediatric trials, so the provisional L1 " | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-11-19 | "Detailed mechanism-of-action data is not currently available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Lyrica Cr (pregabalin) prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f280bbd8-2af2-444a-bd96-e409337ca6dd) |
| 2026-12-01 | „Twenty single-ingredient licences are currently valid.“ → „The DINs in the table below are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for LYRICA added as a quotation | Added a sourced section | [LYRICA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00087119.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for TEVA-PREGABALIN added as a quotation | Added a sourced section | [TEVA-PREGABALIN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00080330.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

