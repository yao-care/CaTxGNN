---
layout: default
title: Hydromorphone Hydrochloride
parent: Model Prediction Only (L5)
nav_order: 536
evidence_level: L5
indication_count: 6
drugbank_id: DB00327
monitor_inn: "Hydromorphone"
predicted_indications: ["pharyngitis", "allergic urticaria", "nasal cavity disease", "acute laryngopharyngitis", "headache disorder", "trigeminal autonomic cephalalgia"]
last_modified_at: 2026-12-22
description: "Hydromorphone Hydrochloride: predicted new indication Pharyngitis (evidence level L5). In Canada: at least 20 DINs"
---

# Hydromorphone Hydrochloride
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **6** 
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

## Hydromorphone Hydrochloride: Pharyngitis
{: .text-alpha }

## One-Sentence Summary

Hydromorphone hydrochloride is an opioid analgesic marketed in Canada in injectable, tablet and controlled-release capsule forms. The TxGNN model predicts it for **pharyngitis**, with a score of 0.9981. The data compiled for this report contain **3 clinical trials** (all in post-tonsillectomy pain, not pharyngitis) and **no publications** on this disease, so the evidence is limited to model prediction.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Pharyngitis |
| TxGNN Prediction Score | 0.9981 |
| Evidence Level | L5 |
| Canada Market Status | Marketed (marketed DINs on record: at least 19; dormant: 1) |
| Number of DINs | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for hydromorphone hydrochloride: "Hydromorphone is a full opioid agonist and is relatively selective for the mu-opioid receptor, although it can bind to other opioid receptors at higher doses. The principal therapeutic action of hydromorphone is analgesia." ([DailyMed: Dilaudid (hydromorphone hydrochloride) prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9eebd88a-5632-460f-b7b6-26c8a180540d), label version 2026-07-15; accessed 2026-12-21.) Hydromorphone is known as a mu-opioid receptor agonist, and through central analgesia it could relieve throat pain.

That would treat only the symptom. It would not address the infectious or inflammatory cause of pharyngitis. The trials found involved pain after tonsillectomy, a surgical pain model, and not pharyngitis itself. The link between the drug and this disease therefore remains speculative.

Opioids also carry risks of respiratory depression and sedation, which matter in upper airway conditions.

## Clinical Trial Evidence

None of these trials studied pharyngitis. They are contextual evidence on opioid analgesia after throat surgery.

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT04230681](https://clinicaltrials.gov/study/NCT04230681) | Early Phase 1 | Completed | 189 | Hydromorphone vs fentanyl for pain control in children after tonsillectomy or adenotonsillectomy; the condition studied is perioperative pain |
| [NCT05244226](https://clinicaltrials.gov/study/NCT05244226) | Phase 2 | Completed | 66 | Short-acting opioids (fentanyl/hydromorphone) vs methadone for pediatric post-tonsillectomy pain; hydromorphone is not the studied intervention |
| [NCT06576830](https://clinicaltrials.gov/study/NCT06576830) | Phase 4 | Recruiting | 440 | Single-dose intraoperative methadone vs short-acting opioids in pediatric tonsillectomy; not a hydromorphone study |

## Canada Market Information

Hydromorphone has at least 20 listed licences, and the list may be partial. Product names include the following:

<!-- licenses:begin -->

| DIN | Product Name | Active Ingredients (DPD) | Status |
|------|------|------|------|
| 00125083 | DILAUDID | HYDROMORPHONE HYDROCHLORIDE | Marketed |
| 00705438 | DILAUDID | HYDROMORPHONE HYDROCHLORIDE | Marketed |
| 00786543 | DILAUDID | HYDROMORPHONE HYDROCHLORIDE | Marketed |
| 00885401 | PMS-HYDROMORPHONE TAB 4MG | HYDROMORPHONE HYDROCHLORIDE | Marketed |
| 00885436 | PMS-HYDROMORPHONE TAB 2MG | HYDROMORPHONE HYDROCHLORIDE | Marketed |
| 02125331 | HYDROMORPH CONTIN-CONTROLLED RELEASE CAP - 6MG | HYDROMORPHONE HYDROCHLORIDE | Marketed |
| 02125366 | HYDROMORPH CONTIN-CONTROLLED RELEASE CAP - 12MG | HYDROMORPHONE HYDROCHLORIDE | Marketed |
| 02125382 | HYDROMORPH CONTIN-CONTROLLED RELEASE CAP - 24MG | HYDROMORPHONE HYDROCHLORIDE | Marketed |
| 02145901 | HYDROMORPHONE HYDROCHLORIDE INJECTION USP | HYDROMORPHONE HYDROCHLORIDE | Marketed |
| 02146126 | HYDROMORPHONE HP 50 | HYDROMORPHONE HYDROCHLORIDE | Marketed |
| 02359502 | HYDROMORPH CONTIN | HYDROMORPHONE HYDROCHLORIDE | Marketed |
| 02359510 | HYDROMORPH CONTIN | HYDROMORPHONE HYDROCHLORIDE | Marketed |
| 02364115 | APO-HYDROMORPHONE | HYDROMORPHONE HYDROCHLORIDE | Marketed |
| 02364123 | APO-HYDROMORPHONE | HYDROMORPHONE HYDROCHLORIDE | Marketed |
| 02468468 | HYDROMORPHONE HYDROCHLORIDE INJECTION HP FORTE | HYDROMORPHONE HYDROCHLORIDE | Marketed |
| 02469413 | HYDROMORPHONE HYDROCHLORIDE INJECTION HP 50 | HYDROMORPHONE HYDROCHLORIDE | Marketed |
| 02485532 | HYDROMORPHONE HYDROCHLORIDE INJECTION USP | HYDROMORPHONE HYDROCHLORIDE | Marketed |
| 02485540 | HYDROMORPHONE HYDROCHLORIDE INJECTION USP | HYDROMORPHONE HYDROCHLORIDE | Marketed |
| 02491699 | HYDROMORPHONE HYDROCHLORIDE INJECTION, USP | HYDROMORPHONE HYDROCHLORIDE | Marketed |
| 02529645 | HYDROMORPHONE HYDROCHLORIDE INJECTION USP | HYDROMORPHONE HYDROCHLORIDE | Dormant |

Source: Health Canada Drug Product Database (DPD); product names, active ingredients and status as recorded in the DPD, sorted by status and then by DIN.

The data contain only part of the DINs for this ingredient; the list may be incomplete.

<!-- licenses:end -->

## Safety Considerations

Please refer to the package insert for safety information. The package insert warnings and contraindications have not yet been obtained, and no drug-interaction records were found.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
No study directly addresses hydromorphone in pharyngitis, so the prediction rests on the model score alone. Any benefit would be symptomatic analgesia, with opioid risks that are significant in upper airway conditions.

**To proceed, the following is needed:**
- Health Canada package insert warnings and contraindications (a blocking gap for safety screening)
- Mechanism-of-action data
- Studies of hydromorphone in pharyngitis itself, and not post-surgical pain
- Comparison with established non-opioid analgesics for sore throat

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism-of-action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Dilaudid (hydromorphone hydrochloride) prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9eebd88a-5632-460f-b7b6-26c8a180540d) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

