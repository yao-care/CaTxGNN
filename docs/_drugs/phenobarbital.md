---
layout: default
title: Phenobarbital
parent: Model Prediction Only (L5)
nav_order: 728
drugbank_id: DB01174
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-25
description: "Phenobarbital: predicted new indication Trigeminal nerve neoplasm (evidence level L5). Approved use: Epilepsy (including generalized tonic-clonic and partial epilepsy)…"
monitor_inn: "PHENOBARBITAL"
predicted_indications: ["trigeminal nerve neoplasm", "trigeminal neuralgia", "beta-ketothiolase deficiency"]
---

# Phenobarbital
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

## Phenobarbital: From Epilepsy to Trigeminal Nerve Neoplasm
{: .text-alpha }

## One-Sentence Summary

Phenobarbital is an established anticonvulsant, originally used for epilepsy (including generalized tonic-clonic and partial seizures), and for migraine and cluster headache-type conditions.
The TxGNN model's top-ranked prediction is **trigeminal nerve neoplasm**, but there are **0 clinical trials** and only **1 publication** (a Sturge-Weber syndrome case series that does not address this condition), so this prediction is not supported by real evidence.
The more credible repurposing directions are reflex-type seizure disorders (for example micturition-induced, eating, startle, audiogenic and reading seizures) and trigeminal neuralgia, which are mechanistically close to phenobarbital's existing use.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Epilepsy (including generalized tonic-clonic and partial epilepsy), migraine, Lennox-Gastaut syndrome |
| Predicted New Indication | Trigeminal nerve neoplasm |
| TxGNN Prediction Score | 0.9996 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 11 of 11) |
| Number of DINs | 11 (marketed: 11) |
| Recommended Decision | Hold |

*Note: Health Canada indication text was not available in the data compiled for this report, so the original indication could not be stated here.*

---

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for phenobarbital: "The precise mechanism of action for phenobarbital for the treatment of neonatal seizures is not fully understood, but it is thought to involve potentiation of synaptic inhibition through an action on the GABA A receptor." ([DailyMed: Sezaby (phenobarbital sodium) prescribing information, Sun Pharmaceutical Industries, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8c7d0402-4977-4c25-bc4b-11db91339e9a), label version 2026-10-23; accessed 2026-11-19.) From general pharmacology, phenobarbital is a barbiturate anticonvulsant that enhances GABA-A receptor-mediated inhibition. This is the basis of its use in epilepsy.

**For trigeminal nerve neoplasm (the top-ranked prediction):** the prediction is not mechanistically credible. Phenobarbital has no known antineoplastic or tumour-directed effect. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. The only retrieved paper is about Sturge-Weber syndrome and does not concern this tumour.

**For other predictions in the list:**
- **Reflex and stimulus-triggered seizures** (micturition-induced, eating, startle, thinking, audiogenic, reading, and orgasm-induced seizures) are seizure disorders. A GABAergic anticonvulsant could plausibly help, but the evidence is indirect. It comes from general seizure literature, case reports, and animal models, and nothing shows phenobarbital efficacy in these specific syndromes.
- **Trigeminal neuralgia** is treated with anticonvulsants, with carbamazepine as first line. Phenobarbital has been discussed historically, but one mechanistic study found it tended to depress, rather than facilitate, the inhibition that effective trigeminal neuralgia drugs enhance.
- **Beta-ketothiolase deficiency** is a metabolic disorder with no plausible link to phenobarbital and no supporting evidence.

---

## Clinical Trial Evidence

Currently no related clinical trials are registered for the top-ranked prediction (trigeminal nerve neoplasm). No clinical trials were found for any of the other nine predicted indications either.

---

## Literature Evidence

For trigeminal nerve neoplasm, a single paper was retrieved, and it is not about the predicted condition:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [9157801](https://pubmed.ncbi.nlm.nih.gov/9157801/) | 1997 | Case series | Anales espanoles de pediatria | Review of 14 Sturge-Weber syndrome cases, covering clinical features, course and treatment response; does not address trigeminal nerve neoplasm |

For context, the most relevant evidence among the lower-ranked predictions (these are not for the top-ranked indication):

| PMID | Year | Type | Journal | Indication | Key Findings |
|------|-----|------|------|------|---------|
| [32385134](https://pubmed.ncbi.nlm.nih.gov/32385134/) | 2020 | RCT | Pediatrics | Seizures (neonatal) | Levetiracetam compared with phenobarbital for neonatal seizures; general seizure evidence, not micturition-induced seizures |
| [37873971](https://pubmed.ncbi.nlm.nih.gov/37873971/) | 2023 | Systematic review | Cochrane Database Syst Rev | Seizures (neonatal) | Anti-seizure medication choices in neonates |
| [37655702](https://pubmed.ncbi.nlm.nih.gov/37655702/) | 2023 | Guideline | Epilepsia | Seizures (neonatal) | ILAE consensus recommendations for neonatal seizure treatment |
| [26690830](https://pubmed.ncbi.nlm.nih.gov/26690830/) | 2017 | Veterinary RCT | J Feline Med Surg | Audiogenic seizures | Levetiracetam compared with phenobarbital in cats with audiogenic reflex seizures |
| [11129121](https://pubmed.ncbi.nlm.nih.gov/11129121/) | 2000 | Review | Drugs | Trigeminal neuralgia | Anticonvulsants for neuropathic pain: mechanisms and place in therapy |
| [6264347](https://pubmed.ncbi.nlm.nih.gov/6264347/) | 1981 | Mechanism study | Neurology | Trigeminal neuralgia | Phenobarbital tended to depress segmental inhibition, unlike carbamazepine, baclofen and phenytoin |
| [24726506](https://pubmed.ncbi.nlm.nih.gov/24726506/) | 2014 | Case report | Seizure | Eating seizures | 50-year follow-up of a case of neonatal eating epilepsy |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00178799 | PHENOBARB | PHENOBARBITAL | Marketed |
| 00178802 | PHENOBARB | PHENOBARBITAL | Marketed |
| 00178810 | PHENOBARB | PHENOBARBITAL | Marketed |
| 00178829 | PHENOBARB | PHENOBARBITAL | Marketed |
| 00645575 | PHENOBARB ELIXIR | PHENOBARBITAL | Marketed |
| 02304082 | PHENOBARBITAL SODIUM INJECTION, USP | PHENOBARBITAL SODIUM | Marketed |
| 02304090 | PHENOBARBITAL SODIUM INJECTION, USP | PHENOBARBITAL SODIUM | Marketed |
| 02557789 | JAMP PHENOBARBITAL | PHENOBARBITAL | Marketed |
| 02557797 | JAMP PHENOBARBITAL | PHENOBARBITAL | Marketed |
| 02557800 | JAMP PHENOBARBITAL | PHENOBARBITAL | Marketed |
| 02557819 | JAMP PHENOBARBITAL | PHENOBARBITAL | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The listed licences are single-ingredient products; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information.

<!-- review:begin ca-lic-20261125b-phenobarbital-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Seven valid single-ingredient licences are listed in total." Corrected: DINs marketed after the March 2026 DPD extract were added to the evidence for this page (same matching rule as the original collector), so the earlier count no longer applies. The current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Updated 2026-12-01: fixed licence counts and statuses were removed; the current state is shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261125b-phenobarbital-1 -->

---

<!-- review:begin ca-lsmpc-20261225-phenobarbital-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for PMS-PHENOBARBITAL (DIN 00178799), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> As a sedative, for the relief of anxiety, tension and apprehension. As a hypnotic, for the short-term management of insomnia. As an anticonvulsant, for the long-term treatment of generalized tonicoclonic and partial (cortical focal) seizures. As prophylaxis and treatment of febrile seizures.

Source: [PMS-PHENOBARBITAL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085981.PDF), section 1 INDICATIONS; DIN 00178799; product monograph date 2026-09-04; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-phenobarbital-1 -->

<!-- review:begin ca-lsmpcfr-20261225-phenobarbital-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for PMS-PHENOBARBITAL (DIN 00178799), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Comme sédatif, pour le soulagement de l’anxiété, de la tension et de l’appréhension. Comme hypnotique, pour le traitement à court terme de l’insomnie. Comme anticonvulsivant, pour le traitement à long terme de crises tonico-cloniques généralisées et/ou partielles (corticales focales). Comme prophylaxie et traitement de crises convulsives fébriles.

Source: [PMS-PHENOBARBITAL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085982.PDF), section 1 INDICATIONS (French product monograph); DIN 00178799; product monograph date 2026-09-04; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-phenobarbital-1 -->

## Safety Considerations

**Contraindications suggested by the knowledge graph** (these are drug-disease associations in the model's knowledge graph, not label text). Main items:
- Liver failure and liver disease
- Kidney disease
- Porphyria (including inherited porphyria)
- Chronic obstructive pulmonary disease
- Hypothyroidism
- Thrombocytopenia
- Systemic lupus erythematosus
- Psychotic and other mental disorders
- Peptic ulcer disease and gastritis
- Hypertension and hyperglycaemia

**Drug interactions:** 100 interactions were identified. Those rated **Major** include:
- Morphine (including liposomal morphine)
- Eliglustat
- Naldemedine
- Naloxegol
- Rolapitant

Many **Moderate** interactions were also found, including:
- Corticosteroids (dexamethasone, hydrocortisone, prednisone, prednisolone, betamethasone, triamcinolone)
- Doxycycline
- Metronidazole
- Bupropion
- Aprepitant
- Pioglitazone

**Additional safety signals from the literature:**
- Brief neonatal exposure to phenobarbital impaired learning and sensorimotor gating in rats.
- Early exposure was associated with later audiogenic seizures and neuronal deficits in mice.
- A follow-up of children given phenobarbital for febrile seizures reported lowered IQ.
- Phenobarbital induces liver enzymes (CYP) and can lower levels of co-administered drugs such as carbamazepine.

Please refer to the package insert for label warnings and contraindications, which were not available in the data compiled for this report.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
- The top-ranked prediction, trigeminal nerve neoplasm, has no clinical trials, no relevant literature, and no plausible antineoplastic mechanism. The score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. The evidence level is L5 (model prediction only).
- The reflex seizure predictions (micturition-induced, eating, startle, thinking, audiogenic and reading seizures) and trigeminal neuralgia are better framed as research questions (L4). They rest on indirect evidence and would extend an existing anticonvulsant use rather than open a new therapeutic area.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Mechanism-of-action data from DrugBank
- Approved indication text, dosage form and manufacturer for the Canadian licences
- Re-ranking of the candidates so that reflex seizure syndromes and trigeminal neuralgia are prioritized over trigeminal nerve neoplasm
- A targeted literature review for phenobarbital in reflex epilepsies and trigeminal neuralgia, including comparison against first-line agents
- A safety plan covering CYP-mediated interactions (particularly with opioids and carbamazepine) and neurodevelopmental risks in young patients

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Sezaby (phenobarbital sodium) prescribing information, Sun Pharmaceutical Industries, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8c7d0402-4977-4c25-bc4b-11db91339e9a) |
| 2026-12-01 | Corrected: "Seven valid single-ingredient licences are listed in total." | Corrected (revised 2026-12-01; earlier version kept in the record) | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for PMS-PHENOBARBITAL added as a quotation | Added a sourced section | [PMS-PHENOBARBITAL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085981.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for PMS-PHENOBARBITAL added as a quotation | Added a sourced section | [PMS-PHENOBARBITAL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085982.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

