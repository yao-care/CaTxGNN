---
layout: default
title: Pyridostigmine
parent: Model Prediction Only (L5)
nav_order: 785
drugbank_id: DB00545
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
monitor_inn: "Pyridostigmine"
predicted_indications: ["autoimmune disease of peripheral nervous system", "disease of receptor activity", "hypersplenism (disease)", "atypical hemolytic-uremic syndrome with B factor anomaly"]
description: "Pyridostigmine: predicted new indication Autoimmune disease of peripheral nervous system (evidence level L5). In Canada: 4 DINs (4 marketed)"
---

# Pyridostigmine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **4** 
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

## Pyridostigmine: Autoimmune disease of peripheral nervous system
{: .text-alpha }

## One-Sentence Summary

Pyridostigmine is an acetylcholinesterase inhibitor originally used to treat myasthenia gravis and related neuromuscular junction disease.
The TxGNN model predicts it may be effective for **autoimmune disease of peripheral nervous system**.
Currently there are **no registered clinical trials** and **3 publications** (one review, one case report and one cohort study) supporting this direction.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Autoimmune disease of peripheral nervous system |
| TxGNN Prediction Score | 0.9975 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 4 of 4) |
| Number of DINs | 4 (marketed: 4) |
| Recommended Decision | Proceed with Guardrails |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for pyridostigmine: "Pyridostigmine bromide oral solution inhibits the destruction of acetylcholine by cholinesterase and thereby permits freer transmission of nerve impulses across the neuromuscular junction. Pyridostigmine is an analog of neostigmine (Prostigmine TM ), but differs from it in certain clinically significant respects; for example, pyridostigmine is characterized by a longer duration of action and fewer gastrointestinal side effects." ([DailyMed: Pryidostigmine Bromide (pyridostigmine bromide) prescribing information, Rising Pharma Holdings, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=beda905e-005a-439d-ac74-92db4e269780), label version 2022-09-07; accessed 2026-11-19.) Based on known information, pyridostigmine is a reversible acetylcholinesterase inhibitor. By slowing the breakdown of acetylcholine, it raises acetylcholine levels at the neuromuscular junction. This is the established symptomatic mechanism in myasthenia gravis.

Thymic hyperplasia is a common feature of myasthenia gravis with acetylcholine receptor (AChR) antibodies. The predicted indication is therefore a subtype of the approved indication, so this is not true repurposing. The supporting literature is observational: a case of MuSK-positive MG with thymic hyperplasia and a cohort on thymectomy outcomes. None tests pyridostigmine specifically in this subgroup.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [25683765](https://pubmed.ncbi.nlm.nih.gov/25683765/) | 2015 | Cohort | Journal of Neurology | Two-year outcomes of thymectomy in 39 patients with non-thymomatous, AChR-antibody-positive late-onset MG |
| [34225443](https://pubmed.ncbi.nlm.nih.gov/34225443/) | 2021 | Review | Molecular Medicine Reports | Genomic, phenotypic and epigenetic insights into MG pathology and autoimmunity |
| [18053719](https://pubmed.ncbi.nlm.nih.gov/18053719/) | 2008 | Case report | Neuromuscular Disorders | MuSK-positive MG with thymus hyperplasia presenting with dropped head syndrome |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00869953 | MESTINON-SR | PYRIDOSTIGMINE BROMIDE | Marketed |
| 00869961 | MESTINON | PYRIDOSTIGMINE BROMIDE | Marketed |
| 02495643 | RIVA-PYRIDOSTIGMINE | PYRIDOSTIGMINE BROMIDE | Marketed |
| 02508362 | JAMP PYRIDOSTIGMINE BROMIDE | PYRIDOSTIGMINE BROMIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The DINs in the table above are single-ingredient products; the table shows the current status of each in the DPD.

<!-- review:begin ca-lic-20261201s-pyridostigmine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All four are valid single-ingredient products." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-pyridostigmine-1 -->

---

<!-- review:begin ca-lsmpc-20261225-pyridostigmine-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for MESTINON-SR (DIN 00869953), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> MESTINON and MESTINON-SR are indicated for the symptomatic treatment of myasthenia gravis. In acute myasthenic crises where difficulty in breathing and swallowing is present, the parenteral form should be used. The patient can be transferred to the oral form as soon as it can be tolerated.

Source: [MESTINON-SR — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00052033.PDF), section 1 INDICATIONS; DIN 00869953; product monograph date 2019-07-03; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-pyridostigmine-1 -->

<!-- review:begin ca-lsmpcfr-20261225-pyridostigmine-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for MESTINON-SR (DIN 00869953), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> MESTINONMD et MESTINONMD-SR sont indiqués pour le traitement symptomatique de la myasthénie grave. Lors des crises aiguës de myasthénie où le patient a de la difficulté à respirer et à avaler, il faut utiliser la forme parentérale. Le patient peut ensuite prendre la forme dès qu'il est capable de la tolérer.

Source: [MESTINON-SR — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00052034.PDF), section 1 INDICATIONS (French product monograph); DIN 00869953; product monograph date 2019-07-03; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-pyridostigmine-1 -->

## Safety Considerations

- **Contraindication-related diseases (from the knowledge graph, not label text)**: kidney disease, pyoureter, asthma (including intrinsic and allergic asthma) and urinary tract obstruction.
- **Drug Interactions**: 78 interactions were identified. The 20 listed in the data compiled for this report are all rated Moderate. They include:
  - Corticosteroids: hydrocortisone, prednisone, prednisolone, dexamethasone, betamethasone, budesonide, triamcinolone
  - Anticholinergics and antispasmodics: atropine, scopolamine, hyoscyamine, glycopyrronium, dicyclomine, propantheline, trospium, methscopolamine, clidinium, mepenzolate
  - Aminoglycosides: neomycin, kanamycin, paromomycin

Please refer to the package insert for the full warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Proceed with Guardrails**

**Rationale:**
Pyridostigmine is already marketed in Canada and is a standard symptomatic treatment for myasthenia gravis. The predicted indication is a subtype of that use, and the pyridostigmine-specific evidence for this subgroup is observational only. No trials are registered.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications, which are currently missing
- Mechanism of action data from DrugBank
- Dosage form and approved indication details for the four Canadian licences
- Review of the knowledge-graph contraindications (asthma, urinary tract obstruction, kidney disease) in the target patient group
- Attention to MuSK-positive MG, where cholinesterase inhibitors may respond poorly or worsen symptoms

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Pryidostigmine Bromide (pyridostigmine bromide) prescribing information, Rising Pharma Holdings, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=beda905e-005a-439d-ac74-92db4e269780) |
| 2026-12-01 | „All four are valid single-ingredient products.“ → „The DINs in the table above are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for MESTINON-SR added as a quotation | Added a sourced section | [MESTINON-SR — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00052033.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for MESTINON-SR added as a quotation | Added a sourced section | [MESTINON-SR — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00052034.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

