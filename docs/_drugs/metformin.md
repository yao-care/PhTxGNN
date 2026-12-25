---
layout: default
title: Metformin
parent: Model Prediction Only (L5)
nav_order: 226
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-20
description: "Metformin: predicted new indication Focal stiff limb syndrome (evidence level L5). Approved use: Type 2 diabetes mellitus"
monitor_inn: "Metformin"
predicted_indications: ["focal stiff limb syndrome", "classic stiff person syndrome", "opsismodysplasia", "thiamine-responsive dysfunction syndrome", "drug-induced localized lipodystrophy"]
---

# Metformin
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **5** 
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

## Metformin: From Type 2 Diabetes Mellitus to Focal Stiff Limb Syndrome
{: .text-alpha }

## One-Sentence Summary

Metformin is a widely used glucose-lowering drug, originally indicated for type 2 diabetes mellitus.
The TxGNN model predicts it may be effective for **focal stiff limb syndrome**,
but there are currently **0 clinical trials** and **0 publications** supporting this prediction, so it rests on model output alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Type 2 diabetes mellitus |
| Predicted New Indication | Focal stiff limb syndrome |
| TxGNN Prediction Score | 0.9945 |
| Evidence Level | L5 |
| Philippines Market Status | Listed in the Philippine National Formulary (PNF entries: 1) – FDA Philippines registration status is not included in this data |
| Number of PNF Entries | 1 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for metformin: "Metformin is an antihyperglycemic agent which improves glucose tolerance in patients with type 2 diabetes mellitus, lowering both basal and postprandial plasma glucose. Metformin decreases hepatic glucose production, decreases intestinal absorption of glucose, and improves insulin sensitivity by increasing peripheral glucose uptake and utilization." ([DailyMed: Metformin Hydrochloride Er (metformin hydrochloride) prescribing information, Leading Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3dca884d-ec44-496f-9eeb-31fd8fa3f574), label version 2026-09-21; accessed 2026-11-19.) Based on general knowledge, metformin activates AMPK, inhibits mitochondrial complex I, and has anti-inflammatory effects. Its efficacy in type 2 diabetes is well established.

Focal stiff limb syndrome is a variant of the stiff-person spectrum, an autoimmune disorder involving anti-GAD65 or related antibodies and impaired GABAergic inhibition. There is no established link between metformin's mechanisms and this pathway. A possible connection is the shared GAD-autoimmunity background with diabetes, or a general immunomodulatory effect, but this is speculative and not supported by the data compiled.

The model also gave an identical score (0.9945) to classic stiff person syndrome. These scores come from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

Other predictions in the data, all with L5 evidence and a Hold recommendation:

| Rank | Predicted Indication | TxGNN Score | Comment |
|------|------|------|------|
| 2 | Classic stiff person syndrome | 0.9945 | Comorbid diabetes may explain the association; no evidence metformin treats the neurological disease |
| 3 | Opsismodysplasia | 0.9940 | INPPL1/SHIP2 loss affects PI3K/AKT and insulin signalling; plausible pathway link but untested, and paediatric safety not assessed |
| 4 | Thiamine-responsive dysfunction syndrome | 0.9940 | Diabetes is a feature, but the defect is thiamine transport and the standard treatment is thiamine |
| 5 | Drug-induced localized lipodystrophy | 0.9906 | Most mechanistically plausible (metformin has been studied in other lipodystrophies), but unvalidated here |

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

<!-- review:begin ph-lt-20261225-metformin-1 -->

## Clinical Trials Registered in the Philippines

This table lists interventional clinical trials registered on ClinicalTrials.gov that name Metformin as a studied intervention and that have at least one trial site in the Philippines. It is not the same as the “Clinical Trial Evidence” section on this page: that section covers trials of the indications predicted by the model, with no country filter, while this table answers whether this drug has registered trials in the Philippines. Trial titles and site names are quoted from the registry entry and are not translated. A registered trial is not evidence that the drug works for that indication, and it does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial site in the Philippines | Period |
|------|------|------|------|------|------|------|
| [NCT01528254](https://clinicaltrials.gov/study/NCT01528254) | VERIFY:A Study to Compare Combination Regimen With Vildagliptin & Metformin Versus Metformin in Treatment-naïve Patients With Type 2 Diabetes Mellitus | Phase 4 | Completed | 2004 | Novartis Investigative Site | 2012-03-30 – 2019-04-04 |
| [NCT01438814](https://clinicaltrials.gov/study/NCT01438814) | Linagliptin in Combination With Metformin in Treatment Naive Patients With Type 2 Diabetes Mellitus and Insufficient Glycaemic Control | Phase 4 | Completed | 689 | 1218.60.63001 Boehringer Ingelheim Investigational Site · 1218.60.63004 Boehringer Ingelheim Investigational Site · 1218.60.63003 Boehringer Ingelheim Investigational Site and 2 more | 2011-11 – 2013-03 |
| [NCT00386100](https://clinicaltrials.gov/study/NCT00386100) | A Type 2 Diabetes Study of the Longer-Term Glycemic Effect of AVANDAMET vs. Metformin | Phase 4 | Completed | 688 | GSK Investigational Site | 2006-10 – 2009-09 |
| [NCT00469092](https://clinicaltrials.gov/study/NCT00469092) | Comparison of Biphasic Insulin Aspart 30 Versus Insulin Glargine Both in Combination With Metformin and Glimepiride in Subjects With Type 2 Diabetes | Phase 4 | Completed | 480 | Novo Nordisk Investigational Site | 2007-05 – 2008-04 |
| [NCT00568984](https://clinicaltrials.gov/study/NCT00568984) | Efficacy and Safety of Repaglinide and Metformin Combined in Type 2 Diabetes | Phase 4 | Completed | 324 | Novo Nordisk Investigational Site | 2002-11-21 – 2003-11-10 |
| [NCT01512979](https://clinicaltrials.gov/study/NCT01512979) | Linagliptin and Metformin Versus Linagliptin in Newly Diagnosed, Untreated Type 2 Diabetes | Phase 4 | Completed | 316 | 1218.83.63001 Boehringer Ingelheim Investigational Site · 1218.83.63007 Boehringer Ingelheim Investigational Site · 1218.83.63003 Boehringer Ingelheim Investigational Site and 4 more | 2012-01 – 2013-04 |
| [NCT00679939](https://clinicaltrials.gov/study/NCT00679939) | Study In Postmenopausal Women With Type 2 Diabetes Looking At Approved Diabetes Drugs And How They Affect Bone Health | Phase 4 | Completed | 226 | GSK Investigational Site | 2008-04-21 – 2010-09-16 |
| [NCT00856284](https://clinicaltrials.gov/study/NCT00856284) | Efficacy and Safety of Alogliptin Plus Metformin Compared to Glipizide Plus Metformin in Patients With Type 2 Diabetes Mellitus | Phase 3 | Completed | 2639 | Manila | 2009-03 – 2012-10 |
| [NCT00968812](https://clinicaltrials.gov/study/NCT00968812) | CANagliflozin Treatment And Trial Analysis-Sulfonylurea (CANTATA-SU) SGLT2 Add-on to Metformin Versus Glimepiride | Phase 3 | Completed | 1452 | Cebu · Marikina City · Pasay and 1 more | 2009-09 – 2013-01 |
| [NCT01719003](https://clinicaltrials.gov/study/NCT01719003) | Safety and Efficacy Study of Empagliflozin and Metformin for 24 Weeks in Treatment Naive Patients With Type 2 Diabetes | Phase 3 | Completed | 1413 | 1276.1.63009 Boehringer Ingelheim Investigational Site · 1276.1.63002 Boehringer Ingelheim Investigational Site · 1276.1.63004 Boehringer Ingelheim Investigational Site and 6 more | 2012-10 – 2014-12 |
| [NCT00327015](https://clinicaltrials.gov/study/NCT00327015) | A Phase 3 Study of BMS-477118 in Combination With Metformin in Subjects With Type 2 Diabetes Who Are Not Controlled With Diet and Exercise | Phase 3 | Completed | 1306 | Local Institution | 2006-05 – 2008-12 |
| [NCT00838903](https://clinicaltrials.gov/study/NCT00838903) | Efficacy and Safety of Albiglutide in Treatment of Type 2 Diabetes | Phase 3 | Completed | 1049 | GSK Investigational Site | 2009-02 – 2013-04 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]Philippines AND AREA[StudyType]INTERVENTIONAL); 28 trials found, 12 shown, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end ph-lt-20261225-metformin-1 -->

## Philippines Market Information

<!-- review:begin ph-lic-20261106-metformin-3 -->

> **Review correction (2026-11-24)**: Originally stated: "Only one registration is on record, and it is cancelled. Dosage form and approved indication text are not available." Removed: the number or status of PNF entries stated here did not match the PNF data (the Philippine National Formulary as of 2026-11-06). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261106-metformin-3 -->

<!-- licenses:begin -->

| PNF entry (active ingredient) | Routes in the PNF |
|------|------|
| Metformin (as hydrochloride) | Oral |

Source: Philippine National Formulary (PNF) Essential Medicines List, 8th Edition (as of 2 November 2022). PNF entries are formulary listings, not FDA Philippines registrations; FDA Philippines registration status is not included in this data.

<!-- licenses:end -->

## Safety Considerations

- **Contraindication signals (knowledge-graph, not label text)**: The TxGNN knowledge graph links metformin to contraindications in the following areas:
  - Liver: liver failure, liver disease
  - Kidney and urinary tract: kidney disease, pyoureter
  - Digestive: pancreatitis, gallbladder disease
  - Cardiac: congestive heart failure
  - Endocrine: adrenocortical insufficiency, thymus gland disease, and multiple pituitary hormone deficiency conditions (hypopituitarism, growth hormone deficiency, hypogonadotropic hypogonadism, Kallmann syndrome, Sheehan syndrome, among others)
- **Drug Interactions**: 100 interactions were found in total; the first 20 returned include:
  - **Major**: Acetazolamide, Ethanol
  - **Moderate**: Dolutegravir, Abemaciclib, Phenylephrine, Ranitidine, Formoterol, Pseudoephedrine, Ketorolac, Nifedipine, Epinephrine, Ibuprofen, Ethinylestradiol, Hydrocortisone, Salbutamol, Hydrochlorothiazide, Acetohexamide
  - **Minor**: Acarbose, topical Hydrocortisone, topical Alclometasone

Package insert warnings and contraindications for the Philippines were not obtained. Please refer to the package insert for label-based safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a model score, with no clinical trials or publications, and the mechanistic link to stiff-person spectrum disorders is speculative.

<!-- review:begin ph-lic-20261031-metformin-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The prediction rests only on a model score, with no clinical trials or publications, and the mechanistic link to stiff-person spectrum disorders is speculative. The only Philippines registration is cancelled, and label-based safety information is missing." Removed: it said the PNF entries were cancelled, discontinued, or not current, which did not match the PNF data (the Philippine National Formulary as of 2026-10-31). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261031-metformin-1 -->

**To proceed, the following is needed:**
- Systematic literature and trial searches for metformin in stiff-person spectrum disorders
- Mechanism of action data (e.g. from DrugBank)
- Philippines package insert warnings and contraindications from the DOH-FDA Philippines website
- Preclinical or mechanistic studies to test whether any plausible link exists
- If any prediction is pursued, lipodystrophy is the most mechanistically plausible candidate to prioritise for evidence review

<!-- review:begin ph-lic-20261031-metformin-2 -->

> **Review correction (2026-11-24)**: Originally stated: "Philippines package insert warnings and contraindications from the DOH-FDA Philippines website / Clarification of the current regulatory status in the Philippines, since the only registration is cancelled" Removed: it said the PNF entries were cancelled, discontinued, or not current, which did not match the PNF data (the Philippine National Formulary as of 2026-10-31). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261031-metformin-2 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Philippine National Formulary (PNF) data. Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The only Philippines registration is cancelled, and label-based safety information is missing" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-24 | Removed: "Clarification of the current regulatory status in the Philippines, since the only registration is cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-24 | Removed: "Only one registration is on record, and it is cancelled. Dosage form and approved indication text are not available" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Metformin Hydrochloride Er (metformin hydrochloride) prescribing information, Leading Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3dca884d-ec44-496f-9eeb-31fd8fa3f574) |
| 2026-12-25 | Registered trials in the Philippines: 12 (selected from ClinicalTrials.gov by the country of the trial site) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

