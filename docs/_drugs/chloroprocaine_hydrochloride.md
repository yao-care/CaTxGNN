---
layout: default
title: Chloroprocaine Hydrochloride
parent: Model Prediction Only (L5)
nav_order: 204
evidence_level: L5
indication_count: 1
drugbank_id: DB01161
monitor_inn: "Chloroprocaine"
predicted_indications: ["cauda equina syndrome"]
last_modified_at: 2026-12-22
description: "Chloroprocaine Hydrochloride: predicted new indication Cauda equina syndrome (evidence level L5). In Canada: 1 DIN (1 marketed)"
---

# Chloroprocaine Hydrochloride
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **1** 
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

## Chloroprocaine Hydrochloride: Cauda equina syndrome
{: .text-alpha }

## One-Sentence Summary

Chloroprocaine hydrochloride is a short-acting local anesthetic. The TxGNN model predicts it for **cauda equina syndrome**, but the data compiled for this report show **no clinical trials** and **4 publications**, none of which supports a therapeutic benefit. The literature instead describes cauda equina syndrome as a *complication* of spinal anesthesia, so this prediction is most likely a reversed causal signal and not a true repurposing opportunity.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Cauda equina syndrome |
| TxGNN Prediction Score | 0.9901 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for chloroprocaine hydrochloride: "Chloroprocaine, like other local anesthetics, blocks the generation and the conduction of nerve impulses, presumably by increasing the threshold for electrical excitation in the nerve, by slowing the propagation of the nerve impulse and by reducing the rate of rise of the action potential. In general, the progression of anesthesia is related to the diameter, myelination and conduction velocity of affected nerve fibers." ([DailyMed: Nesacaine (chloroprocaine hydrochloride) prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a844e68a-1462-40e4-be5e-f56214906eb9), label version 2022-09-01; accessed 2026-12-21.) Based on general pharmacology, chloroprocaine is a short-acting ester local anesthetic that blocks voltage-gated sodium channels and thereby blocks nerve conduction.

This mechanism does not provide a plausible way to treat cauda equina syndrome. The condition results from compression or injury of the lumbosacral nerve roots and generally requires decompression, not nerve blockade. The high score (0.9901) most likely reflects a link in which the drug is associated with the condition as an adverse event. Intrathecal local anesthetics, including chloroprocaine formulations containing preservatives or given at high doses, have been reported to cause cauda equina syndrome as a neurotoxic complication. The causal direction appears reversed (the drug may cause the condition), so the prediction cannot be considered a credible therapeutic signal.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [22236346](https://pubmed.ncbi.nlm.nih.gov/22236346/) | 2012 | RCT | Acta Anaesthesiol Scand | Chloroprocaine compared with lidocaine (both with fentanyl) for selective spinal anesthesia in outpatient transurethral prostatectomy; addresses anesthesia, not cauda equina syndrome |
| [23320599](https://pubmed.ncbi.nlm.nih.gov/23320599/) | 2013 | Review | Acta Anaesthesiol Scand | Use of 2-chloroprocaine for spinal anesthesia as an alternative to lidocaine, which carries a risk of transient neurologic symptoms; notes neurologic sequelae after large doses of preservative-containing chloroprocaine |
| [11368250](https://pubmed.ncbi.nlm.nih.gov/11368250/) | 2001 | Review | Drug Safety | Complications of regional anesthesia (failure, neural injury, local anesthetic toxicity) and their prevention |
| [9338907](https://pubmed.ncbi.nlm.nih.gov/9338907/) | 1997 | Case report | Regional Anesthesia | Two cases of cauda equina syndrome after spinal-epidural anesthesia; earlier reports implicate lidocaine, chloroprocaine and procaine as possible causes |

None of these studies shows a treatment benefit of chloroprocaine for cauda equina syndrome. Those that mention the condition describe it as a harm associated with spinal anesthesia.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02551063 | CLOROTEKAL | CHLOROPROCAINE HYDROCHLORIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

## Safety Considerations

- **Neurotoxicity signal:** The literature compiled for this report links intrathecal local anesthetics, including chloroprocaine (particularly preservative-containing formulations or high doses), to cauda equina syndrome and transient neurologic symptoms.

Please refer to the package insert for further safety information, including warnings, contraindications and drug interactions.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
No study supports chloroprocaine as a treatment for cauda equina syndrome, and the available literature points the other way: the condition is a recognized complication of intrathecal local anesthetics. With no clinical trials and no direct supporting study, the evidence level is L5 (model prediction only), and the high score appears to reflect an adverse-event association.

**To proceed, the following is needed:**
- Confirmation that the prediction does not simply reflect an adverse-event relationship (reversed causality)
- Mechanism of action data to assess any plausible therapeutic link
- Health Canada package insert warnings and contraindications
- Any direct clinical evidence in cauda equina syndrome; none is currently identified

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Nesacaine (chloroprocaine hydrochloride) prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a844e68a-1462-40e4-be5e-f56214906eb9) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

