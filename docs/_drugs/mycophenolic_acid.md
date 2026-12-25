---
layout: default
title: Mycophenolic Acid
parent: Model Prediction Only (L5)
nav_order: 636
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Mycophenolic Acid: predicted new indication Hemoglobinopathy (evidence level L5). Approved use: Not available in the data compiled for this report"
monitor_inn: "MYCOPHENOLIC ACID"
predicted_indications: ["hemoglobinopathy", "migraine disorder", "migraine with brainstem aura", "partial deletion of the short arm of chromosome 16", "beta-thalassemia with other manifestations", "pyropoikilocytosis, hereditary", "hemolytic anemia due to glucophosphate isomerase deficiency", "pyruvate kinase deficiency of red cells", "rheumatoid arthritis", "antithrombin deficiency type 2"]
---

# Mycophenolic Acid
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

## Mycophenolic Acid: From Immunosuppression in Transplantation to Hemoglobinopathy
{: .text-alpha }

## One-Sentence Summary

Mycophenolic acid is an immunosuppressant that inhibits lymphocyte proliferation. It is marketed in Canada, but the data compiled for this report do not list an approved indication.
The TxGNN model predicts it may be effective for **hemoglobinopathy**, supported by **1 clinical trial** (indirect relevance only) and **1 publication**.
The evidence is weak and indirect: the likely role is as transplant-related immunosuppression (GVHD prophylaxis) in thalassemia, not treatment of the underlying red cell disease.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not available in the data compiled for this report (licence indication text is empty) |
| Predicted New Indication | Hemoglobinopathy |
| TxGNN Prediction Score | 0.9960 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 8 of 8) |
| Number of DINs | 8 (marketed: 8) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for mycophenolic acid: "Mycophenolic acid (MPA), an immunosuppressant, is an uncompetitive and reversible inhibitor of inosine monophosphate dehydrogenase (IMPDH), and therefore inhibits the de novo pathway of guanosine nucleotide synthesis without incorporation to DNA. T- and B-lymphocytes are critically dependent for their proliferation on de novo synthesis of purines, whereas other cell types can utilize salvage pathways." ([DailyMed: Myfortic (mycophenolic acid) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=eed26501-890d-4ff6-88e7-6dbea4726e53), label version 2026-07-29; accessed 2026-11-19.) Based on known pharmacology, mycophenolic acid inhibits inosine monophosphate dehydrogenase (IMPDH), an enzyme needed for de novo guanine nucleotide synthesis. This suppresses the proliferation of T and B lymphocytes.

In hemoglobinopathies such as thalassemia, this mechanism is relevant mainly in allogeneic hematopoietic stem cell transplantation, where immunosuppression helps prevent graft-versus-host disease (GVHD). It does not act on the underlying red cell defect. A 2025 publication on off-label mycophenolate mofetil (the prodrug of mycophenolic acid) dosing in children with thalassemia undergoing transplantation suggests this use occurs in practice.

The prediction is therefore best read as support for a transplant-setting research question, not as evidence of disease-modifying activity.

Other high-scoring predictions have little support:
- **Rheumatoid arthritis** (score 0.9918, L3): the mechanism is biologically plausible, and older literature from 1991–1999 describes mycophenolate as investigational for this disease. No efficacy RCTs were identified.
- **Migraine, rare red cell enzyme or membrane disorders, antithrombin deficiency, chromosomal deletion**: model prediction only (L5), with no plausible mechanistic link in the supplied data.

---

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT02342145](https://clinicaltrials.gov/study/NCT02342145) | Phase 4 | Completed | 205 | Basiliximab for prevention of acute GVHD in unrelated allogeneic stem cell transplantation for thalassemia major. The tested drug is basiliximab, not mycophenolic acid, so this is indirect evidence only. |

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [39891881](https://pubmed.ncbi.nlm.nih.gov/39891881/) | 2025 | Cohort / population PK | Eur J Drug Metab Pharmacokinet | Population pharmacokinetic model and dosing simulation for off-label mycophenolate mofetil in children with thalassemia undergoing stem cell transplantation, to fill the gap in dosing guidance. |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02264560 | MYFORTIC | MYCOPHENOLIC ACID (MYCOPHENOLATE SODIUM) | Marketed |
| 02264579 | MYFORTIC | MYCOPHENOLIC ACID (MYCOPHENOLATE SODIUM) | Marketed |
| 02372738 | APO-MYCOPHENOLIC ACID | MYCOPHENOLIC ACID (MYCOPHENOLATE SODIUM) | Marketed |
| 02372746 | APO-MYCOPHENOLIC ACID | MYCOPHENOLIC ACID (MYCOPHENOLATE SODIUM) | Marketed |
| 02511673 | MAR-MYCOPHENOLIC ACID | MYCOPHENOLIC ACID (MYCOPHENOLATE SODIUM) | Marketed |
| 02511681 | MAR-MYCOPHENOLIC ACID | MYCOPHENOLIC ACID (MYCOPHENOLATE SODIUM) | Marketed |
| 02518511 | JAMP MYCOPHENOLIC ACID | MYCOPHENOLIC ACID (MYCOPHENOLATE SODIUM) | Marketed |
| 02518538 | JAMP MYCOPHENOLIC ACID | MYCOPHENOLIC ACID (MYCOPHENOLATE SODIUM) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The DINs in the table above are single-ingredient products; the table shows the current status of each in the DPD.

<!-- review:begin ca-lic-20261201s-mycophenolic_acid-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All 8 licences are valid single-ingredient products." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-mycophenolic_acid-1 -->

---

<!-- review:begin ca-lsmpc-20261225-mycophenolic_acid-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for MYFORTIC (DIN 02264560), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> MYFORTIC® (mycophenolate sodium) is indicated for:
> • the prophylaxis of organ rejection in patients receiving allogeneic renal transplants, administered in combination with cyclosporine, and corticosteroids.

Source: [MYFORTIC — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00083085.PDF), section 1 INDICATIONS; DIN 02264560; product monograph date 2026-01-08; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-mycophenolic_acid-1 -->

<!-- review:begin ca-lsmpcfr-20261225-mycophenolic_acid-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for MYFORTIC (DIN 02264560), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> MYFORTICMD (mycophénolate sodique) est indiqué pour :
> • la prévention du rejet du greffon chez le receveur d’une greffe de rein allogénique, en association avec la cyclosporine et les corticostéroïdes.

Source: [MYFORTIC — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00083473.PDF), section 1 INDICATIONS (French product monograph); DIN 02264560; product monograph date 2026-01-08; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-mycophenolic_acid-1 -->

## Safety Considerations

- **Drug Interactions**: 100 interactions were found in the DDI query; the 20 retrieved include one major, many moderate and a few minor.
  - **Major**: activated charcoal.
  - **Moderate**: antacids and mineral products (magnesium oxide, magnesium hydroxide, magnesium carbonate, magaldrate, aluminum hydroxide, calcium carbonate); tetracycline-class antibiotics (doxycycline, minocycline, tetracycline); other anti-infectives (amoxicillin, clarithromycin, levofloxacin, metronidazole, vancomycin, kanamycin, paromomycin).
  - **Minor**: zinc sulfate, zinc acetate, iron.

Please refer to the package insert for warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The evidence for hemoglobinopathy is indirect. The only trial tests a different drug (basiliximab), and the only publication is a dosing-modelling study of the prodrug in transplanted thalassemia patients. Any benefit would come from GVHD prophylaxis, not from treating the red cell disease. The package insert safety data are also missing, so safety screening cannot proceed.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap)
- Mechanism of action data (for example, from DrugBank)
- Licence indication text, to establish the original approved indication
- Clinical studies of mycophenolate-containing GVHD prophylaxis regimens specifically in thalassemia or other hemoglobinopathy transplants
- A decision on whether the question should be framed as a transplant-immunosuppression use rather than treatment of hemoglobinopathy itself

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data are not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Myfortic (mycophenolic acid) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=eed26501-890d-4ff6-88e7-6dbea4726e53) |
| 2026-12-01 | „All 8 licences are valid single-ingredient products.“ → „The DINs in the table above are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for MYFORTIC added as a quotation | Added a sourced section | [MYFORTIC — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00083085.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for MYFORTIC added as a quotation | Added a sourced section | [MYFORTIC — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00083473.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

