---
layout: default
title: Fluorouracil
parent: Model Prediction Only (L5)
nav_order: 398
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "Fluorouracil"
predicted_indications: ["botryoid-type embryonal rhabdomyosarcoma of the vagina", "rhabdomyosarcoma (disease)", "parameningeal embryonal rhabdomyosarcoma", "embryonal extrahepatic bile duct rhabdomyosarcoma", "prostate embryonal rhabdomyosarcoma", "extrahepatic bile duct rhabdomyosarcoma", "liver sarcoma", "sickle cell-beta-thalassemia disease syndrome", "sickle cell-hemoglobin c disease syndrome", "sickle cell-hemoglobin d disease syndrome"]
description: "Fluorouracil: predicted new indication Botryoid-type embryonal rhabdomyosarcoma of the vagina (evidence level L5). In Canada: 7 DINs (7 marketed)"
---

# Fluorouracil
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

## Fluorouracil: Botryoid-type embryonal rhabdomyosarcoma of the vagina
{: .text-alpha }

## One-Sentence Summary

Fluorouracil is a long-established antimetabolite chemotherapy, originally used for skin conditions such as actinic keratosis and basal cell carcinoma, and for gastrointestinal cancers such as colon, pancreatic and gastric cancer.
The TxGNN model predicts it may be effective for **rhabdomyosarcoma**, with **0 registered clinical trials** and only **4 publications**, none of which show a benefit specific to fluorouracil.
This is a computational prediction with very limited supporting evidence.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Botryoid-type embryonal rhabdomyosarcoma of the vagina |
| TxGNN Prediction Score | 0.9975 |
| Evidence Level | L5 for the top-ranked prediction; L4 for rhabdomyosarcoma |
| Canada Market Status | Marketed (marketed DINs: 7 of 7) |
| Number of DINs | 7 (marketed: 7) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for fluorouracil: "Fluorouracil is a nucleoside metabolic inhibitor that interferes with the synthesis of deoxyribonucleic acid (DNA) and to a lesser extent inhibits the formation of ribonucleic acid (RNA); these affect rapidly growing cells and may lead to cell death. Fluorouracil is converted to three main active metabolites: 5-fluoro-2′-deoxyuridine-5′-monophosphate (FdUMP), 5-fluorouridine-5′triphosphate (FUTP) and 5-fluoro-2′-deoxyuridine-5′-triphosphate (FdUTP)." ([DailyMed: Favlyxa (fluorouracil) prescribing information, Avyxa Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1daf714b-704c-4bcc-b6e0-6f0eb2bfe66b), label version 2026-10-23; accessed 2026-11-19.) Based on general knowledge, fluorouracil is a thymidylate synthase inhibitor and antimetabolite. It disrupts DNA and RNA synthesis in rapidly dividing cells. Its efficacy in several epithelial cancers is well established.

Rhabdomyosarcoma is a rapidly proliferating soft tissue sarcoma, mostly seen in children. In principle, an antimetabolite could act against it. The prediction may also partly reflect similarities the TxGNN model (deep learning) learned between related diseases, such as other cancers in which fluorouracil is used, not biological evidence. For example, fluorouracil has an established role in biliary tract and gastrointestinal adenocarcinomas, which may influence the prediction for the bile duct rhabdomyosarcoma entries.

However, standard rhabdomyosarcoma regimens (such as VAC, VDC and IE) do not center on fluorouracil. Any contribution of fluorouracil is therefore indirect and unproven. For the more specific subtypes (vaginal botryoid, parameningeal, bile duct and prostate), no trials or publications were available, so those predictions rest on the model alone.

Other predictions in the list include liver sarcoma (L4) and several sickle cell syndromes (L5). The sickle cell predictions are highly speculative. Fluorouracil's myelosuppression and toxicity would be a major concern in a non-malignant blood disorder.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

The table covers the rhabdomyosarcoma prediction (rank 2).

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [3884137](https://pubmed.ncbi.nlm.nih.gov/3884137/) | 1985 | Review | Cancer | Reviews adjuvant chemotherapy for childhood sarcomas, about half of which are rhabdomyosarcomas; no fluorouracil-specific benefit is described in the available text |
| [42483493](https://pubmed.ncbi.nlm.nih.gov/42483493/) | 2026 | Case report | Case Reports in Oncological Medicine | A young adult with lingual rhabdomyosarcoma progressed on cisplatin plus 5-fluorouracil (after doxorubicin plus ifosfamide); a later vincristine-based regimen was used in the third line |
| [6277228](https://pubmed.ncbi.nlm.nih.gov/6277228/) | 1981 | Review | Annals of the Academy of Medicine, Singapore | General review of curable cancers with chemotherapy, listing rhabdomyosarcoma among childhood cancers; not specific to fluorouracil |
| [3951398](https://pubmed.ncbi.nlm.nih.gov/3951398/) | 1986 | Cohort | Medical and Pediatric Oncology | Childhood nasopharyngeal carcinoma series; not directly relevant to rhabdomyosarcoma |

The only fluorouracil-specific data point is the 2026 case report, in which a fluorouracil-containing regimen did not control the disease.

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00012882 | FLUOROURACIL INJECTION | FLUOROURACIL | Marketed |
| 00330582 | EFUDEX | FLUOROURACIL | Marketed |
| 02413450 | FLUOROURACIL INJECTION USP | FLUOROURACIL | Marketed |
| 02428946 | ACTIKERALL | FLUOROURACIL; SALICYLIC ACID | Marketed |
| 02473763 | FLUOROURACIL INJECTION | FLUOROURACIL | Marketed |
| 02473771 | FLUOROURACIL INJECTION | FLUOROURACIL | Marketed |
| 02485346 | TOLAK | FLUOROURACIL (FLUOROURACIL SODIUM) | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lic-20261124b-fluorouracil-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Two further authorizations are also valid: 02413450 (Fluorouracil Injection USP) and 02428946 (Actikerall)." Removed: it referred to the earlier licence table, which showed only some of the DINs (for example "the sixth", "the remaining …", "shown here"). The table under Canada Market Information is now generated from the Health Canada DPD data and lists every DIN in the data with its current status. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261124b-fluorouracil-1 -->

The table above lists each DIN with its current status in the DPD.

<!-- review:begin ca-lic-20261106-fluorouracil-1 -->

> **Review correction (2026-11-24)**: Originally stated: "All 7 licenses are single-ingredient products and currently valid." Removed: it described the products as single-ingredient or combination products in a way that did not match the Health Canada DPD data (the Health Canada Drug Product Database as of 2026-11-06). Revised 2026-11-24: the number of DINs and any reference to the earlier licence table, which showed only some of the DINs, were removed from the corrected sentence; the Quick Overview and the table under Canada Market Information show the current number and status of DINs. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261106-fluorouracil-1 -->

---

<!-- review:begin ca-lsmpc-20261225-fluorouracil-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for FLUOROURACIL INJECTION (DIN 00012882), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Fluorouracil Injection (5-fluorouracil) is indicated in the palliative management of carcinoma of the breast, colon, rectum, stomach and pancreas. In clinical practice, 5-fluorouracil is often combined with other cytotoxic agents such as methotrexate, cyclophosphamide, cisplatin, vincristine, mitomycin, adriamycin, levamisole and interferon alpha-2a; or drugs which may enhance its effect on killing tumor cells such as calcium leucovorin.

Source: [FLUOROURACIL INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084520.PDF), section 1 INDICATIONS; DIN 00012882; product monograph date 2026-05-01; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-fluorouracil-1 -->

<!-- review:begin ca-lsmpcfr-20261225-fluorouracil-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for FLUOROURACIL INJECTION (DIN 00012882), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Injection de Fluorouracile (5-fluorouracile) est indiqué dans la prise en charge palliative du cancer du sein, du colon, du rectum, de l’estomac et du pancréas. En clinique, le 5-fluorouracile est souvent combiné à d’autres agents cytotoxiques tels le méthotrexate, la cyclophosphamide, la cisplatine, la vincristine, la mitomycine, l’adriamycine, le lévamisole et l’interféron alpha-2a; ou encore à des médicaments pouvant augmenter son effet létal sur les cellules tumorales comme la leucovorine calcique.

Source: [FLUOROURACIL INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084811.PDF), section 1 INDICATIONS (French product monograph); DIN 00012882; product monograph date 2026-05-01; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-fluorouracil-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Conventional cytotoxic (fluoropyrimidine antimetabolite) |
| Emetogenicity Classification | Low to moderate |
| Monitoring Items | Complete blood count with differential, liver and renal function, electrolytes |
| Handling Protection | Systemic injectable forms must be handled according to cytotoxic drug handling regulations |

Please refer to the package insert warnings and precautions for full details.

---

## Safety Considerations

- **Conditions flagged as contraindication-related (from a knowledge graph, not label text):** kidney disease, liver disease, gallbladder disease, thrombocytopenia, neutropenia, agranulocytosis, leukopenia, diarrheal disease, active peptic ulcer disease, pharyngitis, stomatitis, pyoureter, and dihydropyrimidine dehydrogenase (DPD) deficiency. DPD deficiency is particularly important because it can lead to severe toxicity.
- **Drug Interactions:** 100 interactions were identified. The main ones with a classified severity are:
  - Moderate: metronidazole, tinidazole
  - Minor: cimetidine, levofloxacin
  - Many others (e.g., omeprazole, pantoprazole, morphine, metformin, doxycycline) have unclassified severity.

Please refer to the package insert for the official warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction scores are very high (0.9962 to 0.9975), but no clinical trials exist, and the available literature contains no controlled evidence that fluorouracil benefits rhabdomyosarcoma. The only recent case report showed disease progression on a fluorouracil-containing regimen. Standard treatments for this disease do not rely on fluorouracil. The sickle cell predictions are purely speculative and carry significant toxicity concerns.

**To proceed, the following is needed:**
- Official Canadian package insert warnings and contraindications (currently missing, and a blocking gap for safety screening)
- Mechanism of action data to support the mechanistic link analysis
- Preclinical or retrospective data on fluorouracil activity in rhabdomyosarcoma models or patient series
- Approved indication text and dosage forms for the Canadian licenses
- A comparison against standard rhabdomyosarcoma regimens to judge whether fluorouracil could add value
- Screening for DPD deficiency as part of any safety plan

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "single-ingredient products and"; revised 2026-11-24 to remove the DIN count and the reference to the earlier licence table | Corrected (revised 2026-11-24; earlier version kept in the record) | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Favlyxa (fluorouracil) prescribing information, Avyxa Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1daf714b-704c-4bcc-b6e0-6f0eb2bfe66b) |
| 2026-11-24 | Removed: "Two further authorizations are also valid: 02413450 (Fluorouracil Injection USP) and 02428946 (Actikerall)." | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for FLUOROURACIL INJECTION added as a quotation | Added a sourced section | [FLUOROURACIL INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084520.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for FLUOROURACIL INJECTION added as a quotation | Added a sourced section | [FLUOROURACIL INJECTION — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00084811.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

