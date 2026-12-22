---
layout: default
title: Donepezil Hydrochloride
parent: Model Prediction Only (L5)
nav_order: 352
evidence_level: L5
indication_count: 8
drugbank_id: DB00843
monitor_inn: "Donepezil"
predicted_indications: ["psychogenic movement disorders", "chronic tic disorder", "primary orthostatic tremor", "extrapyramidal and movement disease", "benign shuddering attacks", "tremor-nystagmus-duodenal ulcer syndrome", "benign paroxysmal tonic upgaze of childhood with ataxia", "lingual-facial-buccal dyskinesia"]
last_modified_at: 2026-12-22
description: "Donepezil Hydrochloride: predicted new indication Psychogenic movement disorders (evidence level L5). In Canada: at least 20 DINs"
---

# Donepezil Hydrochloride
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **8** 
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

## Donepezil Hydrochloride: Psychogenic movement disorders
{: .text-alpha }

## One-Sentence Summary

Donepezil hydrochloride is an acetylcholinesterase inhibitor that is currently marketed in Canada. The TxGNN model predicts it may be relevant to **psychogenic movement disorders**. However, there are **no registered clinical trials** and only **2 publications**, both case reports of movement abnormalities *caused* by donepezil. The evidence therefore does not support a therapeutic benefit at this time.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Psychogenic movement disorders |
| TxGNN Prediction Score | 0.9923 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs on record: at least 19; dormant: 1) |
| Number of DINs | at least 20 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for donepezil hydrochloride: "Current theories on the pathogenesis of the cognitive signs and symptoms of Alzheimer's disease attribute some of them to a deficiency of cholinergic neurotransmission. Donepezil hydrochloride is postulated to exert its therapeutic effect by enhancing cholinergic function." ([DailyMed: donepezil hydrochloride prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=41c095b6-acd9-4627-a813-bbca7ecafee5), label version 2026-11-19; accessed 2026-12-21.) Donepezil is known to be an acetylcholinesterase inhibitor, so it increases cholinergic signalling. In the striatum, a region central to movement control, cholinergic activity interacts closely with dopaminergic activity. This is the likely reason a network-based model links the drug to movement disorders.

The available literature does not support a benefit for psychogenic movement disorders. Both publications describe donepezil as a *cause* of abnormal movements, such as lateral trunk bending (Pisa syndrome) and cervical dystonia. These are consistent with excess cholinergic activity in the striatum. This is adverse-event evidence, not therapeutic evidence.

The high score probably reflects general proximity to movement disorders in the model's network, not a demonstrated treatment effect. No study in the data directly examines donepezil in psychogenic movement disorders, so the prediction remains unsupported by direct evidence.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [28104598](https://pubmed.ncbi.nlm.nih.gov/28104598/) | 2017 | Case report | Age and Ageing | Pisa syndrome (reversible lateral trunk bending) attributed to donepezil, possibly precipitated by pharmacokinetic interactions with commonly used medications. It went unrecognised at first, causing increasing disability and carer stress. |
| [20235482](https://pubmed.ncbi.nlm.nih.gov/20235482/) | 2010 | Case report | Rinsho Shinkeigaku (Clinical Neurology) | A woman with probable dementia with Lewy bodies developed severe cervical dystonia (antecollis, later laterocollis) on donepezil. It resolved after discontinuation and recurred on re-challenge. |

Both reports describe drug-induced movement abnormalities. Neither studies donepezil as a treatment.

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02232043 | ARICEPT | DONEPEZIL HYDROCHLORIDE | Marketed |
| 02232044 | ARICEPT | DONEPEZIL HYDROCHLORIDE | Marketed |
| 02322331 | PMS-DONEPEZIL | DONEPEZIL HYDROCHLORIDE (DONEPEZIL HYDROCHLORIDE MONOHYDRATE) | Marketed |
| 02322358 | PMS-DONEPEZIL | DONEPEZIL HYDROCHLORIDE (DONEPEZIL HYDROCHLORIDE MONOHYDRATE) | Marketed |
| 02328682 | SANDOZ DONEPEZIL | DONEPEZIL HYDROCHLORIDE | Marketed |
| 02340607 | TEVA-DONEPEZIL | DONEPEZIL HYDROCHLORIDE | Marketed |
| 02340615 | TEVA-DONEPEZIL | DONEPEZIL HYDROCHLORIDE | Marketed |
| 02362260 | APO-DONEPEZIL | DONEPEZIL HYDROCHLORIDE (DONEPEZIL HYDROCHLORIDE MONOHYDRATE) | Marketed |
| 02381508 | TARO-DONEPEZIL | DONEPEZIL HYDROCHLORIDE | Marketed |
| 02381516 | TARO-DONEPEZIL | DONEPEZIL HYDROCHLORIDE | Marketed |
| 02400588 | AURO-DONEPEZIL | DONEPEZIL HYDROCHLORIDE | Marketed |
| 02416417 | PRO-DONEPEZIL | DONEPEZIL HYDROCHLORIDE (DONEPEZIL HYDROCHLORIDE MONOHYDRATE) | Marketed |
| 02426846 | DONEPEZIL | DONEPEZIL HYDROCHLORIDE | Marketed |
| 02426854 | DONEPEZIL | DONEPEZIL HYDROCHLORIDE | Marketed |
| 02432684 | AG-DONEPEZIL | DONEPEZIL HYDROCHLORIDE | Marketed |
| 02432692 | AG-DONEPEZIL | DONEPEZIL HYDROCHLORIDE | Marketed |
| 02467453 | M-DONEPEZIL | DONEPEZIL HYDROCHLORIDE | Marketed |
| 02475278 | DONEPEZIL | DONEPEZIL HYDROCHLORIDE | Marketed |
| 02535386 | NRA-DONEPEZIL | DONEPEZIL HYDROCHLORIDE | Marketed |
| 02362279 | APO-DONEPEZIL | DONEPEZIL HYDROCHLORIDE (DONEPEZIL HYDROCHLORIDE MONOHYDRATE) | Dormant |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

The data contain only part of the DINs for this ingredient; the list may be incomplete.

<!-- licenses:end -->

## Safety Considerations

Please refer to the package insert for safety information.

The two case reports above indicate that donepezil can provoke abnormal movements, including Pisa syndrome and cervical dystonia. This is a relevant concern for any use in people who already have a movement disorder.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
No clinical trial or publication directly studies donepezil in psychogenic movement disorders, so the evidence level is L5 despite the high model score of 0.9923. The only literature found reports donepezil causing movement abnormalities, which argues against a therapeutic role.

**To proceed, the following is needed:**
- Studies or clinical data in patients with psychogenic (functional) movement disorders that show a therapeutic signal
- Mechanism of action data to assess whether cholinergic augmentation could plausibly help this condition
- Safety information from the Canadian package insert, with particular attention to movement-related adverse effects

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: donepezil hydrochloride prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=41c095b6-acd9-4627-a813-bbca7ecafee5) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

