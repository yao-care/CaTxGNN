---
layout: default
title: Ephedrine Sulfate
parent: Model Prediction Only (L5)
nav_order: 394
evidence_level: L5
indication_count: 2
drugbank_id: DB01364
monitor_inn: "Ephedrine"
predicted_indications: ["nasal cavity disease", "trigeminal autonomic cephalalgia"]
last_modified_at: 2026-12-22
description: "Ephedrine Sulfate: predicted new indication Nasal cavity disease (evidence level L5). In Canada: 1 DIN (1 marketed)"
---

# Ephedrine Sulfate
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **2** 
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

## Ephedrine Sulfate: Nasal cavity disease
{: .text-alpha }

## One-Sentence Summary

Ephedrine sulfate is a mixed-acting sympathomimetic that has one injectable product licensed in Canada.
The TxGNN model predicts it may be useful for **nasal cavity disease** (prediction score 0.9990).
The supporting evidence is thin: **no registered clinical trials** and **2 publications**, both of which study ephedrine only as part of a combination.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Nasal cavity disease |
| TxGNN Prediction Score | 0.9990 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for ephedrine sulfate: "Ephedrine sulfate is a sympathomimetic amine that directly acts as an agonist at α- and β-adrenergic receptors and indirectly causes the release of norepinephrine from sympathetic neurons. Pressor effects by direct alpha- and beta-adrenergic receptor activation are mediated by increases in arterial pressures, cardiac output, and peripheral resistance." ([DailyMed: Emerphed Pfs (ephedrine sulfate) prescribing information, Nexus Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=14601778-93ac-43ec-b66b-5a942317133f), label version 2024-09-16; accessed 2026-12-21.) The following is based on its generally known pharmacology. Ephedrine acts directly on alpha- and beta-adrenergic receptors and also indirectly, by releasing norepinephrine. Alpha-1-mediated constriction of the blood vessels in the nasal lining can reduce swelling and congestion. This makes a benefit in nasal conditions such as rhinitis mechanistically plausible.

The high score is consistent with this pharmacology. However, the mechanistic link is inferred and is not confirmed by the data compiled for this report. Ephedrine is also known as a nasal decongestant in general practice. The prediction may therefore reflect a use close to existing practice rather than a truly new one. The local licence record for the injectable product does not document it.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [11789239](https://pubmed.ncbi.nlm.nih.gov/11789239/) | 2000 | Preliminary clinical observation (uncontrolled) | Zhongguo Zhong Xi Yi Jie He Za Zhi | Observation of a compound rhinitis spray in chronic rhinitis. Ephedrine is not clearly isolated as the active component, so the findings cannot be attributed to ephedrine alone. |
| [14211229](https://pubmed.ncbi.nlm.nih.gov/14211229/) | 1964 | Experimental clinical testing | Svenska Lakartidningen | Experimental testing in the nasal cavity of N-hydroxyethylpromethazine chloride combined with ephedrine hydrochloride. No abstract is available, and the effect of ephedrine alone cannot be separated out. |

Both publications involve combination products, are small or old, and lack controls. Neither directly shows that ephedrine alone is effective for nasal cavity disease.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00876534 | EPHEDRINE SULFATE INJECTION USP | EPHEDRINE SULFATE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

## Safety Considerations

Please refer to the package insert for safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is high, and the vasoconstrictor mechanism is plausible. However, no cited study directly evaluates ephedrine alone in nasal cavity disease, so the evidence level is L5. The only Canadian product is an injectable, and the safety data needed for screening is missing.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications, which are currently the blocking gap for safety screening
- Mechanism-of-action data from a drug database
- Controlled clinical studies of ephedrine alone in a defined nasal condition such as rhinitis
- An assessment of route and formulation, since the only local product is an injection and no nasal formulation is recorded
- A review of cardiovascular and central nervous system effects of sympathomimetic exposure for any new use

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism-of-action data for ephedrine sulfate is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Emerphed Pfs (ephedrine sulfate) prescribing information, Nexus Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=14601778-93ac-43ec-b66b-5a942317133f) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

