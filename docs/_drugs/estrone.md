---
layout: default
title: Estrone
parent: Model Prediction Only (L5)
nav_order: 356
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Estrone: predicted new indication Zinc, elevated plasma (evidence level L5). Approved use: Acne"
monitor_inn: "ESTRONE"
predicted_indications: ["zinc, elevated plasma", "pyogenic arthritis-pyoderma gangrenosum-acne syndrome"]
---

# Estrone
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **2** 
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

## Estrone: From Acne to zinc, elevated plasma
{: .text-alpha }

## One-Sentence Summary

Estrone is a weak estrogen, and in the knowledge base used for this report its original indication is acne.
The TxGNN model predicts it may be effective for **elevated plasma zinc**, but there are **0 clinical trials** and only **1 loosely related publication** supporting this direction.
The prediction is purely computational and has no clinical corroboration.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Acne |
| Predicted New Indication | Zinc, elevated plasma |
| TxGNN Prediction Score | 0.9981 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 1 of 1) |
| Number of DINs | 1 (marketed: 1) |
| Recommended Decision | Hold |

*Note: The approved-indication text for the Canadian product is not available, so the original indication is taken from the indication records.*

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of estrone as: Estrogen receptor alpha agonist ([ChEMBL CHEMBL1405 (estrone): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1405), CC BY-SA 3.0; accessed 2026-11-19.) Based on known information, estrone is a weak estrogen and a precursor/metabolite of estradiol. Estrogens can modestly influence circulating trace metals, for example through changes in binding proteins such as albumin and ceruloplasmin.

However, there is no evidence that estrone raises, lowers or treats elevated plasma zinc. The high TxGNN score (0.9981) is a network-based prediction without clinical support. In addition, elevated plasma zinc is a laboratory finding rather than a treatable clinical condition, which further limits its therapeutic relevance.

A second prediction, **pyogenic arthritis-pyoderma gangrenosum-acne (PAPA) syndrome** (score 0.9930), also has no clinical trials or literature. It is an autoinflammatory disorder driven by PSTPIP1 mutations and excess IL-1β. The link to estrone appears to come only from the shared "acne" phenotype. Established treatments target IL-1 or TNF, not estrogens.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [12081830](https://pubmed.ncbi.nlm.nih.gov/12081830/) | 2002 | Clinical intervention study | The American Journal of Clinical Nutrition | Soy protein intake in perimenopausal women and its effect on iron indexes and antioxidant status. Only indirectly related to estrogens and trace metals, and it does not address estrone or zinc. |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00727369 | ESTRAGYN VAGINAL CREAM | ESTRONE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-estrone-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for ESTRAGYN VAGINAL CREAM (DIN 00727369), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Estragyn Vaginal Cream is indicated for the treatment of the symptoms of vulvovaginal atrophy due to estrogen deficiency.
> Estragyn Vaginal Cream should be prescribed with an appropriate dosage of a progestin for women with intact uteri to prevent endometrial hyperplasia/carcinoma.

Source: [ESTRAGYN VAGINAL CREAM — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00036132.PDF), section 1 INDICATIONS; DIN 00727369; product monograph date 2016-08-17; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-estrone-1 -->

<!-- review:begin ca-lsmpcfr-20261225-estrone-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for ESTRAGYN VAGINAL CREAM (DIN 00727369), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> La crème vaginale Estragyn est indiquée pour le traitement des symptômes de l'atrophie vulvo-vaginale due à une carence en œstrogènes.
> La crème vaginale Estragyn doit être prescrite avec une dose appropriée de progestatifs, chez les femmes dont l’utérus est intact, afin de prévenir l’hyperplasie et le carcinome de l’endomètre.

Source: [ESTRAGYN VAGINAL CREAM — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085884.PDF), section 1 INDICATIONS (French product monograph); DIN 00727369; product monograph date 2016-08-17; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-estrone-1 -->

## Safety Considerations

- **Contraindications (from the knowledge graph, not label text):** The knowledge graph links estrone with a wide range of conditions, including:
  - Cardiovascular and metabolic: hypertension, diabetes mellitus, diabetic ketoacidosis, hyperglycemia, hypertriglyceridemia, hypercalcemia, nephrocalcinosis, humoral hypercalcemia of malignancy
  - Hepatic and biliary: liver failure, liver disease, gallbladder disease
  - Neurological and psychiatric: epilepsy, basal ganglia disease, focal hand dystonia, blepharospasm, anxiety disorder, neurotic disorder, dysthymic disorder
  - Porphyrias: inherited porphyria, porphyrin metabolism disease, porphyria
  - Endocrine: hypothyroidism, myxedema, congenital hypothyroidism
  - Immune and respiratory: systemic lupus erythematosus (including pediatric), asthma (including intrinsic and allergic)
- **Drug Interactions:** 100 interactions were found in total. The 20 reviewed are mostly Moderate, with one Minor (cimetidine). The main ones are:
  - Corticosteroids: hydrocortisone, triamcinolone, dexamethasone, betamethasone, budesonide
  - Antidiabetic agents: acarbose, metformin, chlorpropamide, and the GLP-1, DPP-4 and SGLT2 classes (albiglutide, dulaglutide, alogliptin, saxagliptin, canagliflozin, dapagliflozin, empagliflozin)
  - Others: aprepitant, clarithromycin, chenodeoxycholic acid, topical calcitriol

Please refer to the package insert for the official warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a model score alone (Evidence Level L5). There are no clinical trials, the only publication is indirectly related, and no credible mechanistic link exists. The target "elevated plasma zinc" is a laboratory finding rather than a disease that requires treatment. The PAPA syndrome prediction is equally unsupported.

**To proceed, the following is needed:**
- Mechanism of action data for estrone
- Health Canada package insert warnings and contraindications, which are needed before safety screening can proceed
- Clear justification that the predicted indication is a clinically meaningful treatment target
- Preclinical or clinical evidence linking estrone to the predicted indication
- Route compatibility assessment (the Canadian product is a vaginal cream)

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1405 (estrone): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1405) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for ESTRAGYN VAGINAL CREAM added as a quotation | Added a sourced section | [ESTRAGYN VAGINAL CREAM — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00036132.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for ESTRAGYN VAGINAL CREAM added as a quotation | Added a sourced section | [ESTRAGYN VAGINAL CREAM — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085884.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

