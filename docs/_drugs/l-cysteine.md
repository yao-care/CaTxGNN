---
layout: default
title: L-Cysteine
parent: Moderate Evidence (L3-L4)
nav_order: 605
evidence_level: L4
indication_count: 7
drugbank_id: DB00151
monitor_inn: "Cysteine"
predicted_indications: ["dry eye syndrome", "closed-angle glaucoma", "nasal cavity disease", "acute laryngopharyngitis", "pharyngitis", "exercise-induced malignant hyperthermia", "angle-closure glaucoma"]
last_modified_at: 2026-12-22
description: "L-Cysteine: predicted new indication Dry eye syndrome (evidence level L4). In Canada: 1 DIN (1 marketed)"
---

# L-Cysteine
{: .fs-9 }

Evidence Level: **L4** | Predicted Indications: **7** 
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

## L-Cysteine: Dry eye syndrome
{: .text-alpha }

## One-Sentence Summary

L-Cysteine is a sulfur-containing amino acid that is currently marketed in Canada only as part of a combination product.
The TxGNN model predicts it may be useful for **dry eye syndrome**, but the data compiled for this report contain **no registered clinical trials** and only **preclinical and mechanistic publications** on dry eye. Those publications concern cysteine-modified delivery materials and redox chemistry, not L-cysteine used as a treatment.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Dry eye syndrome |
| TxGNN Prediction Score | 0.9998 |
| Evidence Level | L4 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for l-cysteine: "Endogenous cysteine is synthesized from methionine by the enzyme, cystathionase, via the trans-sulfuration pathway, and serves as a precursor substrate for both glutathione and taurine. ELCYS ® provides cysteine to the systemic circulation of patients who require PN and cannot synthesize adequate quantities of cysteine due to insufficient or deficient cystathionase activity." ([DailyMed: Elcys (cysteine hydrochloride) prescribing information, Exela Pharma Sciences, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=52317b38-b2e6-4a1c-b5b0-43cada0d205e), label version 2026-04-09; accessed 2026-12-21.) L-cysteine is an amino acid that provides a free thiol (sulfhydryl) group. Thiols take part in redox buffering and form disulfide bonds with cysteine-rich mucus proteins.

Dry eye disease is closely linked to excess reactive oxygen species (ROS) and inflammation on the ocular surface. Recent preclinical work shows that thiol-bearing materials may help here:
- A catalase eye drop assembled with cysteine-modified chitosan was designed to remove ROS in dry eye.
- A chondroitin sulfate–L-cysteine conjugate improved retention and permeation of a drug-loaded carrier on the cornea.
- Thiolated polymers are well known for mucoadhesion, which is attractive for eye-drop design.

These findings support the plausibility of the prediction only indirectly. In the studies provided, cysteine acts as a chemical building block of a delivery system, not as the active therapy. The high TxGNN score is therefore not corroborated by any clinical data on L-cysteine itself.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [40123221](https://pubmed.ncbi.nlm.nih.gov/40123221/) | 2025 | Preclinical formulation study | Advanced Materials | Catalase self-assembled with cysteine-modified chitosan as an eye-drop nanoformulation that targets ROS in dry eye disease |
| [41485487](https://pubmed.ncbi.nlm.nih.gov/41485487/) | 2026 | Preclinical | J Control Release | Superoxide-responsive persulfide prodrug designed to eliminate ROS in dry eye disease |
| [36581034](https://pubmed.ncbi.nlm.nih.gov/36581034/) | 2023 | Preclinical formulation study | Int J Biol Macromol | Chondroitin sulfate–L-cysteine conjugate on lipid carriers improved corneal retention and permeation for dry eye treatment |
| [36626177](https://pubmed.ncbi.nlm.nih.gov/36626177/) | 2023 | Preclinical mechanistic study | Invest Ophthalmol Vis Sci | Aquaporin5 deficiency worsens ROS/NLRP3-driven pyroptosis in lacrimal glands |
| [33187980](https://pubmed.ncbi.nlm.nih.gov/33187980/) | 2021 | Preclinical mechanistic study | J Biol Chem | Lacritin proteoforms prevent tear film collapse and maintain epithelial homeostasis |
| [31028759](https://pubmed.ncbi.nlm.nih.gov/31028759/) | 2019 | Review | Adv Drug Deliv Rev | Thiolated polymers (thiomers) and their mucoadhesive disulfide chemistry |
| [24993428](https://pubmed.ncbi.nlm.nih.gov/24993428/) | 2014 | Review | J Control Release | Thiomers from bench to market, including improved mucoadhesion |
| [31996771](https://pubmed.ncbi.nlm.nih.gov/31996771/) | 2020 | Preclinical (mouse) | Sci Rep | Cathepsin S (a cysteine protease) activity raises fractalkine in tears in a Sjögren's syndrome mouse model |

None of these studies tested L-cysteine itself as a treatment for dry eye.

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02236875 | PRIMENE 10% | GLUTAMIC ACID; GLYCINE; HISTIDINE; L-ALANINE; L-ARGININE; L-ASPARTIC ACID; L-CYSTEINE; L-ISOLEUCINE; L-LEUCIN… | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

This is the only licence on record, and it covers a combination product. It does not describe how single-ingredient L-cysteine is approved or marketed in Canada.

---

## Safety Considerations

Please refer to the package insert for safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is very high, but there are no clinical trials. The supporting literature is preclinical, and it involves cysteine-modified carriers or general dry eye biology, not L-cysteine as a therapy. Safety and mechanism-of-action data are also missing.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from Health Canada, which are currently a blocking gap
- Mechanism-of-action data from DrugBank
- Preclinical evidence that L-cysteine itself, in an ophthalmic form, improves dry eye outcomes
- An assessment of route and formulation feasibility, since the only Canadian licence is a combination product with no recorded dosage form
- A safety and tolerability review for ocular administration

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism-of-action data for L-cysteine are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Elcys (cysteine hydrochloride) prescribing information, Exela Pharma Sciences, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=52317b38-b2e6-4a1c-b5b0-43cada0d205e) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

