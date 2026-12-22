---
layout: default
title: Foscarnet Sodium
parent: Model Prediction Only (L5)
nav_order: 482
evidence_level: L5
indication_count: 4
drugbank_id: DB00529
monitor_inn: "Foscarnet"
predicted_indications: ["autosomal dominant familial hematuria-retinal arteriolar tortuosity-contractures syndrome", "brain small vessel disease 1 with or without ocular anomalies", "rheumatoid arthritis", "diabetic nephropathy"]
last_modified_at: 2026-12-22
description: "Foscarnet Sodium: predicted new indication Autosomal dominant familial hematuria-retinal arteriolar tortuosity-contractures syndrome (evidence level L5). In Canada: 1 DIN (1 marketed)"
---

# Foscarnet Sodium
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **4** 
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

## Foscarnet Sodium: Autosomal dominant familial hematuria-retinal arteriolar tortuosity-contractures syndrome
{: .text-alpha }

## One-Sentence Summary

Foscarnet sodium is an antiviral agent that acts as a pyrophosphate analog and blocks viral DNA polymerase.
The TxGNN model predicts it may be relevant to **autosomal dominant familial hematuria-retinal arteriolar tortuosity-contractures syndrome**, but **no clinical trials and no publications** support this prediction, so the evidence rests on the model prediction alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Autosomal dominant familial hematuria-retinal arteriolar tortuosity-contractures syndrome |
| TxGNN Prediction Score | 0.9956 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for foscarnet sodium: "Foscarnet exerts its antiviral activity by a selective inhibition at the pyrophosphate binding site on virus-specific DNA polymerases at concentrations that do not affect cellular DNA polymerases. Foscarnet does not require activation (phosphorylation) by thymidine kinase or other kinases." ([DailyMed: Foscavir (foscarnet sodium) prescribing information, Clinigen Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=90e3da4e-3b1f-428b-99ca-e4bed1c80028), label version 2025-12-11; accessed 2026-12-21.) From general pharmacology, foscarnet is a pyrophosphate analog that inhibits the DNA polymerase of herpesviruses, so its activity is directed at viral replication.

The predicted condition is a rare, inherited vascular and connective tissue disorder. Its name points to a COL4A1-related phenotype involving the kidney (hematuria), the retinal arterioles and muscle contractures, and it has no viral cause. Blocking viral DNA polymerase does not address this pathology, and no plausible mechanistic link could be identified.

The high score therefore looks like a statistical association, probably driven by the retinal terms the condition shares with other eye diseases, and not a biological rationale. The prediction should be treated as a hypothesis with no supporting evidence.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02505924 | VOCARVI | FOSCARNET SODIUM | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

Dosage form and approved indication text are not recorded for this authorization in the local data.

## Safety Considerations

Please refer to the package insert for safety information.

For context, the evidence review for other predicted conditions noted that foscarnet is known to cause kidney toxicity and electrolyte disturbances (low magnesium, calcium and phosphate). These risks would need careful weighing in a patient population that may already have renal involvement, as this syndrome does. They come from general drug knowledge and not from label text in the data compiled for this report.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a high model score (0.9956) but no clinical trials, no literature and no identifiable mechanistic link. Foscarnet's antiviral action does not match the non-infectious, genetic nature of this syndrome, and its known renal toxicity is an added concern. Evidence level is L5.

**To proceed, the following is needed:**
- A credible biological rationale linking foscarnet's activity to the disease pathway, supported by preclinical or mechanistic studies
- Mechanism-of-action data for foscarnet in a curated source
- Package insert warnings and contraindications from Health Canada, to support a safety screen, with particular attention to renal and electrolyte effects
- Any case reports, registry data or experimental models that directly study this syndrome, so the evidence level could be reassessed

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism-of-action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Foscavir (foscarnet sodium) prescribing information, Clinigen Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=90e3da4e-3b1f-428b-99ca-e4bed1c80028) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

