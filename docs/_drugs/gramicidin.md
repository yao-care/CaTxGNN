---
layout: default
title: Gramicidin
parent: Model Prediction Only (L5)
nav_order: 515
evidence_level: L5
indication_count: 10
drugbank_id: DB00027
monitor_inn: "Gramicidin D"
predicted_indications: ["postinfectious vasculitis", "post-bacterial disorder", "post-infectious syndrome", "infective urethral stricture", "Chagas cardiomyopathy", "infection-related hemolytic uremic syndrome", "otitis externa", "tinea corporis", "parasitic eyelid infestation", "ulcerative blepharitis"]
last_modified_at: 2026-12-23
description: "Gramicidin: predicted new indication Postinfectious vasculitis (evidence level L5). In Canada: 19 DINs (19 marketed)"
---

# Gramicidin
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **10** 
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

## Gramicidin: Postinfectious vasculitis
{: .text-alpha }

## One-Sentence Summary

Gramicidin is a channel-forming peptide antibiotic that disrupts bacterial membrane ion gradients, and in Canada it is found only in combination topical products.
The TxGNN model predicts it may be relevant to **postinfectious vasculitis**, with a score of 0.9982.
There are currently **no clinical trials and no publications** supporting this prediction, so it rests on model output alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Postinfectious vasculitis |
| TxGNN Prediction Score | 0.9982 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 19 of 19) |
| Number of DINs | 19 (marketed: 19) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

Detailed mechanism of action data is not available in the data compiled for this report. In general pharmacology, gramicidin is a channel-forming peptide antibiotic that disrupts ion gradients across bacterial membranes. Because of haemolysis and systemic toxicity, its clinical use is limited to topical application.

Postinfectious vasculitis is an immune-mediated condition that follows an infection. It is not an active bacterial infection, so a membrane-disrupting antibacterial peptide has no clear way to act on it. No plausible mechanism links gramicidin to this disease. The high TxGNN score (0.9982) is a model output only and is not backed by any trial or literature in the data compiled for this report.

Other predictions in the list (for example post-bacterial disorder, post-infectious syndrome and infection-related haemolytic uraemic syndrome) are similarly unsupported. For the last of these, gramicidin's known haemolytic effect raises a potential safety signal.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available.

---

## Canada Market Information

All 19 licences listed are combination products, so they do not describe how single-ingredient gramicidin is approved or marketed. No indication text, dosage form or manufacturer is recorded for them. Main examples:

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00550507 | TEVA-TRIACOMB | GRAMICIDIN; NEOMYCIN (NEOMYCIN SULFATE); NYSTATIN; TRIAMCINOLONE ACETONIDE | Marketed |
| 00701785 | OPTIMYXIN | GRAMICIDIN; POLYMYXIN B (POLYMYXIN B SULFATE) | Marketed |
| 00717002 | VIADERM KC CRM | GRAMICIDIN; NEOMYCIN (NEOMYCIN SULFATE); NYSTATIN; TRIAMCINOLONE ACETONIDE | Marketed |
| 00717029 | VIADERM KC ONT | GRAMICIDIN; NEOMYCIN (NEOMYCIN SULFATE); NYSTATIN; TRIAMCINOLONE ACETONIDE | Marketed |
| 02022818 | THERADERM CREAM | GRAMICIDIN; NEOMYCIN (NEOMYCIN SULFATE); NYSTATIN; TRIAMCINOLONE ACETONIDE | Marketed |
| 02224623 | SOFRACORT | DEXAMETHASONE (DEXAMETHASONE SODIUM METASULPHOBENZOATE); FRAMYCETIN SULFATE; GRAMICIDIN | Marketed |
| 02224860 | SOFRAMYCIN NASAL SPRAY | FRAMYCETIN SULFATE; GRAMICIDIN; PHENYLEPHRINE HYDROCHLORIDE | Marketed |
| 02230844 | POLYSPORIN ANTIBIOTIC CREAM | GRAMICIDIN; POLYMYXIN B (POLYMYXIN B SULFATE) | Marketed |
| 02237226 | POLYSPORIN TRIPLE ANTIBIOTIC OINTMENT | BACITRACIN ZINC; GRAMICIDIN; POLYMYXIN B (POLYMYXIN B SULFATE) | Marketed |
| 02239156 | POLYSPORIN EYE AND EAR DROPS STERILE | GRAMICIDIN; POLYMYXIN B (POLYMYXIN B SULFATE) | Marketed |
| 02239201 | POLYSPORIN PLUS PAIN RELIEF | GRAMICIDIN; LIDOCAINE HYDROCHLORIDE; POLYMYXIN B (POLYMYXIN B SULFATE) | Marketed |
| 02240568 | POLYSPORIN COMPLETE | BACITRACIN ZINC; GRAMICIDIN; LIDOCAINE; POLYMYXIN B (POLYMYXIN B SULFATE) | Marketed |
| 02246693 | TRIPLE ANTIBIOTIC OINTMENT | BACITRACIN ZINC; GRAMICIDIN; POLYMYXIN B (POLYMYXIN B SULFATE) | Marketed |
| 02248189 | POLYSPORIN FOR KIDS | GRAMICIDIN; LIDOCAINE HYDROCHLORIDE; POLYMYXIN B (POLYMYXIN B SULFATE) | Marketed |
| 02304457 | ANTIBIOTIC PLUS PAIN RELIEF CREAM | GRAMICIDIN; LIDOCAINE HYDROCHLORIDE; POLYMYXIN B SULFATE | Marketed |
| 02304465 | COMPLETE ANTIBIOTIC OINTMENT | BACITRACIN ZINC; GRAMICIDIN; LIDOCAINE; POLYMYXIN B SULFATE | Marketed |
| 02315033 | ANTIBIOTIC CREAM FOR KIDS | GRAMICIDIN; LIDOCAINE HYDROCHLORIDE; POLYMYXIN B SULFATE | Marketed |
| 02317656 | ORIGINAL ANTIBIOTIC CREAM | GRAMICIDIN; POLYMYXIN B SULFATE | Marketed |
| 02552418 | SOOTHE ANTIBIOTIC DROPS | GRAMICIDIN; POLYMYXIN B SULFATE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

## Safety Considerations

Please refer to the package insert for safety information.

Note: gramicidin is known to cause haemolysis and has systemic toxicity, which is why it is restricted to topical use. This matters particularly for any proposed systemic indication.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no supporting trials or publications and no plausible mechanistic link, and gramicidin's systemic toxicity argues against use in a systemic immune-mediated disease. Evidence level is L5.

**To proceed, the following is needed:**
- Mechanism of action data (for example from DrugBank)
- Package insert warnings and contraindications from Health Canada
- Any targeted studies of gramicidin in postinfectious vasculitis (none currently identified)
- A route and safety assessment showing how a topical-only, haemolytic peptide could be used for this condition
## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

