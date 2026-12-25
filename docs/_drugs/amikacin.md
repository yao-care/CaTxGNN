---
layout: default
title: Amikacin
parent: Model Prediction Only (L5)
nav_order: 49
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Amikacin: predicted new indication Paratyphoid fever (evidence level L5). Approved use: Bacterial pneumonia, Pseudomonas aeruginosa infection…"
monitor_inn: "AMIKACIN"
predicted_indications: ["paratyphoid fever", "diffuse scleroderma", "punctate epithelial keratoconjunctivitis", "typhoid fever", "epiglottitis", "salmonellosis", "congenital analbuminemia", "polyclonal hyperviscosity syndrome", "hyperamylasemia", "meningococcemia"]
---

# Amikacin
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

## Amikacin: From Bacterial Infections to Paratyphoid Fever
{: .text-alpha }

## One-Sentence Summary

Amikacin is an aminoglycoside antibiotic originally used for serious gram-negative bacterial infections such as bacterial pneumonia, Pseudomonas aeruginosa infection and bacterial meningitis.
The TxGNN model predicts it may be effective for **paratyphoid fever**, but **no clinical trials** and only **8 publications** (mostly epidemiology, antibiogram and case reports) are available, and none provides controlled evidence for amikacin.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Bacterial pneumonia, Pseudomonas aeruginosa infection, bacterial meningitis and other gram-negative infections (Health Canada indication text is not available) |
| Predicted New Indication | Paratyphoid fever |
| TxGNN Prediction Score | 0.9982 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs: 4 of 5; cancelled: 1) |
| Number of DINs | 5 (marketed: 4) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for amikacin: "Amikacin, an aminoglycoside, binds to the prokaryotic ribosome, inhibiting protein synthesis in susceptible bacteria. It is bactericidal in vitro against Gram-positive and Gram-negative bacteria." ([DailyMed: amikacin sulfate prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f260ff2a-76a0-4672-9516-91c344b67890), label version 2026-07-27; accessed 2026-11-19.) Based on known information, amikacin is an aminoglycoside antibiotic that binds the 30S ribosomal subunit and is active against many gram-negative Enterobacterales, including Salmonella. Its efficacy in gram-negative infections is established, so the prediction has some biological plausibility for paratyphoid fever, which is caused by *Salmonella* Paratyphi.

There are important limits. Aminoglycosides penetrate cells poorly, and *Salmonella* Paratyphi is an intracellular pathogen. Aminoglycosides are generally not considered effective for enteric fever in vivo, even when the isolate is susceptible in vitro. For typhoid fever, a related condition, one small study (PMID 2598731) reported a clinical effective rate of 36.4% with amikacin (11 patients) versus 100% with ofloxacin. No amikacin-specific clinical data for paratyphoid fever are available.

Other predictions in the list (for example typhoid fever, salmonellosis and meningococcemia) have a similar pattern: antibacterial plausibility but only indirect evidence. Several (diffuse scleroderma, congenital analbuminemia, polyclonal hyperviscosity syndrome, hyperamylasemia) have no plausible mechanistic link and no evidence.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [10505326](https://pubmed.ncbi.nlm.nih.gov/10505326/) | 1999 | Case report | Pediatr Hematol Oncol | Child with leukemia and *S.* Paratyphi B acalculous cholecystitis, treated successfully with cefepime, amikacin and G-CSF (combination therapy) |
| [2516600](https://pubmed.ncbi.nlm.nih.gov/2516600/) | 1989 | Cohort | Mikrobiyol Bul | 48 paratyphoid B patients; antibiotic options for strains resistant to classical therapy |
| [8354556](https://pubmed.ncbi.nlm.nih.gov/8354556/) | 1993 | Epidemiology | Indian J Pathol Microbiol | Multidrug-resistant *S.* Typhi remained sensitive to aminoglycosides, including amikacin, in vitro |
| [27407999](https://pubmed.ncbi.nlm.nih.gov/27407999/) | 2007 | Cohort | Med J Armed Forces India | Susceptibility patterns of *S.* Typhi and Paratyphi A in northern India |
| [18383953](https://pubmed.ncbi.nlm.nih.gov/18383953/) | 2007 | Cohort | J Indian Med Assoc | 145 children with enteric fever; clinical profile and antibiotic sensitivity |
| [14596347](https://pubmed.ncbi.nlm.nih.gov/14596347/) | 2003 | Epidemiology | New Microbiol | Occurrence of *S.* Typhi and Paratyphi in Jordan, 1988–2000 |
| [30724049](https://pubmed.ncbi.nlm.nih.gov/30724049/) | 2018 | Epidemiology | Pak J Biol Sci | Isolation and identification of *S.* Paratyphi from enteric fever patients in Quetta |
| [26905550](https://pubmed.ncbi.nlm.nih.gov/26905550/) | 2014 | Cohort | JNMA | Blood culture isolates and antibiograms in a teaching hospital |

For the closely related typhoid fever prediction, the most relevant paper is an in vitro study ([19554971](https://pubmed.ncbi.nlm.nih.gov/19554971/), 2009), in which 464 *S.* Typhi isolates were sensitive to gentamicin and amikacin.

---

## Canada Market Information

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 02242971 | AMIKACIN SULFATE INJECTION USP | AMIKACIN (AMIKACIN SULFATE) | Marketed |
| 02481073 | AMIKACIN SULFATE INJECTION USP | AMIKACIN (AMIKACIN SULFATE) | Marketed |
| 02486717 | AMIKACIN SULFATE INJECTION | AMIKACIN (AMIKACIN SULFATE) | Marketed |
| 02529459 | AMIKACIN SULFATE INJECTION | AMIKACIN (AMIKACIN SULFATE) | Marketed |
| 02525909 | AMIKACIN SULFATE INJECTION | AMIKACIN (AMIKACIN SULFATE) | Cancelled post market |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

<!-- licenses:end -->

---

<!-- review:begin ca-lsmpc-20261225-amikacin-1 -->

## Approved Indications in Canada

The text below is quoted verbatim from section 1 INDICATIONS of the English Health Canada product monograph for AMIKACIN SULFATE INJECTION USP (DIN 02242971), as published by Health Canada (Drug Product Database). It is the indication approved in Canada for that product itself — not a prediction on this page. Other products containing the same active ingredient may have different approved indications.

> Amikacin Sulfate Injection USP is indicated in the short-term treatment of serious infections due to susceptible strains of Pseudomonas species, Escherichia coli, Proteus species, Klebsiella - Enterobacter - Serratia species, Providencia species, Salmonella species, Citrobacter species and Staphylococcus aureus.
> Clinical effectiveness has been shown in bacteremia, septicemia (including neonatal sepsis), osteomyelitis, septic arthritis; respiratory tract, urinary tract, intra-abdominal (including peritonitis) infections and soft tissue abscesses.

Source: [AMIKACIN SULFATE INJECTION USP — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085205.PDF), section 1 INDICATIONS; DIN 02242971; product monograph date 2026-06-26; accessed 2026-12-25.

<!-- review:end ca-lsmpc-20261225-amikacin-1 -->

<!-- review:begin ca-lsmpcfr-20261225-amikacin-1 -->

## Approved Indications in Canada (French product monograph)

The text below is quoted verbatim, in French, from section 1 INDICATIONS of the French-language Health Canada product monograph for AMIKACIN SULFATE INJECTION USP (DIN 02242971), as published by Health Canada (Drug Product Database). Health Canada publishes an English and a French product monograph separately; this is the French one. It is the indication approved in Canada for that product itself — not a prediction on this page, and not a translation made for this site.

> Le Sulfate d’Amikacine injection USP est indiqué dans le traitement de courte durée des infections graves dues aux souches sensibles Escherichia coli, des espèces Pseudomonas, Proteus, Klebsiella – Enterobacter – Serratia, Providencia, Salmonella et Citrobacter, ainsi qu'à Staphylococcus aureus.
> L’efficacité clinique a été démontrée dans les cas de bactériémie, de septicémie (incluant la septicémie néonatale), d'ostéomyélite, d'arthrite septique, d'infections des voies respiratoires et des voies urinaires, d'infections intra-abdominales (incluant la péritonite) et d'abcès des tissus mous.

Source: [AMIKACIN SULFATE INJECTION USP — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085290.PDF), section 1 INDICATIONS (French product monograph); DIN 02242971; product monograph date 2026-06-26; accessed 2026-12-25.

<!-- review:end ca-lsmpcfr-20261225-amikacin-1 -->

## Safety Considerations

- **Contraindication signals (from knowledge-graph drug-disease links, not label text)**: kidney disease, pyoureter, hypercalcemia, nephrocalcinosis, phosphorus metabolism disease, central nervous system vertigo, myasthenia gravis (including adult-onset), neuromuscular junction disease, parkinsonian disorders and Parkinson disease.
- **Drug Interactions** (100 interactions recorded; examples):
  - **Major**: magnesium sulfate, mannitol
  - **Moderate**: amphotericin B (including lipid complex, liposomal and cholesteryl sulfate forms), other aminoglycosides (kanamycin, neomycin), proton pump inhibitors (omeprazole, esomeprazole, lansoprazole, pantoprazole, rabeprazole, dexlansoprazole), aspirin, mesalazine and related agents (balsalazide, olsalazine), exenatide

Please refer to the package insert for warnings and full contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The TxGNN score is high, but there are no clinical trials, and the literature is mostly epidemiology, susceptibility data and case reports. Aminoglycosides penetrate cells poorly and are not recommended for enteric fever, and the available clinical signal for amikacin in typhoid fever was weak. Effective, established alternatives exist for enteric fever.

**To proceed, the following is needed:**
- Health Canada package insert warnings, contraindications and approved indication text (currently a blocking gap for safety screening)
- Mechanism of action data from DrugBank
- Clinical evidence specific to amikacin in paratyphoid or enteric fever, including intracellular activity and comparison with standard therapy
- A nephrotoxicity, ototoxicity and neuromuscular monitoring plan, given the kidney, neuromuscular and vestibular signals

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Health Canada data (the Drug Product Database, DPD). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: amikacin sulfate prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f260ff2a-76a0-4672-9516-91c344b67890) |
| 2026-12-25 | Section 1 INDICATIONS of the English Canadian product monograph for AMIKACIN SULFATE INJECTION USP added as a quotation | Added a sourced section | [AMIKACIN SULFATE INJECTION USP — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085205.PDF) |
| 2026-12-25 | Section 1 INDICATIONS of the French Canadian product monograph for AMIKACIN SULFATE INJECTION USP added as a quotation | Added a sourced section | [AMIKACIN SULFATE INJECTION USP — product monograph (Health Canada)](https://pdf.hres.ca/dpd_pm/00085290.PDF) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

