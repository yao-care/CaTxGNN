---
layout: default
title: Cimetidine
parent: Model Prediction Only (L5)
nav_order: 195
evidence_level: L5
indication_count: 4
monitor_inn: "CIMETIDINE"
predicted_indications: ["peptic ulcer perforation", "duodenal obstruction", "acne (disease)", "abnormality of glucagon secretion"]
last_modified_at: 2026-11-24
description: "Cimetidine: predicted new indication peptic ulcer perforation (evidence level L5). In Canada: 2 DINs (2 marketed)"
---

# Cimetidine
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

## Cimetidine: H2-receptor antagonist (acid suppression) → peptic ulcer perforation
{: .text-alpha }

## One-Sentence Summary

Cimetidine is an acid-suppressing H2-receptor antagonist that has been marketed in Canada.
The TxGNN model predicts it may be effective for **peptic ulcer perforation**, but there are **no registered clinical trials** and only **literature that is mostly indirect or case-level** (20 publications, mainly case reports and general ulcer papers) behind this prediction.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | peptic ulcer perforation |
| TxGNN Prediction Score | 0.9977 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 2 of 2) |
| Number of DINs | 2 (marketed: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for cimetidine: "Cimetidine tablets competitively inhibits the action of histamine at the histamine H 2 receptors of the parietal cells and thus is a histamine H 2 -receptor antagonist. Cimetidine is not an anticholinergic agent. Studies have shown that cimetidine tablets inhibit both daytime and nocturnal basal gastric acid secretion." ([DailyMed: cimetidine prescribing information, Mylan Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=06c0a509-026f-44e0-9975-a94a8de51d43), label version 2026-07-15; accessed 2026-11-19.) Based on known information, cimetidine is an H2-receptor antagonist that reduces gastric acid secretion. Acid suppression addresses the underlying ulcer disease, and this is the likely reason the model links the drug to ulcer perforation.

However, perforation is an acute surgical emergency, not a condition that acid suppression alone treats. Several supplied reports describe perforation occurring while patients were on cimetidine (PMIDs 3967139, 6743974) or after it was withdrawn (PMID 922364). A hospital review found only a 10% fall in perforations after cimetidine became available, versus a 45% fall in elective ulcer operations (PMID 7082957). The score therefore most likely reflects the link to ulcer disease in general, not a demonstrated benefit for perforation. The evidence signals possible treatment failure rather than protection.

No cited study tests cimetidine as a treatment for perforated ulcer itself, so the evidence level is L5.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [8364140](https://pubmed.ncbi.nlm.nih.gov/8364140/) | 1993 | Review | Aliment Pharmacol Ther | Continuous H2-antagonist therapy reduces ulcer recurrence; relapse rates vary with study design |
| [7082957](https://pubmed.ncbi.nlm.nih.gov/7082957/) | 1982 | Case report/Letter | Br J Surg | After cimetidine, elective ulcer surgery fell 45% but perforations fell only 10% |
| [6743974](https://pubmed.ncbi.nlm.nih.gov/6743974/) | 1984 | Case report | Br J Surg | Nine duodenal ulcer perforations occurred during cimetidine therapy; all needed vagotomy and drainage |
| [3967139](https://pubmed.ncbi.nlm.nih.gov/3967139/) | 1985 | Case report | Br J Surg | Report of perforation occurring on cimetidine |
| [922364](https://pubmed.ncbi.nlm.nih.gov/922364/) | 1977 | Not classified | Br Med J | Perforation of peptic ulcer after withdrawal of cimetidine |
| [6649737](https://pubmed.ncbi.nlm.nih.gov/6649737/) | 1983 | Not classified | Z Gastroenterol | Operations fell 35% after cimetidine; ulcer-complication operations fell less than elective ones |
| [6861858](https://pubmed.ncbi.nlm.nih.gov/6861858/) | 1983 | Not classified | Eur J Clin Pharmacol | Ulcer-related discharges were about 10% lower once cimetidine became available |
| [1975090](https://pubmed.ncbi.nlm.nih.gov/1975090/) | 1990 | Not classified | Minerva Chir | Overview of ulcer therapy and surgery before and after the cimetidine era |
| [2573146](https://pubmed.ncbi.nlm.nih.gov/2573146/) | 1989 | Not classified | Scand J Gastroenterol Suppl | H2 antagonists protect mucosa against NSAID injury |
| [6150640](https://pubmed.ncbi.nlm.nih.gov/6150640/) | 1984 | Not classified | Am J Med | Hospitalisations for duodenal ulcer fell, but the perforation rate did not change significantly |

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00487872 | CIMETIDINE | CIMETIDINE | Marketed |
| 00584215 | CIMETIDINE | CIMETIDINE | Marketed |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

<!-- review:begin ca-lsmpc-20261225-cimetidine-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for CIMETIDINE (DIN 00487872), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> CIMETIDINE (Cimetidine) is primary therapy - for conditions where the inhibition of gastric acid secretion is likely to be beneficial such as:
> • Duodenal ulcer therapy.
> • Non-malignant gastric ulcer therapy.
> • Prophylaxis of recurrent duodenal or gastric ulcer.
> • Gastroesophageal reflux disease.
> • Pathological hypersecretion associated with Zollinger-Ellison Syndrome, systemic mastocytosis and multiple endocrine adenomas.
> • Treatment of NSAID-induced lesions (ulcers, erosions) and gastrointestinal symptoms and prevention of their recurrence.
> • Adjunctive therapy in the management of cystic fibrosis in children.

Source: [CIMETIDINE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00064698.PDF), section 1 INDICATIONS; DIN 00487872; product monograph date 2022-02-10; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-cimetidine-1 -->

<!-- review:begin ca-lsmpcfr-20261225-cimetidine-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for CIMETIDINE (DIN 00487872), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> CIMETIDINE (cimétidine) est utilisé comme traitement principal dans le cas des affections où l’inhibition de la sécrétion d’acide gastrique est susceptible d’être bénéfique, par exemple :
> • Traitement des ulcères duodénaux
> • Traitement des ulcères gastriques non malins
> • Prophylaxie de l’ulcère duodénal ou gastrique récurrent
> • Traitement du reflux gastro-œsophagien
> • Traitement de l’hypersécrétion pathologique associée au syndrome de

Source: [CIMETIDINE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00065571.PDF), section 1 INDICATIONS (French product monograph); DIN 00487872; product monograph date 2022-02-10; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-cimetidine-1 -->

## Safety Considerations

**Drug Interactions** (100 interactions were found in the interaction database; examples):
- **Moderate**: paclitaxel, fentanyl, acalabrutinib, lidocaine, acebutolol, dihydrocodeine, codeine, tramadol, nifedipine, alfentanil
- **Minor**: dolutegravir, zidovudine, acetaminophen, ketorolac, ibuprofen, ethinylestradiol, albendazole, ethanol, alendronic acid, cholecalciferol

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
No trial or publication directly shows that cimetidine treats peptic ulcer perforation. The available case reports suggest perforation can occur despite therapy, and perforation requires surgical management. The high score appears to reflect the general link to ulcer disease.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from Health Canada
- Mechanism of action data
- Controlled studies, if any, that examine cimetidine as an adjunct in perforated ulcer or in preventing perforation

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not currently available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: cimetidine prescribing information, Mylan Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=06c0a509-026f-44e0-9975-a94a8de51d43) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for CIMETIDINE added as a quotation | Added a sourced section | [CIMETIDINE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00064698.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for CIMETIDINE added as a quotation | Added a sourced section | [CIMETIDINE — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00065571.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

