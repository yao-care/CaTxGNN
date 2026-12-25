---
layout: default
title: Phenytoin
parent: Model Prediction Only (L5)
nav_order: 733
drugbank_id: DB00252
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
monitor_inn: "PHENYTOIN"
predicted_indications: ["trigeminal nerve neoplasm", "trigeminal neuralgia", "beta-ketothiolase deficiency"]
description: "Phenytoin: predicted new indication Trigeminal nerve neoplasm (evidence level L5). In Canada: 8 DINs (7 marketed, 1 dormant)"
---

# Phenytoin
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

## Phenytoin: Trigeminal nerve neoplasm
{: .text-alpha }

## One-Sentence Summary

Phenytoin is an established antiseizure medication, originally used for epilepsy, including generalized tonic-clonic seizures, partial seizures, status epilepticus and Lennox-Gastaut syndrome.
The TxGNN model predicts it may be effective for **trigeminal nerve neoplasm** (top-ranked prediction), but there are **0 clinical trials** and only **2 publications**, neither of which addresses a tumour.
The more clinically credible direction among the predictions is **trigeminal neuralgia**, which has literature support (L3) but is not a tumour indication.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Trigeminal nerve neoplasm |
| TxGNN Prediction Score | 0.9999 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 7 of 8; dormant: 1) |
| Number of DINs | 8 (marketed: 7) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for phenytoin: "The precise mechanism by which phenytoin exerts its therapeutic effect has not been established but is thought to involve the voltage-dependent blockade of membrane sodium channels resulting in a reduction in sustained high-frequency neuronal discharges." ([DailyMed: Extended Phenytoin Sodium (phenytoin sodium) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=363cd347-d25e-42b9-9ce7-30642f3cb353), label version 2026-06-25; accessed 2026-11-19.) Based on general pharmacology, phenytoin is a voltage-gated sodium channel blocker that stabilizes hyperexcitable neuronal membranes and limits seizure spread. Its efficacy in epilepsy is well established.

For the top-ranked prediction, **trigeminal nerve neoplasm**, there is no plausible mechanistic link between sodium channel blockade and tumor control. The two retrieved publications concern trigeminal neuralgia treatment and Sturge-Weber syndrome, not neoplasm. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. This prediction should be treated as a probable model artifact.

Other high-scoring predictions fall into three groups:
- **Trigeminal neuralgia** (score 0.9997): this is the most credible new direction. Phenytoin shares the sodium-channel mechanism underlying carbamazepine's efficacy, and it appears as a second-line or acute option in the literature. Carbamazepine and oxcarbazepine remain first-line.
- **Beta-ketothiolase deficiency**: no mechanistic link, no trials, no literature; likely a model artifact. The score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

---

## Clinical Trial Evidence

Currently no related clinical trials registered for trigeminal nerve neoplasm.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [17997704](https://pubmed.ncbi.nlm.nih.gov/17997704/) | 2007 | Review | Expert Rev Neurother | Overview of medical and surgical treatments for trigeminal neuralgia; concerns neuralgia, not neoplasm |
| [9157801](https://pubmed.ncbi.nlm.nih.gov/9157801/) | 1997 | Case series | An Esp Pediatr | Experience with 14 Sturge-Weber syndrome cases; no tumour-treatment evidence for phenytoin |

For context, the trigeminal neuralgia prediction (not the headline prediction) is supported by items such as a 2022 retrospective analysis of 144 cases of intravenous lacosamide and phenytoin for acute exacerbations ([35469475](https://pubmed.ncbi.nlm.nih.gov/35469475/)), a 2020 retrospective cohort of IV phenytoin as rescue treatment ([32981076](https://pubmed.ncbi.nlm.nih.gov/32981076/)), and a 2017 appraisal of phenytoin and carbamazepine ([28761370](https://pubmed.ncbi.nlm.nih.gov/28761370/)). No randomized trials were identified in the data.

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00022772 | DILANTIN | PHENYTOIN SODIUM | Marketed |
| 00022780 | DILANTIN | PHENYTOIN SODIUM | Marketed |
| 00023698 | DILANTIN INFATABS | PHENYTOIN | Marketed |
| 00780626 | PHENYTOIN SODIUM INJECTION USP | PHENYTOIN SODIUM | Marketed |
| 02250896 | TARO-PHENYTOIN | PHENYTOIN | Marketed |
| 02431378 | PHENYTOIN SODIUM INJECTION USP | PHENYTOIN SODIUM | Marketed |
| 02460912 | PHENYTOIN SODIUM | PHENYTOIN SODIUM | Marketed |
| 00498335 | PHENYTOIN SODIUM INJECTION USP | PHENYTOIN SODIUM | Dormant |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The DINs in the table above are single-ingredient products; the table shows the current status of each in the DPD.

<!-- review:begin ca-lic-20261201s-phenytoin-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Eight valid single-ingredient authorizations are listed in total. No cancelled licences were recorded." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-phenytoin-1 -->

---

<!-- review:begin ca-lsmpc-20261225-phenytoin-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for DILANTIN (DIN 00022772), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> DILANTIN (extended phenytoin sodium capsules) are indicated for:
>  the control of generalized tonic-clonic and psychomotor (grand mal and temporal lobe) seizures; and

Source: [DILANTIN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00071169.PDF), section 1 INDICATIONS; DIN 00022772; product monograph date 2023-06-07; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-phenytoin-1 -->

<!-- review:begin ca-lsmpcfr-20261225-phenytoin-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for DILANTIN (DIN 00022772), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> DILANTIN (capsules de phénytoïne sodique à libération prolongée) est indiqué pour :
> • maîtriser les crises tonicocloniques généralisées (grand mal) et les crises complexes partielles (psychomotrices et temporales);
> • prévenir et traiter les crises pendant et après une intervention neurochirurgicale.

Source: [DILANTIN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00071170.PDF), section 1 INDICATIONS (French product monograph); DIN 00022772; product monograph date 2023-06-07; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-phenytoin-1 -->

## Safety Considerations

- **Contraindications / risk conditions (from the knowledge graph, not label text)**: long QT syndrome and torsades de pointes, liver failure and liver disease, porphyria, kidney disease, thrombocytopenia, neutropenia and agranulocytosis, hyperglycemia, diabetes mellitus and diabetic ketoacidosis, systemic lupus erythematosus, hypotensive disorder, hepatic coma and hepatic encephalopathy, anxiety and related disorders, substance abuse/dependence, and sleep apnea syndromes.
- **Drug interactions**: 100 interactions were identified in total. Examples at Moderate level include acarbose, famotidine, ranitidine, doxycycline, hydrocortisone, dexamethasone, betamethasone, triamcinolone, metformin, pioglitazone, bupropion, aprepitant, morphine, omeprazole, metronidazole, cholecalciferol and calcifediol. Acetylsalicylic acid is Minor.
- **Literature-reported adverse effects**: thrombocytopenia, hyperglycemia/diabetic ketoacidosis, EMPACT syndrome (erythema multiforme with cranial radiation), peripheral neuropathy, ophthalmoplegia, gingival hyperplasia, and bone health effects.
- Phenytoin has a narrow therapeutic index, so drug-level monitoring is important. Please refer to the package insert for official warnings and contraindications, as label text was not available in the data compiled for this report.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The top-ranked prediction, trigeminal nerve neoplasm, rests on a very high model score but has no trials, no tumor-specific literature, and no plausible mechanistic link, so it appears to be a model artifact. The score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. Trigeminal neuralgia (L3) is the only direction with meaningful literature, though it remains a second-line option behind carbamazepine and oxcarbazepine.

**To proceed, the following is needed:**
- Re-focus the evaluation on trigeminal neuralgia as a research question, with a structured review of the evidence for phenytoin versus first-line agents
- Mechanism of action data and Health Canada package insert warnings and contraindications (not currently available)
- Product-level approved indication text and dosage forms for the Canadian DINs
- A drug interaction and therapeutic drug monitoring plan, given the 100 identified interactions and narrow therapeutic index
- Prospective or randomized evidence if any acute or rescue use in trigeminal neuralgia is to be pursued

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Extended Phenytoin Sodium (phenytoin sodium) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=363cd347-d25e-42b9-9ce7-30642f3cb353) |
| 2026-12-01 | „Eight valid single-ingredient authorizations are listed in total. No cancelled licences w…“ → „The DINs in the table above are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for DILANTIN added as a quotation | Added a sourced section | [DILANTIN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00071169.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for DILANTIN added as a quotation | Added a sourced section | [DILANTIN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00071170.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

