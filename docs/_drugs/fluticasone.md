---
layout: default
title: Fluticasone
parent: Model Prediction Only (L5)
nav_order: 154
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-20
description: "Fluticasone: predicted new indication Migraine disorder (evidence level L5). Approved use: Not available in the compiled data"
monitor_inn: "Fluticasone"
predicted_indications: ["migraine disorder", "Prinzmetal angina", "migraine with brainstem aura"]
---

# Fluticasone
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **3** 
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

## Fluticasone: From an Unspecified Original Indication to Migraine Disorder
{: .text-alpha }

## One-Sentence Summary

Fluticasone is a glucocorticoid (corticosteroid), but the data compiled for this report do not specify the indication it was approved for in the Philippines.
The TxGNN model predicts it may be effective for **migraine disorder**, but there are **0 clinical trials** and only **1 publication** (a safety-focused review, not evidence of benefit).
This prediction rests on a computational model alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not available in the compiled data (the approved indication text on the registration is empty) |
| Predicted New Indication | Migraine disorder |
| TxGNN Prediction Score | 0.9920 |
| Evidence Level | L5 |
| Philippines Market Status | Listed in the Philippine National Formulary (PNF entries: 3) – FDA Philippines registration status is not included in this data |
| Number of PNF Entries | 3 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for fluticasone: "Fluticasone propionate is a synthetic trifluorinated corticosteroid with anti-inflammatory activity. Fluticasone propionate has been shown in vitro to exhibit a binding affinity for the human glucocorticoid receptor that is 18 times that of dexamethasone, almost twice that of beclomethasone-17-monopropionate (BMP), the active metabolite of beclomethasone dipropionate, and over 3 times that of budesonide." ([DailyMed: Xhance (fluticasone propionate) prescribing information, Paratek Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=44fcea33-8cfa-3a5c-e063-6394a90aafb2), label version 2026-10-23; accessed 2026-11-19.) Fluticasone is generally known as a glucocorticoid with anti-inflammatory activity. Because neurogenic inflammation is thought to contribute to migraine, a mechanistic link is conceivable, but the compiled data provide no direct mechanistic or clinical support.

The only publication retrieved (PMID 18681087) is a pharmacovigilance review of neuropsychiatric disturbances reported with intranasal corticosteroids. It addresses safety, not therapeutic benefit. Headache or migraine-like events may appear there as adverse events rather than as an indication.

The high TxGNN score (0.9920, rank 5485) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. It should not be read as clinical evidence.

**Other predicted indications (also model-only, no trials or literature):**
- **Prinzmetal angina** (score 0.9919): Any link to the anti-inflammatory or vascular effects of a corticosteroid is speculative.
- **Migraine with brainstem aura** (score 0.9909): This score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [18681087](https://pubmed.ncbi.nlm.nih.gov/18681087/) | 2008 | Review | Ann Allergy Asthma Immunol | Review of WHO international pharmacovigilance reports on neuropsychiatric disturbances with intranasal corticosteroids. It concerns safety signals, not efficacy in migraine. |

---

<!-- review:begin ph-lt-20261225-fluticasone-1 -->

## Clinical Trials Registered in the Philippines

This table lists interventional clinical trials registered on ClinicalTrials.gov that name Fluticasone as a studied intervention and that have at least one trial site in the Philippines. It is not the same as the “Clinical Trial Evidence” section on this page: that section covers trials of the indications predicted by the model, with no country filter, while this table answers whether this drug has registered trials in the Philippines. Trial titles and site names are quoted from the registry entry and are not translated. A registered trial is not evidence that the drug works for that indication, and it does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial site in the Philippines | Period |
|------|------|------|------|------|------|------|
| [NCT01475721](https://clinicaltrials.gov/study/NCT01475721) | SAS115359: A 6-month Study to Assess the Safety and Benefit of Inhaled Fluticasone Propionate/Salmeterol Combination Compared With Inhaled Fluticasone… | Phase 4 | Completed | 11751 | GSK Investigational Site | 2011-11-18 – 2015-06-23 |
| [NCT01462344](https://clinicaltrials.gov/study/NCT01462344) | 6-month Safety and Benefit Study of ADVAIR in Children 4-11 Years Old | Phase 4 | Completed | 6250 | GSK Investigational Site | 2011-11-17 – 2015-11-03 |
| [NCT00975195](https://clinicaltrials.gov/study/NCT00975195) | Inhaled Corticosteroid Withdrawal in Patients With Chronic Obstructive Pulmonary Disease | Phase 4 | Completed | 2488 | 352.2046.63001 Boehringer Ingelheim Investigational Site · 352.2046.63009 Boehringer Ingelheim Investigational Site · 352.2046.63003 Boehringer Ingelheim Investigational Site and 5 more | 2009-02 – 2013-07 |
| [NCT00452348](https://clinicaltrials.gov/study/NCT00452348) | A 12-Month Study Comparing Fluticasone Propionate/Salmeterol (ADVAIR) DISKUS Combination Product 250/50mcg Twice Daily To Fluticasone Propionate (FLOV… | Phase 4 | Completed | 628 | GSK Investigational Site | 2007-05 – 2009-04 |
| [NCT00452699](https://clinicaltrials.gov/study/NCT00452699) | A 12-Month Study Comparing Fluticasone Propionate/Salmeterol (ADVAIR) DISKUS Combination Product 250/50mcg BID To Fluticasone Propionate (FLOVENT) DIS… | Phase 4 | Completed | 621 | GSK Investigational Site | 2007-05 – 2009-05 |
| [NCT02516592](https://clinicaltrials.gov/study/NCT02516592) | Assessment of Switching From Salmeterol/Fluticasone to Indacaterol/Glycopyrronium in a symtomaticCOPD Patient Cohort | Phase 4 | Completed | 500 | Novartis Investigative Site | 2015-10-13 – 2017-05-04 |
| [NCT00542880](https://clinicaltrials.gov/study/NCT00542880) | Evaluation of Onset of Effect in Patients With Severe Chronic Obstructive Pulmonary Disease (COPD) Treated With Symbicort® Compared to Seretide® | Phase 4 | Completed | 442 | Research Site | 2007-09 – 2008-08 |
| [NCT01313676](https://clinicaltrials.gov/study/NCT01313676) | Study to Evaluate the Effect of Fluticasone Furoate/Vilanterol on Survival in Subjects With Chronic Obstructive Pulmonary Disease | Phase 3 | Completed | 16568 | GSK Investigational Site | 2011-01-25 – 2015-07-15 |
| [NCT02164513](https://clinicaltrials.gov/study/NCT02164513) | A Study Comparing the Efficacy, Safety and Tolerability of Fixed Dose Combination (FDC) of FF/UMEC/VI With the FDC of FF/VI and UMEC/VI; Administered… | Phase 3 | Completed | 10355 | GSK Investigational Site | 2014-06-30 – 2017-07-17 |
| [NCT00268216](https://clinicaltrials.gov/study/NCT00268216) | Survival Of Subjects With Chronic Obstructive Pulmonary Disease (COPD) | Phase 3 | Completed | 6228 | GSK Investigational Site | 2000-09 – 2005-11 |
| [NCT02571777](https://clinicaltrials.gov/study/NCT02571777) | Study to Compare the Efficacy and Safety of QVM149 With QMF149 in Patients With Asthma | Phase 3 | Completed | 3092 | Novartis Investigative Site | 2015-12-08 – 2019-06-14 |
| [NCT00242775](https://clinicaltrials.gov/study/NCT00242775) | Comparison of the Efficacy/Safety of Symbicort® Turbuhaler®,Seretide™ Diskus™ 50/500 µg & Terbutaline Turbuhaler® 0.4 mg | Phase 3 | Completed | 2100 | Research Site | 2005-05 – 2006-05 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]Philippines AND AREA[StudyType]INTERVENTIONAL); 21 trials found, 12 shown, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end ph-lt-20261225-fluticasone-1 -->

## Philippines Market Information

<!-- licenses:begin -->

| PNF entry (active ingredient) | Routes in the PNF |
|------|------|
| Fluticasone (as propionate) | Nasal Aqueous Solution, Inhalation (DPI), Inhalation (MDI),… |
| Fluticasone (as propionate) + Formoterol (as fumarate dihydrate) | Inhalation, Inhalation (MDI) |
| Fluticasone (as propionate) + Salmeterol (as xinafoate) | Inhalation, Inhalation (DPI), Inhalation (MDI) |

Source: Philippine National Formulary (PNF) Essential Medicines List, 8th Edition (as of 2 November 2022). PNF entries are formulary listings, not FDA Philippines registrations; FDA Philippines registration status is not included in this data.

<!-- licenses:end -->

---

## Safety Considerations

- **Drug Interactions**: 100 interactions were identified in total. The main ones with a defined severity level are:
  - **Clarithromycin**: Major
  - **Aprepitant**: Moderate
  - **Insulin human (inhalation, rapid acting)**: Moderate
  - Many other listed interactions have an unclassified severity, including triamcinolone, prednisone, simvastatin, omeprazole, pantoprazole, and morphine.

Please refer to the package insert for warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by a model score. There are no clinical trials, and the sole publication is a safety review rather than evidence of benefit.

<!-- review:begin ph-lic-20261031-fluticasone-1 -->

> **Review correction (2026-11-24)**: Originally stated: "There are no clinical trials, and the sole publication is a safety review rather than evidence of benefit. The only Philippine registration is cancelled, and the package insert and mechanism data are missing." Removed: it said the PNF entries were cancelled, discontinued, or not current, which did not match the PNF data (the Philippine National Formulary as of 2026-10-31). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261031-fluticasone-1 -->

**To proceed, the following is needed:**
- Package insert warnings and contraindications from DOH-FDA Philippines (a blocking gap for safety screening)
- Mechanism of action data (for example, from DrugBank) to assess the link to migraine
- A targeted literature search for corticosteroids in migraine, including the 2008 review's relevance to headache as an adverse event versus a treatment effect
- Clarification of the original approved indication and available dosage forms or routes
- Confirmation of the registration status of any current fluticasone products in the Philippines

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Philippine National Formulary (PNF) data. Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The only Philippine registration is cancelled, and the package insert and mechanism data are missing" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Xhance (fluticasone propionate) prescribing information, Paratek Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=44fcea33-8cfa-3a5c-e063-6394a90aafb2) |
| 2026-12-25 | Registered trials in the Philippines: 12 (selected from ClinicalTrials.gov by the country of the trial site) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

