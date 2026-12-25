---
layout: default
title: Nepafenac
parent: High Evidence (L1-L2)
nav_order: 648
evidence_level: L2
indication_count: 10
last_modified_at: 2026-11-24
description: "Nepafenac: predicted new indication Eye disease (evidence level L2). Approved use: Not specified in the Canadian licence records (marketed ophthalmic NS…"
monitor_inn: "NEPAFENAC"
predicted_indications: ["eye disease", "optic papillitis", "hypotrichosis simplex of the scalp", "seborrheic keratosis", "von Hippel anomaly", "congenital hypotrichosis milia", "mcpherson robertson cammarano syndrome", "lagophthalmos", "vulvar inverted follicular keratosis", "vitreous detachment"]
---

# Nepafenac
{: .fs-9 }

Evidence Level: **L2** | Predicted Indications: **10** 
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

## Nepafenac: From Postoperative Ocular Inflammation to Eye Disease
{: .text-alpha }

## One-Sentence Summary

Nepafenac is a topical NSAID eye drop (a prodrug of amfenac), marketed in Canada as NEVANAC and ILEVRO for eye conditions.
The TxGNN model predicts it may be effective for **eye disease** (a broad label), with **40 clinical trials** and **20 publications** currently supporting this direction.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not specified in the Canadian licence records (marketed ophthalmic NSAID, used for inflammation and pain after cataract surgery) |
| Predicted New Indication | Eye disease |
| TxGNN Prediction Score | 0.9985 |
| Evidence Level | L2 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Proceed with Guardrails |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for nepafenac: "After topical ocular dosing, nepafenac penetrates the cornea and is converted by ocular tissue hydrolases to amfenac, a NSAID. Nepafenac and amfenac are thought to inhibit the action of prostaglandin H synthase (cyclooxygenase), an enzyme required for prostaglandin production." ([DailyMed: Ilevro (nepafenac) prescribing information, Harrow Eye, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=10f411d3-a81e-074a-e063-6294a90ab547), label version 2026-04-01; accessed 2026-11-19.) Based on the literature, nepafenac is a prodrug that ocular tissue enzymes convert to amfenac, a COX-1/COX-2 inhibitor. By reducing prostaglandin synthesis, it lowers intraocular inflammation, pain, and breakdown of the blood-retinal barrier.

"Eye disease" is a very broad label and is already largely covered by existing ophthalmic use, namely inflammation and pain after cataract surgery. The strongest evidence is for post-cataract-surgery use and for preventing macular edema, including in diabetic patients. The prediction is not specific to any single disease entity.

Other predicted indications were also reviewed. Their support is much weaker:
- **Vitreous detachment** (L4): one biomarker study in retinal detachment, which is a related but different condition.
- **Optic papillitis** (L4): only a rabbit retinal-edema study, with no clinical data.
- **Seven further predictions** (L5): hypotrichosis simplex of the scalp, seborrheic keratosis, von Hippel anomaly, congenital hypotrichosis milia, McPherson-Robertson-Cammarano syndrome, lagophthalmos, and vulvar inverted follicular keratosis. These have no trials, literature, or plausible mechanism and are prediction only.

---

## Clinical Trial Evidence

The table lists the 10 most relevant of the 40 trials identified, prioritising completed Phase 3 and large Phase 2 studies.

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT01109173](https://clinicaltrials.gov/study/NCT01109173) | Phase 3 | Completed | 2120 | Nepafenac 0.3% for prevention and treatment of inflammation and pain after cataract surgery |
| [NCT01853072](https://clinicaltrials.gov/study/NCT01853072) | Phase 3 | Completed | 881 | Nepafenac 0.3% once daily vs vehicle in diabetic patients after cataract surgery |
| [NCT01872611](https://clinicaltrials.gov/study/NCT01872611) | Phase 3 | Completed | 819 | Same design as above (companion study) for clinical outcomes in diabetic patients |
| [NCT03499873](https://clinicaltrials.gov/study/NCT03499873) | Phase 3 | Completed | 448 | Bioequivalence of generic nepafenac 0.3% vs ILEVRO for pain and inflammation after cataract surgery |
| [NCT00333255](https://clinicaltrials.gov/study/NCT00333255) | Phase 3 | Completed | 267 | NEVANAC 0.1% vs Acular LS for inflammation around cataract surgery |
| [NCT01426854](https://clinicaltrials.gov/study/NCT01426854) | Phase 3 | Completed | 260 | Nepafenac 0.1% vs placebo after cataract surgery in Chinese adults |
| [NCT00405730](https://clinicaltrials.gov/study/NCT00405730) | Phase 3 | Completed | 227 | Nepafenac 0.1% vs ketorolac vs placebo for inflammation and pain after cataract surgery (European study) |
| [NCT01318499](https://clinicaltrials.gov/study/NCT01318499) | Phase 2 | Completed | 1342 | Nepafenac 0.3% vs 0.1% vs vehicle for inflammation and pain after cataract surgery |
| [NCT00782717](https://clinicaltrials.gov/study/NCT00782717) | Phase 2 | Completed | 263 | NEVANAC 0.1% vs vehicle for macular edema after cataract surgery in diabetic retinopathy |
| [NCT03025945](https://clinicaltrials.gov/study/NCT03025945) | N/A | Completed | 662 | Adjunctive nepafenac 0.3% vs placebo for preventing pseudophakic cystoid macular edema |

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [39095467](https://pubmed.ncbi.nlm.nih.gov/39095467/) | 2024 | Systematic review / network meta-analysis | Eye (London) | Compared topical NSAIDs for macular thickening, visual outcome and intraocular pressure after phacoemulsification |
| [34120417](https://pubmed.ncbi.nlm.nih.gov/34120417/) | 2021 | RCT | Korean J Ophthalmol | Nepafenac 0.1% vs prednisolone 1% for inflammation control after micro-incisional cataract surgery |
| [32672612](https://pubmed.ncbi.nlm.nih.gov/32672612/) | 2020 | RCT | Ophthalmology Glaucoma | Nepafenac 0.1% vs prednisolone acetate 1% after laser peripheral iridotomy |
| [41039316](https://pubmed.ncbi.nlm.nih.gov/41039316/) | 2025 | Comparative study | BMC Ophthalmology | Compared analgesic efficacy of 7 topical NSAIDs for pain during panretinal photocoagulation |
| [34210237](https://pubmed.ncbi.nlm.nih.gov/34210237/) | 2022 | Review | Clin Exp Optom | Nepafenac in cataract surgery: high ocular penetration and low side-effect profile |
| [26502088](https://pubmed.ncbi.nlm.nih.gov/26502088/) | 2016 | Review | Dev Ophthalmol | NSAIDs in retinal diseases, acting through prostaglandin inhibition |
| [25686158](https://pubmed.ncbi.nlm.nih.gov/25686158/) | 2015 | Systematic review | Cochrane Database Syst Rev | Topical NSAIDs for diabetic cystoid macular oedema |
| [26474497](https://pubmed.ncbi.nlm.nih.gov/26474497/) | 2016 | Preclinical PK study | Exp Eye Res | Topical nepafenac and amfenac reach the posterior segment of the eye |
| [17259381](https://pubmed.ncbi.nlm.nih.gov/17259381/) | 2007 | Animal study | Diabetes | Topical nepafenac inhibited early diabetes-induced retinal microvascular disease in rats |
| [17964407](https://pubmed.ncbi.nlm.nih.gov/17964407/) | 2007 | Case report | J Cataract Refract Surg | Corneal melt (perforation) with nepafenac in a patient with graft-versus-host disease |

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02308983 | NEVANAC | NEPAFENAC | Marketed |
| 02411393 | ILEVRO | NEPAFENAC | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-nepafenac-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for NEVANAC (DIN 02308983), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> ®
> NEVANAC (nepafenac) ophthalmic suspension, 0.1% is indicated for management of pain and inflammation associated with cataract surgery.

Source: [NEVANAC — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00043689.PDF), section 1 INDICATIONS; DIN 02308983; product monograph date 2018-01-18; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-nepafenac-1 -->

<!-- review:begin ca-lsmpcfr-20261225-nepafenac-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for NEVANAC (DIN 02308983), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> La suspension ophtalmique 0,1 % NEVANACMD (népafénac) est indiquée pour le traitement de la douleur et de l’inflammation, associées à l’extraction de la cataracte.
> Personnes âgées (> 65 ans) :
> On n’a observé aucune différence d’innocuité et d’efficacité entre les patients âgés et les patients plus jeunes.

Source: [NEVANAC — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00043690.PDF), section 1 INDICATIONS (French product monograph); DIN 02308983; product monograph date 2018-01-18; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-nepafenac-1 -->

## Safety Considerations

- **Corneal risk**: A published case report describes corneal melt with nepafenac after cataract surgery in a patient with a predisposing condition (graft-versus-host disease). Topical NSAIDs may promote corneal melting in compromised corneas.
- **Conditions flagged in the knowledge graph**: The TxGNN knowledge graph links nepafenac to contraindication-type relationships with rheumatoid arthritis, diabetes mellitus, diabetic ketoacidosis, blood coagulation disease, keratitis, keratoconjunctivitis, dry eye syndrome, xerophthalmia, and corneal ulcer. These come from a knowledge graph, not from label text, and need confirmation against the product monograph.
- **Drug interactions**: No interaction data were found.

Please refer to the package insert for the full warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Proceed with Guardrails**

**Rationale:**
Multiple completed Phase 3 trials (several with more than 800 participants) support nepafenac for inflammation, pain and macular edema prevention around cataract surgery, and it is already marketed in Canada. However, "eye disease" is too broad to be a distinct new indication, and evidence for the other predicted diseases is weak or absent. Any expansion should be limited to specific, well-defined ocular conditions.

**To proceed, the following is needed:**
- Retrieve the Health Canada product monograph to confirm approved indications, warnings and contraindications (a blocking gap for safety screening)
- Obtain detailed mechanism-of-action data from DrugBank
- Define a specific target condition rather than the broad "eye disease" label
- Establish a corneal-safety monitoring plan, especially for patients with keratitis, dry eye, corneal ulcer or diabetes
- Keep the weakly supported predictions (optic papillitis, vitreous detachment and the dermatologic or rare-disease predictions) on Hold pending any clinical evidence

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data was not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Ilevro (nepafenac) prescribing information, Harrow Eye, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=10f411d3-a81e-074a-e063-6294a90ab547) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for NEVANAC added as a quotation | Added a sourced section | [NEVANAC — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00043689.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for NEVANAC added as a quotation | Added a sourced section | [NEVANAC — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00043690.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

