---
layout: default
title: Mebendazole
parent: Model Prediction Only (L5)
nav_order: 216
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-20
monitor_inn: "Mebendazole"
predicted_indications: ["acne (disease)"]
description: "Mebendazole: predicted new indication Acne (disease) (evidence level L5). In the Philippines: 1 PNF entry"
---

# Mebendazole
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **1** 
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

## Mebendazole: Acne (disease)
{: .text-alpha }

## One-Sentence Summary

Mebendazole is an anthelmintic originally used to treat intestinal worm infections (enterobiasis, ascariasis and trichuriasis).
The TxGNN model predicts it may be effective for **acne**, but there are currently **0 clinical trials** and only **1 publication** (an unrelated case report) behind this prediction, so it rests on the model score alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Acne (disease) |
| TxGNN Prediction Score | 0.9920 |
| Evidence Level | L5 |
| Philippines Market Status | Listed in the Philippine National Formulary (PNF entries: 1) – FDA Philippines registration status is not included in this data |
| Number of PNF Entries | 1 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for mebendazole: "Mebendazole, a benzimidazole, is an anthelmintic. […] Mebendazole interferes with cellular tubulin formation in the helminth and causes ultrastructural degenerative changes in its intestine. As a result, its glucose uptake and the digestive and reproductive functions are disrupted, leading to immobilization, inhibition of egg production and death of the helminth." ([DailyMed: Vermox (mebendazole) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a720c424-517a-461b-8e13-6c37caf8aa3f), label version 2021-10-05; accessed 2026-11-19.) Mebendazole is generally known as an anthelmintic that binds tubulin and disrupts microtubule polymerization in parasites. This general knowledge is not part of the compiled data.

No established link was found between this mechanism and acne pathophysiology, such as sebum production, *C. acnes* colonization, or follicular inflammation. The original indications (intestinal worm infections) and acne are also unrelated diseases.

The very high score (0.992) is therefore treated as a computational prediction only. The biological rationale remains unsupported.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [7072899](https://pubmed.ncbi.nlm.nih.gov/7072899/) | 1982 | Case report | The American Journal of Tropical Medicine and Hygiene | Report of human proliferative sparganosis in Venezuela. The patient had acne-like skin lesions as a symptom of a parasitic infection. It does not test mebendazole for acne and offers no support for the prediction. |

<!-- review:begin ph-lt-20261225-mebendazole-1 -->

## Clinical Trials Registered in the Philippines

This table lists interventional clinical trials registered on ClinicalTrials.gov that name Mebendazole as a studied intervention and that have at least one trial site in the Philippines. It is not the same as the “Clinical Trial Evidence” section on this page: that section covers trials of the indications predicted by the model, with no country filter, while this table answers whether this drug has registered trials in the Philippines. Trial titles and site names are quoted from the registry entry and are not translated. A registered trial is not evidence that the drug works for that indication, and it does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial site in the Philippines | Period |
|------|------|------|------|------|------|------|
| [NCT06800248](https://clinicaltrials.gov/study/NCT06800248) | Efficacy and Safety of Emodepside in Participants With Soil-transmitted Helminth Infections | Phase 3 | Not Yet Recruiting | 315 | Siargao Island Medical Center | 2026-11-06 – 2027-10 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]Philippines AND AREA[StudyType]INTERVENTIONAL); 1 trial found, 1 shown, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end ph-lt-20261225-mebendazole-1 -->

## Philippines Market Information

<!-- licenses:begin -->

| PNF entry (active ingredient) | Routes in the PNF |
|------|------|
| Mebendazole | Oral |

Source: Philippine National Formulary (PNF) Essential Medicines List, 8th Edition (as of 2 November 2022). PNF entries are formulary listings, not FDA Philippines registrations; FDA Philippines registration status is not included in this data.

<!-- licenses:end -->

## Safety Considerations

- **Contraindications (from the knowledge graph, not label text)**: liver disease, gallbladder disease.
- **Drug Interactions**: 10 interactions were identified.
  - Moderate (9): metronidazole, iodide I-131, iodide I-123, phenobarbital, carbamazepine, ritonavir, fosphenytoin, phenytoin, primidone.
  - Minor (1): cimetidine.

Please refer to the package insert for further safety information, such as warnings.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by a model score (evidence level L5). There are no clinical trials, the only publication is an unrelated case report, and no mechanistic link to acne is established.

<!-- review:begin ph-lic-20261106-mebendazole-1 -->

> **Review correction (2026-11-24)**: Originally stated: "There are no clinical trials, the only publication is an unrelated case report, and no mechanistic link to acne is established. The drug is marketed in this country, with 1 of 1 licenses currently valid." Removed: the number or status of PNF entries stated here did not match the PNF data (the Philippine National Formulary as of 2026-11-06). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261106-mebendazole-1 -->

**To proceed, the following is needed:**
- Mechanism of action data and a plausible biological link to acne
- Preclinical or clinical studies of mebendazole in acne
- Package insert warnings and contraindications from the Philippines FDA
- Review of the liver and gallbladder disease contraindications and the drug interactions listed above

<!-- review:begin ph-lic-20261106-mebendazole-2 -->

> **Review correction (2026-11-24)**: Originally stated: "Package insert warnings and contraindications from the Philippines FDA / Clarification of the cancelled registration status and the availability of a suitable formulation (including any topical route)" Removed: it said the PNF entries were cancelled, discontinued, or not current, which did not match the PNF data (the Philippine National Formulary as of 2026-11-06). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261106-mebendazole-2 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Philippine National Formulary (PNF) data. Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The drug is marketed in this country, with 1 of 1 licenses currently valid" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-24 | Removed: "Clarification of the cancelled registration status and the availability of a suitable formulation (including any topical route)" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Vermox (mebendazole) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a720c424-517a-461b-8e13-6c37caf8aa3f) |
| 2026-12-25 | Registered trials in the Philippines: 1 (selected from ClinicalTrials.gov by the country of the trial site) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

