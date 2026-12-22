---
layout: default
title: Framycetin Sulfate
parent: Model Prediction Only (L5)
nav_order: 490
evidence_level: L5
indication_count: 7
drugbank_id: DB00452
monitor_inn: "Framycetin"
predicted_indications: ["sclerosing cholangitis", "urinary tract infection (disease)", "congenital prothrombin deficiency", "Ureaplasma urethritis", "gonococcal urethritis", "uterine inflammatory disease", "xanthogranulomatous pyelonephritis"]
last_modified_at: 2026-12-22
description: "Framycetin Sulfate: predicted new indication Sclerosing cholangitis (evidence level L5). In Canada: 5 DINs (5 marketed)"
---

# Framycetin Sulfate
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **7** 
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

## Framycetin Sulfate: Sclerosing cholangitis
{: .text-alpha }

## One-Sentence Summary

Framycetin sulfate is an aminoglycoside antibiotic that appears in Canada only within combination products. The TxGNN model predicts it may be relevant to **sclerosing cholangitis**, but the data compiled for this report contain **no clinical trials and no publications** for this prediction, so it rests on the model score alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Sclerosing cholangitis |
| TxGNN Prediction Score | 0.9966 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 5 of 5) |
| Number of DINs | 5 (marketed: 5) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Currently, detailed mechanism of action data is not available. Framycetin is an aminoglycoside antibiotic, a class that works by binding to the bacterial ribosome and blocking protein synthesis. In Canada it is authorised only as a component of combination products: a nasal spray, a corticosteroid combination, and rectal ointments and suppositories.

No mechanistic link between framycetin and sclerosing cholangitis has been established in the data compiled for this report. Sclerosing cholangitis is a chronic inflammatory and fibrosing disease of the bile ducts, and an aminoglycoside given locally is not an obvious fit. The prediction should therefore be treated as a computational hypothesis only. Any rationale would need to be developed and tested, for example by considering whether gut or biliary microbial effects might matter, which remains speculative.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02224623 | SOFRACORT | DEXAMETHASONE (DEXAMETHASONE SODIUM METASULPHOBENZOATE); FRAMYCETIN SULFATE; GRAMICIDIN | Marketed |
| 02224860 | SOFRAMYCIN NASAL SPRAY | FRAMYCETIN SULFATE; GRAMICIDIN; PHENYLEPHRINE HYDROCHLORIDE | Marketed |
| 02226383 | TEVA-PROCTOSONE | DIBUCAINE HYDROCHLORIDE; ESCULIN; FRAMYCETIN SULFATE; HYDROCORTISONE (HYDROCORTISONE ACETATE) | Marketed |
| 02247322 | PROCTOL OINTMENT | DIBUCAINE HYDROCHLORIDE; ESCULIN; FRAMYCETIN SULFATE; HYDROCORTISONE | Marketed |
| 02247882 | PROCTOL SUPPOSITORIES | DIBUCAINE HYDROCHLORIDE; ESCULIN; FRAMYCETIN SULFATE; HYDROCORTISONE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

All five licences are valid and are for combination products. No single-ingredient framycetin licence is recorded, so these licences say nothing about how framycetin alone is authorised.

## Safety Considerations

Please refer to the package insert for safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a high model score but no supporting clinical trials, literature or mechanistic data. Safety label information is also missing, so safety screening cannot proceed.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (currently blocking safety screening)
- Mechanism of action data, for example from DrugBank
- A literature and trial search that directly addresses framycetin or aminoglycosides in sclerosing cholangitis
- A route-of-administration assessment, since all Canadian products are topical, nasal or rectal combinations
## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

