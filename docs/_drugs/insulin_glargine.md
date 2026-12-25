---
layout: default
title: Insulin Glargine
parent: Model Prediction Only (L5)
nav_order: 176
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-20
description: "Insulin Glargine: predicted new indication Autoimmune oophoritis (evidence level L5). Approved use: Type 2 diabetes mellitus, type 1 diabetes mellitus…"
monitor_inn: "Insulin glargine"
predicted_indications: ["autoimmune oophoritis", "thiamine-responsive dysfunction syndrome", "classic stiff person syndrome", "focal stiff limb syndrome", "opsismodysplasia", "pancreatic agenesis", "drug-induced localized lipodystrophy", "centrifugal lipodystrophy", "pressure-induced localized lipoatrophy", "idiopathic localized lipodystrophy"]
---

# Insulin Glargine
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

## Insulin Glargine: From Diabetes Mellitus to Autoimmune Oophoritis
{: .text-alpha }

## One-Sentence Summary

Insulin glargine is a long-acting basal insulin analog, originally used to treat type 1 and type 2 diabetes mellitus and diabetic ketoacidosis.
The TxGNN model predicts it may be effective for **autoimmune oophoritis**, but there are currently **0 clinical trials** and **0 publications** supporting this specific prediction.
The score comes from the model alone, so the evidence is very weak.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Type 2 diabetes mellitus, type 1 diabetes mellitus, diabetic ketoacidosis (approved indication text is not available for the Philippines registration) |
| Predicted New Indication | Autoimmune oophoritis |
| TxGNN Prediction Score | 0.9988 |
| Evidence Level | L5 |
| Philippines Market Status | Listed in the Philippine National Formulary (PNF entries: 1) – FDA Philippines registration status is not included in this data |
| Number of PNF Entries | 1 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for insulin glargine: "The primary activity of insulin, including insulin glargine products, is regulation of glucose metabolism. Insulin and its analogs lower blood glucose by stimulating peripheral glucose uptake, especially by skeletal muscle and fat, and by inhibiting hepatic glucose production." ([DailyMed: Langlara (insulin glargine-aldy) prescribing information, Lanexa Biologics, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5328761e-59d3-ca7a-e063-6394a90ae810), label version 2026-10-15; accessed 2026-11-19.) Based on known information, insulin glargine is a long-acting basal insulin analog whose efficacy in diabetes mellitus is well established.

For autoimmune oophoritis, there is no clear mechanistic link. This condition is an immune-mediated injury of the ovary, and insulin glargine has no known immunomodulatory action in this setting. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, such as autoimmune polyglandular syndromes in which diabetes also occurs, not biological evidence.

The model's other top predictions show the same pattern. Most are linked to insulin only through comorbid diabetes or autoimmunity (thiamine-responsive dysfunction syndrome, stiff person syndrome, focal stiff limb syndrome). Others are linked through insulin-related signaling (opsismodysplasia). Several localized lipodystrophies are in fact known adverse effects of insulin injection, so they are safety concerns rather than repurposing opportunities. Pancreatic agenesis (rank 6) is mechanistically coherent, since it causes insulin-deficient diabetes. However, insulin replacement there is essentially the same as the existing diabetes use, not a new indication.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

For autoimmune oophoritis, currently no related literature is available.

The only literature retrieved among the top predictions relates to pancreatic agenesis (rank 6) and is indirect. None of it addresses insulin glargine in that condition directly:

<!-- review:begin ph-lic-20261106-insulin_glargine-2 -->

> **Review correction (2026-11-24)**: Originally stated: "The only registration is valid, so a valid registration currently exists in the Philippines." Removed: the number or status of PNF entries stated here did not match the PNF data (the Philippine National Formulary as of 2026-11-06). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261106-insulin_glargine-2 -->

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [12150359](https://pubmed.ncbi.nlm.nih.gov/12150359/) | 2002 | Review | J Am Pharm Assoc | Review of insulin therapy use and initiation in type 2 diabetes |
| [19322513](https://pubmed.ncbi.nlm.nih.gov/19322513/) | 2009 | Review | Acta Diabetol | Secondary diabetes associated with endocrine diseases such as acromegaly and Cushing syndrome |
| [32871938](https://pubmed.ncbi.nlm.nih.gov/32871938/) | 2020 | Case report | Medicine | First reported MODY5 case treated with a GLP-1 receptor agonist |
| [25818213](https://pubmed.ncbi.nlm.nih.gov/25818213/) | 2015 | Veterinary cohort | J Vet Intern Med | Pancreatic enzymes and ultrasound findings in diabetic cats (non-human) |

<!-- review:begin ph-lt-20261225-insulin_glargine-1 -->

## Clinical Trials Registered in the Philippines

This table lists interventional clinical trials registered on ClinicalTrials.gov that name Insulin Glargine as a studied intervention and that have at least one trial site in the Philippines. It is not the same as the “Clinical Trial Evidence” section on this page: that section covers trials of the indications predicted by the model, with no country filter, while this table answers whether this drug has registered trials in the Philippines. Trial titles and site names are quoted from the registry entry and are not translated. A registered trial is not evidence that the drug works for that indication, and it does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial site in the Philippines | Period |
|------|------|------|------|------|------|------|
| [NCT01169818](https://clinicaltrials.gov/study/NCT01169818) | Evaluation of the Effectiveness and Safety of Physician Versus Patient-led of Insulin Glargine Initiation and Titration in Type 2 Diabetes Mellitus | Phase 4 | Completed | 555 | Administrative office | 2010-08 – 2012-06 |
| [NCT00469092](https://clinicaltrials.gov/study/NCT00469092) | Comparison of Biphasic Insulin Aspart 30 Versus Insulin Glargine Both in Combination With Metformin and Glimepiride in Subjects With Type 2 Diabetes | Phase 4 | Completed | 480 | Novo Nordisk Investigational Site | 2007-05 – 2008-04 |
| [NCT03760991](https://clinicaltrials.gov/study/NCT03760991) | Evaluation of the Efficacy and Safety of Insulin Glargine 300 U/mL in Patients With Type 2 Diabetes Mellitus Uncontrolled on Other Kinds of Insulin | Phase 4 | Completed | 372 | investigational site PHILIPPINES | 2018-12-18 – 2020-09-23 |
| [NCT00069784](https://clinicaltrials.gov/study/NCT00069784) | The ORIGIN Trial (Outcome Reduction With Initial Glargine Intervention) | Phase 3 | Completed | 12537 | Sanofi-Aventis Administrative Office | 2003-08 – 2011-12 |
| [NCT02229227](https://clinicaltrials.gov/study/NCT02229227) | Safety and Efficacy of Albiglutide + Insulin Glargine Versus Insulin Lispro + Insulin Glargine Subjects With Type 2 Diabetes Mellitus | Phase 3 | Completed | 814 | GSK Investigational Site | 2014-11-21 – 2017-07-24 |
| [NCT00976391](https://clinicaltrials.gov/study/NCT00976391) | A Study to Determine the Safety and Efficacy of Albiglutide Administered in Combination With Insulin Glargine | Phase 3 | Completed | 586 | GSK Investigational Site | 2009-09 – 2012-05 |
| [NCT00331851](https://clinicaltrials.gov/study/NCT00331851) | Effect of Liraglutide on Blood Glucose Control in Subjects With Type 2 Diabetes | Phase 3 | Completed | 584 | Novo Nordisk Investigational Site | 2006-05 – 2007-04 |
| [NCT01051011](https://clinicaltrials.gov/study/NCT01051011) | A Study to Compare Taspoglutide and Insulin Glargine in Insulin-Naïve Patients With Type 2 Diabetes Mellitus Inadequately Controlled on Metformin and… | Phase 3 | Terminated | 370 | Cebu · Iloilo City · Manila and 1 more | 2010-01 – 2010-12 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]Philippines AND AREA[StudyType]INTERVENTIONAL); 8 trials found, 8 shown, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end ph-lt-20261225-insulin_glargine-1 -->

## Philippines Market Information

<!-- licenses:begin -->

| PNF entry (active ingredient) | Routes in the PNF |
|------|------|
| Insulin Glargine | Injection |

Source: Philippine National Formulary (PNF) Essential Medicines List, 8th Edition (as of 2 November 2022). PNF entries are formulary listings, not FDA Philippines registrations; FDA Philippines registration status is not included in this data.

<!-- licenses:end -->

## Safety Considerations

- **Drug Interactions**: The interaction query found 100 interacting drugs, mostly of moderate severity. Examples:
  - Other glucose-lowering drugs: metformin, pioglitazone, alogliptin, albiglutide
  - Beta-agonists and sympathomimetics: salbutamol, formoterol, epinephrine, phenylephrine, pseudoephedrine
  - Beta-blocker: acebutolol
  - Corticosteroids: hydrocortisone
  - Hormones: estradiol, ethinylestradiol
  - Others: acetazolamide, hydrochlorothiazide, doxycycline, alpelisib, ethanol
  - Topical corticosteroids such as hydrocortisone (topical) and alclometasone (topical) are minor.
- **Injection-site lipodystrophy**: Several predicted conditions (localized lipodystrophy and lipoatrophy) are known adverse effects of repeated insulin injection at the same site. Insulin glargine is more likely a cause than a treatment for these.

Please refer to the package insert for other warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction for autoimmune oophoritis rests on a model score alone (L5), with no trials, no literature and no plausible mechanism.

<!-- review:begin ph-lic-20261031-insulin_glargine-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The prediction for autoimmune oophoritis rests on a model score alone (L5), with no trials, no literature and no plausible mechanism. In the Philippines, the only registration is cancelled." Removed: it said the PNF entries were cancelled, discontinued, or not current, which did not match the PNF data (the Philippine National Formulary as of 2026-10-31). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261031-insulin_glargine-1 -->

**To proceed, the following is needed:**
- Mechanistic evidence that insulin glargine affects autoimmune ovarian injury, and any clinical or preclinical data in this condition
- Detailed mechanism of action data (MOA)
- Package insert warnings and contraindications from the Philippines FDA
- If a new indication is pursued, a better-supported prediction. Pancreatic agenesis is coherent but overlaps with the existing use. The lipodystrophy predictions should be treated as safety signals.

<!-- review:begin ph-lic-20261106-insulin_glargine-3 -->

> **Review correction (2026-11-24)**: Originally stated: "Package insert warnings and contraindications from the Philippines FDA / Clarification of the cancelled registration status and a valid local authorization, if use is planned" Removed: it said the PNF entries were cancelled, discontinued, or not current, which did not match the PNF data (the Philippine National Formulary as of 2026-11-06). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261106-insulin_glargine-3 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Philippine National Formulary (PNF) data. Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "In the Philippines, the only registration is cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-24 | Removed: "The only registration is valid, so a valid registration currently exists in the Philippines" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-24 | Removed: "Clarification of the cancelled registration status and a valid local authorization, if use is planned" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Langlara (insulin glargine-aldy) prescribing information, Lanexa Biologics, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5328761e-59d3-ca7a-e063-6394a90ae810) |
| 2026-12-25 | Registered trials in the Philippines: 8 (selected from ClinicalTrials.gov by the country of the trial site) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

