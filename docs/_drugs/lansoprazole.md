---
layout: default
title: Lansoprazole
parent: Model Prediction Only (L5)
nav_order: 199
evidence_level: L5
indication_count: 1
monitor_inn: "Lansoprazole"
predicted_indications: ["duodenal obstruction"]
last_modified_at: 2026-11-20
description: "Lansoprazole: predicted new indication duodenal obstruction (evidence level L5). In the Philippines: 1 PNF entry"
---

# Lansoprazole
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

## Lansoprazole: proton pump inhibitor → duodenal obstruction
{: .text-alpha }

## One-Sentence Summary

Lansoprazole is a proton pump inhibitor used to reduce stomach acid. The TxGNN model predicts it may be relevant for **duodenal obstruction**, but **no clinical trials and no publications** were found in the data compiled for this report, so the prediction rests on the model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | duodenal obstruction |
| TxGNN Prediction Score | 0.9968 |
| Evidence Level | L5 |
| Philippines Market Status | Listed in the Philippine National Formulary (PNF entries: 1) – FDA Philippines registration status is not included in this data |
| Number of PNF Entries | 1 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for lansoprazole: "Lansoprazole belongs to a class of antisecretory compounds, the substituted benzimidazoles, that suppress gastric acid secretion by specific inhibition of the (H +, K + )-ATPase enzyme system at the secretory surface of the gastric parietal cell. Because this enzyme system is regarded as the acid (proton) pump within the parietal cell, lansoprazole has been characterized as a gastric acid-pump inhibitor, in that it blocks the final step of acid production." ([DailyMed: Prevacid (lansoprazole) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=71ba78cb-7e46-43eb-9425-fa130f537f84), label version 2025-07-08; accessed 2026-11-19.) Lansoprazole belongs to the proton pump inhibitor class, which suppresses gastric acid secretion.

Duodenal obstruction is a mechanical or structural problem, for example from a tumour, stenosis or annular pancreas. Acid suppression does not treat the blockage itself. A possible indirect link is that ulcer disease of the duodenum can cause narrowing through scarring and swelling, so acid suppression might help with ulcer-related inflammatory narrowing or serve as supportive therapy. This is speculative.

The high score (0.9968) most likely reflects the model's closeness between duodenal obstruction and duodenal ulcer-related conditions, not a demonstrated therapeutic effect.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

<!-- review:begin ph-lt-20261225-lansoprazole-1 -->

## Clinical Trials Registered in the Philippines

This table lists interventional clinical trials registered on ClinicalTrials.gov that name Lansoprazole as a studied intervention and that have at least one trial site in the Philippines. It is not the same as the “Clinical Trial Evidence” section on this page: that section covers trials of the indications predicted by the model, with no country filter, while this table answers whether this drug has registered trials in the Philippines. Trial titles and site names are quoted from the registry entry and are not translated. A registered trial is not evidence that the drug works for that indication, and it does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial site in the Philippines | Period |
|------|------|------|------|------|------|------|
| [NCT03050359](https://clinicaltrials.gov/study/NCT03050359) | Comparison of TAK-438 (Vonoprazan) to Lansoprazole in the Treatment of Duodenal Ulcer Participants With or Without Helicobacter Pylori Infection | Phase 3 | Completed | 533 | Cebu Doctors University Hospital · St. Luke's Medical Center Global City · De La Salle University Medical Center and 3 more | 2017-04-05 – 2019-07-19 |
| [NCT03050307](https://clinicaltrials.gov/study/NCT03050307) | Comparison of TAK-438 (Vonoprazan) to Lansoprazole in the Treatment of Gastric Ulcer Participants With or Without Helicobacter Pylori Infection | Phase 3 | Completed | 234 | Cebu Doctors University Hospital · St. Luke's Medical Center Global City · De La Salle University Medical Center and 3 more | 2017-04-17 – 2020-05-26 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]Philippines AND AREA[StudyType]INTERVENTIONAL); 2 trials found, 2 shown, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end ph-lt-20261225-lansoprazole-1 -->

## Philippines Market Information

<!-- licenses:begin -->

| PNF entry (active ingredient) | Routes in the PNF |
|------|------|
| Lansoprazole | Oral |

Source: Philippine National Formulary (PNF) Essential Medicines List, 8th Edition (as of 2 November 2022). PNF entries are formulary listings, not FDA Philippines registrations; FDA Philippines registration status is not included in this data.

<!-- licenses:end -->

## Safety Considerations

- **Drug Interactions**: 100 interactions were found in the data compiled for this report. Examples:
  - **Major**: acalabrutinib, atazanavir
  - **Moderate**: amphotericin B, amikacin, ampicillin, amphetamine, apalutamide, aprepitant, atorvastatin, bosutinib, brigatinib, bromocriptine, fenofibrate, hydrochlorothiazide
  - **Minor**: acetylsalicylic acid, axitinib, brivaracetam, cyanocobalamin

Package insert warnings and contraindications were not available. Please refer to the package insert for further safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no supporting clinical trials or publications, and duodenal obstruction is a mechanical condition that acid suppression is not expected to treat directly. The high score alone is not enough to justify moving forward.

**To proceed, the following is needed:**
- Clinical or observational studies that directly examine lansoprazole in duodenal obstruction
- Mechanism of action data and a clear rationale for any effect beyond ulcer-related narrowing
- Package insert warnings and contraindications from the Philippine regulator
- Review of the major drug interactions (acalabrutinib, atazanavir) before any use in new populations

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Philippine National Formulary (PNF) data. Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Prevacid (lansoprazole) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=71ba78cb-7e46-43eb-9425-fa130f537f84) |
| 2026-12-25 | Registered trials in the Philippines: 2 (selected from ClinicalTrials.gov by the country of the trial site) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

