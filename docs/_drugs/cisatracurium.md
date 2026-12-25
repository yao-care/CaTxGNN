---
layout: default
title: Cisatracurium
parent: Model Prediction Only (L5)
nav_order: 198
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Cisatracurium: predicted new indication Cauda equina syndrome (evidence level L5). Approved use: Not specified in the Canadian license records"
monitor_inn: "Cisatracurium"
predicted_indications: ["cauda equina syndrome", "preeclampsia", "obsolete neurogenic bladder (disease)", "migraine disorder", "thrombotic disease", "irritable bowel syndrome", "migraine with brainstem aura", "mild pre-eclampsia", "severe pre-eclampsia", "neurocirculatory asthenia"]
---

# Cisatracurium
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

## Cisatracurium: From Neuromuscular Blockade to Cauda Equina Syndrome
{: .text-alpha }

## One-Sentence Summary

Cisatracurium is a non-depolarizing neuromuscular blocker, used as a muscle relaxant during anesthesia and intensive care.
The TxGNN model predicts it may be effective for **cauda equina syndrome**,
but **no clinical trials and no publications** currently support this direction. The prediction is based on the model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not specified in the Canadian license records |
| Predicted New Indication | Cauda equina syndrome |
| TxGNN Prediction Score | 0.9999 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for cisatracurium: "Cisatracurium besylate binds competitively to cholinergic receptors on the motor end-plate to antagonize the action of acetylcholine, resulting in blockade of neuromuscular transmission. This action is antagonized by acetylcholinesterase inhibitors such as neostigmine." ([DailyMed: cisatracurium besylate prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=67908e20-044d-454d-9c51-bf106e817bd0), label version 2026-10-14; accessed 2026-11-19.) Based on general pharmacology, cisatracurium is a non-depolarizing neuromuscular blocker that acts on nicotinic acetylcholine receptors at the neuromuscular junction, relaxing skeletal muscle.

A plausible therapeutic link to cauda equina syndrome is hard to find. Cauda equina syndrome is a compressive neurological emergency, usually treated by urgent surgical decompression. Blocking neuromuscular transmission does not relieve nerve root compression. The very high TxGNN score (0.9999, rank 254) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

Other predicted indications show the same pattern. For example, the preeclampsia-related literature describes cisatracurium only as part of anesthesia during cesarean section, not as treatment of the disease. Likewise, the thrombotic disease paper is about anesthesia for pediatric liver transplantation. These are peri-procedural uses, not new therapeutic indications.

## Clinical Trial Evidence

Currently no related clinical trials registered for cauda equina syndrome.

## Literature Evidence

Currently no related literature available for cauda equina syndrome.

For reference, the second-ranked prediction, preeclampsia, has two loosely related papers on anesthesia during cesarean section:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [41103680](https://pubmed.ncbi.nlm.nih.gov/41103680/) | 2025 | Cohort | Anesthesiology and Pain Medicine | Compared serum interleukin-6, leptin and adiponectin after cesarean section under general vs spinal anesthesia |
| [18383970](https://pubmed.ncbi.nlm.nih.gov/18383970/) | 2008 | Case series | Revista Espanola de Anestesiologia y Reanimacion | Remifentanil bolus for hemodynamic control during cesarean section in 12 high-risk patients |

Neither paper tests cisatracurium as a treatment for preeclampsia.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02408813 | CISATRACURIUM BESYLATE INJECTION USP MULTIDOSE | CISATRACURIUM (CISATRACURIUM BESYLATE) | Marketed |
| 02563266 | CISATRACURIUM BESYLATE INJECTION USP MULTI-DOSE | CISATRACURIUM (CISATRACURIUM BESYLATE) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-cisatracurium-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for CISATRACURIUM BESYLATE INJECTION USP MULTIDOSE (DIN 02408813), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> CISATRACURIUM SINGLE DOSE and Cisatracurium Besylate Injection USP Multidose (cisatracurium besylate injection) are non-depolarizing skeletal neuromuscular blocking agents with an intermediate onset and duration of action indicated as an adjunct to general anesthesia, to facilitate non-emergency endotracheal intubation, and to provide skeletal muscle relaxation during surgery or mechanical ventilation.
> Geriatrics (> 65 years of age):
> The time to maximum block is about 1 minute slower in the elderly. For details, see DOSAGE AND ADMINISTRATION, Recommended Dose and Dosage Adjustment, Elderly and Renal Failure Patients.

Source: [CISATRACURIUM BESYLATE INJECTION USP MULTIDOSE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086330.PDF), section 1 INDICATIONS; DIN 02408813; product monograph date 2026-10-06; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-cisatracurium-1 -->

<!-- review:begin ca-lsmpcfr-20261225-cisatracurium-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for CISATRACURIUM BESYLATE INJECTION USP MULTIDOSE (DIN 02408813), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> CISATRACURIUM UNIDOSE et Cisatracurium Besylate Injection USP Multidose (bésylate de cisatracurium injectable) sont des inhibiteurs neuromusculaires squelettiques non dépolarisants, à début d’action et à durée d’action intermédiaires, indiqués comme adjuvants à l’anesthésie générale pour faciliter l’intubation endotrachéale non urgente et pour fournir un relâchement des muscles squelettiques pendant une intervention chirurgicale ou une ventilation mécanique.
> Gériatrie (> 65 ans) :
> Le délai écoulé jusqu’au blocage maximal est prolongé d’environ 1 minute chez les personnes âgées. Pour plus de détails, voir POSOLOGIE ET ADMINISTRATION, Posologie recommandée et ajustement posologique, Gériatrie et insuffisance rénale.

Source: [CISATRACURIUM BESYLATE INJECTION USP MULTIDOSE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086331.PDF), section 1 INDICATIONS (French product monograph); DIN 02408813; product monograph date 2026-10-06; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-cisatracurium-1 -->

## Safety Considerations

- **Drug Interactions**: 61 interactions were recorded. The 20 reviewed include the following.
  - **Major**: kanamycin, neomycin, paromomycin, polymyxin B, streptomycin. These are aminoglycoside and polypeptide antibiotics that may potentiate neuromuscular blockade.
  - **Moderate**: amphotericin B (including lipid, cholesteryl sulfate and liposomal forms), doxycycline, minocycline, tetracycline, vancomycin, magnesium chloride, magnesium sulfate, mannitol, metoclopramide, topical neomycin.
  - **Minor**: ranitidine, ranitidine (bismuth citrate).
- Magnesium sulfate is especially relevant in obstetric settings such as preeclampsia, because it potentiates neuromuscular blockade.

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on model output alone (L5). There are no trials or supporting literature, and no plausible mechanism links neuromuscular blockade to cauda equina syndrome. The other nine predicted indications (including preeclampsia, migraine, irritable bowel syndrome and thrombotic disease) are also on Hold and show the same lack of mechanistic plausibility.

**To proceed, the following is needed:**
- Health Canada package insert data (warnings, contraindications, approved indications)
- Mechanism of action data from DrugBank
- A credible biological rationale linking neuromuscular blockade to the predicted disease
- Preclinical or clinical evidence specific to the predicted indication
- Route and formulation compatibility assessment

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: cisatracurium besylate prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=67908e20-044d-454d-9c51-bf106e817bd0) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for CISATRACURIUM BESYLATE INJECTION USP MULTIDOSE added as a quotation | Added a sourced section | [CISATRACURIUM BESYLATE INJECTION USP MULTIDOSE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086330.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for CISATRACURIUM BESYLATE INJECTION USP MULTIDOSE added as a quotation | Added a sourced section | [CISATRACURIUM BESYLATE INJECTION USP MULTIDOSE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086331.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

