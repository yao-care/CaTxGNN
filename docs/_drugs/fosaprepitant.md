---
layout: default
title: Fosaprepitant
parent: Model Prediction Only (L5)
nav_order: 411
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Fosaprepitant: predicted new indication Nephrogenic syndrome of inappropriate antidiuresis (evidence level L5). Approved use: Not available in the compiled data"
monitor_inn: "FOSAPREPITANT"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis", "pneumocystosis", "leprosy", "Cryptococcal meningitis", "multiple endocrine neoplasia", "intracranial abscess", "retinitis", "Plasmodium falciparum malaria", "echinococcus granulosus infectious disease", "hyperargininemia"]
---

# Fosaprepitant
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

## Fosaprepitant: From Chemotherapy-Associated Nausea and Vomiting to Nephrogenic Syndrome of Inappropriate Antidiuresis
{: .text-alpha }

## One-Sentence Summary

Fosaprepitant is an intravenous prodrug of aprepitant, a substance P/NK1 receptor antagonist. It is marketed in Canada, but the data compiled for this report do not list an approved indication.
The TxGNN model predicts it may be effective for **nephrogenic syndrome of inappropriate antidiuresis (NSIAD)**, but **no clinical trials and no publications** support this prediction, so it is a computational signal only.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not available in the compiled data (the Canadian license records contain no indication text) |
| Predicted New Indication | Nephrogenic syndrome of inappropriate antidiuresis |
| TxGNN Prediction Score | 0.9992 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for fosaprepitant: "Fosaprepitant is a prodrug of aprepitant and accordingly, its antiemetic effects are attributable to aprepitant. Aprepitant is a selective high-affinity antagonist of human substance P/neurokinin 1 (NK-1) receptors. Aprepitant has little or no affinity for serotonin (5-HT 3 ), dopamine, and corticosteroid receptors, the targets of existing therapies for chemotherapy-induced nausea and vomiting (CINV)." ([DailyMed: Navitrux (fosaprepitant) prescribing information, AVYXA Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a41b7c3a-1376-43a7-b5b9-6ba2eba1e169), label version 2026-07-29; accessed 2026-11-19.) Fosaprepitant is known to be a prodrug of aprepitant, which blocks the NK1 receptor (the receptor for substance P). This is general pharmacological knowledge and is not confirmed by the compiled data.

The link to NSIAD is weak. NK1/substance P signaling has been discussed in relation to central fluid regulation, but nothing in the data supports a mechanism in this disease. NSIAD is driven by gain-of-function mutations in the vasopressin V2 receptor (AVPR2), which act downstream of vasopressin release. An NK1 antagonist would not be expected to correct that defect directly. The high score is therefore best treated as a hypothesis-generating output of the model, not as evidence of efficacy.

### Other Predicted Indications (for context)

| Rank | Predicted Indication | Score | Evidence Level | Comment |
|------|------|------|------|------|
| 2 | Pneumocystosis | 0.9987 | L5 | No antifungal mechanism identified; likely a network artifact |
| 3 | Leprosy | 0.9982 | L5 | No antimycobacterial mechanism identified |
| 4 | Cryptococcal meningitis | 0.9979 | L5 | Only speculative blood-brain barrier or neuroinflammatory links |
| 5 | Multiple endocrine neoplasia | 0.9976 | L5 | Hypothetical substance P/NK1 link in tumour biology |
| 6 | Intracranial abscess | 0.9975 | L5 | No supported mechanism |
| 7 | Retinitis | 0.9968 | L5 | One preclinical study (see below); the only prediction with any supporting publication |
| 8 | Plasmodium falciparum malaria | 0.9964 | L5 | No antiparasitic mechanism identified |
| 9 | Echinococcus granulosus infection | 0.9950 | L5 | No plausible mechanism |
| 10 | Hyperargininemia | 0.9941 | L5 | No connection to NK1 antagonism |

Of the ten predictions, retinitis has the most (though still limited) supporting evidence. A mouse study reported that fosaprepitant blocked UVR-B-induced NK1 receptor expression in ocular tissues (PMID 32058829, 2021, *Ocular Immunology and Inflammation*). This is indirect, preclinical, and about UV-induced ocular injury, not retinitis in patients. Its relevance to retinitis needs verification.

---

## Clinical Trial Evidence

Currently no related clinical trials registered for nephrogenic syndrome of inappropriate antidiuresis.

---

## Literature Evidence

Currently no related literature available for nephrogenic syndrome of inappropriate antidiuresis.

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02363356 | EMEND IV | FOSAPREPITANT (FOSAPREPITANT DIMEGLUMINE) | Marketed |
| 02549379 | FOSAPREPITANT FOR INJECTION | FOSAPREPITANT (FOSAPREPITANT DIMEGLUMINE) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

The DINs in the table above are single-ingredient products; the table shows the current status of each in the DPD.

<!-- review:begin ca-lic-20261201s-fosaprepitant-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Both licenses are valid single-ingredient products. No cancelled licenses are recorded." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-fosaprepitant-1 -->

---

<!-- review:begin ca-lsmpc-20261225-fosaprepitant-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for EMEND IV (DIN 02363356), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> EMEND® IV (fosaprepitant dimeglumine), in combination with a 5-HT3 antagonist class of antiemetics and dexamethasone, is indicated for the:
> 1. prevention of acute and delayed nausea and vomiting due to highly emetogenic cancer chemotherapy.
> 2. prevention of nausea and vomiting due to treatment with moderately emetogenic cancer chemotherapy.

Source: [EMEND IV — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00047888.PDF), section 1 INDICATIONS; DIN 02363356; product monograph date 2018-10-17; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-fosaprepitant-1 -->

<!-- review:begin ca-lsmpcfr-20261225-fosaprepitant-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for EMEND IV (DIN 02363356), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> EMEND® IV (fosaprépitant diméglumine), en association avec un antiémétique de la classe des antagonistes des récepteurs 5-HT3 et la dexaméthasone, est indiqué :
> 1. pour la prévention des nausées et des vomissements immédiats et différés induits par l’administration d’une chimiothérapie anticancéreuse hautement émétisante;
> 2. pour la prévention des nausées et des vomissements induits par l’administration d’une chimiothérapie anticancéreuse modérément émétisante.

Source: [EMEND IV — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00048087.PDF), section 1 INDICATIONS (French product monograph); DIN 02363356; product monograph date 2018-10-17; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-fosaprepitant-1 -->

## Safety Considerations

- **Knowledge-graph contraindication signal**: The TxGNN knowledge graph (not label text) links fosaprepitant to a contraindication in **liver failure**.
- **Drug Interactions**: 100 interactions were identified in the DDI database. Two are rated **Major**: **eliglustat** and **naloxegol**. Many others are rated Moderate, including:
  - Corticosteroids: dexamethasone, hydrocortisone, betamethasone, budesonide, triamcinolone
  - Acid suppressants: rabeprazole, lansoprazole, cimetidine
  - Antidiabetic drugs: pioglitazone, glimepiride, saxagliptin, nateglinide
  - Others: clarithromycin, miconazole, alosetron, dronabinol, naldemedine

  Only 20 of the 100 interactions were available for review.

Please refer to the package insert for the full warnings and contraindications, which were not available in the compiled data.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a computational score alone (L5). There are no trials or publications for NSIAD, and the known mechanism of NSIAD (V2 receptor gain-of-function) does not plausibly connect to NK1 antagonism. Package insert safety data are also missing, so safety screening cannot proceed.

**To proceed, the following is needed:**
- Health Canada package insert (warnings, contraindications, approved indications, dosage forms)
- Confirmed mechanism of action data from DrugBank
- A mechanistic rationale or preclinical data linking NK1 antagonism to NSIAD
- Consideration of retinitis as a possible alternative research question, starting with verification of the ocular study design and its relevance
- Review of the two Major interactions (eliglustat, naloxegol) and the hepatic-failure signal for any target population

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Navitrux (fosaprepitant) prescribing information, AVYXA Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a41b7c3a-1376-43a7-b5b9-6ba2eba1e169) |
| 2026-12-01 | „Both licenses are valid single-ingredient products. No cancelled licenses are recorded.“ → „The DINs in the table above are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for EMEND IV added as a quotation | Added a sourced section | [EMEND IV — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00047888.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for EMEND IV added as a quotation | Added a sourced section | [EMEND IV — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00048087.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

