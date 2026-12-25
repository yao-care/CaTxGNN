---
layout: default
title: Fludarabine
parent: High Evidence (L1-L2)
nav_order: 390
drugbank_id: DB01073
evidence_level: L2
indication_count: 10
last_modified_at: 2026-11-24
description: "Fludarabine: predicted new indication Plasma cell myeloma (evidence level L2). Approved use: Not available in the data compiled for this report"
monitor_inn: "Fludarabine"
predicted_indications: ["plasma cell myeloma", "hyperthyroidism", "autosomal dominant familial hematuria-retinal arteriolar tortuosity-contractures syndrome", "indolent plasma cell myeloma", "resistance to thyroid hormone due to a mutation in thyroid hormone receptor beta", "brain small vessel disease 1 with or without ocular anomalies", "myelodysplastic syndrome", "unclassified myelodysplastic syndrome", "partial deletion of the long arm of chromosome 5", "diabetic nephropathy"]
---

# Fludarabine
{: .fs-9 }

Evidence Level: **L2** | Predicted Indications: **10** 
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

## Fludarabine: From Hematologic Malignancy Therapy to Plasma Cell Myeloma
{: .text-alpha }

## One-Sentence Summary

Fludarabine is a purine nucleoside analog chemotherapy drug that is marketed in Canada. The data compiled for this report do not include its approved indication text.
The TxGNN model predicts it may be effective for **plasma cell myeloma**, with **31 registered clinical trials** and **20 publications** in this direction. Nearly all of this evidence tests fludarabine as part of a regimen (transplant conditioning or CAR-T lymphodepletion), not as a stand-alone myeloma treatment.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not available in the data compiled for this report |
| Predicted New Indication | Plasma cell myeloma |
| TxGNN Prediction Score | 0.9982 |
| Evidence Level | L2 (conditioning and lymphodepletion use; mostly Phase 1–2 trials, with Phase 3 CAR-T trials in which fludarabine is only part of the lymphodepletion) |
| Canada Market Status | Marketed (marketed DINs: 3 of 3) |
| Number of DINs | 3 (marketed: 3) |
| Recommended Decision | Proceed with Guardrails |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for fludarabine: "Fludarabine phosphate is rapidly converted to active 2-fluoro-ara-ATP, which appears to inhibit DNA synthesis through inhibition of DNA polymerase alpha, ribonucleotide reductase and DNA primase." ([DailyMed: fludarabine phosphate prescribing information, Hisun Pharmaceuticals USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=291f6ee2-f5d2-ae6c-e063-6294a90a5951), label version 2026-09-20; accessed 2026-11-19.) Based on known pharmacology, fludarabine is a purine nucleoside analog that inhibits DNA synthesis and induces apoptosis in lymphoid cells.

In myeloma, it is used mainly in two ways:
- **Lymphodepletion** (usually with cyclophosphamide) before BCMA-directed CAR-T therapy.
- **Reduced-intensity conditioning** before allogeneic stem cell transplant, combined with busulfan, melphalan, or treosulfan.

Preclinical work (PMID 17976186) also shows some direct antimyeloma activity, including in a myeloma cell line (RPMI8226) and in vivo. Taken together, the prediction is plausible as a regimen component. It is not supported as a stand-alone antimyeloma agent.

---

## Clinical Trial Evidence

The 10 most relevant of the 31 trials are listed below.

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT03303950](https://clinicaltrials.gov/study/NCT03303950) | Phase 2 | Terminated | 6 | Busulfan/fludarabine/cyclophosphamide transplant conditioning in myeloma or myelofibrosis; stopped early |
| [NCT06045806](https://clinicaltrials.gov/study/NCT06045806) | Phase 3 | Active, not recruiting | 79 | Ide-cel plus lenalidomide maintenance vs lenalidomide alone (KarMMa-9); fludarabine is part of lymphodepletion only |
| [NCT07764978](https://clinicaltrials.gov/study/NCT07764978) | Phase 3 | Recruiting | 750 | AZD0120 BCMA/CD19 CAR-T consolidation in transplant-ineligible newly diagnosed myeloma (DURGA-5); fludarabine is likely in the lymphodepletion backbone |
| [NCT06413498](https://clinicaltrials.gov/study/NCT06413498) | Phase 3 | Active, not recruiting | 452 | Anitocabtagene autoleucel vs standard care in relapsed/refractory myeloma (iMMagine-3) |
| [NCT01658319](https://clinicaltrials.gov/study/NCT01658319) | Phase 1 | Completed | 20 | Fludarabine plus methoxyamine (TRC102) in relapsed/refractory hematologic malignancies; mixed population |
| [NCT01008462](https://clinicaltrials.gov/study/NCT01008462) | Phase 2 | Completed | 16 | Sequential autologous then nonmyeloablative haploidentical transplant in high-risk lymphoma, myeloma, or CLL |
| [NCT00309842](https://clinicaltrials.gov/study/NCT00309842) | Phase 2 | Completed | 213 | Cord blood transplant with cyclophosphamide/fludarabine/TBI conditioning; mixed hematologic diseases |
| [NCT00014508](https://clinicaltrials.gov/study/NCT00014508) | Phase 2 | Completed | N/A | Autologous transplant followed by mini-allogeneic transplant for myeloma |
| [NCT05020444](https://clinicaltrials.gov/study/NCT05020444) | Phase 1 | Active, not recruiting | 16 | TriPRIL CAR-T in relapsed/refractory myeloma; fludarabine and cyclophosphamide used for lymphodepletion |
| [NCT05577000](https://clinicaltrials.gov/study/NCT05577000) | Phase 1b | Active, not recruiting | 5 | Anti-BCMA CAR-T in relapsed/refractory myeloma; fludarabine only as lymphodepletion |

---

## Literature Evidence

The 10 most relevant of the 20 publications are listed below.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [17976186](https://pubmed.ncbi.nlm.nih.gov/17976186/) | 2007 | Preclinical | Eur J Haematol | Fludarabine inhibited myeloma cells in vitro and in vivo |
| [38483213](https://pubmed.ncbi.nlm.nih.gov/38483213/) | 2024 | Phase 1 trial | Am J Clin Oncol | Bortezomib, fludarabine, and melphalan conditioning with or without total marrow irradiation before allogeneic transplant in high-risk myeloma |
| [17310135](https://pubmed.ncbi.nlm.nih.gov/17310135/) | 2007 | Cohort | Bone Marrow Transplant | Reduced-toxicity fludarabine/treosulfan conditioning in 34 myeloma patients |
| [37701906](https://pubmed.ncbi.nlm.nih.gov/37701906/) | 2023 | Phase 2 | Leuk Res Rep | Split-dose busulfan/fludarabine/cyclophosphamide allogeneic transplant (2 myeloma patients, 4 myelofibrosis); 33.3% non-relapse mortality at 1 year |
| [40972962](https://pubmed.ncbi.nlm.nih.gov/40972962/) | 2025 | Real-world study | Transplant Cell Ther | Fludarabine exposure during lymphodepletion was associated with toxicities after ide-cel |
| [39365257](https://pubmed.ncbi.nlm.nih.gov/39365257/) | 2025 | Cohort | Blood | Standard-of-care cilta-cel in 236 patients with relapsed/refractory myeloma |
| [38659046](https://pubmed.ncbi.nlm.nih.gov/38659046/) | 2024 | Cohort | J Hematol Oncol | 5-year follow-up of LEGEND-2 LCAR-B38M CAR-T |
| [35333600](https://pubmed.ncbi.nlm.nih.gov/35333600/) | 2022 | Cohort | J Clin Oncol | Long-term follow-up of combined BCMA and CD19 CAR-T in myeloma |
| [1415309](https://pubmed.ncbi.nlm.nih.gov/1415309/) | 1992 | Review | Am J Med | Parallels and contrasts between myeloma and CLL |
| [38576761](https://pubmed.ncbi.nlm.nih.gov/38576761/) | 2024 | Review | World J Transplant | Autologous transplant conditioning regimens and CAR-T across diseases |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02246226 | FLUDARA | FLUDARABINE PHOSPHATE | Marketed |
| 02283859 | FLUDARABINE PHOSPHATE FOR INJECTION | FLUDARABINE PHOSPHATE | Marketed |
| 02438577 | FLUDARABINE PHOSPHATE INJECTION, USP | FLUDARABINE PHOSPHATE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-fludarabine-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for FLUDARA (DIN 02246226), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> FLUDARA (fludarabine phosphate) is indicated for:
> • Second-line treatment in patients with chronic lymphocytic leukemia (CLL) who have failed other conventional therapies.

Source: [FLUDARA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00072471.PDF), section 1 INDICATIONS; DIN 02246226; product monograph date 2023-09-13; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-fludarabine-1 -->

<!-- review:begin ca-lsmpcfr-20261225-fludarabine-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for FLUDARA (DIN 02246226), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Les indications de FLUDARA (phosphate de fludarabine) sont comme suit :
> • Le traitement de deuxième intention après l’échec d’autres traitements classiques chez les patients atteints de leucémie lymphoïde chronique (LLC).

Source: [FLUDARA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00072991.PDF), section 1 INDICATIONS (French product monograph); DIN 02246226; product monograph date 2023-09-13; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-fludarabine-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Conventional cytotoxic (purine nucleoside analog) |
| Myelosuppression Risk | High; significant myelosuppression and neurotoxicity at higher doses are documented in the literature (PMID 23787174, 7525188) |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | CBC with differential, liver and renal function (dose adjustment is needed in renal impairment) |
| Handling Protection | Must follow cytotoxic drug handling regulations |

---

## Safety Considerations

- **Drug Interactions**: The interaction screen returned 100 potential interactions; 20 are shown in the compiled data. Metronidazole, rosuvastatin, simvastatin, and tinidazole are rated Moderate. Levofloxacin is rated Minor. The remaining listed drugs (for example doxycycline, amphotericin B, omeprazole, and metformin) have no assigned severity (Unknown).
- **Other literature signals**: Therapy-related MDS/AML has been reported after fludarabine combination chemotherapy (PMID 20962860). Fludarabine exposure during CAR-T lymphodepletion has been associated with toxicities after ide-cel (PMID 40972962).

Please refer to the package insert for warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Proceed with Guardrails**

**Rationale:**
Fludarabine is already an established component of lymphodepletion for BCMA CAR-T therapy and of reduced-intensity conditioning for allogeneic transplant in myeloma. Evidence is mostly Phase 1–2 and indirect, because fludarabine is a regimen component and not the tested variable. Evidence for stand-alone antimyeloma use is limited to preclinical work.

**To proceed, the following is needed:**
- Approved indication text and package insert warnings and contraindications from Health Canada
- Mechanism of action data
- Studies isolating fludarabine's contribution within conditioning and lymphodepletion regimens (for example, dose and exposure optimization)
- A safety monitoring plan covering myelosuppression, neurotoxicity, and dose adjustment in renal impairment

---

**Other predictions in the data:**
- **Indolent plasma cell myeloma** (score 0.9976, L1, Proceed with Guardrails): supported by Phase 3 conditioning and transplant trials, such as NCT00075478 (TBI vs fludarabine/TBI) and NCT01231412. Fludarabine is again a regimen component.
- **Myelodysplastic syndrome** (score 0.9975, L1, Proceed with Guardrails): supported by randomized evidence for treosulfan vs busulfan, each combined with fludarabine, in older patients with AML/MDS (PMID 31606445, 35617104).
- **Unclassified myelodysplastic syndrome** (L3, research question): a single non-randomized phase II study (PMID 21659356).
- **Hyperthyroidism, diabetic nephropathy, and several rare genetic disorders**: no plausible mechanistic link and no supporting evidence. Hold, since these scores come from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: fludarabine phosphate prescribing information, Hisun Pharmaceuticals USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=291f6ee2-f5d2-ae6c-e063-6294a90a5951) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for FLUDARA added as a quotation | Added a sourced section | [FLUDARA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00072471.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for FLUDARA added as a quotation | Added a sourced section | [FLUDARA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00072991.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

