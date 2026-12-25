---
layout: default
title: Paromomycin
parent: Model Prediction Only (L5)
nav_order: 707
evidence_level: L5
indication_count: 8
last_modified_at: 2026-11-24
monitor_inn: "PAROMOMYCIN"
predicted_indications: ["idiopathic copper-associated cirrhosis", "primitive portal vein thrombosis", "early-onset familial noncirrhotic portal hypertension", "hepatopulmonary syndrome", "hepatoportal sclerosis", "hepatic porphyria", "acute urate nephropathy", "peritonitis"]
description: "Paromomycin: predicted new indication Idiopathic copper-associated cirrhosis (evidence level L5). In Canada: 1 DIN (1 marketed)"
---

# Paromomycin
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

## Paromomycin: Idiopathic copper-associated cirrhosis
{: .text-alpha }

## One-Sentence Summary

Paromomycin is an oral aminoglycoside antibiotic, originally associated with hepatic coma and hepatic encephalopathy.
The TxGNN model (deep learning) predicts it may be effective for **idiopathic copper-associated cirrhosis**, but **no clinical trials and no publications** support this prediction. The score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Idiopathic copper-associated cirrhosis |
| TxGNN Prediction Score | 0.9990 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of paromomycin as: Bacterial 70S ribosome inhibitor ([ChEMBL CHEMBL2206196 (paromomycin sulfate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2206196), CC BY-SA 3.0; accessed 2026-12-01.) Based on known information, paromomycin is a poorly absorbed aminoglycoside that acts in the gut lumen. It reduces ammonia-producing bacteria, which is why it has been used in hepatic encephalopathy.

The predicted indication, idiopathic copper-associated cirrhosis, is a liver disease driven by copper handling. Paromomycin has no known link to copper metabolism or copper-associated liver injury. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. The prediction should be treated as a hypothesis-generating signal, not as supported evidence.

Other predictions in the same list show a similar pattern. Several are portal hypertension or liver-vascular conditions (primitive portal vein thrombosis, early-onset familial noncirrhotic portal hypertension, hepatoportal sclerosis), and all are scored at L5 with a Hold recommendation. Of these, hepatopulmonary syndrome has a plausible but unverified hypothesis: antibiotics that reduce gut bacterial translocation have been explored there. The only prediction with any literature was peritonitis (L4), but that literature does not address peritonitis treatment, and oral paromomycin is minimally absorbed.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available for idiopathic copper-associated cirrhosis.

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02078759 | HUMATIN | PAROMOMYCIN (PAROMOMYCIN SULFATE) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpcfr-20261225-paromomycin-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for HUMATIN (DIN 02078759), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> HUMATIN\* (sulfate de paromomycine) est indiqué pour le traitement de l’amibiase intestinale aiguë ou chronique.

Source: [HUMATIN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00068283.PDF), section 1 INDICATIONS (French product monograph); DIN 02078759; product monograph date 2022-11-23; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-paromomycin-1 -->

<!-- review:begin ca-lsmpc-20261225-paromomycin-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for HUMATIN (DIN 02078759), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> HUMATIN\* (Paromomycin Sulfate) is indicated for the treatment of intestinal amebiasis, acute and chronic.
> (NOTE--It is not effective in extraintestinal amebiasis).

Source: [HUMATIN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00068282.PDF), section 1 INDICATIONS; DIN 02078759; product monograph date 2022-11-23; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-paromomycin-1 -->

## Safety Considerations

- **Knowledge-graph contraindication signals** (not label text): kidney disease, pyoureter, hearing loss disorder, and X-linked mixed deafness with perilymphatic gusher. These are consistent with the known renal and ototoxicity concerns of aminoglycosides, particularly with systemic exposure or impaired renal function.
- **Drug Interactions**: 36 interactions were recorded. The ones flagged as **Major** are:
  - Neuromuscular blockers: cisatracurium, atracurium, doxacurium, metocurine, mivacurium
  - Live cholera vaccine (Vibrio cholerae CVD 103-HgR strain)
- **Moderate** interactions include proton pump inhibitors (rabeprazole, omeprazole, esomeprazole, lansoprazole, dexlansoprazole), oestrogens (ethinylestradiol, estradiol, mestranol), methotrexate, mycophenolate mofetil, picosulfuric acid, enflurane, and indium In-111 oxyquinoline.
- **Minor**: digoxin.

Label warnings and contraindications from the Health Canada package insert were not available. Please refer to the package insert for the full safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a very high model score but no trials, no literature, and no plausible mechanism linking paromomycin to copper-associated cirrhosis. Paromomycin's nephrotoxicity and ototoxicity signals add caution. Evidence is at L5, and there is no basis to advance.

**To proceed, the following is needed:**
- Mechanistic evidence connecting paromomycin to copper metabolism or copper-associated liver injury
- Any preclinical or clinical data in this indication
- Mechanism of action data for paromomycin
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Approved indication text and dosage form for DIN 02078759
- Route and exposure compatibility assessment, given minimal systemic absorption after oral use
- If the team wants to pursue other liver-related predictions, hepatopulmonary syndrome is the most mechanistically plausible candidate, but it would need its own evidence review

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL2206196 (paromomycin sulfate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2206196) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for HUMATIN added as a quotation | Added a sourced section | [HUMATIN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00068283.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for HUMATIN added as a quotation | Added a sourced section | [HUMATIN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00068282.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

