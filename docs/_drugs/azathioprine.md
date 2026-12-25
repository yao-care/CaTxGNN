---
layout: default
title: Azathioprine
parent: Model Prediction Only (L5)
nav_order: 89
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
description: "Azathioprine: predicted new indication Colobomatous microphthalmia-rhizomelic dysplasia syndrome (evidence level L5). Approved use: Rheumatoid arthritis"
monitor_inn: "AZATHIOPRINE"
predicted_indications: ["colobomatous microphthalmia-rhizomelic dysplasia syndrome", "brachydactyly-syndactyly syndrome", "WHIM syndrome", "granulomatous disease, chronic, autosomal recessive, 5", "osteoarthritis", "granulomatous disease with defect in neutrophil chemotaxis", "acromesomelic dysplasia, Hunter-Thompson type"]
---

# Azathioprine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **7** 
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

## Azathioprine: From Rheumatoid Arthritis to Colobomatous Microphthalmia-Rhizomelic Dysplasia Syndrome
{: .text-alpha }

## One-Sentence Summary

Azathioprine is an immunosuppressant originally used for rheumatoid arthritis.
The TxGNN model's top-ranked prediction is **colobomatous microphthalmia-rhizomelic dysplasia syndrome**, a rare developmental malformation syndrome, but there are **0 clinical trials** and **0 publications** supporting it, so this result is most likely a model artifact.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Rheumatoid arthritis |
| Predicted New Indication | Colobomatous microphthalmia-rhizomelic dysplasia syndrome |
| TxGNN Prediction Score | 1.0000 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 3 of 3) |
| Number of DINs | 3 (marketed: 3) |
| Recommended Decision | Hold |

*Note: The approved indication text was not available in the Canadian licence records.*

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of azathioprine as: Amidophosphoribosyltransferase inhibitor; DNA inhibitor ([ChEMBL CHEMBL1542 (azathioprine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1542), CC BY-SA 3.0; accessed 2026-11-19.) Based on known information, azathioprine is a thiopurine immunosuppressant. It is converted to 6-mercaptopurine and then to thioguanine nucleotides, which inhibit purine synthesis and suppress lymphocyte function. Its efficacy in rheumatoid arthritis, an immune-mediated condition, is established.

**For the top-ranked prediction, there is no identifiable mechanistic link.** Colobomatous microphthalmia-rhizomelic dysplasia syndrome is a rare developmental malformation syndrome, and immunosuppression has no plausible relevance to its pathogenesis. The very high score (1.0000) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. The next-ranked prediction, brachydactyly-syndactyly syndrome (a congenital limb malformation), has the same problem.

Other high-scoring predictions share this weakness:
- **WHIM syndrome** and **chronic granulomatous disease variants**: these are immunodeficiencies. Azathioprine's myelosuppression and infection risk make the mechanistic direction likely unfavourable.
- **Osteoarthritis**: it is mainly degenerative, and azathioprine's role in rheumatoid arthritis does not transfer to it.
- **Acromesomelic dysplasia, Hunter-Thompson type**: this is a genetic skeletal dysplasia with no plausible link.

---

## Clinical Trial Evidence

**For the top-ranked prediction (colobomatous microphthalmia-rhizomelic dysplasia syndrome):** Currently no related clinical trials registered.

For reference, the most relevant trials for the two best-supported predictions are listed below. Many trials use azathioprine as a comparator or as a combination partner with biologics.

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00537316](https://clinicaltrials.gov/study/NCT00537316) | Phase 3 | Terminated | 242 | Infliximab alone or with azathioprine vs azathioprine alone in moderate to severe active UC |
| [NCT02177071](https://clinicaltrials.gov/study/NCT02177071) | Phase 4 | Completed | 211 | Infliximab-antimetabolite combination vs antimetabolite alone vs infliximab alone in Crohn's disease patients in steroid-free remission |
| [NCT00984568](https://clinicaltrials.gov/study/NCT00984568) | Phase 3 | Terminated | 28 | Conventional step-up (including azathioprine) vs infliximab monotherapy in active UC |
| [NCT02425852](https://clinicaltrials.gov/study/NCT02425852) | Phase 4 | Completed | 65 | Early infliximab plus azathioprine vs steroids plus azathioprine in acute severe UC |
| [NCT00976690](https://clinicaltrials.gov/study/NCT00976690) | Phase 3 | Completed | 83 | Azathioprine vs mesalazine for preventing postoperative recurrence of Crohn's disease |
| [NCT00098111](https://clinicaltrials.gov/study/NCT00098111) | Phase 3 | Terminated | 31 | Dose-ranging study of azathioprine (Imuran) in active Crohn's disease |
| [NCT01564823](https://clinicaltrials.gov/study/NCT01564823) | Phase 3 | Completed | 86 | Adalimumab vs azathioprine for preventing endoscopic recurrence after Crohn's surgery |
| [NCT03101800](https://clinicaltrials.gov/study/NCT03101800) | Phase 3 | Unknown | 84 | Low-dose azathioprine plus allopurinol vs azathioprine alone in UC |
| [NCT02247258](https://clinicaltrials.gov/study/NCT02247258) | Phase 2 | Terminated | 63 | Immediate vs endoscopy-directed azathioprine for postoperative ileal Crohn's recurrence |
| [NCT07235904](https://clinicaltrials.gov/study/NCT07235904) | Phase 4 | Recruiting | 300 | Top-down mirikizumab vs standard care with azathioprine in newly diagnosed UC |

---

## Literature Evidence

**For the top-ranked prediction:** Currently no related literature available.

For reference, key publications for the two best-supported predictions:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [39586616](https://pubmed.ncbi.nlm.nih.gov/39586616/) | 2025 | RCT | Gut | ACTIVE trial: top-down infliximab plus azathioprine vs azathioprine alone in acute severe UC responsive to IV steroids |
| [40013523](https://pubmed.ncbi.nlm.nih.gov/40013523/) | 2025 | Systematic review (Cochrane) | Cochrane Database Syst Rev | Updated review of azathioprine and 6-mercaptopurine for maintenance of remission in UC |
| [27192092](https://pubmed.ncbi.nlm.nih.gov/27192092/) | 2016 | Systematic review (Cochrane) | Cochrane Database Syst Rev | Earlier version of the review of thiopurines for maintaining remission in UC |
| [19392869](https://pubmed.ncbi.nlm.nih.gov/19392869/) | 2009 | Meta-analysis | Aliment Pharmacol Ther | Efficacy of azathioprine and mercaptopurine in UC |
| [29293971](https://pubmed.ncbi.nlm.nih.gov/29293971/) | 2018 | Review | J Crohns Colitis | State-of-the-art overview of thiopurine treatment in IBD |
| [16048561](https://pubmed.ncbi.nlm.nih.gov/16048561/) | 2005 | Review | J Gastroenterol Hepatol | Thiopurine pharmacogenetics and metabolite monitoring in IBD |
| [19072367](https://pubmed.ncbi.nlm.nih.gov/19072367/) | 2008 | Review | Expert Rev Gastroenterol Hepatol | Molecular insights into azathioprine in IBD, with data from numerous trials and meta-analyses documenting efficacy |
| [37586320](https://pubmed.ncbi.nlm.nih.gov/37586320/) | 2023 | Basic/translational | Cell Rep Med | Gut commensal bacteria (Blautia wexlerae) promote azathioprine failure by reducing 6-mercaptopurine bioavailability |
| [32799195](https://pubmed.ncbi.nlm.nih.gov/32799195/) | 2020 | Review | Digestion | Association between IBD and malignancy |
| [34287682](https://pubmed.ncbi.nlm.nih.gov/34287682/) | 2021 | Review | J Gastroenterol | Thiopurine pharmacogenomics and pregnancy in IBD, including NUDT15-associated myelotoxicity |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00004596 | IMURAN | AZATHIOPRINE | Marketed |
| 02236819 | TEVA-AZATHIOPRINE | AZATHIOPRINE | Marketed |
| 02242907 | APO-AZATHIOPRINE | AZATHIOPRINE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-azathioprine-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for IMURAN (DIN 00004596), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> IMURAN (azathioprine Tablets USP) and IMURAN for injection (azathioprine sodium for Injection, Manufacturer’s Standard) is indicated for:
> • Renal Homotransplantation

Source: [IMURAN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086049.PDF), section 1 INDICATIONS; DIN 00004596; product monograph date 2026-09-09; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-azathioprine-1 -->

<!-- review:begin ca-lsmpcfr-20261225-azathioprine-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for IMURAN (DIN 00004596), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> IMURAN (comprimés d’azathioprine, USP) et IMURAN pour injection (azathioprine sodique pour injection, norme du fabricant) est indiqué pour :
> • Homotransplantation rénale

Source: [IMURAN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086309.PDF), section 1 INDICATIONS (French product monograph); DIN 00004596; product monograph date 2026-09-09; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-azathioprine-1 -->

## Safety Considerations

- **Drug interactions:** 100 interactions were identified in total. The main ones are:
  - **Moderate:** mesalazine, balsalazide, olsalazine, sulfasalazine (5-aminosalicylates)
  - **Minor:** zinc acetate, zinc gluconate, zinc sulfate
  - **Unclassified severity:** epinephrine, amphotericin B, acetylsalicylic acid, calcitriol, pantoprazole, omeprazole, glimepiride, doxycycline, clotrimazole, morphine, metformin, sucralfate, rosiglitazone
- **Disease-level cautions from the knowledge graph:** The following conditions are flagged as contraindication-related: pancreatitis, thrombocytopenia, anaemia (including macrocytic anaemia), impaired renal function, fungal infections and dermatophytosis, infectious disease in general, lymphomas (including primary CNS lymphoma, lymphosarcoma and hepatosplenic T-cell lymphoma), and hepatic vein thrombosis / Budd-Chiari syndrome. These come from graph relationships, not label text.
- **Practical guardrails for IBD or UC use:** TPMT/NUDT15 genotyping, metabolite monitoring, regular blood count and liver monitoring, and surveillance for infection and malignancy (lymphoma, skin cancer).

Please refer to the package insert for the full official warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold** (for the top-ranked prediction, colobomatous microphthalmia-rhizomelic dysplasia syndrome)

**Rationale:**
The top prediction has a very high model score but no clinical trials, no literature, and no plausible mechanism. It is evidence level L5, and its score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. The same applies to the other developmental and skeletal syndromes in the top ten.

**To proceed, the following is needed:**
- For the top prediction: independent biological evidence linking azathioprine to the disease mechanism, which is currently absent. Without it, no further development is recommended.
- Mechanism-of-action data from DrugBank.
- Health Canada package insert warnings and contraindications, which are currently missing and block safety screening.
- Approved indication text, dosage forms and manufacturers for the three Canadian licences.
- If the goal is a genuine repurposing candidate, re-run the evaluation focused on predictions with a plausible mechanism, and clarify whether established uses such as IBD or UC count as new indications.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data is not currently available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1542 (azathioprine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1542) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for IMURAN added as a quotation | Added a sourced section | [IMURAN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086049.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for IMURAN added as a quotation | Added a sourced section | [IMURAN — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00086309.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

