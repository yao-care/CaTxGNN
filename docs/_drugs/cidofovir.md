---
layout: default
title: Cidofovir
parent: Model Prediction Only (L5)
nav_order: 192
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
description: "Cidofovir: predicted new indication Sclerosing cholangitis (evidence level L5). Approved use: Not specified in the Canadian licence data compiled for this report"
monitor_inn: "CIDOFOVIR"
predicted_indications: ["sclerosing cholangitis", "rheumatoid arthritis", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "brachydactyly-syndactyly syndrome"]
---

# Cidofovir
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

## Cidofovir: From Antiviral Therapy to Sclerosing Cholangitis
{: .text-alpha }

## One-Sentence Summary

Cidofovir is a nucleotide-analog antiviral that inhibits viral DNA polymerase and is listed in the Health Canada Drug Product Database (DPD). The TxGNN model predicts it may be effective for **sclerosing cholangitis**, with a very high score. However, **no clinical trials and no publications** currently support this prediction, so it is a computational signal only.

<!-- review:begin ca-lic-20261201s-cidofovir-1 -->

> **Review correction (2026-12-01)**: Originally stated: "and has a single marketed product in Canada." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-cidofovir-1 -->

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not specified in the Canadian licence data compiled for this report |
| Predicted New Indication | Sclerosing cholangitis |
| TxGNN Prediction Score | 0.9994 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for cidofovir: "Cidofovir suppresses cytomegalovirus (CMV) replication by selective inhibition of viral DNA synthesis. Biochemical data support selective inhibition of CMV DNA polymerase by cidofovir diphosphate, the active intracellular metabolite of cidofovir." ([DailyMed: Cidofovir (cidofovir anhydrous) prescribing information, Mylan Institutional LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=56541229-8c1a-4550-8951-2415ed08e7e9), label version 2021-04-15; accessed 2026-11-19.) Based on general knowledge, cidofovir is a nucleotide analog that inhibits DNA polymerase in cytomegalovirus (CMV) and other DNA viruses.

A possible indirect link is AIDS-related or CMV-associated cholangiopathy, which can present as secondary sclerosing cholangitis. This is speculative and is not supported by the supplied data. Primary sclerosing cholangitis is largely immune-mediated, so an antiviral mechanism is not an obvious fit. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. It should not be read as evidence of efficacy.

Other predictions in the candidate list have even weaker support:

- **Rheumatoid arthritis (score 0.9982):** None of the 5 retrieved publications tests cidofovir in this disease. They cover CMV in transplant recipients, drug-related retinal toxicity and wart treatment. The association appears to come from leflunomide, an RA drug used as an anti-CMV agent, which is the reverse direction of repurposing.
- **Colobomatous microphthalmia-rhizomelic dysplasia syndrome (0.9962)** and **brachydactyly-syndactyly syndrome (0.9949):** These are rare developmental genetic disorders with no plausible link to an antiviral mechanism. The scores likely reflect network artifacts.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available for the lead prediction, sclerosing cholangitis.

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02473925 | MAR-CIDOFOVIR | CIDOFOVIR (CIDOFOVIR DIHYDRATE) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-cidofovir-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for MAR-CIDOFOVIR (DIN 02473925), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Mar-Cidofovir is indicated for the treatment of cytomegalovirus (CMV) retinitis in adult patients having acquired immunodeficiency syndrome (AIDS).

Source: [MAR-CIDOFOVIR — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00044242.PDF), section 1 INDICATIONS; DIN 02473925; product monograph date 2018-03-13; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-cidofovir-1 -->

<!-- review:begin ca-lsmpcfr-20261225-cidofovir-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for MAR-CIDOFOVIR (DIN 02473925), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Mar-Cidofovir est indiqué pour le traitement du cytomégalovirus (CMV) rétinite chez les patients adultes ayant le syndrome d'immunodéficience acquise (SIDA).

Source: [MAR-CIDOFOVIR — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00044434.PDF), section 1 INDICATIONS (French product monograph); DIN 02473925; product monograph date 2018-03-13; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-cidofovir-1 -->

## Cytotoxicity

Cidofovir is an antiviral, not an antineoplastic agent, so this section does not apply.

---

## Safety Considerations

- **Contraindications suggested by the knowledge graph** (derived from PrimeKG drug-disease edges, not from label text): kidney disease, pyoureter, acidosis disorder, acquired lactic acidosis.
- **Nephrotoxicity:** Cidofovir is known to be nephrotoxic and is generally given with probenecid and hydration. This is a significant concern for any new use.
- **Drug interactions:** The interaction check found 55 interacting drugs. Examples of **Major** interactions include:
  - Amphotericin B (including lipid complex, cholesteryl sulfate and liposomal forms)
  - Aminoglycosides: kanamycin, neomycin, streptomycin
  - Polymyxin B and vancomycin
  - Aminosalicylates: mesalazine, balsalazide, olsalazine, sulfasalazine
  - Deferasirox and deferoxamine
  - Iodinated contrast agents: diatrizoate, iodipamide
  - Iobenguane (I-131)

  **Moderate** interactions include exenatide and trospium. Many of these are nephrotoxic agents, which adds to the renal risk.

Please refer to the package insert for the full warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
- The only support for sclerosing cholangitis is a model prediction (evidence level L5), with no clinical trials or literature. The mechanistic fit is weak, and cidofovir's nephrotoxicity and extensive interaction profile raise the bar for any new use.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications, which are currently missing and block safety screening
- Mechanism-of-action data from DrugBank
- The approved indication, dosage form and manufacturer for the Canadian licence
- A targeted literature search on cidofovir or antivirals in CMV-associated or secondary cholangiopathy
- Preclinical or mechanistic evidence for a role in sclerosing cholangitis
- Route-of-administration compatibility assessment and a renal safety plan

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data for cidofovir is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Cidofovir (cidofovir anhydrous) prescribing information, Mylan Institutional LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=56541229-8c1a-4550-8951-2415ed08e7e9) |
| 2026-12-01 | „and has a single marketed product in Canada.“ → „and is listed in the Health Canada Drug Product Database (DPD).“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for MAR-CIDOFOVIR added as a quotation | Added a sourced section | [MAR-CIDOFOVIR — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00044242.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for MAR-CIDOFOVIR added as a quotation | Added a sourced section | [MAR-CIDOFOVIR — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00044434.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

