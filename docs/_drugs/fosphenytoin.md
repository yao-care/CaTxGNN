---
layout: default
title: Fosphenytoin
parent: Model Prediction Only (L5)
nav_order: 415
drugbank_id: DB01320
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
monitor_inn: "Fosphenytoin"
predicted_indications: ["conjunctivitis", "nephrogenic syndrome of inappropriate antidiuresis", "Tourette syndrome", "manic bipolar affective disorder", "myositis fibrosa", "idiopathic granulomatous myositis", "fibromyalgia"]
description: "Fosphenytoin: predicted new indication Conjunctivitis (evidence level L5). In Canada: 1 DIN (1 marketed)"
---

# Fosphenytoin
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **7** 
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

## Fosphenytoin: Conjunctivitis
{: .text-alpha }

## One-Sentence Summary

Fosphenytoin is an intravenous prodrug of phenytoin, originally used to treat epilepsy and status epilepticus.
The TxGNN model predicts it may be effective for **conjunctivitis**, but this is a TxGNN model (deep learning) prediction only, with **0 clinical trials** and **0 publications** supporting it.
Among the other predicted indications, only manic bipolar affective disorder has any published evidence (1 small publication).

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Conjunctivitis |
| TxGNN Prediction Score | 0.9936 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for fosphenytoin: "Fosphenytoin is a prodrug of phenytoin and accordingly, its anticonvulsant effects are attributable to phenytoin. The precise mechanism by which phenytoin exerts its therapeutic effect has not been established but is thought to involve the voltage-dependent blockade of membrane sodium channels resulting in a reduction in sustained high-frequency neuronal discharges." ([DailyMed: Cerebyx (fosphenytoin sodium) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d4c36fad-0ba2-4cd4-9c5e-dcf843f38a5a), label version 2025-08-28; accessed 2026-11-19.) Fosphenytoin is a prodrug of phenytoin, a voltage-gated sodium channel blocker, and its efficacy in seizure control is established.

For conjunctivitis, there is no clear mechanistic link. Conjunctivitis is typically infectious or allergic/inflammatory, and sodium channel blockade has no established role in it. The high score (0.9936) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. Phenytoin is also associated with hypersensitivity reactions, which could plausibly worsen ocular inflammatory conditions.

**Other predicted indications (for reference):**

| Predicted Indication | Score | Evidence Level | Assessment |
|------|------|------|------|
| Nephrogenic syndrome of inappropriate antidiuresis | 0.9928 | L5 | No action on the V2 receptor pathway; phenytoin can cause SIADH-like hyponatremia, which argues against benefit |
| Tourette syndrome | 0.9922 | L5 | No established rationale; IV dosing and cardiac monitoring are impractical for a chronic tic disorder |
| Manic bipolar affective disorder | 0.9918 | L5 | Plausible class-level rationale, since other anticonvulsants are mood stabilizers; one small publication; research question |
| Myositis fibrosa | 0.9902 | L5 | No identified mechanistic link |
| Idiopathic granulomatous myositis | 0.9902 | L5 | No immunomodulatory role; same score as myositis fibrosa suggests a similarity the TxGNN model (deep learning) learned between related diseases, not biological evidence |
| Fibromyalgia | 0.9902 | L5 | Loose class-level rationale only; IV dosing is a poor fit for chronic pain |

---

## Clinical Trial Evidence

Currently no related clinical trials registered for conjunctivitis (nor for any of the other predicted indications).

---

## Literature Evidence

Currently no related literature available for conjunctivitis.

For reference, the only publication retrieved across all predicted indications relates to manic bipolar affective disorder:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [12716241](https://pubmed.ncbi.nlm.nih.gov/12716241/) | 2003 | Small pilot study / case report (to be verified from full text) | The Journal of Clinical Psychiatry | Tested the hypothesis that high-dose intravenous fosphenytoin might be acutely antimanic, using a prodrug with fewer cardiac and local vein side effects than phenytoin |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02230988 | CEREBYX | FOSPHENYTOIN SODIUM | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-fosphenytoin-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for CEREBYX (DIN 02230988), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> CEREBYX (Fosphenytoin Sodium Injection) is indicated for:
> • short-term parenteral administration when other means of phenytoin administration are unavailable, inappropriate or deemed less advantageous.

Source: [CEREBYX — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00078109.PDF), section 1 INDICATIONS; DIN 02230988; product monograph date 2024-12-20; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-fosphenytoin-1 -->

<!-- review:begin ca-lsmpcfr-20261225-fosphenytoin-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for CEREBYX (DIN 02230988), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> CEREBYX (injection de fosphénytoïne sodique) est indiqué pour :
> • l’administration parentérale à court terme lorsque les autres moyens d’administration de la phénytoïne ne sont pas disponibles, inappropriés ou jugés moins avantageux.

Source: [CEREBYX — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00078500.PDF), section 1 INDICATIONS (French product monograph); DIN 02230988; product monograph date 2024-12-20; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-fosphenytoin-1 -->

## Safety Considerations

**Knowledge-graph contraindication signals** (from drug-disease contraindication edges, not label text):

- **Cardiac and conduction:** long QT syndrome (including familial), torsades de pointes, sudden cardiac arrest, heart conduction disease, atrioventricular block, Adams-Stokes syndrome, hypotensive disorder
- **Haematological:** thrombocytopenia, leukopenia, pancytopenia, agranulocytosis, neutropenia (including congenital and cyclic forms), lymphatic system disease
- **Organ function:** kidney disease, liver disease, gallbladder disease, pyoureter
- **Other:** systemic lupus erythematosus (including paediatric), substance abuse/dependence, hyperphosphatemia

**Drug Interactions:** The interaction screen returned 100 interactions. Examples:
- **Major:** cimetidine, eliglustat
- **Moderate:** acarbose, famotidine, ranitidine, doxycycline, hydrocortisone, betamethasone, clarithromycin, aprepitant, canagliflozin, dulaglutide, and others
- **Minor:** acetylsalicylic acid

Package insert warnings and contraindications from Health Canada were not available. Please refer to the package insert for full safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The conjunctivitis prediction rests on the model score alone. There are no trials or publications, no plausible mechanism, and a possible hypersensitivity concern. The same applies to most of the other predicted indications. Manic bipolar affective disorder is the only one with a plausible rationale and a (small, preliminary) publication, and it could be considered a research question.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Mechanism of action data
- Full-text review of PMID 12716241 to confirm study design and results if the mania direction is pursued
- Route compatibility assessment, since fosphenytoin is given intravenously and chronic or ocular conditions may need other routes
- Any preclinical or clinical evidence supporting a role in conjunctivitis

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Cerebyx (fosphenytoin sodium) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d4c36fad-0ba2-4cd4-9c5e-dcf843f38a5a) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for CEREBYX added as a quotation | Added a sourced section | [CEREBYX — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00078109.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for CEREBYX added as a quotation | Added a sourced section | [CEREBYX — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00078500.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

