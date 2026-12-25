---
layout: default
title: Topiramate
parent: Model Prediction Only (L5)
nav_order: 341
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-20
monitor_inn: "Topiramate"
predicted_indications: ["trigeminal nerve neoplasm"]
description: "Topiramate: predicted new indication Trigeminal nerve neoplasm (evidence level L5). In the Philippines: 1 PNF entry"
---

# Topiramate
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

## Topiramate: Trigeminal nerve neoplasm
{: .text-alpha }

## One-Sentence Summary

Topiramate is an antiseizure medicine originally used for epilepsy (generalized tonic-clonic seizures, partial epilepsy and Lennox-Gastaut syndrome).
The TxGNN model predicts it may be effective for **trigeminal nerve neoplasm** with a very high score, but there are currently **0 clinical trials** and **0 publications** supporting this specific prediction. The prediction rests on model output alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Trigeminal nerve neoplasm |
| TxGNN Prediction Score | 0.9970 |
| Evidence Level | L5 |
| Philippines Market Status | Listed in the Philippine National Formulary (PNF entries: 1) – FDA Philippines registration status is not included in this data |
| Number of PNF Entries | 1 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for topiramate: "The precise mechanisms by which topiramate exerts its anticonvulsant and preventive migraine effects are unknown; however, preclinical studies have revealed four properties that may contribute to topiramate's efficacy for epilepsy and the preventive treatment of migraine." ([DailyMed: Trokendi Xr (topiramate) prescribing information, Supernus Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2dc7957e-a3e5-46bb-aa66-f3250f872f5e), label version 2026-10-05; accessed 2026-11-19.) From the broader literature, topiramate is a broad-spectrum antiseizure drug acting on voltage-gated sodium channels, GABA-A receptors, AMPA/kainate glutamate receptors, and weakly on carbonic anhydrase. Its efficacy in epilepsy is well established.

There is no known biological link between these actions and the growth of tumors of the trigeminal nerve. The score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases (such as trigeminal neuralgia) and neurological indications in general, not biological evidence. No mechanistic rationale for this indication can be established from the available data. The score is high, but it should be read as a model signal only.

### Other Predicted Indications (for context)

Several other high-scoring predictions are reflex or rare seizure types, which are much closer to topiramate's original use. None has a registered clinical trial.

| Predicted Indication | Score | Evidence Level | Evidence Summary |
|------|------|------|------|

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available for trigeminal nerve neoplasm.

---

<!-- review:begin ph-lt-20261225-topiramate-1 -->

## Clinical Trials Registered in the Philippines

This table lists interventional clinical trials registered on ClinicalTrials.gov that name Topiramate as a studied intervention and that have at least one trial site in the Philippines. It is not the same as the “Clinical Trial Evidence” section on this page: that section covers trials of the indications predicted by the model, with no country filter, while this table answers whether this drug has registered trials in the Philippines. Trial titles and site names are quoted from the registry entry and are not translated. A registered trial is not evidence that the drug works for that indication, and it does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial site in the Philippines | Period |
|------|------|------|------|------|------|------|
| [NCT02201251](https://clinicaltrials.gov/study/NCT02201251) | A Study to Investigate the Safety of the Drugs Topiramate and Levetiracetam in Treating Children Recently Diagnosed With Epilepsy | Phase 3 | Completed | 63 | Cebu · Manila | 2014-10-06 – 2020-04-30 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]Philippines AND AREA[StudyType]INTERVENTIONAL); 1 trial found, 1 shown, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end ph-lt-20261225-topiramate-1 -->

## Philippines Market Information

<!-- licenses:begin -->

| PNF entry (active ingredient) | Routes in the PNF |
|------|------|
| Topiramate | Oral |

Source: Philippine National Formulary (PNF) Essential Medicines List, 8th Edition (as of 2 November 2022). PNF entries are formulary listings, not FDA Philippines registrations; FDA Philippines registration status is not included in this data.

<!-- licenses:end -->

---

## Safety Considerations

- **Drug Interactions**: The interaction query returned 100 records. Those listed include:
  - **Major**: metformin, and anticholinergic agents (hyoscyamine, atropine, scopolamine, glycopyrronium, clidinium, dicyclomine, mepenzolate, methscopolamine, propantheline, trospium)
  - **Moderate**: pioglitazone, glyburide, morphine, dronabinol, nabilone, phentermine, metoclopramide, phenylbutyric acid, glycerol phenylbutyrate
- **Conditions flagged in the knowledge graph as contraindication-related** (from graph relationships, not label text): anxiety disorder, neurotic disorder, dysthymic disorder, kidney disease, liver disease, gallbladder disease, diarrheal disease, ocular hypertension, nephrolithiasis (including the SLC26A1-related form), pyoureter, acute urate nephropathy, acidosis disorder, metabolic acidosis, amnestic disorder, retrograde amnesia.
- **Literature safety signals** (from reports retrieved for related indications): psychotic and manic exacerbation (case reports), cognitive impairment, complications during pregnancy, and adverse reactions in children.

The package insert warnings and contraindications from the Philippines regulator were not available, so please refer to the package insert for authoritative safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The TxGNN score for trigeminal nerve neoplasm is very high (0.9970), but there are no clinical trials, no literature, and no plausible mechanistic link to tumor growth. The evidence is model prediction only (L5).

<!-- review:begin ph-lic-20261106-topiramate-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The evidence is model prediction only (L5). In addition, topiramate is currently marketed in this country, with 1 valid license out of 1." Removed: the number or status of PNF entries stated here did not match the PNF data (the Philippine National Formulary as of 2026-11-06). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261106-topiramate-1 -->

**To proceed, the following is needed:**
- Mechanism of action data and a biological rationale linking topiramate to trigeminal nerve tumours
- Preclinical or case-level evidence for this indication
- Package insert warnings and contraindications from the Philippines regulator, which are required before safety screening

<!-- review:begin ph-lic-20261106-topiramate-2 -->

> **Review correction (2026-11-24)**: Originally stated: "Package insert warnings and contraindications from the Philippines regulator, which are required before safety screening / Clarification of the cancelled registration status and the available dosage forms and routes" Removed: it said the PNF entries were cancelled, discontinued, or not current, which did not match the PNF data (the Philippine National Formulary as of 2026-11-06). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261106-topiramate-2 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Philippine National Formulary (PNF) data. Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "In addition, topiramate is currently marketed in this country, with 1 valid license out of 1" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-24 | Removed: "Clarification of the cancelled registration status and the available dosage forms and routes" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Trokendi Xr (topiramate) prescribing information, Supernus Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2dc7957e-a3e5-46bb-aa66-f3250f872f5e) |
| 2026-12-25 | Registered trials in the Philippines: 1 (selected from ClinicalTrials.gov by the country of the trial site) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

