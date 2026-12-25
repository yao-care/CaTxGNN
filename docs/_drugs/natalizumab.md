---
layout: default
title: Natalizumab
parent: Model Prediction Only (L5)
nav_order: 644
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
monitor_inn: "NATALIZUMAB"
predicted_indications: ["bronchitis", "parapsoriasis", "psoriasis", "severe nonproliferative diabetic retinopathy", "acute lichenoid pityriasis"]
description: "Natalizumab: predicted new indication Bronchitis (evidence level L5). In Canada: 1 DIN (1 marketed)"
---

# Natalizumab
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **5** 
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

## Natalizumab: Bronchitis
{: .text-alpha }

## One-Sentence Summary

Natalizumab is a monoclonal antibody originally used for multiple sclerosis and inflammatory bowel conditions, including Crohn's disease.
The TxGNN model predicts it may be effective for **bronchitis**, but this is a model prediction only, with **0 clinical trials** and **0 publications** currently supporting this specific indication.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Bronchitis |
| TxGNN Prediction Score | 0.9946 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for natalizumab: "Natalizumab binds to the α4-subunit of α4β1 and α4β7 integrins expressed on the surface of all leukocytes except neutrophils, and inhibits the α4-mediated adhesion of leukocytes to their counter-receptor(s). The receptors for the α4 family of integrins include vascular cell adhesion molecule-1 (VCAM-1), which is expressed on activated vascular endothelium, and mucosal addressin cell adhesion molecule-1 (MAdCAM-1) present on vascular endothelial cells of the gastrointestinal tract." ([DailyMed: Tysabri (natalizumab) prescribing information, Biogen Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c5fdde91-1989-4dd2-9129-4f3323ea2962), label version 2026-10-09; accessed 2026-11-19.) Based on known information, natalizumab is a monoclonal antibody that blocks alpha-4 integrin and so inhibits leukocyte trafficking into inflamed tissue. Its efficacy in multiple sclerosis and Crohn's disease is established, and mechanistically it might dampen leukocyte-driven inflammation in the airways.

The link to bronchitis is theoretical. The high TxGNN score (0.9904) is a prediction only, and no trials or literature were found to support it. Natalizumab's immunosuppressive effect may also raise the risk of respiratory infections, so the net direction of effect is unclear.

## Other Predicted Indications Reviewed

| Rank | Predicted Indication | TxGNN Score | Evidence Level | Evidence Summary |
|------|------|------|------|------|
| 2 | Parapsoriasis | 0.9937 | L5 | One case report (PMID 32470781) of unusual skin adverse events with fingolimod and natalizumab. It suggests a drug-associated event rather than a benefit. |
| 3 | Psoriasis | 0.9919 | L4 | Mixed evidence. Several case reports describe natalizumab-induced or aggravated psoriasis, while one small case series reports improvement in 18 MS patients with comorbid psoriasis. |
| 4 | Severe nonproliferative diabetic retinopathy | 0.9918 | L5 | No trials or literature. The rationale is theoretical (leukocyte adhesion in retinal inflammation). |
| 5 | Acute lichenoid pityriasis | 0.9904 | L5 | The same single case report, which points to an adverse event rather than a therapeutic effect. |

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

For bronchitis (the top prediction), currently no related literature is available.

The most substantial literature relates to the third-ranked prediction, psoriasis. It is summarised here because it is the only indication with a direct clinical signal.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [33589543](https://pubmed.ncbi.nlm.nih.gov/33589543/) | 2021 | Cohort/Case series | Neurol Neuroimmunol Neuroinflamm | Natalizumab in 18 MS patients with comorbid psoriasis; psoriasis improvement observed |
| [30323758](https://pubmed.ncbi.nlm.nih.gov/30323758/) | 2018 | Case report/Review | Case Rep Neurol | Plaque psoriasis developed during natalizumab treatment; limited case-based evidence that it can induce or aggravate psoriasis |
| [28905124](https://pubmed.ncbi.nlm.nih.gov/28905124/) | 2018 | Case report/Review | Neurol Sci | Arthritic psoriasis during natalizumab treatment |
| [35646438](https://pubmed.ncbi.nlm.nih.gov/35646438/) | 2022 | Case report | Dermatol Pract Concept | Natalizumab-induced pustular psoriasis of palms and soles |
| [40526577](https://pubmed.ncbi.nlm.nih.gov/40526577/) | 2025 | Review | Dtsch Arztebl Int | Treatment options for MS comorbid with chronic inflammatory diseases, including psoriasis and IBD |
| [25448040](https://pubmed.ncbi.nlm.nih.gov/25448040/) | 2015 | Review | Pharmacol Ther | Leukocyte integrins as therapeutic targets in inflammatory disease |
| [18345706](https://pubmed.ncbi.nlm.nih.gov/18345706/) | 2008 | Review | BioDrugs | Cell adhesion antagonists: therapeutic potential in asthma and COPD (indirect, airway-related) |
| [20298966](https://pubmed.ncbi.nlm.nih.gov/20298966/) | 2010 | Review | Lancet Neurol | PML and other JC virus disorders; notes risk with natalizumab |
| [19647202](https://pubmed.ncbi.nlm.nih.gov/19647202/) | 2009 | Review | Lancet Oncol | PML associated with rituximab, natalizumab and efalizumab (RADAR project) |
| [32470781](https://pubmed.ncbi.nlm.nih.gov/32470781/) | 2020 | Case report | Clin Neurol Neurosurg | Unusual dermatologic adverse events with fingolimod and natalizumab in an MS patient |

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02286386 | TYSABRI | NATALIZUMAB | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-natalizumab-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for TYSABRI (DIN 02286386), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> TYSABRI (natalizumab) is indicated:
> • as monotherapy (i.e. single disease-modifying agent) for the treatment of patients with the relapsing-remitting form of multiple sclerosis (MS) to reduce the frequency of clinical exacerbations, to decrease the number and volume of active brain lesions identified on magnetic resonance imaging (MRI) scans and to delay the progression of physical disability.

Source: [TYSABRI — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00078272.PDF), section 1 INDICATIONS; DIN 02286386; product monograph date 2025-01-09; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-natalizumab-1 -->

<!-- review:begin ca-lsmpcfr-20261225-natalizumab-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for TYSABRI (DIN 02286386), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> TYSABRI (natalizumab) est indiqué :
> • en monothérapie (c’est-à-dire comme agent d’un traitement de fond utilisé seul) pour le traitement de la forme rémittente de la sclérose en plaques (SEP) afin de diminuer la fréquence des poussées cliniques, de réduire le nombre et le volume des lésions cérébrales actives décelées aux examens d’imagerie par résonance magnétique (IRM) et de ralentir la progression de l’incapacité. TYSABRI est généralement recommandé chez les patients atteints de SEP qui ne répondent pas bien aux autres traitements de la SEP ou ne peuvent les tolérer.

Source: [TYSABRI — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00078441.PDF), section 1 INDICATIONS (French product monograph); DIN 02286386; product monograph date 2025-01-09; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-natalizumab-1 -->

## Safety Considerations

- **Contraindications (knowledge graph, not label text)**: progressive multifocal leukoencephalopathy (PML).
- **PML risk**: much of the literature compiled for this report concerns natalizumab-associated PML, a rare and often fatal brain infection caused by JC virus reactivation.
- **Drug interactions**: 100 interactions were identified. The main ones are:
  - **Major**: corticosteroids (hydrocortisone, prednisone, prednisolone, dexamethasone, betamethasone, budesonide, triamcinolone), mercaptopurine, trimetrexate, levamisole, and radiopharmaceuticals/radioimmunotherapies (iobenguane I-131, ibritumomab tiuxetan, tositumomab).
  - **Moderate**: naltrexone.
  - **Minor**: zinc salts (sulfate, acetate, gluconate, chloride).

Label warnings and contraindications were not available for this report; please refer to the Health Canada package insert.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
- All predicted indications rest on model scores with no clinical trials. The top prediction, bronchitis, has no supporting literature. For parapsoriasis, psoriasis and acute lichenoid pityriasis, the available reports lean toward adverse events rather than benefit. Systemic immunosuppression and PML risk are not justified without supporting evidence.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Detailed mechanism of action data
- Direct preclinical or clinical evidence for bronchitis, including whether the effect on respiratory infection risk is beneficial or harmful
- For psoriasis, a clearer determination of the direction of effect, since case reports of induced or worsened disease conflict with one small case series showing improvement
- Approved indication text and dosage form for the Canadian licence (DIN 02286386)

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Tysabri (natalizumab) prescribing information, Biogen Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c5fdde91-1989-4dd2-9129-4f3323ea2962) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for TYSABRI added as a quotation | Added a sourced section | [TYSABRI — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00078272.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for TYSABRI added as a quotation | Added a sourced section | [TYSABRI — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00078441.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

