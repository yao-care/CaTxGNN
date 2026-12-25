---
layout: default
title: Fidaxomicin
parent: Model Prediction Only (L5)
nav_order: 385
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "Fidaxomicin"
predicted_indications: ["staphylococcal scalded skin syndrome", "bullous impetigo", "inhalational botulism", "impetigo", "toxin-mediated infectious botulism", "vulvovaginal candidiasis", "hordeolum", "staphylococcus aureus pneumonia", "punctate epithelial keratoconjunctivitis"]
description: "Fidaxomicin: predicted new indication Staphylococcal scalded skin syndrome (evidence level L5). In Canada: 1 DIN (1 marketed)"
---

# Fidaxomicin
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **9** 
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

## Fidaxomicin: Staphylococcal scalded skin syndrome
{: .text-alpha }

## One-Sentence Summary

Fidaxomicin is a narrow-spectrum macrocyclic antibiotic originally used to treat *Clostridium difficile* colitis.
The TxGNN model predicts it may be effective for **staphylococcal scalded skin syndrome**,
but **no clinical trials and no directly relevant publications** currently support this prediction, so it rests on model output alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Staphylococcal scalded skin syndrome |
| TxGNN Prediction Score | 0.9971 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for fidaxomicin: "Fidaxomicin is an antibacterial drug. […] Fidaxomicin is a fermentation product obtained from the Actinomycete Dactylosporangium aurantiacum. Fidaxomicin is a macrolide antibacterial drug that inhibits RNA synthesis by binding to RNA polymerases. Fidaxomicin is bactericidal against C. difficile in vitro, and demonstrates a post-antibiotic effect vs. C. difficile of 6-10 hrs." ([DailyMed: Dificid (fidaxomicin) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dd966338-c820-4270-b704-09ef75fa3ceb), label version 2024-10-16; accessed 2026-11-19.) Based on known information, fidaxomicin is a narrow-spectrum macrocyclic antibiotic that inhibits bacterial RNA polymerase. It has in vitro activity against some Gram-positive organisms, including *Staphylococcus aureus*. Its efficacy in *C. difficile* colitis is established, and this Gram-positive activity is the likely basis of the model's prediction.

The link to the new indication is weak. Staphylococcal scalded skin syndrome is driven by exfoliative toxins from *S. aureus* and is normally managed with systemic anti-staphylococcal agents. Fidaxomicin is barely absorbed into the bloodstream, so it is unlikely to reach effective concentrations in skin tissue. The prediction therefore has some theoretical support (Gram-positive activity) but a major practical barrier (exposure).

Other top-ranked predictions show the same pattern:
- **Skin and eye staphylococcal infections** (bullous impetigo, impetigo, hordeolum): the organism is plausible, but there is no topical or ocular formulation, and effective alternatives already exist.
- **Botulism forms** (inhalational and toxin-mediated infectious): these are neurotoxin-driven diseases. Antibiotics have a limited role, and bacterial lysis may even increase toxin release.
- **Vulvovaginal candidiasis and parasitic skin disease**: the causes are fungi and eukaryotic parasites, against which a bacterial RNA polymerase inhibitor is not expected to work. These predictions lack a plausible mechanism.
- **Punctate epithelial keratoconjunctivitis**: often viral or inflammatory, with no clear role for an antibacterial agent.
- ***S. aureus* pneumonia**: negligible lung exposure is expected with oral fidaxomicin.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for the lead prediction (staphylococcal scalded skin syndrome).

For reference, the only publication in the top-10 predictions is linked to *S. aureus* pneumonia (rank 8). It is a general hospital medicine literature update that notes vancomycin or fidaxomicin as first-line treatment for *C. difficile* infection. It is not a study of fidaxomicin in *S. aureus* disease and provides no direct evidence for any predicted indication.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [31634096](https://pubmed.ncbi.nlm.nih.gov/31634096/) | 2019 | Review | Journal of Hospital Medicine | Summary of high-impact hospital medicine articles; notes vancomycin or fidaxomicin as first-line therapy for *C. difficile* infection (related to the rank 8 prediction, not the lead prediction) |

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02387174 | DIFICID | FIDAXOMICIN | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-fidaxomicin-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for DIFICID (DIN 02387174), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> DIFICID® (fidaxomicin) is indicated in adults (≥18 years of age) for the treatment of Clostridium difficile infection (CDI).
> To reduce the development of drug-resistant bacteria and maintain the effectiveness of DIFICID® and other antibacterial drugs, DIFICID® should be used only to treat infections that are proven or strongly suspected to be caused by Clostridium difficile.

Source: [DIFICID — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00050425.PDF), section 1 INDICATIONS; DIN 02387174; product monograph date 2019-03-29; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-fidaxomicin-1 -->

<!-- review:begin ca-lsmpcfr-20261225-fidaxomicin-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for DIFICID (DIN 02387174), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> DIFICID® (fidaxomicine) est indiqué chez les adultes (18 ans et plus) pour le traitement des infections par Clostridium difficile (ICD).
> Pour réduire l’apparition de bactéries pharmacorésistantes et pour maintenir l’efficacité de DIFICID® et des autres médicaments antibactériens, DIFICID® doit être utilisé uniquement pour traiter les infections pour lesquelles il est démontré ou fortement présumé que Clostridium difficile en est la cause.

Source: [DIFICID — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00050926.PDF), section 1 INDICATIONS (French product monograph); DIN 02387174; product monograph date 2019-03-29; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-fidaxomicin-1 -->

## Safety Considerations

- **Drug Interactions**: 79 interactions were identified in total. The sample reviewed is mostly Minor, with some Moderate and one Major.
  - **Major**: Vibrio cholerae CVD 103-HgR strain live antigen (live vaccine)
  - **Moderate**: alpelisib, apalutamide, binimetinib, picosulfuric acid
  - **Minor** (examples): nifedipine, amiodarone, diltiazem, verapamil, cyclosporine, clarithromycin, erythromycin, spironolactone

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is high (0.9971), but it is supported only by the model. There are no clinical trials and no relevant literature. Fidaxomicin's minimal systemic absorption is a major obstacle for a toxin-mediated systemic skin disease, and established treatments already exist.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Detailed mechanism of action data
- Evidence of tissue exposure or a new formulation (e.g., topical) that could reach the site of infection
- Preclinical or clinical data on fidaxomicin activity against *S. aureus* in skin infection models
- Route compatibility assessment between the available oral product and the route required for the new indication

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Dificid (fidaxomicin) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dd966338-c820-4270-b704-09ef75fa3ceb) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for DIFICID added as a quotation | Added a sourced section | [DIFICID — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00050425.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for DIFICID added as a quotation | Added a sourced section | [DIFICID — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00050926.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

