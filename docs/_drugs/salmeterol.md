---
layout: default
title: Salmeterol
parent: Model Prediction Only (L5)
nav_order: 835
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
monitor_inn: "SALMETEROL"
predicted_indications: ["respiratory malformation", "Rienhoff syndrome", "atopic eczema"]
description: "Salmeterol: predicted new indication Respiratory malformation (evidence level L5). In Canada: 12 DINs (12 marketed)"
---

# Salmeterol
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **3** 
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

## Salmeterol: Respiratory malformation
{: .text-alpha }

## One-Sentence Summary

Salmeterol is a long-acting beta2-adrenergic agonist that is marketed in Canada as an inhaled medicine.
The TxGNN model predicts it may be useful for **respiratory malformation**, but no study directly addresses this disease.
The only supporting material is **2 loosely related clinical trials** and **several publications on other airway conditions**, so the evidence is weak.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Respiratory malformation |
| TxGNN Prediction Score | 0.9991 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 12 of 12) |
| Number of DINs | 12 (marketed: 12) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for salmeterol: "Salmeterol is a selective LABA. In vitro studies show salmeterol to be at least 50 times more selective for beta 2 -adrenoceptors than albuterol. Although beta 2 -adrenoceptors are the predominant adrenergic receptors in bronchial smooth muscle and beta 1 -adrenoceptors are the predominant receptors in the heart, there are also beta 2 -adrenoceptors in the human heart comprising 10% to 50% of the total beta-adrenoceptors." ([DailyMed: Serevent Diskus (salmeterol xinafoate) prescribing information, GlaxoSmithKline LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=12d9728e-6b5c-4aee-bfb0-745e542ed2e4), label version 2022-10-10; accessed 2026-11-19.) Salmeterol belongs to the long-acting beta2-agonist class. These drugs relax airway smooth muscle and may also influence ciliary beat frequency and mucociliary clearance.

"Respiratory malformation" is a heterogeneous category with no single, direct mechanistic rationale for salmeterol. Any plausible link is indirect. Some conditions with abnormal ciliary function or impaired airway clearance, such as primary ciliary dyskinesia and cystic fibrosis, might respond to agents that modulate ciliary activity. This evidence is not specific to malformation. The high TxGNN score should therefore be treated as a hypothesis-generating signal, not as proof of benefit.

---

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00005110](https://clinicaltrials.gov/study/NCT00005110) | Not applicable | Suspended | Not reported | Six-month comparison of inhaled salmeterol with albuterol or placebo for long-term bronchodilator benefit in cystic fibrosis. This is a related airway disease, not a malformation. |
| [NCT01681979](https://clinicaltrials.gov/study/NCT01681979) | Not applicable | Completed | 1 | Study of asthma treatment in pregnancy and adverse pregnancy outcomes. Not related to respiratory malformation. |

Neither trial studies respiratory malformation directly.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [34902004](https://pubmed.ncbi.nlm.nih.gov/34902004/) | 2022 | RCT | JAMA Pediatrics | Inhaled corticosteroids alone or with long-acting beta2-agonists for reduced lung function in preterm-born children. This is a related population, not malformation. |
| [15293609](https://pubmed.ncbi.nlm.nih.gov/15293609/) | 2004 | Randomized crossover study | European Respiratory Journal | In 23 patients with COPD, salmeterol reduced lung hyperinflation and changed the ventilatory response to exercise. |
| [26229457](https://pubmed.ncbi.nlm.nih.gov/26229457/) | 2015 | Review | Int J Chron Obstruct Pulmon Dis | Role of dual bronchodilation in COPD management. |
| [20528601](https://pubmed.ncbi.nlm.nih.gov/20528601/) | 2010 | Review | Journal of Asthma | Review of a combined inhaled corticosteroid and long-acting beta2-agonist inhaler in persistent asthma. |
| [22608352](https://pubmed.ncbi.nlm.nih.gov/22608352/) | 2012 | Observational | Respiratory Medicine | Nasal ciliary beating is depressed in COPD, which provides context for ciliary function. |
| [30021361](https://pubmed.ncbi.nlm.nih.gov/30021361/) | 2018 | Preclinical | Biomedicine & Pharmacotherapy | Thyme extract increased mucociliary beating frequency in cells from COPD patients. Salmeterol was not tested. |
| [20703071](https://pubmed.ncbi.nlm.nih.gov/20703071/) | 2010 | Case report | Arerugi | A patient with primary ciliary dyskinesia who had previously been diagnosed with asthma. |

None of these publications studies salmeterol in respiratory malformation.

---

## Canada Market Information

The table below lists each DIN with its current status in the DPD. Several are products that combine salmeterol with fluticasone propionate, so they do not describe the approval of salmeterol alone.

<!-- review:begin ca-lic-20261201s-salmeterol-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Health Canada records show 12 valid licences, with none cancelled." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-salmeterol-1 -->

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02231129 | SEREVENT DISKUS (50MCG/DOSE) | SALMETEROL (SALMETEROL XINAFOATE) | Marketed |
| 02240835 | ADVAIR 100 DISKUS | FLUTICASONE PROPIONATE; SALMETEROL (SALMETEROL XINAFOATE) | Marketed |
| 02240836 | ADVAIR 250 DISKUS | FLUTICASONE PROPIONATE; SALMETEROL (SALMETEROL XINAFOATE) | Marketed |
| 02240837 | ADVAIR 500 DISKUS | FLUTICASONE PROPIONATE; SALMETEROL (SALMETEROL XINAFOATE) | Marketed |
| 02245126 | ADVAIR | FLUTICASONE PROPIONATE; SALMETEROL (SALMETEROL XINAFOATE) | Marketed |
| 02245127 | ADVAIR | FLUTICASONE PROPIONATE; SALMETEROL (SALMETEROL XINAFOATE) | Marketed |
| 02494507 | PMS-FLUTICASONE PROPIONATE/SALMETEROL DPI | FLUTICASONE PROPIONATE; SALMETEROL (SALMETEROL XINAFOATE) | Marketed |
| 02494515 | PMS-FLUTICASONE PROPIONATE/SALMETEROL DPI | FLUTICASONE PROPIONATE; SALMETEROL (SALMETEROL XINAFOATE) | Marketed |
| 02494523 | PMS-FLUTICASONE PROPIONATE/SALMETEROL DPI | FLUTICASONE PROPIONATE; SALMETEROL (SALMETEROL XINAFOATE) | Marketed |
| 02495597 | WIXELA INHUB | FLUTICASONE PROPIONATE; SALMETEROL (SALMETEROL XINAFOATE) | Marketed |
| 02495600 | WIXELA INHUB | FLUTICASONE PROPIONATE; SALMETEROL (SALMETEROL XINAFOATE) | Marketed |
| 02495619 | WIXELA INHUB | FLUTICASONE PROPIONATE; SALMETEROL (SALMETEROL XINAFOATE) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-salmeterol-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for SEREVENT DISKUS (50MCG/DOSE) (DIN 02231129), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Asthma
> SEREVENT DISKUS (salmeterol xinafoate) is indicated for the treatment of asthma only as add-on therapy to an inhaled corticosteroid; a long-term asthma control medication; in patients 4 years of age and older with reversible obstructive airway disease, including patients with nocturnal asthma.

Source: [SEREVENT DISKUS (50MCG/DOSE) — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00060366.PDF), section 1 INDICATIONS; DIN 02231129; product monograph date 2021-03-02; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-salmeterol-1 -->

<!-- review:begin ca-lsmpcfr-20261225-salmeterol-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for SEREVENT DISKUS (50MCG/DOSE) (DIN 02231129), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Asthme
> SEREVENT DISKUS (xinafoate de salmétérol) est indiqué pour le traitement de l’asthme en appoint seulement à une corticothérapie en inhalation (médicament pour la maîtrise de l’asthme au long cours) chez les patients de 4 ans et plus souffrant de maladie obstructive réversible des voies respiratoires, y compris les patients qui souffrent d’asthme nocturne.

Source: [SEREVENT DISKUS (50MCG/DOSE) — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00061152.PDF), section 1 INDICATIONS (French product monograph); DIN 02231129; product monograph date 2021-03-02; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-salmeterol-1 -->

## Safety Considerations

- **Key Warnings and Contraindications**: Please refer to the package insert for safety information.
- **Drug Interactions**: The interaction screening found 100 interacting drugs. Notable examples:
  - **Major**: clarithromycin.
  - **Moderate**: epinephrine, famotidine, isometheptene, diethylpropion, dolasetron, and several antidiabetic agents (acarbose, alogliptin, canagliflozin, chlorpropamide, dapagliflozin, empagliflozin, albiglutide, dulaglutide).
  - **Minor**: several corticosteroids (hydrocortisone, triamcinolone, dexamethasone, beclomethasone, betamethasone, budesonide).

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is high, but no trial or publication studies respiratory malformation directly. The mechanistic link is indirect and non-specific, so the evidence level is L5.

**To proceed, the following is needed:**
- Clear definition of which respiratory malformation subtypes, if any, might benefit, and a mechanistic rationale for each.
- Mechanism-of-action data for salmeterol.
- Preclinical or clinical studies directly in the target condition.
- Review of the Health Canada package insert for warnings and contraindications.
- Assessment of formulation and route suitability for the target population, including paediatric use.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Serevent Diskus (salmeterol xinafoate) prescribing information, GlaxoSmithKline LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=12d9728e-6b5c-4aee-bfb0-745e542ed2e4) |
| 2026-12-01 | „Health Canada records show 12 valid licences, with none cancelled.“ → „The table below lists each DIN with its current status in the DPD.“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for SEREVENT DISKUS (50MCG/DOSE) added as a quotation | Added a sourced section | [SEREVENT DISKUS (50MCG/DOSE) — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00060366.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for SEREVENT DISKUS (50MCG/DOSE) added as a quotation | Added a sourced section | [SEREVENT DISKUS (50MCG/DOSE) — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00061152.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

