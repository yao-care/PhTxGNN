---
layout: default
title: Rosuvastatin
parent: Model Prediction Only (L5)
nav_order: 303
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-20
monitor_inn: "Rosuvastatin"
predicted_indications: ["cholesterol-ester transfer protein deficiency", "brain stem infarction", "HIV infectious disease", "hypoalphalipoproteinemia", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "ABri amyloidosis"]
description: "Rosuvastatin: predicted new indication Cholesterol-ester transfer protein deficiency (evidence level L5). In the Philippines: 1 PNF entry"
---

# Rosuvastatin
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

## Rosuvastatin: Cholesterol-ester transfer protein deficiency
{: .text-alpha }

## One-Sentence Summary

Rosuvastatin is a statin that was originally used for lipid disorders such as hypertriglyceridemia, familial hypercholesterolemia and hyperlipoproteinemia, and for atherosclerosis and stroke-related conditions.
The TxGNN model predicts it may be effective for **cholesterol-ester transfer protein (CETP) deficiency**, but this is a model prediction only, with **0 clinical trials** and **0 publications** found to support it.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Cholesterol-ester transfer protein deficiency |
| TxGNN Prediction Score | 0.9954 |
| Evidence Level | L5 |
| Philippines Market Status | Listed in the Philippine National Formulary (PNF entries: 1) – FDA Philippines registration status is not included in this data |
| Number of PNF Entries | 1 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for rosuvastatin: "CRESTOR is an inhibitor of HMG‑CoA reductase, the rate-limiting enzyme that converts 3‑hydroxy‑3‑methylglutaryl coenzyme A to mevalonate, a precursor of cholesterol." ([DailyMed: Crestor (rosuvastatin) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=325a5d0e-9a72-4015-9fcd-1655fb504cee), label version 2026-09-23; accessed 2026-11-19.) Rosuvastatin is a statin (an HMG-CoA reductase inhibitor). Its efficacy in lowering LDL cholesterol in lipid disorders is well established, and it may be mechanistically applicable to CETP deficiency.

CETP deficiency raises HDL cholesterol and lowers LDL cholesterol. Statin-driven LDL lowering is therefore biologically plausible, but no retrieved trial or publication tests it. It is also not a clear unmet need for statin therapy, because LDL cholesterol is already low in this condition. The high TxGNN score is best read as a network-based signal that needs experimental confirmation.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available.

---

<!-- review:begin ph-lt-20261225-rosuvastatin-1 -->

## Clinical Trials Registered in the Philippines

This table lists interventional clinical trials registered on ClinicalTrials.gov that name Rosuvastatin as a studied intervention and that have at least one trial site in the Philippines. It is not the same as the “Clinical Trial Evidence” section on this page: that section covers trials of the indications predicted by the model, with no country filter, while this table answers whether this drug has registered trials in the Philippines. Trial titles and site names are quoted from the registry entry and are not translated. A registered trial is not evidence that the drug works for that indication, and it does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial site in the Philippines | Period |
|------|------|------|------|------|------|------|
| [NCT04504851](https://clinicaltrials.gov/study/NCT04504851) | Rosuvastatin Evaluation as a Tuberculosis Treatment Adjunct | Phase 2 | Unknown | 154 | Tropical Disease Foundation · De La Salle Health Sciences Institute · Lung Center Philippines | 2020-08-12 – 2021-03-31 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]Philippines AND AREA[StudyType]INTERVENTIONAL); 1 trial found, 1 shown, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end ph-lt-20261225-rosuvastatin-1 -->

## Philippines Market Information

<!-- licenses:begin -->

| PNF entry (active ingredient) | Routes in the PNF |
|------|------|
| Rosuvastatin (as calcium salt) | Oral |

Source: Philippine National Formulary (PNF) Essential Medicines List, 8th Edition (as of 2 November 2022). PNF entries are formulary listings, not FDA Philippines registrations; FDA Philippines registration status is not included in this data.

<!-- licenses:end -->

---

## Safety Considerations

- **Contraindications (TxGNN model (deep learning) associations that may reflect similarities the model learned between related diseases, not biological evidence or label text)**: liver disease, gallbladder disease, hypothyroidism, myxedema, congenital hypothyroidism, myopathy, muscular disease, skeletal muscle disease, familial periodic paralysis, substance abuse/dependence, rhabdomyolysis, nodular fasciitis, injury, proteinuria.
- **Drug Interactions**: 100 interactions are recorded. Examples from the first 20 entries:
  - **Major**: fenofibrate, atazanavir.
  - **Moderate**: atorvastatin, ezetimibe, bempedoic acid, amiodarone, paclitaxel, zidovudine, alpelisib, apalutamide, ethanol and others.
  - **Minor**: levonorgestrel, norethisterone, desogestrel.

For label-based warnings, please refer to the package insert.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on the model score alone, with no trials or publications, and the mechanistic case is weak because CETP deficiency already involves low LDL-C.

<!-- review:begin ph-lic-20261106-rosuvastatin-2 -->

> **Review correction (2026-11-24)**: Originally stated: "The prediction rests on the model score alone, with no trials or publications, and the mechanistic case is weak because CETP deficiency already involves low LDL-C. The Philippine registration is also cancelled, so there is currently no marketed product to repurpose locally." Removed: it said the PNF entries were cancelled, discontinued, or not current, which did not match the PNF data (the Philippine National Formulary as of 2026-11-06). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261106-rosuvastatin-2 -->

**To proceed, the following is needed:**
- Any clinical or genetic-epidemiology evidence that statin therapy provides benefit in CETP deficiency.
- Detailed mechanism of action data.
- Package insert warnings and contraindications from DOH-FDA Philippines.
- A review of the 100 recorded drug interactions, especially the major ones (fenofibrate, atazanavir).

<!-- review:begin ph-lic-20261031-rosuvastatin-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Package insert warnings and contraindications from DOH-FDA Philippines. / Confirmation of whether any valid rosuvastatin registration exists in the Philippines, given that the only record is cancelled." Removed: it said the PNF entries were cancelled, discontinued, or not current, which did not match the PNF data (the Philippine National Formulary as of 2026-10-31). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261031-rosuvastatin-1 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Philippine National Formulary (PNF) data. Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "Confirmation of whether any valid rosuvastatin registration exists in the Philippines, given that the only record is cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-24 | Removed: "The Philippine registration is also cancelled, so there is currently no marketed product to repurpose locally" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Crestor (rosuvastatin) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=325a5d0e-9a72-4015-9fcd-1655fb504cee) |
| 2026-12-25 | Registered trials in the Philippines: 1 (selected from ClinicalTrials.gov by the country of the trial site) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

