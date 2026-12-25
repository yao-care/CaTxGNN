---
layout: default
title: Sulindac
parent: Model Prediction Only (L5)
nav_order: 873
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "SULINDAC"
predicted_indications: ["acromesomelic dysplasia, Hunter-Thompson type", "brachyolmia-amelogenesis imperfecta syndrome", "brachyolmia", "myosclerosis", "pseudoachondroplasia", "brachydactyly-syndactyly syndrome", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "WHIM syndrome", "hypermobility of coccyx"]
description: "Sulindac: predicted new indication Acromesomelic dysplasia, Hunter-Thompson type (evidence level L5). In Canada: 2 DINs (2 marketed)"
---

# Sulindac
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **9** 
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

## Sulindac: Acromesomelic dysplasia, Hunter-Thompson type
{: .text-alpha }

## One-Sentence Summary

Sulindac is a non-steroidal anti-inflammatory drug (NSAID) originally used for inflammatory joint and soft-tissue conditions such as rheumatoid arthritis, osteoarthritis, ankylosing spondylitis, gout, bursitis and tendinitis.
The TxGNN model predicts it may be effective for **acromesomelic dysplasia, Hunter-Thompson type**, a rare genetic skeletal disorder,
but there are **0 clinical trials** and **0 publications** supporting this prediction, so it rests on model output alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Acromesomelic dysplasia, Hunter-Thompson type |
| TxGNN Prediction Score | 0.9992 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of sulindac as: Cyclooxygenase inhibitor ([ChEMBL CHEMBL15770 (sulindac): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL15770), CC BY-SA 3.0; accessed 2026-11-19.) Based on known information, sulindac is a cyclooxygenase (COX) inhibitor NSAID, its efficacy in inflammatory musculoskeletal conditions is established, and it is used to relieve pain and inflammation in joints and soft tissues.

For the predicted condition, however, the rationale is weak. Acromesomelic dysplasia, Hunter-Thompson type, is a genetic skeletal dysplasia caused by loss-of-function variants in the CDMP1/GDF5 gene. This gene is part of the BMP/GDF5 signalling pathway, which sulindac does not target. No established mechanistic link exists between COX inhibition and correction of this defect.

The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. At best, an NSAID could relieve joint pain symptomatically, which falls within existing class use and would not be true repurposing.

Other top-ranked predictions show the same pattern. These include brachyolmia, pseudoachondroplasia, brachydactyly-syndactyly syndrome and WHIM syndrome. All have no clinical or literature evidence and little or no mechanistic plausibility.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00745588 | TEVA-SULINDAC | SULINDAC | Marketed |
| 00745596 | TEVA-SULINDAC | SULINDAC | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-sulindac-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for TEVA-SULINDAC (DIN 00745588), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> TEVA-SULINDAC (sulindac tablets) is indicated for:
>  The relief of signs and symptoms related to osteoarthritis, rheumatoid arthritis, ankylosing spondylitis, acute painful shoulder (acute subacromial bursitis/supraspinatus tendinitis) and acute gouty arthritis.

Source: [TEVA-SULINDAC — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00066946.PDF), section 1 INDICATIONS; DIN 00745588; product monograph date 2022-08-10; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-sulindac-1 -->

<!-- review:begin ca-lsmpcfr-20261225-sulindac-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for TEVA-SULINDAC (DIN 00745588), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> TEVA-SULINDAC (comprimés de sulindac) est indiqué pour :
>  le soulagement des signes et symptômes associés à l’arthrose, la polyarthrite rhumatoïde, la spondylarthrite ankylosante, la bursite sous-acromiale aiguë/tendinite du susépineux (douleur aiguë à l’épaule) et l’arthrite goutteuse aiguë.

Source: [TEVA-SULINDAC — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00067191.PDF), section 1 INDICATIONS (French product monograph); DIN 00745588; product monograph date 2022-08-10; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-sulindac-1 -->

## Safety Considerations

- **Contraindications and risk conditions (from the knowledge graph, not label text)**: The knowledge graph links sulindac to the following conditions, which signal caution.
  - Cardiovascular: hypertension, congestive heart failure, myocardial infarction, coronary thrombosis, cardiovascular disease
  - Gastrointestinal: active peptic ulcer disease
  - Renal and hepatic: kidney disease, liver disease, nephrolithiasis, acute urate nephropathy
  - Haematological: blood coagulation disease, anaemia, hemoglobinopathy
  - Autoimmune and connective tissue: systemic lupus erythematosus, connective tissue disease
  - Other: gallbladder disease, bone and cartilage disease, substance abuse/dependence
- **Drug Interactions**: The interaction screen returned 100 records. The 20 retrieved included mainly Moderate and some Minor interactions.
  - Moderate: corticosteroids (hydrocortisone, dexamethasone, betamethasone, budesonide, triamcinolone), acetylsalicylic acid, metformin, sulfonylureas (glimepiride, chlorpropamide), mesalazine, balsalazide, potassium salts (potassium citrate, potassium bicarbonate), and bowel-preparation agents (picosulfuric acid, polyethylene glycol with electrolytes, sodium sulfate)
  - Minor: H2 blockers (famotidine, ranitidine, cimetidine) and linaclotide

Package insert warnings and contraindications could not be retrieved. Please refer to the package insert for the full safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is computational only (L5), with no clinical trials or publications. Sulindac has no plausible mechanistic link to the GDF5-driven genetic defect in this condition. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

**To proceed, the following is needed:**
- Any preclinical or mechanistic evidence connecting COX inhibition to GDF5/BMP signalling or skeletal growth in this condition
- Mechanism of action data for sulindac
- Health Canada package insert warnings and contraindications, which is a blocking gap for safety screening
- A clear definition of the intended use. If it is only symptomatic joint pain relief, this is already within the NSAID class and is not a new indication.
- Consideration of other predicted indications only if supporting clinical evidence emerges. The current evidence there is also lacking.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL15770 (sulindac): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL15770) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for TEVA-SULINDAC added as a quotation | Added a sourced section | [TEVA-SULINDAC — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00066946.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for TEVA-SULINDAC added as a quotation | Added a sourced section | [TEVA-SULINDAC — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00067191.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

