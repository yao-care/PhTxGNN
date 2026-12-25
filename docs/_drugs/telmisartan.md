---
layout: default
title: Telmisartan
parent: Model Prediction Only (L5)
nav_order: 328
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-20
monitor_inn: "Telmisartan"
predicted_indications: ["Prinzmetal angina", "brain stem infarction", "ABri amyloidosis", "cerebral artery occlusion", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "malignant hypertensive renal disease", "intracerebral hemorrhage", "Braddock syndrome"]
description: "Telmisartan: predicted new indication Prinzmetal angina (evidence level L5). In the Philippines: 2 PNF entries"
---

# Telmisartan
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **9** 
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

## Telmisartan: Prinzmetal angina
{: .text-alpha }

## One-Sentence Summary

Telmisartan is an angiotensin receptor blocker, originally used to treat hypertension and to lower stroke risk.
The TxGNN model predicts it may be effective for **Prinzmetal angina** (coronary vasospasm),
but there are currently **0 clinical trials** and **0 publications** supporting this specific prediction.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Prinzmetal angina |
| TxGNN Prediction Score | 0.9998 |
| Evidence Level | L5 |
| Philippines Market Status | Listed in the Philippine National Formulary (PNF entries: 2) – FDA Philippines registration status is not included in this data |
| Number of PNF Entries | 2 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for telmisartan: "Angiotensin II is formed from angiotensin I in a reaction catalyzed by angiotensin-converting enzyme (ACE, kininase II). Angiotensin II is the principal pressor agent of the reninangiotensin system, with effects that include vasoconstriction, stimulation of synthesis and release of aldosterone, cardiac stimulation, and renal reabsorption of sodium. […] Telmisartan blocks the vasoconstrictor and aldosterone-secreting effects of angiotensin II by selectively blocking the binding of angiotensin II to the AT 1 receptor in many tissues, such as vascular smooth muscle and the adrenal gland." ([DailyMed: telmisartan prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=56a72ddf-c2a2-45ce-91b1-1fcfbff52c10), label version 2026-11-02; accessed 2026-11-19.) Based on known information, telmisartan belongs to the angiotensin II receptor blocker (ARB) class. Its efficacy in hypertension and in reducing cerebrovascular events is established, and it may act on blood vessel tone.

Prinzmetal angina is caused by spasm of the coronary arteries. A plausible link is ARB-mediated vasodilation and improved endothelial function, and telmisartan is also reported to have partial PPARγ activity. However, this link is speculative. No trials or publications were retrieved to show that telmisartan prevents or treats coronary vasospasm. The prediction therefore rests on the model score alone.

<!-- review:begin ph-lt-20261225-telmisartan-1 -->

## Clinical Trials Registered in the Philippines

This table lists interventional clinical trials registered on ClinicalTrials.gov that name Telmisartan as a studied intervention and that have at least one trial site in the Philippines. It is not the same as the “Clinical Trial Evidence” section on this page: that section covers trials of the indications predicted by the model, with no country filter, while this table answers whether this drug has registered trials in the Philippines. Trial titles and site names are quoted from the registry entry and are not translated. A registered trial is not evidence that the drug works for that indication, and it does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial site in the Philippines | Period |
|------|------|------|------|------|------|------|
| [NCT00153101](https://clinicaltrials.gov/study/NCT00153101) | Effectiveness and Safety of Ramipril Alone Compared With Telmisartan Alone and in Combination With Ramipril in Patients at High Risk for Cardiovascula… | Phase 4 | Completed | 31546 | 502.373.0702 De La Salle University Medical Center · 502.373.0700 Philippine General Hospital · 502.373.0701 Manila Doctors Hospital, Room 3 Annex and 3 more | 2001-11 |
| [NCT00865020](https://clinicaltrials.gov/study/NCT00865020) | Efficacy and Safety of Aliskiren 300 mg Compared to Telmisartan 80 mg After 1 Week of Treatment Withdrawal | Phase 4 | Completed | 822 | Investigative Site | 2009-03 – 2010-06 |
| [NCT00558428](https://clinicaltrials.gov/study/NCT00558428) | Telmisartan/Amlodipine (80/5) vs. Telmisartan/Amlodipine (40/5) vs. Amlodipine 10 or 5 in Resistant Hypertension | Phase 3 | Completed | 1098 | 1235.5.63006 Boehringer Ingelheim Investigational Site · 1235.5.63001 Boehringer Ingelheim Investigational Site · 1235.5.63002 Boehringer Ingelheim Investigational Site and 5 more | 2007-10 |
| [NCT00614380](https://clinicaltrials.gov/study/NCT00614380) | Open Label Study Telmisartan and Amlodipine in Hypertension | Phase 3 | Completed | 976 | 1235.7.63006 Boehringer Ingelheim Investigational Site · 1235.7.63001 Boehringer Ingelheim Investigational Site · 1235.7.63002 Boehringer Ingelheim Investigational Site and 5 more | 2008-01 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]Philippines AND AREA[StudyType]INTERVENTIONAL); 4 trials found, 4 shown, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end ph-lt-20261225-telmisartan-1 -->

## Philippines Market Information

<!-- licenses:begin -->

| PNF entry (active ingredient) | Routes in the PNF |
|------|------|
| Telmisartan | Oral |
| Telmisartan + Hydrochlorothiazide | Oral |

Source: Philippine National Formulary (PNF) Essential Medicines List, 8th Edition (as of 2 November 2022). PNF entries are formulary listings, not FDA Philippines registrations; FDA Philippines registration status is not included in this data.

<!-- licenses:end -->

## Safety Considerations

- **Contraindications (knowledge-graph derived, not label text)**: The TxGNN knowledge graph links telmisartan to the following conditions as contraindications. Verify them against the official label.
  - Liver and biliary: liver failure, liver disease, hepatic coma, hepatic encephalopathy, cholestasis (including benign recurrent and familial intrahepatic forms), gallbladder disease, neonatal jaundice
  - Kidney and urinary: kidney disease, anuria, renal artery obstruction, pyoureter, nephrocalcinosis
  - Metabolic and electrolyte: diabetes mellitus, diabetic ketoacidosis, potassium deficiency, hyperuricemia, gout, hypercalcemia, hyperparathyroidism, osteitis fibrosa, phosphorus metabolism disease
  - Other: pancreatitis, systemic lupus erythematosus (including the pediatric form), hypotensive disorder
- **Drug Interactions**: 100 interactions were recorded. The major-severity ones shown are:
  - Potassium citrate (Major)
  - Potassium bicarbonate (Major)

  Moderate-severity examples include:
  - Corticosteroids (hydrocortisone, dexamethasone, betamethasone, budesonide, triamcinolone)
  - SGLT2 inhibitors (canagliflozin, dapagliflozin, empagliflozin)
  - Insulins and exenatide
  - Aspirin
  - Morphine
  - Bupropion
  - Dronabinol
  - Bowel-preparation agents

For package-insert warnings, please refer to the official label, as none were available in the data compiled.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The Prinzmetal angina prediction has a very high model score but no supporting clinical trials or literature (L5). There is not enough evidence to advance this candidate.

<!-- review:begin ph-lic-20261031-telmisartan-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The Prinzmetal angina prediction has a very high model score but no supporting clinical trials or literature (L5). The only Philippines registration is cancelled, and label-based safety data are missing." Removed: it said the PNF entries were cancelled, discontinued, or not current, which did not match the PNF data (the Philippine National Formulary as of 2026-10-31). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261031-telmisartan-1 -->

**To proceed, the following is needed:**
- A systematic literature search on ARBs/telmisartan in coronary vasospasm and Prinzmetal angina, including preclinical and case-level data
- Detailed mechanism of action data (MOA)
- Package insert warnings and contraindications from the Philippines regulator

<!-- review:begin ph-lic-20261031-telmisartan-2 -->

> **Review correction (2026-11-24)**: Originally stated: "Package insert warnings and contraindications from the Philippines regulator / Confirmation of current regulatory and market availability, since the only registration found is cancelled" Removed: it said the PNF entries were cancelled, discontinued, or not current, which did not match the PNF data (the Philippine National Formulary as of 2026-10-31). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261031-telmisartan-2 -->

**Note on other predicted indications:** Among the lower-ranked predictions, **intracerebral hemorrhage** has the strongest evidence. It rests on the large Phase 3 TRIDENT trial (NCT02699645, n=1671), which tested a low-dose triple-pill combination that includes telmisartan. Its benefit cannot be attributed to telmisartan alone, and the full results should be verified. **Cerebral artery occlusion** has only preclinical support and substantially overlaps with the already-established stroke indication. A separate report on these may be worthwhile.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Philippine National Formulary (PNF) data. Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The only Philippines registration is cancelled, and label-based safety data are missing" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-24 | Removed: "Confirmation of current regulatory and market availability, since the only registration found is cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: telmisartan prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=56a72ddf-c2a2-45ce-91b1-1fcfbff52c10) |
| 2026-12-25 | Registered trials in the Philippines: 4 (selected from ClinicalTrials.gov by the country of the trial site) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

