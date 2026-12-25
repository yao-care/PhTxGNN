---
layout: default
title: Aztreonam
parent: Model Prediction Only (L5)
nav_order: 37
evidence_level: L5
indication_count: 10
monitor_inn: "Aztreonam"
predicted_indications: ["polyclonal hyperviscosity syndrome", "hyperamylasemia", "congenital analbuminemia", "Ureaplasma urethritis", "gonococcal urethritis", "blood group incompatibility", "premalignant hematological system disease", "epiglottitis", "monoclonal gammopathy", "xanthogranulomatous pyelonephritis"]
last_modified_at: 2026-11-20
description: "Aztreonam: predicted new indication polyclonal hyperviscosity syndrome (evidence level L5). In the Philippines: 1 PNF entry"
---

# Aztreonam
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

## Aztreonam: monobactam antibiotic (PBP3 inhibitor) → polyclonal hyperviscosity syndrome
{: .text-alpha }

## One-Sentence Summary

Aztreonam is a monobactam antibiotic that acts against gram-negative aerobic bacteria.
The TxGNN model predicts it may be effective for **polyclonal hyperviscosity syndrome**, but **no clinical trials** and **no publications** currently support this direction.
The prediction rests on model output alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | polyclonal hyperviscosity syndrome |
| TxGNN Prediction Score | 0.9973 |
| Evidence Level | L5 |
| Philippines Market Status | Listed in the Philippine National Formulary (PNF entries: 1) – FDA Philippines registration status is not included in this data |
| Number of PNF Entries | 1 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for aztreonam: "Aztreonam is a bactericidal agent that acts by inhibition of bacterial cell wall synthesis. Aztreonam has activity in the presence of some beta-lactamases, both penicillinases and cephalosporinases, of Gram-negative and Gram-positive bacteria." ([DailyMed: aztreonam prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d4500795-3b07-4a7d-b432-73cafbb3dbc6), label version 2024-06-03; accessed 2026-11-19.) Aztreonam is known as a monobactam antibiotic that inhibits bacterial cell wall synthesis by binding penicillin-binding protein 3 (PBP3), with activity against gram-negative aerobes.

Polyclonal hyperviscosity syndrome is a haematologic, protein-related disorder with no bacterial target. No plausible mechanistic link between aztreonam and this condition was identified. The high TxGNN score (0.9973) appears to be an artifact of the model's network-based scoring rather than a biologically grounded signal.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

<!-- review:begin ph-lt-20261225-aztreonam-1 -->

## Clinical Trials Registered in the Philippines

This table lists interventional clinical trials registered on ClinicalTrials.gov that name Aztreonam as a studied intervention and that have at least one trial site in the Philippines. It is not the same as the “Clinical Trial Evidence” section on this page: that section covers trials of the indications predicted by the model, with no country filter, while this table answers whether this drug has registered trials in the Philippines. Trial titles and site names are quoted from the registry entry and are not translated. A registered trial is not evidence that the drug works for that indication, and it does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial site in the Philippines | Period |
|------|------|------|------|------|------|------|
| [NCT01499277](https://clinicaltrials.gov/study/NCT01499277) | Evaluation of Ceftaroline Fosamil Versus Vancomycin Plus Aztreonam in the Treatment of Patients With Skin Infections | Phase 3 | Completed | 802 | Research Site | 2012-05 – 2015-01 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]Philippines AND AREA[StudyType]INTERVENTIONAL); 1 trial found, 1 shown, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end ph-lt-20261225-aztreonam-1 -->

## Philippines Market Information

<!-- review:begin ph-lic-20261106-aztreonam-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The local data lists one single-ingredient licence record, and its status is recorded as cancelled. The overall market status in the Philippines is reported as marketed; the two should be reconciled with the regulator before any decision." Removed: the number or status of PNF entries stated here did not match the PNF data (the Philippine National Formulary as of 2026-11-06). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261106-aztreonam-1 -->

<!-- licenses:begin -->

| PNF entry (active ingredient) | Routes in the PNF |
|------|------|
| Aztreonam | Injection |

Source: Philippine National Formulary (PNF) Essential Medicines List, 8th Edition (as of 2 November 2022). PNF entries are formulary listings, not FDA Philippines registrations; FDA Philippines registration status is not included in this data.

<!-- licenses:end -->

## Safety Considerations

Safety information is limited in the data compiled for this report. Package insert warnings and contraindications were not available, so please refer to the package insert.

**Drug Interactions**: 27 interactions were recorded. Those graded Moderate:
- Picosulfuric acid
- Dicoumarol
- Warfarin

Many other recorded interactions have no assigned severity level (for example vancomycin, amikacin, tacrolimus, amphotericin B, heparin, acetylsalicylic acid and metronidazole) and need review before any co-prescription.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
There are no clinical trials or publications for polyclonal hyperviscosity syndrome, and no plausible biological link between a gram-negative antibacterial and this disorder. The evidence level is L5 (model prediction only).

**To proceed, the following is needed:**
- Any direct preclinical or clinical evidence in this disease, together with a credible mechanistic hypothesis
- Package insert warnings and contraindications for the Philippines product
- Complete mechanism of action data

<!-- review:begin ph-lic-20261106-aztreonam-2 -->

> **Review correction (2026-11-24)**: Originally stated: "Package insert warnings and contraindications for the Philippines product / Clarification of the licence status (the single record is cancelled, while the market status is reported as marketed)" Removed: it said the PNF entries were cancelled, discontinued, or not current, which did not match the PNF data (the Philippine National Formulary as of 2026-11-06). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261106-aztreonam-2 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Philippine National Formulary (PNF) data. Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The local data lists one single-ingredient licence record, and its status is recorded as cancelled. The overall market status in the Philipp" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-24 | Removed: "Clarification of the licence status (the single record is cancelled, while the market status is reported as marketed)" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: aztreonam prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d4500795-3b07-4a7d-b432-73cafbb3dbc6) |
| 2026-12-25 | Registered trials in the Philippines: 1 (selected from ClinicalTrials.gov by the country of the trial site) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

