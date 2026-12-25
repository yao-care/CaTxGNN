---
layout: default
title: Pantoprazole
parent: Model Prediction Only (L5)
nav_order: 704
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "PANTOPRAZOLE"
predicted_indications: ["duodenal obstruction"]
description: "Pantoprazole: predicted new indication Duodenal obstruction (evidence level L5). In Canada: at least 20 DINs"
---

# Pantoprazole
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **1** 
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

## Pantoprazole: Duodenal obstruction
{: .text-alpha }

## One-Sentence Summary

Pantoprazole is a proton pump inhibitor originally used for peptic ulcer disease, gastroesophageal reflux disease, esophagitis and Zollinger-Ellison syndrome.
The TxGNN model predicts it may be effective for **duodenal obstruction**, with **1 completed Phase 3 trial** in the top-ranked indication and **18 publications** supporting this direction.
This prediction largely overlaps with the drug's established use, so it is closer to a marketed indication than to true repurposing.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Duodenal obstruction |
| TxGNN Prediction Score | 0.9921 |
| Evidence Level | L5 (by the strict rules: 1 completed Phase 3 RCT in this indication). Supporting trials for the closely related duodenal ulcer prediction would qualify as L1. |
| Canada Market Status | Marketed (marketed DINs on record: at least 19; cancelled: 1) |
| Number of DINs | at least 20 |
| Recommended Decision | Proceed with Guardrails |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for pantoprazole: "Pantoprazole is a PPI that suppresses the final step in gastric acid production by covalently binding to the (H +, K + )-ATPase enzyme system at the secretory surface of the gastric parietal cell. This effect leads to inhibition of both basal and stimulated gastric acid secretion irrespective of the stimulus." ([DailyMed: Protonix I.V. (pantoprazole sodium) prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3cde88e6-28f2-4cbe-8c3f-770b05cc0e1b), label version 2026-11-06; accessed 2026-11-19.) Based on the published literature, however, pantoprazole irreversibly inhibits the gastric H+/K+ ATPase (the proton pump) in parietal cells. This suppresses gastric acid secretion and allows ulcers to heal.

Peptic ulcers are acid-mediated injuries. The predicted indication is therefore essentially the same disease as the drug's original use, and the mechanism applies directly. This is an on-label use rather than a novel repurposing candidate.

Other predictions from the model show a gradient of plausibility:
- **Duodenal ulcer**: well supported, with Phase 3 and head-to-head RCTs against ranitidine and omeprazole.
- **Gastrojejunal (marginal) ulcer and peptic ulcer perforation**: mechanistically plausible, but supported only by indirect evidence. Pantoprazole is an adjunct to repair or other management here.
- **Duodenogastric reflux**: pantoprazole mainly reduces acid reflux and has limited direct effect on bile reflux.
- **Duodenal obstruction**: no clear mechanistic link. The obstruction is usually mechanical, and the high score likely reflects network proximity to peptic ulcer disease.

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT02084420](https://clinicaltrials.gov/study/NCT02084420) | Phase 3 | Completed | 323 | Multicenter, randomized, double-blind trial of ilaprazole vs pantoprazole triple therapy for 7 days in H. pylori-positive gastric and/or duodenal ulcer patients |

Further trials were retrieved for the closely related duodenal ulcer prediction:

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00374101](https://clinicaltrials.gov/study/NCT00374101) | Phase 3 | Completed | 450 | High vs standard dose PPI with endoscopic therapy for bleeding peptic ulcers |
| [NCT00843063](https://clinicaltrials.gov/study/NCT00843063) | Phase 4 | Completed | 161 | Famotidine vs pantoprazole to prevent recurrent aspirin-induced ulcers |
| [NCT02467621](https://clinicaltrials.gov/study/NCT02467621) | Phase 4 | Completed | 3350 | SUP-ICU: stress ulcer prophylaxis with pantoprazole in ICU patients |
| [NCT02551744](https://clinicaltrials.gov/study/NCT02551744) | N/A | Completed | 101 | Pantoprazole vs famotidine to prevent recurrent ulcers in thienopyridine users |
| [NCT00261300](https://clinicaltrials.gov/study/NCT00261300) | Phase 3 | Completed | 100 | Long-term pantoprazole in chronic acid peptic complaints |
| [NCT01182597](https://clinicaltrials.gov/study/NCT01182597) | Phase 3 | Unknown | 190 | Oral vs IV PPI in high-risk bleeding peptic ulcers after endoscopic hemostasis |
| [NCT00001191](https://clinicaltrials.gov/study/NCT00001191) | Phase 2 | Completed | Not reported | Oral omeprazole and IV pantoprazole in gastric acid hypersecretion (Zollinger-Ellison syndrome) |
| [NCT00881413](https://clinicaltrials.gov/study/NCT00881413) | Phase 4 | Withdrawn | 0 | Esomeprazole vs pantoprazole for rebleeding prevention; no data |
| [NCT00839488](https://clinicaltrials.gov/study/NCT00839488) | Phase 4 | Terminated | 6 | IV pantoprazole vs famotidine for stress ulcer prophylaxis; too small to be informative |

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [7569755](https://pubmed.ncbi.nlm.nih.gov/7569755/) | 1995 | RCT | Scand J Gastroenterol | Multicentre study of pantoprazole vs ranitidine in acute duodenal ulcer |
| [7614102](https://pubmed.ncbi.nlm.nih.gov/7614102/) | 1995 | RCT | Eur J Gastroenterol Hepatol | Double-blind comparison of pantoprazole 40 mg and omeprazole 20 mg for acute duodenal ulcer healing |
| [38345252](https://pubmed.ncbi.nlm.nih.gov/38345252/) | 2024 | Systematic review / network meta-analysis | Am J Gastroenterol | P-CAB vs PPI for healing grade C/D esophagitis |
| [8882382](https://pubmed.ncbi.nlm.nih.gov/8882382/) | 1996 | Review | Drugs | Pantoprazole 40 mg was superior to ranitidine and equivalent to omeprazole in short-term treatment of acute peptic ulcer and reflux oesophagitis |
| [19938880](https://pubmed.ncbi.nlm.nih.gov/19938880/) | 2009 | Review | Clin Drug Investig | Pantoprazole binds irreversibly to the proton pump, with a long duration of action and few known drug interactions |
| [11402494](https://pubmed.ncbi.nlm.nih.gov/11402494/) | 2001 | Review | Am J Health Syst Pharm | Pharmacology, pharmacokinetics, efficacy and dosing of pantoprazole |
| [10638560](https://pubmed.ncbi.nlm.nih.gov/10638560/) | 2000 | Comparative study | Am J Gastroenterol | Pantoprazole vs ranitidine in duodenal ulcer, multicenter study in Brazil |
| [38384180](https://pubmed.ncbi.nlm.nih.gov/38384180/) | 2024 | RCT | Gut Liver | Tegoprazan (a P-CAB) vs active control for endoscopic resection-induced ulcers |
| [15244210](https://pubmed.ncbi.nlm.nih.gov/15244210/) | 2003 | Comparative study | Hepatogastroenterology | Lansoprazole vs pantoprazole in active duodenal ulcer and H. pylori eradication |
| [23480366](https://pubmed.ncbi.nlm.nih.gov/23480366/) | 2013 | Preclinical (rat) | J Pineal Res | Melatonin vs pantoprazole or ranitidine in a reflux esophagitis model |

## Canada Market Information

Dosage form and approved indication text are not available for these records.

<!-- review:begin ca-lic-20261105-pantoprazole-1 -->

> **Review correction (2026-11-05)**: Originally stated: "Health Canada lists 20 valid single-ingredient pantoprazole authorizations. Dosage form and approved indication text are not available for these records." Removed: the number or status of DINs stated here did not match the Health Canada DPD data (the Health Canada Drug Product Database as of 2026-11-05). Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261105-pantoprazole-1 -->

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02267233 | TECTA | PANTOPRAZOLE (PANTOPRAZOLE MAGNESIUM) | Marketed |
| 02285487 | TEVA-PANTOPRAZOLE | PANTOPRAZOLE (PANTOPRAZOLE SODIUM SESQUIHYDRATE) | Marketed |
| 02292920 | APO-PANTOPRAZOLE | PANTOPRAZOLE (PANTOPRAZOLE SODIUM) | Marketed |
| 02301075 | SANDOZ PANTOPRAZOLE | PANTOPRAZOLE (PANTOPRAZOLE SODIUM SESQUIHYDRATE) | Marketed |
| 02305046 | SPC-PANTOPRAZOLE | PANTOPRAZOLE (PANTOPRAZOLE SODIUM SESQUIHYDRATE) | Marketed |
| 02318695 | PANTOPRAZOLE | PANTOPRAZOLE (PANTOPRAZOLE SODIUM) | Marketed |
| 02357054 | JAMP-PANTOPRAZOLE | PANTOPRAZOLE (PANTOPRAZOLE SODIUM SESQUIHYDRATE) | Marketed |
| 02370808 | PANTOPRAZOLE | PANTOPRAZOLE (PANTOPRAZOLE SODIUM SESQUIHYDRATE) | Marketed |
| 02392615 | JAMP PANTOPRAZOLE SODIUM | PANTOPRAZOLE (PANTOPRAZOLE SODIUM SESQUIHYDRATE) | Marketed |
| 02415208 | AURO-PANTOPRAZOLE | PANTOPRAZOLE (PANTOPRAZOLE SODIUM SESQUIHYDRATE) | Marketed |
| 02417448 | MINT-PANTOPRAZOLE | PANTOPRAZOLE (PANTOPRAZOLE SODIUM SESQUIHYDRATE) | Marketed |
| 02428180 | PANTOPRAZOLE | PANTOPRAZOLE (PANTOPRAZOLE SODIUM SESQUIHYDRATE) | Marketed |
| 02431327 | PANTOPRAZOLE | PANTOPRAZOLE (PANTOPRAZOLE SODIUM SESQUIHYDRATE) | Marketed |
| 02440628 | TEVA-PANTOPRAZOLE MAGNESIUM | PANTOPRAZOLE (PANTOPRAZOLE MAGNESIUM) | Marketed |
| 02458969 | PANTOPRAZOLE FOR INJECTION | PANTOPRAZOLE (PANTOPRAZOLE SODIUM SESQUIHYDRATE) | Marketed |
| 02466147 | PANTOPRAZOLE T | PANTOPRAZOLE (PANTOPRAZOLE MAGNESIUM HEMIPENTAHYDRATE) | Marketed |
| 02467372 | M-PANTOPRAZOLE | PANTOPRAZOLE (PANTOPRAZOLE SODIUM SESQUIHYDRATE) | Marketed |
| 02481588 | AG-PANTOPRAZOLE SODIUM | PANTOPRAZOLE (PANTOPRAZOLE SODIUM SESQUIHYDRATE) | Marketed |
| 02557304 | NB-PANTOPRAZOLE | PANTOPRAZOLE (PANTOPRAZOLE SODIUM SESQUIHYDRATE) | Marketed |
| 02306727 | PANTOPRAZOLE SODIUM FOR INJECTION | PANTOPRAZOLE (PANTOPRAZOLE SODIUM) | Cancelled post market |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

The data contain only part of the DINs for this ingredient; the list may be incomplete.

<!-- licenses:end -->

Injectable products (for example DIN 02458969 and 02306727) are also among the authorizations.

<!-- review:begin ca-lic-20261201s-pantoprazole-1 -->

> **Review correction (2026-12-01)**: Originally stated: "are also among the valid authorizations." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-pantoprazole-1 -->

<!-- review:begin ca-lsmpc-20261225-pantoprazole-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for TECTA (DIN 02267233), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> TECTA (pantoprazole magnesium enteric-coated tablets) is indicated for the treatment of conditions where a reduction of gastric acid secretion is required, such as the following:
> • Duodenal ulcer
> • Gastric ulcer
> • Reflux esophagitis
> • Symptomatic gastro-esophageal reflux disease (such as, acid regurgitation and heartburn)
> • Helicobacter pylori (H. pylori) associated duodenal ulcer

Source: [TECTA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086650.PDF), section 1 INDICATIONS; DIN 02267233; product monograph date 2026-11-10; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-pantoprazole-1 -->

<!-- review:begin ca-lsmpcfr-20261225-pantoprazole-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for TECTA (DIN 02267233), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> TECTA (comprimés de pantoprazole magnésien à enrobage entéro-soluble) est indiqué dans le traitement des affections où une diminution de la sécrétion d’acide gastrique est nécessaire, telles :
> • l’ulcère duodénal
> • l’ulcère gastrique
> • l’œsophagite par reflux gastro-œsophagien
> • le reflux gastro-œsophagien symptomatique (c’est-à-dire, régurgitation d’acide gastrique et brûlures d’estomac)
> • l’ulcère duodénal associé à l’infection à Helicobacter pylori (H. pylori)

Source: [TECTA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086926.PDF), section 1 INDICATIONS (French product monograph); DIN 02267233; product monograph date 2026-11-10; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-pantoprazole-1 -->

## Safety Considerations

- **Contraindications from the knowledge graph (not label text)**: osteoporosis, postmenopausal osteoporosis, bone fracture, pernicious anemia. These reflect known concerns with long-term acid suppression, such as effects on bone health and vitamin B12 absorption.
- **Drug interactions**: 100 interactions were identified. Examples:
  - **Major**: acalabrutinib, atazanavir.
  - **Moderate**: hydrochlorothiazide, alpelisib, amphotericin B, amikacin, amphetamine, fenofibrate, apalutamide, armodafinil, atorvastatin, bosutinib, bumetanide.
  - **Minor**: acetylsalicylic acid, axitinib, bortezomib, brivaracetam, cyanocobalamin.

  Absorption of acid-dependent drugs such as atazanavir and acalabrutinib may be reduced by acid suppression.

Package insert warnings and contraindications from Health Canada have not been obtained. Please refer to the package insert for complete safety information.

## Conclusion and Next Steps

**Decision: Proceed with Guardrails**

**Rationale:**
Pantoprazole is already marketed in Canada, and its acid-suppressing mechanism directly fits ulcer healing. A completed Phase 3 RCT and head-to-head RCTs in duodenal ulcer support this. The label-level safety information has not yet been reviewed, which is why the decision carries guardrails.

<!-- review:begin ca-lic-20261105-pantoprazole-2 -->

> **Review correction (2026-11-05)**: Originally stated: "Pantoprazole is already marketed in Canada with 20 valid authorizations, and its acid-suppressing mechanism directly fits ulcer healing." Removed: the number or status of DINs stated here did not match the Health Canada DPD data (the Health Canada Drug Product Database as of 2026-11-05). Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261105-pantoprazole-2 -->

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Approved indication text, dosage forms and routes for the Canadian authorizations
- Detailed mechanism of action data from DrugBank
- A safety plan for long-term use (bone health, vitamin B12 status) and for interacting drugs such as atazanavir and acalabrutinib
- Evidence for the lower-ranked predictions (gastrojejunal ulcer, peptic ulcer perforation, duodenogastric reflux) before pursuing them. Duodenal obstruction should stay on hold, as there is no supporting evidence.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-05 | Removed: "Health Canada lists 20 valid single-ingredient pantoprazole authorizations" | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-11-05 | Removed: "with 20 valid authorizations" | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Protonix I.V. (pantoprazole sodium) prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3cde88e6-28f2-4cbe-8c3f-770b05cc0e1b) |
| 2026-12-01 | „are also among the valid authorizations.“ → „are also among the authorizations.“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for TECTA added as a quotation | Added a sourced section | [TECTA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086650.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for TECTA added as a quotation | Added a sourced section | [TECTA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086926.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

