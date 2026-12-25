---
layout: default
title: Bromfenac
parent: High Evidence (L1-L2)
nav_order: 129
evidence_level: L1
indication_count: 10
last_modified_at: 2026-11-25
description: "Bromfenac: predicted new indication Eye disease (evidence level L1). Approved use: Not stated in the licence data compiled for this report (the product…"
monitor_inn: "BROMFENAC"
predicted_indications: ["eye disease", "optic papillitis", "von Hippel anomaly", "mcpherson robertson cammarano syndrome", "vulvar inverted follicular keratosis", "lagophthalmos", "microblepharon-ablephara syndrome", "seborrheic keratosis", "conjunctival degeneration", "luxation of globe"]
---

# Bromfenac
{: .fs-9 }

Evidence Level: **L1** | Predicted Indications: **10** 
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

## Bromfenac: From Postoperative Ocular Inflammation to Eye Disease (Dry Eye and VEGF-Driven Maculopathies)
{: .text-alpha }

## One-Sentence Summary

Bromfenac is a topical non-steroidal anti-inflammatory drug (NSAID) marketed in Canada as an ophthalmic solution, and it is used in the eye for postoperative inflammation and pain.
The TxGNN model predicts it may be effective for **eye disease** (a broad category), with **39 clinical trials** and **20 publications** linked to this prediction. The most promising specific directions are dry eye disease and macular conditions.
The broad "eye disease" label largely overlaps with its established use, so the real repurposing value lies in these sub-indications.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the licence data compiled for this report (the product is an ophthalmic NSAID; postoperative ocular inflammation and pain after cataract surgery is its known use) |
| Predicted New Indication | Eye disease |
| TxGNN Prediction Score | 0.9980 |
| Evidence Level | L1 |
| Canada Market Status | Marketed (marketed DINs: 2 of 3; dormant: 1) |
| Number of DINs | 3 (marketed: 2) |
| Recommended Decision | Proceed with Guardrails |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for bromfenac: "Bromfenac is a nonsteroidal anti-inflammatory drug (NSAID) that has anti-inflammatory activity. The mechanism of its action is thought to be due to its ability to block prostaglandin synthesis by inhibiting cyclooxygenase (COX) 1 and 2." ([DailyMed: Bromfenac Ophthalmic Solution, 0.07% (bromfenac sodium) prescribing information, Apotex Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4246c669-3c2a-2a2b-3b1c-696deb4ab519), label version 2026-06-15; accessed 2026-11-19.) Based on known pharmacology, bromfenac is an NSAID that inhibits cyclooxygenase (COX-1/COX-2) and reduces prostaglandin E2 synthesis. This mechanism is directly relevant to ocular inflammation, post-cataract pain, cystoid macular oedema, and ocular surface inflammation.

Because bromfenac is already used as an ophthalmic solution for postoperative inflammation, "eye disease" is mostly a broad umbrella over established use. The repurposing value lies in more specific sub-indications:

- **Dry eye disease**: supported by a completed Phase 3 dose-ranging trial and a clinical study in patients not controlled by artificial tears.
- **VEGF-driven maculopathies** (neovascular AMD, diabetic macular oedema, retinal vein occlusion): a 2024 review and meta-analysis supports topical bromfenac as an add-on to anti-VEGF injections, and small studies exist for AMD and diabetic macular oedema.

The other predictions are much weaker. Optic papillitis has only an indirect link (topical bromfenac has limited posterior segment penetration). The remaining predictions have no supporting trials or are not mechanistically plausible (for example, von Hippel anomaly, seborrheic keratosis, luxation of globe, lagophthalmos). The literature counts for some of them reflect retrieval artifacts rather than real evidence.

---

## Clinical Trial Evidence

The table lists the most relevant trials among the 39 linked to the "eye disease" prediction.

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT01212471](https://clinicaltrials.gov/study/NCT01212471) | Phase 3 | Completed | 840 | Dose-ranging safety and efficacy of bromfenac ophthalmic solution in dry eye disease (strongest direct evidence) |
| [NCT00198445](https://clinicaltrials.gov/study/NCT00198445) | Phase 3 | Completed | 527 | Bromfenac vs placebo for ocular inflammation after cataract surgery |
| [NCT01774474](https://clinicaltrials.gov/study/NCT01774474) | Phase 3 | Completed | 1127 | Large RCT on preventing macular oedema after cataract surgery, in patients with and without diabetes |
| [NCT01367249](https://clinicaltrials.gov/study/NCT01367249) | Phase 3 | Completed | 440 | Bromfenac vs placebo for ocular inflammation and pain after cataract surgery |
| [NCT00704418](https://clinicaltrials.gov/study/NCT00704418) | Phase 3 | Completed | 156 | Efficacy and safety of bromfenac in cataract surgery |
| [NCT00423007](https://clinicaltrials.gov/study/NCT00423007) | Phase 3 | Completed | 90 | Bromfenac vs placebo in people with a history of allergic conjunctivitis |
| [NCT00805233](https://clinicaltrials.gov/study/NCT00805233) | Phase 2 | Completed | 30 | Ranibizumab plus bromfenac vs ranibizumab alone in neovascular AMD (small, combination design) |
| [NCT00758784](https://clinicaltrials.gov/study/NCT00758784) | Phase 2 | Completed | 38 | Ophthalmic solution in dry eye disease (drug attribution to bromfenac should be verified) |
| [NCT00520260](https://clinicaltrials.gov/study/NCT00520260) | Phase 4 | Completed | 42 | Bromfenac vs ketorolac during induction of topical cyclosporine in chronic dry eye (comfort outcomes) |
| [NCT07090044](https://clinicaltrials.gov/study/NCT07090044) | Phase 4 | Completed | 77 | Bromfenac, loteprednol or artificial tears for pain after intravitreal injection |

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [39180057](https://pubmed.ncbi.nlm.nih.gov/39180057/) | 2024 | Meta-analysis | BMC Ophthalmology | Topical bromfenac as an add-on to anti-VEGF therapy in VEGF-driven maculopathies |
| [25686158](https://pubmed.ncbi.nlm.nih.gov/25686158/) | 2015 | Systematic review | Cochrane Database Syst Rev | Topical NSAIDs for diabetic cystoid macular oedema |
| [39095467](https://pubmed.ncbi.nlm.nih.gov/39095467/) | 2024 | Systematic review / network meta-analysis | Eye (London) | Topical NSAIDs and macular oedema after phacoemulsification |
| [31343372](https://pubmed.ncbi.nlm.nih.gov/31343372/) | 2019 | RCT-based review | Expert Opin Pharmacother | Bromfenac 0.075% in DuraSite for pain and inflammation in cataract surgery |
| [17445902](https://pubmed.ncbi.nlm.nih.gov/17445902/) | 2007 | Clinical trial | Ophthalmology | Bromfenac 0.09% for postoperative ocular pain and inflammation |
| [26068607](https://pubmed.ncbi.nlm.nih.gov/26068607/) | 2015 | Clinical study | Asia Pac J Ophthalmol | Bromfenac in dry eye disease inadequately controlled by artificial tears |
| [37083870](https://pubmed.ncbi.nlm.nih.gov/37083870/) | 2023 | Clinical study | Int Ophthalmol | Topical bromfenac with intravitreal ranibizumab for diabetic macular oedema |
| [19735215](https://pubmed.ncbi.nlm.nih.gov/19735215/) | 2009 | Review | Expert Opin Pharmacother | Twice-daily topical bromfenac; superior to placebo in postoperative inflammation |
| [26502088](https://pubmed.ncbi.nlm.nih.gov/26502088/) | 2016 | Review | Dev Ophthalmol | NSAIDs in the treatment of retinal diseases |
| [38920673](https://pubmed.ncbi.nlm.nih.gov/38920673/) | 2024 | Preclinical (animal) | Cells | Bromfenac reduced neuroinflammation in an ischaemia-reperfusion glaucoma model |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02439123 | PROLENSA | BROMFENAC (BROMFENAC SODIUM SESQUIHYDRATE) | Marketed |
| 02540789 | AURO-BROMFENAC | BROMFENAC (BROMFENAC SODIUM SESQUIHYDRATE) | Marketed |
| 02537788 | APO-BROMFENAC | BROMFENAC (BROMFENAC SODIUM SESQUIHYDRATE) | Dormant |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-bromfenac-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for PROLENSA (DIN 02439123), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> PROLENSA (bromfenac ophthalmic solution 0.07% w/v) is indicated for:
>  treatment of postoperative inflammation and reduction of ocular pain in patients who have undergone cataract surgery

Source: [PROLENSA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00059151.PDF), section 1 INDICATIONS; DIN 02439123; product monograph date 2020-12-08; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-bromfenac-1 -->

<!-- review:begin ca-lsmpcfr-20261225-bromfenac-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for AURO-BROMFENAC (DIN 02540789), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Auro-Bromfenac (solution ophtalmique de bromfénac à 0,07 % p/v) est indiqué pour :
>  Le traitement de l'inflammation et la réduction de la douleur oculaires post-opératoires chez les patients ayant subi une chirurgie de la cataracte.

Source: [AURO-BROMFENAC — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00073562.PDF), section 1 INDICATIONS (French product monograph); DIN 02540789; product monograph date 2023-08-22; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-bromfenac-1 -->

## Safety Considerations

- **Knowledge-graph contraindication signals** (from drug-disease relationships in the TxGNN knowledge graph, not from label text): rheumatoid arthritis, diabetes mellitus, diabetic ketoacidosis. These should be checked against the official product monograph.
- **Drug interactions**: 100 interactions were found. Those listed here are mostly Moderate, with a few Minor. Examples include:
  - Corticosteroids: hydrocortisone, dexamethasone, betamethasone, triamcinolone, budesonide
  - Antidiabetic agents: metformin, glimepiride, chlorpropamide
  - Aspirin and mesalazine-type agents: acetylsalicylic acid, mesalazine, balsalazide
  - Aminoglycosides and glycopeptides: kanamycin, vancomycin
  - Bowel preparations and potassium salts
  - Minor: cimetidine, linaclotide
- **Safety signals in the literature**: case reports describe corneal melting or perforation (including in Stevens-Johnson syndrome and undiagnosed Sjögren's syndrome) and toxic epidermal necrolysis after bromfenac eye drops. Systemic bromfenac was withdrawn from the market because of severe liver injury; this concerns the oral form and is not shown for topical use, but it is relevant to risk awareness.

Please refer to the package insert for the official warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Proceed with Guardrails**

**Rationale:**
Phase 3 trials are completed in dry eye disease and in postoperative ocular inflammation, and a recent meta-analysis supports use in maculopathies. However, "eye disease" is a very broad prediction that largely overlaps with the existing approved use, and the other nine predictions (for example optic papillitis and the rare or unrelated conditions) have little or no support and should stay on Hold.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Approved indication text and dosage forms for the two Canadian licences
- Mechanism of action data from DrugBank
- A narrower target indication (for example dry eye disease or add-on therapy in diabetic macular oedema) with confirmed drug attribution for the ambiguous trials
- A monitoring plan for corneal adverse events in patients with ocular surface disease or dry eye, and a review of the interactions listed above

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Bromfenac Ophthalmic Solution, 0.07% (bromfenac sodium) prescribing information, Apotex Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4246c669-3c2a-2a2b-3b1c-696deb4ab519) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for PROLENSA added as a quotation | Added a sourced section | [PROLENSA — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00059151.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for AURO-BROMFENAC added as a quotation | Added a sourced section | [AURO-BROMFENAC — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00073562.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

