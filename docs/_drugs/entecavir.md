---
layout: default
title: Entecavir
parent: Moderate Evidence (L3-L4)
nav_order: 332
evidence_level: L4
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "ENTECAVIR"
predicted_indications: ["chronic hepatitis C virus infection", "HIV infectious disease", "hepatitis C virus infection", "simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "hepatitis, viral, animal", "hepatitis E virus infection", "hepatitis A virus infection"]
description: "Entecavir: predicted new indication Chronic hepatitis C virus infection (evidence level L4). In Canada: 10 DINs (10 marketed)"
---

# Entecavir
{: .fs-9 }

Evidence Level: **L4** | Predicted Indications: **9** 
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

## Entecavir: Chronic hepatitis C virus infection
{: .text-alpha }

## One-Sentence Summary

Entecavir is an antiviral drug originally used to treat chronic hepatitis B virus (HBV) infection.
The TxGNN model predicts it may be effective for **chronic hepatitis C virus infection**, but the evidence is weak: **2 clinical trials** and **20 publications** are linked to this prediction, and none shows entecavir treating hepatitis C. They address HBV in patients who have both infections.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Chronic hepatitis C virus infection |
| TxGNN Prediction Score | 0.9998 |
| Evidence Level | L4 |
| Canada Market Status | Marketed (marketed DINs: 10 of 10) |
| Number of DINs | 10 (marketed: 10) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for entecavir: "Entecavir is an antiviral drug against hepatitis B virus. […] Entecavir, a deoxyguanosine nucleoside analogue with activity against HBV reverse transcriptase (rt), is efficiently phosphorylated to the active triphosphate form, which has an intracellular half-life of 15 hours. By competing with the natural substrate deoxyguanosine triphosphate, entecavir triphosphate functionally inhibits all three activities of the HBV reverse transcriptase: base priming, reverse transcription of the negative strand from the pregenomic messenger RNA, and synthesis of the positive strand of HBV DNA." ([DailyMed: Baraclude (entecavir) prescribing information, E.R. Squibb & Sons, L.L.C.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=046e61c9-9298-4b2e-b76e-b26b81fecd20), label version 2019-11-06; accessed 2026-11-19.) Based on established pharmacology, entecavir is a guanosine nucleoside analogue. Inside cells it is converted to its triphosphate form, which competes with the natural nucleotide dGTP and blocks the HBV polymerase.

Hepatitis B and C are both chronic viral liver infections, so the similarity the model learned between them is understandable. The mechanisms differ, though. HCV replicates with its own RNA-dependent RNA polymerase (NS5B), and entecavir has no known direct activity against it. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence of an antiviral effect on HCV.

The one plausible clinical link is co-infection. In people with both HBV and HCV, entecavir can suppress HBV replication or prevent HBV reactivation during HCV direct-acting antiviral (DAA) therapy. That is an HBV benefit, not treatment of HCV.

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT02555943](https://clinicaltrials.gov/study/NCT02555943) | Phase 2/3 | Completed | 23 | Tracks HBV reactivation during HCV DAA therapy in HCV/HBV co-infected patients. It does not test entecavir against HCV. |
| [NCT04405011](https://clinicaltrials.gov/study/NCT04405011) | Not applicable | Unknown | 60 | Tests whether prophylactic nucleos(t)ide analogues, with 12 vs 24 weeks of prophylaxis, prevent HBV reactivation in co-infected patients on DAA therapy. This supports HBV prophylaxis, not HCV efficacy. |

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [34864158](https://pubmed.ncbi.nlm.nih.gov/34864158/) | 2022 | RCT | Clin Gastroenterol Hepatol | Entecavir prevents HBV reactivation during DAA treatment of HCV/HBV dual infection (an HBV-protective effect). |
| [25027705](https://pubmed.ncbi.nlm.nih.gov/25027705/) | 2014 | Review | Minerva Gastroenterol Dietol | Antiviral drugs for hepatitis B and C and their effects on kidney function. |
| [24773464](https://pubmed.ncbi.nlm.nih.gov/24773464/) | 2014 | Review | Expert Opin Pharmacother | Advances in treating HBV/HCV co-infection. |
| [16937041](https://pubmed.ncbi.nlm.nih.gov/16937041/) | 2006 | Review | Wien Med Wochenschr | Current treatment and future prospects for chronic hepatitis B and C. |
| [36146665](https://pubmed.ncbi.nlm.nih.gov/36146665/) | 2022 | Cohort | Viruses | HCV reactivation in anti-HCV-positive chronic hepatitis B patients (66 patients) on nucleos(t)ide analogue therapy for HBV. |
| [35108715](https://pubmed.ncbi.nlm.nih.gov/35108715/) | 2022 | Not classified | Dig Dis | Incidence and course of HBV reactivation in patients treated with DAAs for hepatitis C. |
| [28230928](https://pubmed.ncbi.nlm.nih.gov/28230928/) | 2017 | Not classified | J Gastroenterol Hepatol | HBV reactivation risk in chronic hepatitis C patients with HBV infection treated with DAAs. |
| [32173307](https://pubmed.ncbi.nlm.nih.gov/32173307/) | 2020 | Not classified | Clin Res Hepatol Gastroenterol | Present and future management of viral hepatitis B and C in children. |
| [24868325](https://pubmed.ncbi.nlm.nih.gov/24868325/) | 2014 | Not classified | World J Hepatol | Management of hepatitis B and C before and after liver and kidney transplantation. Entecavir and tenofovir are described for HBV. |
| [28487602](https://pubmed.ncbi.nlm.nih.gov/28487602/) | 2017 | Not classified | World J Gastroenterol | HBV infection and alcohol consumption as causes of hepatocellular carcinoma. |

## Canada Market Information

The DINs in the table below are single-ingredient products; the table shows the current status of each in the DPD. Dosage form and approved-indication text were not available for these licenses.

<!-- review:begin ca-lic-20261201s-entecavir-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Entecavir has 10 valid single-ingredient licenses in Canada, and no cancelled ones." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-entecavir-1 -->

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02282224 | BARACLUDE | ENTECAVIR | Marketed |
| 02396955 | APO-ENTECAVIR | ENTECAVIR | Marketed |
| 02430576 | PMS-ENTECAVIR | ENTECAVIR | Marketed |
| 02430584 | PMS-ENTECAVIR | ENTECAVIR | Marketed |
| 02448777 | AURO-ENTECAVIR | ENTECAVIR (ENTECAVIR MONOHYDRATE) | Marketed |
| 02453797 | ENTECAVIR TABLETS | ENTECAVIR (ENTECAVIR MONOHYDRATE) | Marketed |
| 02467232 | JAMP ENTECAVIR | ENTECAVIR (ENTECAVIR MONOHYDRATE) | Marketed |
| 02479907 | ACCEL-ENTECAVIR | ENTECAVIR (ENTECAVIR MONOHYDRATE) | Marketed |
| 02485907 | MINT-ENTECAVIR | ENTECAVIR (ENTECAVIR MONOHYDRATE) | Marketed |
| 02527154 | ENTECAVIR | ENTECAVIR | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-entecavir-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for BARACLUDE (DIN 02282224), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> BARACLUDE (entecavir) is indicated for the treatment of chronic hepatitis B virus infection in adults with evidence of active viral replication and either evidence of persistent elevations in serum aminotransferases (ALT or AST) or histologically active disease.
> This indication is based on efficacy and safety data in nucleoside-treatment-naive and in lamivudine-refractory adult patients with HBeAg-positive or HBeAg-negative chronic HBV infection with compensated liver disease and on more limited data in adult patients with HIV/HBV co-infection who have received prior lamivudine therapy.

Source: [BARACLUDE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00058046.PDF), section 1 INDICATIONS; DIN 02282224; product monograph date 2020-09-23; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-entecavir-1 -->

<!-- review:begin ca-lsmpcfr-20261225-entecavir-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for BARACLUDE (DIN 02282224), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> BARACLUDE (entécavir) est indiqué dans le traitement de l’infection chronique par le virus de l’hépatite B (VHB) chez l’adulte en présence de réplication virale active et de hausses persistantes des aminotransférases sériques (ALAT ou ASAT) ou de maladie évolutive démontrée à l’histologie.

Source: [BARACLUDE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00058360.PDF), section 1 INDICATIONS (French product monograph); DIN 02282224; product monograph date 2020-09-23; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-entecavir-1 -->

## Safety Considerations

- **Contraindication-related conditions (from the knowledge graph, not label text):** impaired renal function, fatty liver disease, non-alcoholic steatohepatitis, and lactic acidosis.
- **Monitoring points from the evidence review:** lactic acidosis, renal function, thrombocytopenia (a case report exists, PMID 34823407), and hepatitis flares after stopping treatment.
- **Drug interactions:** 44 interactions were recorded, and all those shown are Moderate. The main ones are:
  - Acid-suppressing H2 blockers: famotidine, ranitidine, cimetidine.
  - Metformin.
  - Potentially nephrotoxic agents: amphotericin B (several formulations), vancomycin, kanamycin, neomycin, polymyxin B.
  - Levofloxacin, amoxicillin, and orlistat.
  - Aminosalicylates: mesalazine, balsalazide, olsalazine, sulfasalazine.

Please also refer to the package insert for full safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
- The TxGNN score is very high (0.9998), but there is no evidence that entecavir treats hepatitis C. Entecavir targets the HBV polymerase, not HCV NS5B.
- The linked trials and publications concern HBV reactivation in HBV/HCV co-infected patients, which is an HBV indication.
- HCV already has highly effective, specific direct-acting antivirals, so there is little need for this repurposing.

**To proceed, the following is needed:**
- In vitro evidence of anti-HCV activity, such as replicon assays.
- Detailed mechanism of action data to support or refute a link to HCV.
- If the co-infection use is of interest, a separate evaluation framed as HBV reactivation prophylaxis during HCV DAA therapy, not HCV treatment.
- The package insert warnings and contraindications from Health Canada, which were missing from the data compiled for this report.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Baraclude (entecavir) prescribing information, E.R. Squibb & Sons, L.L.C.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=046e61c9-9298-4b2e-b76e-b26b81fecd20) |
| 2026-12-01 | „Entecavir has 10 valid single-ingredient licenses in Canada, and no cancelled ones.“ → „The DINs in the table below are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for BARACLUDE added as a quotation | Added a sourced section | [BARACLUDE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00058046.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for BARACLUDE added as a quotation | Added a sourced section | [BARACLUDE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00058360.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

