---
layout: default
title: Acetylcysteine
parent: High Evidence (L1-L2)
nav_order: 20
evidence_level: L1
indication_count: 10
last_modified_at: 2026-11-24
description: "Acetylcysteine: predicted new indication Thrombotic disease (evidence level L1). Approved use: Bronchitis, paracetamol poisoning, cystic fibrosis, bronchiectasis"
monitor_inn: "ACETYLCYSTEINE"
predicted_indications: ["thrombotic disease", "closed-angle glaucoma", "nasal cavity disease", "dry eye syndrome", "pharyngitis", "acute laryngopharyngitis", "tracheal disease", "transient ischemic attack (disease)", "laryngotracheitis", "angle-closure glaucoma"]
---

# Acetylcysteine
{: .fs-9 }

Evidence Level: **L1** | Predicted Indications: **10** 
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

## Acetylcysteine: From Bronchitis and Paracetamol Poisoning to Thrombotic Disease
{: .text-alpha }

## One-Sentence Summary

Acetylcysteine is a mucolytic and antidote, originally used for bronchitis, paracetamol (acetaminophen) poisoning, cystic fibrosis and bronchiectasis.
The TxGNN model predicts it may be effective for **thrombotic disease**, with **7 clinical trials** and **20 publications** currently supporting this direction.
The strongest support is in thrombotic microangiopathy (transplant-associated TMA and TTP), and less so for general arterial or venous thrombosis.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Bronchitis, paracetamol poisoning, cystic fibrosis, bronchiectasis (approved indication text is not available for the Canadian licences) |
| Predicted New Indication | Thrombotic disease |
| TxGNN Prediction Score | 0.9996 |
| Evidence Level | L1 (see note below) |
| Canada Market Status | Marketed (marketed DINs: 3 of 3) |
| Number of DINs | 3 (marketed: 3) |
| Recommended Decision | Proceed with Guardrails |

*Note on evidence level: one completed Phase 3 trial (NCT03252925) and one Phase 2/3 trial (NCT07279610, not yet completed) exist, so the L1 criterion of at least two completed Phase 3 RCTs is not strictly met. Because the results of the completed trial have not been verified, a conservative reading would be L2.*

---

## Why is This Prediction Reasonable?

Acetylcysteine is a thiol compound. It reduces disulfide bonds, which is the basis of its mucolytic action in the airway. According to the Mechanism of Action section of the US FDA-approved prescribing information for acetylcysteine: "Acetylcysteine has been shown to reduce the extent of liver injury following acetaminophen overdose. Acetaminophen doses of 150 mg/kg or greater have been associated with hepatotoxicity. Acetylcysteine probably protects the liver by maintaining or restoring the glutathione levels, or by acting as an alternate substrate for conjugation with, and thus detoxification of, the reactive metabolite of acetaminophen." ([DailyMed: Acetadote (acetylcysteine) prescribing information, Cumberland Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=472f158a-5ab9-4308-8e49-1116e6ea3d39), label version 2025-04-30; accessed 2026-11-19.) The following mechanistic reasoning is supported by the literature compiled for this report.

In thrombotic thrombocytopenic purpura (TTP), ultra-large von Willebrand factor (VWF) multimers form platelet-rich clots in small vessels. By reducing disulfide bonds in these multimers, acetylcysteine may lower their platelet-binding and prothrombotic activity. It is also an antioxidant that may limit endothelial oxidative stress. This is supported by preclinical mouse and baboon TTP models (PMID 28011677).

The link to the original indications is the shared thiol chemistry: disulfide-bond reduction acts on mucins in the airway and on VWF multimers in the blood. The evidence is strongest for thrombotic microangiopathy and TTP-like conditions, and indirect for general arterial or venous thrombosis.

---

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT03252925](https://clinicaltrials.gov/study/NCT03252925) | Phase 3 | Completed | 170 | Safety and efficacy of N-acetylcysteine in transplant-associated thrombotic microangiopathy (TA-TMA); results should be checked before relying on them |
| [NCT07279610](https://clinicaltrials.gov/study/NCT07279610) | Phase 2/3 | Active, not recruiting | 44 | Single-arm multicentre study of NAC in TA-TMA; follow-up to the earlier Phase 3 trial |
| [NCT03636932](https://clinicaltrials.gov/study/NCT03636932) | Phase 2 | Completed | 40 | RENACTIF: randomized, double-blind, placebo-controlled cross-over trial of NAC on the thrombotic phenotype in renal insufficiency |
| [NCT01808521](https://clinicaltrials.gov/study/NCT01808521) | Early Phase 1 | Completed | 3 | Pilot of intravenous NAC in suspected TTP; too small to support efficacy |
| [NCT04368598](https://clinicaltrials.gov/study/NCT04368598) | Phase 2 | Unknown | 44 | High-dose dexamethasone plus acetylcysteine in newly diagnosed immune thrombocytopenia (indirect relevance) |
| [NCT05551624](https://clinicaltrials.gov/study/NCT05551624) | Early Phase 1 | Completed | 15 | Atorvastatin plus NAC on platelet count in steroid-resistant or relapsed ITP (indirect relevance) |
| [NCT03460808](https://clinicaltrials.gov/study/NCT03460808) | Phase 1/2 | Unknown | 200 | Atorvastatin, acetylcysteine and danazol in steroid-resistant or relapsed ITP (indirect relevance) |

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [41977015](https://pubmed.ncbi.nlm.nih.gov/41977015/) | 2026 | Systematic review | J Clin Med | Systematic review and critical appraisal of NAC therapy in TTP |
| [42338865](https://pubmed.ncbi.nlm.nih.gov/42338865/) | 2026 | Systematic review | Cureus | Systematic review of NAC as adjunctive therapy in TTP |
| [37311880](https://pubmed.ncbi.nlm.nih.gov/37311880/) | 2023 | Cohort study | Ann Hematol | Association of NAC treatment with in-hospital mortality in acquired TTP; use of NAC remains controversial |
| [28011677](https://pubmed.ncbi.nlm.nih.gov/28011677/) | 2017 | Preclinical | Blood | NAC in mouse and baboon models of TTP |
| [32243196](https://pubmed.ncbi.nlm.nih.gov/32243196/) | 2020 | Review | Expert Rev Hematol | Repurposed drugs and novel agents in TTP, including NAC |
| [28416507](https://pubmed.ncbi.nlm.nih.gov/28416507/) | 2017 | Review | Blood | Overview of TTP pathophysiology and treatment |
| [33540569](https://pubmed.ncbi.nlm.nih.gov/33540569/) | 2021 | Review | J Clin Med | TTP pathophysiology, diagnosis and management |
| [36410267](https://pubmed.ncbi.nlm.nih.gov/36410267/) | 2022 | Review | J Infect Public Health | NAC in COVID-19, which involves oxidative stress and a prothrombotic state |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02243098 | ACETYLCYSTEINE SOLUTION | ACETYLCYSTEINE | Marketed |
| 02459906 | ACETYLCYSTEINE SOLUTION USP | ACETYLCYSTEINE | Marketed |
| 02538431 | ACETYLCYSTEINE SOLUTION USP | ACETYLCYSTEINE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-acetylcysteine-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for ACETYLCYSTEINE SOLUTION (DIN 02243098), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Acetylcysteine Solution is indicated as adjuvant therapy for patients with abnormal, viscid, or inspissated mucous secretions in such conditions as: chronic bronchopulmonary disease (chronic emphysema, emphysema with bronchitis, chronic asthmatic bronchitis, tuberculosis, bronchiectasis and primary amyloidosis of the lung); acute bronchopulmonary disease (pneumonia, bronchitis, tracheobronchitis); pulmonary complications of cystic fibrosis; post tracheostomy care;

Source: [ACETYLCYSTEINE SOLUTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00083664.PDF), section 1 INDICATIONS; DIN 02243098; product monograph date 2026-02-27; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-acetylcysteine-1 -->

<!-- review:begin ca-lsmpcfr-20261225-acetylcysteine-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for ACETYLCYSTEINE SOLUTION (DIN 02243098), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> La solution d’acétylcystéine est indiquée en tant que traitement adjuvant pour les patients dont les sécrétions de mucus sont anormales, viscides ou épaissies en présence d’une affection telle que : maladie bronchopulmonaire chronique (emphysème chronique, emphysème avec bronchite, bronchite asthmatique chronique, tuberculose, bronchiectasie et amylose primaire du poumon); maladie bronchopulmonaire aiguë (pneumonie, bronchite, trachéobronchite); complications pulmonaires de la fibrose kystique; soins post- trachéostomie; complications pulmonaires associées à la chirurgie; utilisation pendant l’anesthésie; affections thoraciques post-traumatiques; atélectasie en raison d’une obstruction de mucus; études diagnostiques bronchiques (bronchogrammes, bronchospirométrie et la mesure de la pression capillaire bloquée).

Source: [ACETYLCYSTEINE SOLUTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00083936.PDF), section 1 INDICATIONS (French product monograph); DIN 02243098; product monograph date 2026-02-27; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-acetylcysteine-1 -->

## Safety Considerations

- **Contraindications suggested by the drug-disease knowledge graph (not label text):** peptic ulcer disease, hypotensive disorder, respiratory failure, asthma, bronchial disease, esophageal varices.
- **Drug interactions:** 100 interactions were found in total. The most notable are insulin human (inhalation, rapid acting), which is rated Moderate, and activated charcoal, which is rated Minor. Most others, including mannitol, bupropion, calcitriol, pantoprazole, glimepiride, doxycycline, morphine, metformin, omeprazole, sucralfate, rosiglitazone, lansoprazole, cimetidine, vancomycin, atropine, lactulose, triamcinolone and prednisone, have no severity rating.

For label warnings and contraindications, please refer to the package insert.

---

## Conclusion and Next Steps

**Decision: Proceed with Guardrails**

**Rationale:**
A completed Phase 3 trial and a follow-up Phase 2/3 trial in transplant-associated thrombotic microangiopathy, plus systematic reviews and preclinical TTP data, give a plausible and directionally consistent signal. The evidence is much weaker for general thrombotic disease, and the TTP evidence is small and still debated.

**To proceed, the following is needed:**
- Review of the results of NCT03252925 and, when available, NCT07279610
- Definition of the target population, such as TA-TMA or TTP rather than thrombosis broadly
- Health Canada package insert warnings, contraindications and approved indications for the three licences
- Detailed mechanism-of-action data
- Review of the knowledge-graph contraindications (asthma, bronchial disease, respiratory failure, hypotension, peptic ulcer, esophageal varices) against the intended patient group, and of the interaction profile

---

*Other predicted indications (closed-angle glaucoma, nasal cavity disease, dry eye syndrome, pharyngitis, acute laryngopharyngitis, tracheal disease, transient ischemic attack, laryngotracheitis, angle-closure glaucoma) are outside the scope of this report. Dry eye syndrome has some clinical evidence (topical chitosan-N-acetylcysteine trials and RCTs) and may merit a separate evaluation.*

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data are not available in the compiled drug record, but t" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Acetadote (acetylcysteine) prescribing information, Cumberland Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=472f158a-5ab9-4308-8e49-1116e6ea3d39) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for ACETYLCYSTEINE SOLUTION added as a quotation | Added a sourced section | [ACETYLCYSTEINE SOLUTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00083664.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for ACETYLCYSTEINE SOLUTION added as a quotation | Added a sourced section | [ACETYLCYSTEINE SOLUTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00083936.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

