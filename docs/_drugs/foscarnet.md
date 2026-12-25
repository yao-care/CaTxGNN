---
layout: default
title: Foscarnet
parent: Model Prediction Only (L5)
nav_order: 412
drugbank_id: DB00529
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
description: "Foscarnet: predicted new indication autosomal dominant familial hematuria-retinal arteriolar tortuosity-contractures syndrome (evidence level L5). Approved use: Not listed in the Canadian license data compiled for this…"
monitor_inn: "Foscarnet"
predicted_indications: ["autosomal dominant familial hematuria-retinal arteriolar tortuosity-contractures syndrome", "brain small vessel disease 1 with or without ocular anomalies", "rheumatoid arthritis", "diabetic nephropathy"]
---

# Foscarnet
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

## Foscarnet: From Antiviral Therapy to Autosomal Dominant Familial Hematuria-Retinal Arteriolar Tortuosity-Contractures Syndrome
{: .text-alpha }

## One-Sentence Summary

Foscarnet is an antiviral drug (a pyrophosphate analog) that inhibits viral DNA polymerase, and it is best known for treating cytomegalovirus (CMV) infections of the eye.
The TxGNN model predicts it may be effective for **autosomal dominant familial hematuria-retinal arteriolar tortuosity-contractures syndrome**, but **no clinical trials and no relevant publications** currently support this prediction. It rests on the model score alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not listed in the Canadian license data compiled for this report |
| Predicted New Indication | Autosomal dominant familial hematuria-retinal arteriolar tortuosity-contractures syndrome |
| TxGNN Prediction Score | 0.9956 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for foscarnet: "Foscarnet exerts its antiviral activity by a selective inhibition at the pyrophosphate binding site on virus-specific DNA polymerases at concentrations that do not affect cellular DNA polymerases. Foscarnet does not require activation (phosphorylation) by thymidine kinase or other kinases." ([DailyMed: Foscavir (foscarnet sodium) prescribing information, Clinigen Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=90e3da4e-3b1f-428b-99ca-e4bed1c80028), label version 2025-12-11; accessed 2026-11-19.) From general pharmacology, foscarnet is a pyrophosphate analog that blocks viral DNA polymerase, and its established use is against herpesvirus infections such as CMV retinitis.

The predicted condition is an ultra-rare genetic disorder caused by COL4A1 mutations. It features tortuous retinal arteries, blood in the urine and joint contractures. It is a defect in collagen IV, not an infection. Foscarnet has no known action on this pathway, so **no plausible biological link was identified**.

The high score comes from the TxGNN model (deep learning) and most likely reflects similarities the model learned between related diseases through shared retinal features (for example, CMV retinitis), not biological evidence or a true therapeutic rationale. The score should therefore be read with caution.

Other high-scoring predictions for this drug show a similar pattern:

- **Brain small vessel disease 1 with or without ocular anomalies** (score 0.9954): also COL4A1-related, with the same lack of mechanistic link.
- **Rheumatoid arthritis** (score 0.9952): the retrieved papers mainly concern CMV/EBV infections and leflunomide, an RA drug used off-label against CMV. Foscarnet does not treat RA itself.
- **Diabetic nephropathy** (score 0.9943): foscarnet is itself nephrotoxic, so the safety direction is likely opposite to a therapeutic effect.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available for the top predicted indication.

For reference, the second-ranked prediction (brain small vessel disease) retrieved publications that match on ocular keywords only and do not address that disease:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [7802522](https://pubmed.ncbi.nlm.nih.gov/7802522/) | 1995 | RCT (CMV retinitis, toxicity comparison) | Archives of Internal Medicine | Compared morbidity and toxic effects of ganciclovir vs foscarnet in CMV retinitis; not relevant to the predicted disease |
| [8564639](https://pubmed.ncbi.nlm.nih.gov/8564639/) | 1995 | Preclinical (animal toxicity) | J Ocul Pharmacol Ther | Ocular toxicity of iontophoretic foscarnet in rabbits |
| [8865393](https://pubmed.ncbi.nlm.nih.gov/8865393/) | 1996 | Case report | Retina | CMV retinitis associated with Hodgkin's disease |
| [8660168](https://pubmed.ncbi.nlm.nih.gov/8660168/) | 1996 | Questionnaire development | Arch Ophthalmol | Visual function and quality-of-life questionnaire for CMV retinitis |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02505924 | VOCARVI | FOSCARNET SODIUM | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-foscarnet-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for VOCARVI (DIN 02505924), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Vocarvi™ is indicated for:
> Cytomegalovirus Retinitis
>  the treatment of cytomegalovirus (CMV) retinitis in patients with acquired immunodeficiency syndrome (AIDS);

Source: [VOCARVI — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00058230.PDF), section 1 INDICATIONS; DIN 02505924; product monograph date 2020-10-05; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-foscarnet-1 -->

<!-- review:begin ca-lsmpcfr-20261225-foscarnet-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for VOCARVI (DIN 02505924), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> L’emploi de VocarviMC est indiqué dans les cas suivants :
> Rétinite à cytomégalovirus
> • Le traitement de la rétinite à cytomégalovirus (CMV) chez les patients atteints du syndrome d’immunodéficience acquise (sida);
> • Le traitement combiné de VocarviMC et du ganciclovir pour les rétinites à CMV chez les patients qui ont le SIDA ayant récidivé à la suite d’une monothérapie avec l’un ou l’autre médicament; et

Source: [VOCARVI — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00058991.PDF), section 1 INDICATIONS (French product monograph); DIN 02505924; product monograph date 2020-10-05; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-foscarnet-1 -->

## Safety Considerations

**Knowledge-graph contraindication signals** (from drug-disease contraindication links in the TxGNN knowledge graph, not from label text):

- **Cardiac rhythm:** long QT syndrome (including familial), torsades de pointes
- **Neurological:** epilepsy
- **Kidney and electrolytes:** kidney disease, potassium deficiency, hypercalcemia, nephrocalcinosis, phosphorus metabolism disease, hyperphosphatemia, hypophosphatemia
- **Blood:** neutropenia (including several congenital forms), agranulocytosis, anemia, macrocytic anemia, cyclic hematopoiesis

**Drug Interactions:** 100 interactions were identified. Examples include:

- **Major:** amphotericin B (including lipid complex), dolasetron, bupropion
- **Moderate:** famotidine, omeprazole, rabeprazole, dexlansoprazole, clarithromycin, hydrocortisone, dexamethasone, betamethasone, triamcinolone, beclomethasone, mesalazine, balsalazide, loperamide, bisacodyl, picosulfuric acid, polyethylene glycol with electrolytes

The documented toxicities of foscarnet (kidney impairment, electrolyte disturbance, seizures) would be a particular concern in the vulnerable populations of the predicted indications, such as patients with cerebrovascular disease or kidney disease.

Please refer to the package insert for label warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a model score alone (evidence level L5), with no clinical trials and no relevant literature. No biological link exists between a viral DNA polymerase inhibitor and a collagen IV disorder. The drug's known kidney, electrolyte, cardiac-rhythm and seizure risks add further concern. The other top predictions show no stronger support.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (currently missing, and a blocking gap for safety screening)
- Mechanism of action data from DrugBank
- Original approved indication from the Canadian license (currently blank)
- Preclinical or mechanistic evidence showing a plausible effect in COL4A1-related disease
- A reassessment of whether the TxGNN score reflects true therapeutic potential or only similarities the model learned between related retinal-phenotype diseases, not biological evidence

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Foscavir (foscarnet sodium) prescribing information, Clinigen Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=90e3da4e-3b1f-428b-99ca-e4bed1c80028) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for VOCARVI added as a quotation | Added a sourced section | [VOCARVI — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00058230.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for VOCARVI added as a quotation | Added a sourced section | [VOCARVI — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00058991.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

