---
layout: default
title: Mupirocin
parent: Model Prediction Only (L5)
nav_order: 243
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-20
description: "Mupirocin: predicted new indication Pleural empyema (evidence level L5). Approved use: Impetigo, bullous impetigo"
monitor_inn: "Mupirocin"
predicted_indications: ["pleural empyema (disease)", "punctate epithelial keratoconjunctivitis"]
---

# Mupirocin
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

## Mupirocin: From Impetigo to Pleural Empyema
{: .text-alpha }

## One-Sentence Summary

Mupirocin is a topical antibiotic originally used to treat impetigo and bullous impetigo.
The TxGNN model predicts it may be effective for **pleural empyema**, but **no clinical trials and no publications** currently support this direction, so the prediction rests on the model score alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Impetigo, bullous impetigo |
| Predicted New Indication | Pleural empyema |
| TxGNN Prediction Score | 0.9949 |
| Evidence Level | L5 |
| Philippines Market Status | Listed in the Philippine National Formulary (PNF entries: 1) – FDA Philippines registration status is not included in this data |
| Number of PNF Entries | 1 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for mupirocin: "Mupirocin is an RNA synthetase inhibitor antibacterial. […] Mupirocin inhibits bacterial protein synthesis by reversibly and specifically binding to bacterial isoleucyl-transfer RNA (tRNA) synthetase. Mupirocin is bactericidal at concentrations achieved by topical administration." ([DailyMed: Pirnuo (mupirocin) prescribing information, Glenmark Pharmaceuticals Inc., USA](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=89c43f7b-1a88-45bf-a356-07518d4e7870), label version 2020-03-20; accessed 2026-11-19.) Based on general pharmacological knowledge, mupirocin is a topical antibiotic that inhibits bacterial isoleucyl-tRNA synthetase. It is mainly active against Gram-positive organisms such as *Staphylococcus aureus*, including MRSA. Its efficacy in impetigo, a skin infection commonly caused by these organisms, is established.

Pleural empyema is often caused by similar Gram-positive bacteria, so a pathogen-level link is plausible. However, this link is speculative. Mupirocin is formulated for topical use and is not suitable for systemic or intrapleural delivery. There is no established pharmacokinetic route for it to reach the pleural space. The prediction is supported only by the model score.

A second predicted indication, punctate epithelial keratoconjunctivitis (score 0.9910), is also at Evidence Level L5 with a Hold recommendation. This condition is often viral (adenovirus), which an antibacterial mechanism would not be expected to address. Mupirocin is also not formulated for ophthalmic use, so ocular tolerability is unknown.

---

<!-- review:begin ph-lt-20261225-mupirocin-1 -->

## Clinical Trials Registered in the Philippines

This table lists interventional clinical trials registered on ClinicalTrials.gov that name Mupirocin as a studied intervention and that have at least one trial site in the Philippines. It is not the same as the “Clinical Trial Evidence” section on this page: that section covers trials of the indications predicted by the model, with no country filter, while this table answers whether this drug has registered trials in the Philippines. Trial titles and site names are quoted from the registry entry and are not translated. A registered trial is not evidence that the drug works for that indication, and it does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial site in the Philippines | Period |
|------|------|------|------|------|------|------|
| [NCT01943136](https://clinicaltrials.gov/study/NCT01943136) | The Efficacy and Safety of Topical Papaya (Carica Papaya) Leaf Extract 1% Ointment Versus Mupirocin 2% Ointment in the Treatment of Limited Impetigo:… | Phase 1 | Unknown | 128 | St. Luke's Medical Center | 2013-08 |
| [NCT07064161](https://clinicaltrials.gov/study/NCT07064161) | Efficacy of Hydrocolloid Dressing vs. Topical Antibiotic on Wound Healing of Post-Punch Biopsy Wounds | N/A | Completed | 60 | University of Santo Tomas Hospital | 2024-01-29 – 2024-10-07 |
| [NCT06046937](https://clinicaltrials.gov/study/NCT06046937) | Monolaurin Ointment Versus Mupirocin Ointment | Early Phase 1 | Completed | 40 | V. Luna Medical Center | 2023-06-01 – 2023-07-15 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]Philippines AND AREA[StudyType]INTERVENTIONAL); 3 trials found, 3 shown, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end ph-lt-20261225-mupirocin-1 -->

## Philippines Market Information

<!-- licenses:begin -->

| PNF entry (active ingredient) | Routes in the PNF |
|------|------|
| Mupirocin | Cream, Ointment |

Source: Philippine National Formulary (PNF) Essential Medicines List, 8th Edition (as of 2 November 2022). PNF entries are formulary listings, not FDA Philippines registrations; FDA Philippines registration status is not included in this data.

<!-- licenses:end -->

---

## Safety Considerations

- **Disease-level contraindication signal (knowledge graph, not label text)**: dermatitis

- **Drug Interactions**: The interaction screen returned 100 potentially interacting drugs, but none has a severity grade (all are "Unknown"). Examples include calcitriol, clotrimazole, morphine, metformin, pantoprazole, omeprazole, vancomycin, triamcinolone, prednisone, simvastatin, and rosuvastatin. These entries should be reviewed and graded before any clinical use.

Please refer to the package insert for warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a high TxGNN score, with no clinical trials or literature. Mupirocin's topical formulation has no established route for pleural delivery.

<!-- review:begin ph-lic-20261031-mupirocin-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Mupirocin's topical formulation has no established route for pleural delivery. In addition, the only Philippines registration is cancelled." Removed: it said the PNF entries were cancelled, discontinued, or not current, which did not match the PNF data (the Philippine National Formulary as of 2026-10-31). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261031-mupirocin-1 -->

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the DOH-FDA Philippines
- Detailed mechanism of action data
- Preclinical or clinical evidence for pleural empyema, including pleural penetration data and a feasible route of administration
- Grading of the drug interactions (currently all "Unknown")

<!-- review:begin ph-lic-20261031-mupirocin-2 -->

> **Review correction (2026-11-24)**: Originally stated: "Grading of the drug interactions (currently all "Unknown") / Clarification of the regulatory status, since the only registration is cancelled" Removed: it said the PNF entries were cancelled, discontinued, or not current, which did not match the PNF data (the Philippine National Formulary as of 2026-10-31). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261031-mupirocin-2 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Philippine National Formulary (PNF) data. Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "In addition, the only Philippines registration is cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-24 | Removed: "Clarification of the regulatory status, since the only registration is cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Pirnuo (mupirocin) prescribing information, Glenmark Pharmaceuticals Inc., USA](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=89c43f7b-1a88-45bf-a356-07518d4e7870) |
| 2026-12-25 | Registered trials in the Philippines: 3 (selected from ClinicalTrials.gov by the country of the trial site) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

