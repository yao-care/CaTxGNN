---
layout: default
title: Levetiracetam
parent: Model Prediction Only (L5)
nav_order: 541
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "LEVETIRACETAM"
predicted_indications: ["beta-ketothiolase deficiency"]
description: "Levetiracetam: predicted new indication Beta-ketothiolase deficiency (evidence level L5). In Canada: at least 20 DINs"
---

# Levetiracetam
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

## Levetiracetam: Beta-ketothiolase deficiency
{: .text-alpha }

## One-Sentence Summary

Levetiracetam is an antiseizure medication, originally used to treat partial epilepsy.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Beta-ketothiolase deficiency |
| TxGNN Prediction Score | 0.9990 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs on record: at least 18; cancelled: 2) |
| Number of DINs | at least 20 |
| Recommended Decision | Proceed with Guardrails |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for levetiracetam: "The precise mechanism(s) by which levetiracetam exerts its antiepileptic effect is unknown. A saturable and stereoselective neuronal binding site in rat brain tissue has been described for levetiracetam. Experimental data indicate that this binding site is the synaptic vesicle protein SV2A, thought to be involved in the regulation of vesicle exocytosis." ([DailyMed: Keppra (levetiracetam) prescribing information, UCB, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c6d5784d-abf9-45fe-ac5a-d5c53bd50f7e), label version 2026-11-11; accessed 2026-11-19.) Based on the literature retrieved, levetiracetam binds synaptic vesicle protein 2A (SV2A) and modulates presynaptic neurotransmitter release. This reduces neuronal hyperexcitability and explains its established activity against partial seizures.

Partial epilepsy and status epilepticus are closely related. Status epilepticus is a prolonged seizure state in which the normal mechanisms that stop a seizure fail. A drug that dampens excessive neurotransmitter release can plausibly help stop such seizures, particularly when benzodiazepines have not worked.

This is supported by direct trial evidence. In the ESETT trial, levetiracetam, fosphenytoin and valproate showed comparable efficacy in benzodiazepine-refractory status epilepticus. Levetiracetam is therefore an equivalent option rather than a superior one.

The other predictions are weaker:
- **Startle epilepsy**: small add-on clinical studies and case reports (L3).
- **Audiogenic seizures**: animal models and one veterinary randomized trial in cats (L4).
- **Visual, micturition-induced, eating, thinking and reading seizures**: only indirect or keyword-matched literature (L4).
- **Orgasm-induced seizures and beta-ketothiolase deficiency**: prediction only, with no trials or literature (L5).

---

## Clinical Trial Evidence

Trials for status epilepticus (up to 10 most relevant shown):

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT01960075](https://clinicaltrials.gov/study/NCT01960075) | Phase 3 | Completed | 478 | ESETT: blinded comparison of fosphenytoin, valproic acid and levetiracetam in benzodiazepine-refractory status epilepticus |
| [NCT01150331](https://clinicaltrials.gov/study/NCT01150331) | Phase 3 | Completed | 203 | Pre-hospital IV levetiracetam plus clonazepam vs clonazepam alone in generalised tonic-clonic status epilepticus |
| [NCT02920060](https://clinicaltrials.gov/study/NCT02920060) | Phase 2 | Completed | 80 | Levetiracetam vs sodium valproate in children with refractory generalised convulsive status epilepticus |
| [NCT04926844](https://clinicaltrials.gov/study/NCT04926844) | Phase 2 | Completed | 144 | Levetiracetam plus midazolam in children with generalised convulsive status epilepticus |
| [NCT07046611](https://clinicaltrials.gov/study/NCT07046611) | Phase 2/3 | Recruiting | 124 | Ketamine plus levetiracetam vs levetiracetam alone as second-line therapy in children |
| [NCT06907173](https://clinicaltrials.gov/study/NCT06907173) | Phase 3 | Recruiting | 770 | KESETT: ketamine add-on to levetiracetam vs levetiracetam alone in established status epilepticus |
| [NCT06403150](https://clinicaltrials.gov/study/NCT06403150) | Phase 4 | Completed | 62 | Open-label levetiracetam vs fosphenytoin in convulsive status epilepticus |
| [NCT07052136](https://clinicaltrials.gov/study/NCT07052136) | Not applicable | Completed | 138 | Levetiracetam vs valproic acid in paediatric status epilepticus |
| [NCT07098728](https://clinicaltrials.gov/study/NCT07098728) | Not applicable | Recruiting | 180 | IV levetiracetam vs phenobarbital in children with prolonged seizures unresponsive to benzodiazepines |
| [NCT00362141](https://clinicaltrials.gov/study/NCT00362141) | Phase 2 | Unknown | 12 | Safety and tolerability of add-on levetiracetam in status epilepticus |

No clinical trials are registered for the other predicted indications.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [31774955](https://pubmed.ncbi.nlm.nih.gov/31774955/) | 2019 | RCT | N Engl J Med | Three anticonvulsants compared for benzodiazepine-refractory status epilepticus |
| [32203691](https://pubmed.ncbi.nlm.nih.gov/32203691/) | 2020 | RCT secondary analysis | Lancet | ESETT results by age group for levetiracetam, fosphenytoin and valproate |
| [33190679](https://pubmed.ncbi.nlm.nih.gov/33190679/) | 2020 | RCT | Health Technol Assess | EcLiPSE: levetiracetam as an alternative to phenytoin in children with convulsive status epilepticus |
| [38580318](https://pubmed.ncbi.nlm.nih.gov/38580318/) | 2024 | Review | Semin Neurol | Phenytoin, valproic acid and levetiracetam appear to have similar safety and efficacy in urgent-phase status epilepticus |
| [35963261](https://pubmed.ncbi.nlm.nih.gov/35963261/) | 2022 | Phase 3 RCT | Lancet Neurol | PEACH: prophylactic levetiracetam after intracerebral haemorrhage (seizure prevention) |
| [32385134](https://pubmed.ncbi.nlm.nih.gov/32385134/) | 2020 | RCT | Pediatrics | Levetiracetam vs phenobarbital for neonatal seizures |
| [18486495](https://pubmed.ncbi.nlm.nih.gov/18486495/) | 2008 | Clinical study | Seizure | Add-on levetiracetam in startle epilepsy: efficacy and tolerability |
| [17401745](https://pubmed.ncbi.nlm.nih.gov/17401745/) | 2007 | Clinical study | J Neurol | Effect of levetiracetam in startle disease |
| [26690830](https://pubmed.ncbi.nlm.nih.gov/26690830/) | 2017 | Veterinary RCT | J Feline Med Surg | Levetiracetam vs phenobarbital in cats with audiogenic reflex seizures |
| [22386591](https://pubmed.ncbi.nlm.nih.gov/22386591/) | 2012 | Case series | Epilepsy Behav | Good response to levetiracetam in reading epilepsy (three patients) |

---

## Canada Market Information

Dosage form and approved indication text were not available.

<!-- review:begin ca-lic-20261105-levetiracetam-1 -->

> **Review correction (2026-11-05)**: Originally stated: "There are 20 valid single-ingredient authorizations. Dosage form and approved indication text were not available." Removed: the number or status of DINs stated here did not match the Health Canada DPD data (the Health Canada Drug Product Database as of 2026-11-05). Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261105-levetiracetam-1 -->

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02285924 | APO-LEVETIRACETAM | LEVETIRACETAM | Marketed |
| 02296136 | PMS-LEVETIRACETAM | LEVETIRACETAM | Marketed |
| 02311372 | PRO-LEVETIRACETAM - 250 | LEVETIRACETAM | Marketed |
| 02353342 | LEVETIRACETAM | LEVETIRACETAM | Marketed |
| 02353350 | LEVETIRACETAM | LEVETIRACETAM | Marketed |
| 02353369 | LEVETIRACETAM | LEVETIRACETAM | Marketed |
| 02375249 | AURO-LEVETIRACETAM | LEVETIRACETAM | Marketed |
| 02442388 | MINT-LEVETIRACETAM | LEVETIRACETAM | Marketed |
| 02442418 | MINT-LEVETIRACETAM | LEVETIRACETAM | Marketed |
| 02461986 | SANDOZ LEVETIRACETAM | LEVETIRACETAM | Marketed |
| 02462028 | SANDOZ LEVETIRACETAM | LEVETIRACETAM | Marketed |
| 02485192 | AG-LEVETIRACETAM | LEVETIRACETAM | Marketed |
| 02485206 | AG-LEVETIRACETAM | LEVETIRACETAM | Marketed |
| 02490447 | PDP-LEVETIRACETAM | LEVETIRACETAM | Marketed |
| 02504553 | JAMP LEVETIRACETAM TABLETS | LEVETIRACETAM | Marketed |
| 02504561 | JAMP LEVETIRACETAM TABLETS | LEVETIRACETAM | Marketed |
| 02504588 | JAMP LEVETIRACETAM TABLETS | LEVETIRACETAM | Marketed |
| 02515318 | PHARMA-LEVETIRACETAM | LEVETIRACETAM | Marketed |
| 02524562 | M-LEVETIRACETAM | LEVETIRACETAM | Cancelled post market |
| 02524570 | M-LEVETIRACETAM | LEVETIRACETAM | Cancelled post market |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

The data contain only part of the DINs for this ingredient; the list may be incomplete.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-levetiracetam-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for APO-LEVETIRACETAM (DIN 02285924), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> APO-LEVETIRACETAM (levetiracetam) is indicated as adjunctive therapy in the management of adult (> 18 years of age) patients with epilepsy who are not satisfactorily controlled by conventional therapy.

Source: [APO-LEVETIRACETAM — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00070544.PDF), section 1 INDICATIONS; DIN 02285924; product monograph date 2023-05-01; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-levetiracetam-1 -->

<!-- review:begin ca-lsmpcfr-20261225-levetiracetam-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for APO-LEVETIRACETAM (DIN 02285924), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> APO-LEVETIRACETAM (lévétiracétam) est indiqué comme traitement adjuvant chez les patients adultes (> 18 ans) épileptiques dont les crises ne sont pas contrôlées de manière satisfaisante par la thérapie conventionnelle.

Source: [APO-LEVETIRACETAM — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082660.PDF), section 1 INDICATIONS (French product monograph); DIN 02285924; product monograph date 2023-05-01; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-levetiracetam-1 -->

## Safety Considerations

Package insert warnings and contraindications were not available. Please refer to the package insert for safety information.

- **Disease-level cautions from the knowledge graph** (not label text): kidney disease, liver disease, gallbladder disease, anxiety and related disorders, psychotic and other mental disorders, and blood-count abnormalities (neutropenia, agranulocytosis, leukopenia, pancytopenia).
- **Drug interactions**: 100 interactions were found. The seven rated Moderate involve morphine (including liposomal), opium, dronabinol, nabilone, metoclopramide and sibutramine. Others, such as pantoprazole, metformin and vancomycin, are rated Unknown.
- **Literature-reported adverse effects**: seizure aggravation, hyponatremia, gingival hyperplasia and irritability have been reported.

---

## Conclusion and Next Steps

**Decision: Proceed with Guardrails** (for status epilepticus)

**Rationale:**
- Two Phase 3 randomized trials, including the large ESETT trial, support levetiracetam in status epilepticus.
- Levetiracetam performed comparably to alternatives rather than better, and many levetiracetam products are listed in the Health Canada Drug Product Database (DPD).
- Results may vary by age and cause.
- Startle epilepsy and audiogenic seizures could be treated as research questions. The remaining predictions should be on Hold.

<!-- review:begin ca-lic-20261201s-levetiracetam-1 -->

> **Review correction (2026-12-01)**: Originally stated: "and it is widely marketed in Canada (20 DINs)." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-levetiracetam-1 -->

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications
- Mechanism of action data from DrugBank
- Confirmation of whether status epilepticus is already covered by the Canadian labelled indications, and the approved dosage forms and routes (particularly IV)
- Dosing and monitoring guidance by age group and cause, following local guidelines
- Direct human evidence for reflex-seizure predictions before further consideration

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "There are 20 valid single-ingredient authorizations" | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-11-19 | "Detailed mechanism of action data were not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Keppra (levetiracetam) prescribing information, UCB, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c6d5784d-abf9-45fe-ac5a-d5c53bd50f7e) |
| 2026-12-01 | „and it is widely marketed in Canada (20 DINs).“ → „and many levetiracetam products are listed in the Health Canada Drug Product Database (DP…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for APO-LEVETIRACETAM added as a quotation | Added a sourced section | [APO-LEVETIRACETAM — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00070544.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for APO-LEVETIRACETAM added as a quotation | Added a sourced section | [APO-LEVETIRACETAM — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00082660.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

