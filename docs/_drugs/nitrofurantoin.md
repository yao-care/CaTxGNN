---
layout: default
title: Nitrofurantoin
parent: Model Prediction Only (L5)
nav_order: 658
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Nitrofurantoin: predicted new indication Rheumatoid arthritis (evidence level L5). Approved use: Urinary tract infection"
monitor_inn: "NITROFURANTOIN"
predicted_indications: ["rheumatoid arthritis", "autosomal dominant familial hematuria-retinal arteriolar tortuosity-contractures syndrome", "brain small vessel disease 1 with or without ocular anomalies", "diabetic nephropathy", "brachydactyly-syndactyly syndrome", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "sclerosing cholangitis", "methemoglobinemia, alpha type", "gout", "methemoglobinemia"]
---

# Nitrofurantoin
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **10** 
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

## Nitrofurantoin: From Urinary Tract Infection to Rheumatoid Arthritis
{: .text-alpha }

## One-Sentence Summary

Nitrofurantoin is an antibacterial agent that is marketed in Canada and is used for urinary tract infections. Its original indication text is not listed in the data compiled for this report.
The TxGNN model predicts it may be effective for **rheumatoid arthritis**, but there are **0 clinical trials** and only **9 publications** (mostly adverse-effect reports), so the prediction is **not supported by therapeutic evidence**.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Urinary tract infection (general knowledge of the drug; no approved indication text in the compiled Health Canada records) |
| Predicted New Indication | Rheumatoid arthritis |
| TxGNN Prediction Score | 0.9989 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 9 of 9) |
| Number of DINs | 9 (marketed: 9) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for nitrofurantoin: "Nitrofurantoin is an antibacterial drug. […] Nitrofurantoin is reduced by a wide range of enzymes including bacterial flavoproteins to reactive intermediates which are damaging to macromolecules such as DNA and proteins." ([DailyMed: nitrofurantoin prescribing information, Somerset Therapeutics, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dd99ba40-edff-47c3-9ee4-7e5b7774e5b5), label version 2026-01-22; accessed 2026-11-19.) Nitrofurantoin is a nitrofuran-class antibacterial used for urinary tract infections. It has no known anti-inflammatory or immunomodulatory activity relevant to rheumatoid arthritis (RA).

The relationship between the original and predicted indications is weak. The available literature is dominated by adverse-effect reports: drug-induced pulmonary fibrosis, a methotrexate–nitrofurantoin interaction causing irreversible pulmonary fibrosis in a patient with RA, and a study linking antibiotic exposure to RA flares. These signals suggest possible harm in RA patients, not benefit. The high score comes from the TxGNN model (deep learning) and most likely reflects similarities the model learned between related diseases, not biological evidence or a true therapeutic signal.

The other predicted indications show the same pattern. Most are rare genetic disorders with no plausible pharmacological link. For methemoglobinemia, nitrofurantoin is a cause of the condition, not a treatment.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [31222078](https://pubmed.ncbi.nlm.nih.gov/31222078/) | 2019 | Cohort | Scientific Reports | Self-controlled case series in UK primary-care data (newly diagnosed RA cohort, n = 31,992) examining the association between antibiotic exposure and RA flares |
| [15195196](https://pubmed.ncbi.nlm.nih.gov/15195196/) | 2004 | Review | Saudi Medical Journal | Drug-induced pulmonary fibrosis; nitrofurantoin is listed as a causative drug, and RA is a predisposing systemic disease |
| [25362778](https://pubmed.ncbi.nlm.nih.gov/25362778/) | 2014 | Review | La Revue du Praticien | Drug-induced interstitial lung disease; nitrofurantoin is named among the implicated antibiotics |
| [35145797](https://pubmed.ncbi.nlm.nih.gov/35145797/) | 2022 | Case report | Cureus | A 94-year-old woman with RA on long-term methotrexate developed irreversible pulmonary fibrosis after nitrofurantoin was added |
| [3335140](https://pubmed.ncbi.nlm.nih.gov/3335140/) | 1988 | Cohort | Chest | Poor prognosis in RA patients hospitalized for interstitial lung fibrosis (not about nitrofurantoin as a treatment) |
| [41635325](https://pubmed.ncbi.nlm.nih.gov/41635325/) | 2026 | Case report | Cureus | Autoimmune hepatitis versus drug-induced liver injury; nitrofurantoin is listed as a possible cause that must be ruled out |
| [11937933](https://pubmed.ncbi.nlm.nih.gov/11937933/) | 2002 | Case report | Annales de Dermatologie et de Vénéréologie | Phenylbutazone-induced sialadenitis; nitrofurantoin is mentioned as another drug reported to cause sialadenitis |
| [8104358](https://pubmed.ncbi.nlm.nih.gov/8104358/) | 1993 | Case report | Revue de Pneumologie Clinique | Gold salt-induced pneumonitis with CD4 alveolitis (not directly about nitrofurantoin) |
| [899886](https://pubmed.ncbi.nlm.nih.gov/899886/) | 1977 | Cohort | Acta Medica Scandinavica | Short-term nitrofurantoin therapy for bacteriuria in middle-aged women, with one-year follow-up (no RA outcome) |

None of these publications shows a therapeutic benefit of nitrofurantoin in RA.

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00312738 | NITROFURANTOIN | NITROFURANTOIN | Marketed |
| 00319511 | NITROFURANTOIN | NITROFURANTOIN | Marketed |
| 02231015 | TEVA-NITROFURANTOIN | NITROFURANTOIN | Marketed |
| 02231016 | TEVA-NITROFURANTOIN | NITROFURANTOIN | Marketed |
| 02455676 | PMS-NITROFURANTOIN BID | NITROFURANTOIN | Marketed |
| 02466392 | AURO-NITROFURANTOIN BID | NITROFURANTOIN | Marketed |
| 02495503 | JAMP NITROFURANTOIN | NITROFURANTOIN | Marketed |
| 02495511 | JAMP NITROFURANTOIN | NITROFURANTOIN | Marketed |
| 02544954 | JAMP NITROFURANTOIN BID | NITROFURANTOIN | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The DINs in the table above are single-ingredient products; the table shows the current status of each in the DPD.

<!-- review:begin ca-lic-20261201s-nitrofurantoin-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All 9 licences are valid single-ingredient products." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-nitrofurantoin-1 -->

---

<!-- review:begin ca-lsmpc-20261225-nitrofurantoin-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for NITROFURANTOIN (DIN 00312738), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> NITROFURANTOIN (Nitrofurantoin Tablets) is indicated for:
> • The treatment of pyelonephritis, pyelitis, and cystitis when due to susceptible organisms.

Source: [NITROFURANTOIN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086495.PDF), section 1 INDICATIONS; DIN 00312738; product monograph date 2026-10-19; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-nitrofurantoin-1 -->

<!-- review:begin ca-lsmpcfr-20261225-nitrofurantoin-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for NITROFURANTOIN (DIN 00312738), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> NITROFURANTOIN (Comprimés de nitrofurantoïne) est indiqué pour :
> • Le traitement de la pyélonéphrite, la pyélite et la cystite lorsqu’elles sont causées par des souches sensibles de micro-organismes.

Source: [NITROFURANTOIN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086670.PDF), section 1 INDICATIONS (French product monograph); DIN 00312738; product monograph date 2026-10-19; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-nitrofurantoin-1 -->

## Safety Considerations

- **Knowledge-graph contraindication signals** (not label text): diabetes mellitus and diabetic ketoacidosis, anuria, impaired renal function, peripheral neuropathy and other peripheral nervous system disease, interstitial lung disease, pulmonary fibrosis, G6PD deficiency, drug-induced liver injury, hepatitis, obstructive jaundice and biliary tract disease, *Clostridium difficile* colitis, vitamin B12 and other B-vitamin deficiencies (including beriberi and ariboflavinosis), optic neuritis, cystinuria, galactosemia, glycogen storage disease, and perinatal necrotizing enterocolitis.
- **Drug interactions** (100 interactions recorded; examples shown):
  - Moderate: balsalazide, metronidazole, picosulfuric acid, naltrexone, rosuvastatin, simvastatin
  - Minor: anticholinergics (atropine, hyoscyamine, glycopyrronium, dicyclomine, scopolamine, and others) and magnesium-containing antacids
- **Relevance to RA:** the literature reports a methotrexate–nitrofurantoin interaction causing irreversible pulmonary fibrosis. RA patients often take methotrexate, and RA itself can involve the lungs. The risk-benefit balance is therefore unfavourable.

Please also refer to the package insert for label warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a high model score alone, with no clinical trials and no supportive literature. The published signals point toward potential harm, particularly pulmonary and hepatic toxicity and a methotrexate interaction, and there is no plausible anti-rheumatic mechanism.

**To proceed, the following is needed:**
- A plausible mechanistic hypothesis for anti-inflammatory or immunomodulatory activity in RA, supported by preclinical data
- Mechanism of action data
- Health Canada package insert warnings, contraindications and approved indication text
- A formal safety assessment for patients with RA, especially those taking methotrexate

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: nitrofurantoin prescribing information, Somerset Therapeutics, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dd99ba40-edff-47c3-9ee4-7e5b7774e5b5) |
| 2026-12-01 | „All 9 licences are valid single-ingredient products.“ → „The DINs in the table above are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for NITROFURANTOIN added as a quotation | Added a sourced section | [NITROFURANTOIN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086495.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for NITROFURANTOIN added as a quotation | Added a sourced section | [NITROFURANTOIN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086670.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

