---
layout: default
title: Trihexyphenidyl
parent: Model Prediction Only (L5)
nav_order: 947
drugbank_id: DB00376
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "Trihexyphenidyl"
predicted_indications: ["attention deficit-hyperactivity disorder", "faciodigitogenital syndrome", "attention deficit hyperactivity disorder, inattentive type", "Rasmussen subacute encephalitis", "PLA2G6-associated neurodegeneration", "congenital disorder of glycosylation with defective fucosylation", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "retinal dystrophy with or without extraocular anomalies", "myelitis", "Charcot-Marie-Tooth disease, demyelinating, type 1G"]
description: "Trihexyphenidyl: predicted new indication Attention deficit-hyperactivity disorder (evidence level L5). In Canada: 2 DINs (2 marketed)"
---

# Trihexyphenidyl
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

## Trihexyphenidyl: Attention deficit-hyperactivity disorder
{: .text-alpha }

## One-Sentence Summary

Trihexyphenidyl is a central anticholinergic drug originally used to treat Parkinson disease and related movement disorders such as dystonia.
The TxGNN model predicts it may be effective for **attention deficit-hyperactivity disorder (ADHD)**,
but there are **no registered clinical trials** and only **1 publication** (a case series that does not test the drug in ADHD), so the prediction rests almost entirely on the model.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Attention deficit-hyperactivity disorder |
| TxGNN Prediction Score | 0.9992 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for trihexyphenidyl: "Trihexyphenidyl Hydrochloride is the substituted piperidine salt, 3-(1-piperidyl)- 1-phenylcyclohexyl-1-propanol hydrochloride, which exerts a direct inhibitory effect upon the parasympathetic nervous system. It also has a relaxing effect on smooth musculature; exerted both directly upon the muscle tissue itself and indirectly through an inhibitory effect upon the parasympathetic nervous system." ([DailyMed: trihexyphenidyl hydrochloride prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b60ef86c-b8b6-4530-baaf-d4671ce961af), label version 2026-07-23; accessed 2026-11-19.) Based on known pharmacology, trihexyphenidyl is a central muscarinic antagonist with a preference for the M1 receptor. It modulates the balance between cholinergic and dopaminergic signalling in the striatum, which is why it relieves tremor, rigidity and dystonia.

ADHD involves dopaminergic and noradrenergic dysregulation in frontostriatal circuits, so a theoretical link to a drug that acts on striatal neurotransmitter balance exists. This is the likely basis of the model's prediction.

However, this link is weak. Anticholinergic drugs can impair attention, memory and cognition, which argues against benefit and raises the possibility of harm in ADHD. The only linked publication describes tic disorder with dystonia, a related movement phenotype, and is not evidence of ADHD treatment. The very high score is a computational output and is not supported by clinical data.

Other predictions in the same list include the inattentive subtype of ADHD (0.9975), PLA2G6-associated neurodegeneration (0.9958), Rasmussen encephalitis, myelitis and several rare genetic syndromes. Among these, only PLA2G6-associated neurodegeneration has a plausible symptomatic rationale, because it includes dystonia-parkinsonism phenotypes. It is still supported only by a single case report that does not examine trihexyphenidyl.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [21506147](https://pubmed.ncbi.nlm.nih.gov/21506147/) | 2011 | Case series | Movement Disorders | Clinical series describing patients with tic disorder and persistent dystonia. It characterises the syndrome and does not evaluate trihexyphenidyl or ADHD treatment. |

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00545058 | TRIHEXYPHENIDYL | TRIHEXYPHENIDYL HYDROCHLORIDE | Marketed |
| 00545074 | TRIHEXYPHENIDYL | TRIHEXYPHENIDYL HYDROCHLORIDE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-trihexyphenidyl-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for TRIHEXYPHENIDYL (DIN 00545058), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> TRIHEXYPHENIDYL (trihexyphenidyl hydrochloride tablets) is indicated for:
> • Treatment of all forms of Parkinsonism (postencephalitic, arteriosclerotic, and idiopathic).
> • Prevention or control of extrapyramidal disorders due to central nervous system drugs such as reserpine and the phenothiazines.

Source: [TRIHEXYPHENIDYL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085675.PDF), section 1 INDICATIONS; DIN 00545058; product monograph date 2026-08-07; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-trihexyphenidyl-1 -->

<!-- review:begin ca-lsmpcfr-20261225-trihexyphenidyl-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for TRIHEXYPHENIDYL (DIN 00545058), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> TRIHEXYPHENIDYL (comprimés de chlorhydrate de trihexyphénidyle) est indiqué pour :
> • Traitement de toutes les formes de parkinsonisme (postencéphalitique, artériosclérotique et idiopathique).
> • Prévention ou contrôle des troubles extrapyramidaux dus aux médicaments du système nerveux central tels que la réserpine et les phénothiazines.

Source: [TRIHEXYPHENIDYL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085945.PDF), section 1 INDICATIONS (French product monograph); DIN 00545058; product monograph date 2026-08-07; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-trihexyphenidyl-1 -->

## Safety Considerations

- **Disease-related cautions (from the knowledge graph, not from label text)**: The knowledge graph links trihexyphenidyl to contraindication or caution in the following conditions:
  - Eye: angle-closure (closed-angle) glaucoma and open-angle glaucoma
  - Urinary and prostate: benign prostatic hyperplasia
  - Gastrointestinal: paralytic ileus, achalasia and megaesophagus, hiatus hernia, ulcerative colitis and inflammatory bowel disease, gastric ulcer, *Clostridium difficile* colitis, necrotizing enterocolitis
  - Cardiovascular: hypertension, hypotension, coronary artery disease, heart conduction disease, sudden cardiac arrest
  - Neuromuscular: myasthenia gravis and neuromuscular junction disease
  - Respiratory, liver and kidney: COPD, liver disease, gallbladder disease, kidney disease
- **Drug Interactions**: 100 interactions were identified in total. The main ones are:
  - **Major**: potassium chloride and potassium citrate
  - **Moderate**: other anticholinergic or antimuscarinic agents (atropine, hyoscyamine, scopolamine, glycopyrronium, dicyclomine, trospium, propantheline, methscopolamine, mepenzolate), opioids and related drugs (morphine, loperamide, eluxadoline), cannabinoids (dronabinol, nabilone), drugs affecting gut motility (metoclopramide, prucalopride, pramlintide), and magnesium hydroxide

Because the compiled data contains no label warnings, please refer to the package insert for full safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction for ADHD has no clinical trial support and only one tangentially related case series. The pharmacology also argues against benefit, because anticholinergics can worsen attention and cognition. The high TxGNN score alone is not sufficient to justify progression.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (currently a blocking gap for safety screening)
- Detailed mechanism of action data (for example from DrugBank)
- Targeted literature review of anticholinergic effects on attention and cognition in ADHD and in children
- If any repurposing direction is pursued, consider the PLA2G6-associated dystonia-parkinsonism indication as a better-justified research question, since it overlaps with the drug's existing symptomatic uses

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: trihexyphenidyl hydrochloride prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b60ef86c-b8b6-4530-baaf-d4671ce961af) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for TRIHEXYPHENIDYL added as a quotation | Added a sourced section | [TRIHEXYPHENIDYL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085675.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for TRIHEXYPHENIDYL added as a quotation | Added a sourced section | [TRIHEXYPHENIDYL — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085945.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

