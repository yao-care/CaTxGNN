---
layout: default
title: Morphine
parent: Model Prediction Only (L5)
nav_order: 632
drugbank_id: DB00295
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "Morphine"
predicted_indications: ["myofascial pain syndrome", "manic bipolar affective disorder", "Tourette syndrome", "restless legs syndrome", "attention deficit hyperactivity disorder, inattentive type", "migraine disorder", "trichotillomania", "methemoglobinemia", "migraine with brainstem aura", "specific developmental disorder"]
description: "Morphine: predicted new indication Myofascial pain syndrome (evidence level L5). In Canada: at least 20 DINs"
---

# Morphine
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

## Morphine: Myofascial pain syndrome
{: .text-alpha }

## One-Sentence Summary

Morphine is a mu-opioid receptor agonist analgesic that is marketed in Canada.
The TxGNN model predicts it may be useful for **myofascial pain syndrome**, but **no clinical trials** are registered and none of the **10 publications** retrieved tests morphine in this condition. The evidence level is therefore L5.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Myofascial pain syndrome |
| TxGNN Prediction Score | 0.9975 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs on record: at least 20) |
| Number of DINs | at least 20 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

Morphine acts as an agonist at the mu-opioid receptor and provides general analgesia. According to the Mechanism of Action section of the US FDA-approved prescribing information for morphine: "Morphine is a full opioid agonist and is relatively selective for the mu-opioid receptor, although it can bind to other opioid receptors at higher doses. The principal therapeutic action of morphine is analgesia. Like all full opioid agonists, there is no ceiling effect for analgesia with morphine." ([DailyMed: Ms Contin (morphine sulfate) prescribing information, Rhodes Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c354b3bf-86c0-4bb8-8b1f-be2164942698), label version 2026-08-14; accessed 2026-11-19.) This link rests on the drug's known class pharmacology.

Myofascial pain is a musculoskeletal pain condition, so a general analgesic link is plausible. However, the retrieved literature is mostly indirect. It covers opioid use in temporomandibular joint dysfunction, post-surgical analgesia and adjunct infiltration comparisons. Opioids are generally not a recommended first-line approach for myofascial pain. No myofascial-specific morphine study was identified, so the high model score has not been confirmed by direct evidence.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

None of these publications directly tests morphine as a treatment for myofascial pain syndrome.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [41664327](https://pubmed.ncbi.nlm.nih.gov/41664327/) | 2026 | RCT | Asian Spine J | Double-blind trial comparing dexmedetomidine plus morphine with plain ropivacaine for myofascial infiltration in spinal fusion surgery. This is a postoperative pain setting, not myofascial pain syndrome. |
| [39793344](https://pubmed.ncbi.nlm.nih.gov/39793344/) | 2025 | RCT | Eur J Obstet Gynecol Reprod Biol | Pudendal nerve block for perioperative pain after OnabotulinumtoxinA injection for myofascial pelvic pain. Morphine was not the studied treatment. |
| [35066974](https://pubmed.ncbi.nlm.nih.gov/35066974/) | 2022 | Cohort | Pain Pract | Retrospective study of a structured stretching program for myofascial pain and opioid use in "legacy pain" patients. |
| [21691691](https://pubmed.ncbi.nlm.nih.gov/21691691/) | 2011 | Cohort | Rev Assoc Med Bras | Descriptive study of therapeutic approaches in 56 patients with failed back surgery pain syndrome. |
| [21419546](https://pubmed.ncbi.nlm.nih.gov/21419546/) | 2011 | Review | J Oral Maxillofac Surg | Long-term opioid use in temporomandibular joint dysfunction can be neither supported nor refuted by current evidence. |
| [16967674](https://pubmed.ncbi.nlm.nih.gov/16967674/) | 2006 | Review | J Calif Dent Assoc | Use of oral medications, infusions and injections in the differential diagnosis of orofacial pain. |
| [16713811](https://pubmed.ncbi.nlm.nih.gov/16713811/) | 2006 | Not classified | J Oral Maxillofac Surg | Arthrocentesis followed by intra-articular morphine infusion for refractory temporomandibular joint pain. |
| [17870625](https://pubmed.ncbi.nlm.nih.gov/17870625/) | 2008 | Randomized comparison | Eur J Pain | Epidural bupivacaine and morphine compared with intercostal nerve cryoanalgesia for post-thoracotomy pain in 107 patients. |
| [15176410](https://pubmed.ncbi.nlm.nih.gov/15176410/) | 2004 | Case report | Nervenarzt | Botulinum toxin A injected into trigger points for long-term phantom and stump pain. |
| [7478690](https://pubmed.ncbi.nlm.nih.gov/7478690/) | 1995 | Preclinical | Pain | Rat model of visceral pain and referred lumbar muscle hyperalgesia. |

---

## Canada Market Information

The DINs in the table below are single-ingredient products; the table shows the current status of each in the DPD. The licence records may be partial. Approved indication text and dosage forms are not recorded in the local data.

<!-- review:begin ca-lic-20261201s-morphine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Morphine is marketed in Canada with 20 valid single-ingredient licences and no cancelled licences." Removed fixed licence counts and statuses (review 2026-12-01) because they change with the weekly Health Canada DPD data; the current number and status of DINs are shown in the Quick Overview and in the table under Canada Market Information. Source: [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html).

<!-- review:end ca-lic-20261201s-morphine-1 -->

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00392561 | MORPHINE SULFATE INJ 15MG/ML USP | MORPHINE SULFATE | Marketed |
| 00392588 | MORPHINE SULFATE INJ 10MG/ML USP | MORPHINE SULFATE | Marketed |
| 00594652 | STATEX | MORPHINE SULFATE | Marketed |
| 02014211 | MS.IR | MORPHINE SULFATE | Marketed |
| 02014238 | MS.IR | MORPHINE SULFATE | Marketed |
| 02015439 | MS CONTIN | MORPHINE SULFATE | Marketed |
| 02019965 | M-ESLON | MORPHINE SULFATE | Marketed |
| 02021048 | MORPHINE LP EPIDURAL | MORPHINE SULFATE | Marketed |
| 02021056 | MORPHINE LP EPIDURAL | MORPHINE SULFATE | Marketed |
| 02184451 | KADIAN | MORPHINE SULFATE | Marketed |
| 02244792 | SANDOZ MORPHINE SR | MORPHINE SULFATE | Marketed |
| 02302764 | TEVA-MORPHINE SR | MORPHINE SULFATE | Marketed |
| 02302772 | TEVA-MORPHINE SR | MORPHINE SULFATE | Marketed |
| 02302802 | TEVA-MORPHINE SR | MORPHINE SULFATE | Marketed |
| 02320428 | M-EDIAT | MORPHINE SULFATE | Marketed |
| 02320444 | M-EDIAT | MORPHINE SULFATE | Marketed |
| 02474980 | MORPHINE SULFATE INJECTION BP | MORPHINE SULFATE | Marketed |
| 02491931 | MORPHINE SULFATE INJECTION USP | MORPHINE SULFATE | Marketed |
| 02498278 | MORPHINE SULFATE INJECTION EPIDURAL | MORPHINE SULFATE | Marketed |
| 02549794 | PMS-MORPHINE SULFATE | MORPHINE SULFATE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

The data contain only part of the DINs for this ingredient; the list may be incomplete.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-morphine-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for MORPHINE SULFATE INJ 15MG/ML USP (DIN 00392561), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Adults
> Morphine Sulfate Injection USP, administered by slow intravenous injection, is indicated exclusively for the symptomatic relief of moderate to severe pain.

Source: [MORPHINE SULFATE INJ 15MG/ML USP — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00057801.PDF), section 1 INDICATIONS; DIN 00392561; product monograph date 2020-07-15; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-morphine-1 -->

<!-- review:begin ca-lsmpcfr-20261225-morphine-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for MORPHINE SULFATE INJ 15MG/ML USP (DIN 00392561), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Adultes
> Sulfate de morphine injectable USP administré par injection intraveineuse lente est indiqué pour le soulagement de la douleur modérée ou intense.

Source: [MORPHINE SULFATE INJ 15MG/ML USP — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00058366.PDF), section 1 INDICATIONS (French product monograph); DIN 00392561; product monograph date 2020-07-15; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-morphine-1 -->

## Safety Considerations

- **Drug Interactions**: 100 interactions are recorded. Major-level interactions include fentanyl, codeine, dihydrocodeine, tramadol, butalbital, dichloralphenazone, alprazolam and ethanol. Combining morphine with other central nervous system depressants or opioids needs particular caution. Moderate-level interactions include chlorpheniramine, cetirizine, nifedipine, hydrochlorothiazide and metformin.

For warnings and contraindications, please refer to the package insert.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The evidence level is L5. No study tests morphine in myofascial pain syndrome, and the one randomized trial retrieved concerns postoperative pain after spinal fusion. Opioids are not a standard approach for this condition, and the indirect literature does not support moving forward on the model score alone.

**To proceed, the following is needed:**
- Controlled studies of morphine or other opioids specifically in myofascial pain syndrome
- Comparison with established non-opioid treatments for myofascial pain
- Detailed mechanism-of-action data
- A risk assessment covering dependence, respiratory depression and opioid-induced hyperalgesia in a chronic musculoskeletal pain population
- The package insert warnings and contraindications from Health Canada

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data were not available in the data compiled for this report, so t" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Ms Contin (morphine sulfate) prescribing information, Rhodes Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c354b3bf-86c0-4bb8-8b1f-be2164942698) |
| 2026-12-01 | „Morphine is marketed in Canada with 20 valid single-ingredient licences and no cancelled …“ → „The DINs in the table below are single-ingredient products; the table shows the current s…“ | Corrected | [Health Canada Drug Product Database (DPD)](https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/drug-product-database.html) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for MORPHINE SULFATE INJ 15MG/ML USP added as a quotation | Added a sourced section | [MORPHINE SULFATE INJ 15MG/ML USP — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00057801.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for MORPHINE SULFATE INJ 15MG/ML USP added as a quotation | Added a sourced section | [MORPHINE SULFATE INJ 15MG/ML USP — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00058366.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

