---
layout: default
title: Ephedrine
parent: Moderate Evidence (L3-L4)
nav_order: 335
drugbank_id: DB01364
evidence_level: L4
indication_count: 2
last_modified_at: 2026-11-24
monitor_inn: "Ephedrine"
predicted_indications: ["nasal cavity disease", "trigeminal autonomic cephalalgia"]
description: "Ephedrine: predicted new indication Nasal cavity disease (evidence level L4). In Canada: 1 DIN (1 marketed)"
---

# Ephedrine
{: .fs-9 }

Evidence Level: **L4** | Predicted Indications: **2** 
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

## Ephedrine: Nasal cavity disease
{: .text-alpha }

## One-Sentence Summary

Ephedrine is a sympathomimetic originally used for upper respiratory conditions such as allergic rhinitis, vasomotor rhinitis, bronchitis, pharyngitis and the common cold.
The TxGNN model predicts it may be effective for **nasal cavity disease**, but the support is thin: **no registered clinical trials** and only **2 older, low-tier publications**. This prediction is largely a restatement of its existing rhinitis-related uses rather than a clearly novel repurposing signal.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Nasal cavity disease |
| TxGNN Prediction Score | 0.9990 |
| Evidence Level | L4 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for ephedrine: "Ephedrine sulfate is a sympathomimetic amine that directly acts as an agonist at α- and β-adrenergic receptors and indirectly causes the release of norepinephrine from sympathetic neurons. Pressor effects by direct alpha- and beta-adrenergic receptor activation are mediated by increases in arterial pressures, cardiac output, and peripheral resistance." ([DailyMed: Emerphed Pfs (ephedrine sulfate) prescribing information, Nexus Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=14601778-93ac-43ec-b66b-5a942317133f), label version 2024-09-16; accessed 2026-11-19.) Based on known pharmacology, ephedrine is a sympathomimetic with alpha-adrenergic agonist activity and indirect norepinephrine release. This causes vasoconstriction of the nasal mucosa and decongestion.

"Nasal cavity disease" is a broad term that overlaps heavily with ephedrine's existing indications (rhinitis, vasomotor rhinitis, nasopharyngitis). The high TxGNN score (0.999) is consistent with this overlap. Because the term is largely redundant with established uses, it should be viewed as a research question rather than a genuinely new indication.

Two other predictions were also generated, both with weaker support:
- **Trigeminal autonomic cephalalgia** (score 0.9934, Evidence Level L5): the link is indirect and no mechanistic or clinical evidence was found. Ephedrine's cardiovascular stimulation (hypertension, tachycardia) is also a safety concern in this population.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [14211229](https://pubmed.ncbi.nlm.nih.gov/14211229/) | 1964 | Clinical study | Svenska lakartidningen | Experimental clinical testing of N-hydroxyethylpromethazine chloride (Aprobit) combined with ephedrine hydrochloride in the nasal cavity; no abstract available |
| [11789239](https://pubmed.ncbi.nlm.nih.gov/11789239/) | 2000 | Preliminary clinical observation | Zhongguo Zhong xi yi jie he za zhi | Preliminary observation of a rhinitis spray in chronic rhinitis; the formulation composition is not confirmed from the title |

Both publications are low-tier and not clearly attributable to ephedrine alone.

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00876534 | EPHEDRINE SULFATE INJECTION USP | EPHEDRINE SULFATE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

## Safety Considerations

- **Conditions flagged as contraindications in the knowledge graph** (these come from a knowledge graph, not from label text):
  - Cardiovascular: hypertension, hypertensive disorder, congestive heart failure
  - Respiratory: chronic obstructive pulmonary disease (including severe early-onset COPD)
  - Neurological and psychiatric: epilepsy, anxiety disorder, neurotic disorder, dysthymic disorder, psychotic disorder, schizophreniform disorder, schizoaffective disorder, mental disorder
  - Hepatic, renal, biliary and pancreatic: liver failure, liver disease, kidney disease, pyoureter, gallbladder disease, pancreatitis
  - Gastrointestinal: gastric ulcer, peptic ulcer disease, inflammatory bowel disease
  - Endocrine and metabolic: hypothyroidism, myxedema, congenital hypothyroidism, porphyria (including inherited porphyria and porphyrin metabolism disease)
  - Other: thrombocytopenia, open-angle glaucoma
- **Drug Interactions**: 100 interactions were identified, of which 20 are listed in the data compiled for this report. Major-level interactions include:
  - Tramadol
  - Amitriptyline
  - Bupropion
  - Methylene blue

  Moderate-level interactions include:
  - Beta-blockers (acebutolol, atenolol)
  - Beta-agonists (formoterol, salbutamol, arformoterol)
  - Stimulants (methylphenidate, amphetamine, atomoxetine)
  - Antidiabetic agents (metformin, acarbose, alogliptin, albiglutide)

  Morphine and ascorbic acid have minor interactions.

Package insert warnings and contraindications for the Canadian product were not available. Please refer to the package insert for authoritative safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by the model score and two old, low-tier publications, with no registered trials. "Nasal cavity disease" largely duplicates existing rhinitis-related uses, so it is not a clearly novel repurposing opportunity. The only Canadian product is an injection, which is not an obvious fit for nasal conditions. Many knowledge-graph contraindications (especially cardiovascular) also call for caution.

**To proceed, the following is needed:**
- Canadian package insert warnings and contraindications (a blocking gap for safety screening)
- Mechanism of action data
- A more specific disease definition, to separate genuinely new uses from existing rhinitis-related indications
- Route and formulation compatibility assessment (an injectable product versus nasal or oral delivery)
- Higher-quality clinical evidence, such as controlled trials of ephedrine alone in a defined nasal condition

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Emerphed Pfs (ephedrine sulfate) prescribing information, Nexus Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=14601778-93ac-43ec-b66b-5a942317133f) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

