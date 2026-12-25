---
layout: default
title: Moxifloxacin
parent: Model Prediction Only (L5)
nav_order: 242
evidence_level: L5
indication_count: 9
monitor_inn: "Moxifloxacin"
predicted_indications: ["polyclonal hyperviscosity syndrome", "hyperamylasemia", "congenital analbuminemia", "blood group incompatibility", "premalignant hematological system disease", "monoclonal gammopathy", "hematological disease associated with an acquired peripheral neuropathy", "congenital hematological disorder", "hematopoietic and lymphoid system neoplasm"]
last_modified_at: 2026-11-20
description: "Moxifloxacin: predicted new indication Polyclonal hyperviscosity syndrome (evidence level L5). Approved use: Bacterial infections (streptococcal, staphylococcal, pneumonia…"
---

# Moxifloxacin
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

## Moxifloxacin: From Bacterial Infections to Polyclonal Hyperviscosity Syndrome
{: .text-alpha }

## One-Sentence Summary

Moxifloxacin is a fluoroquinolone antibacterial.
The TxGNN model predicts it may be useful for **polyclonal hyperviscosity syndrome**, but **no clinical trials and no publications** support this prediction, so it rests on the model score alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Bacterial infections (streptococcal, staphylococcal, pneumonia, peritonitis, conjunctivitis, plague), as recorded in the knowledge graph. The local licence record contains no approved indication text. |
| Predicted New Indication | Polyclonal hyperviscosity syndrome |
| TxGNN Prediction Score | 0.9998 |
| Evidence Level | L5 |
| Philippines Market Status | Listed in the Philippine National Formulary (PNF entries: 1) – FDA Philippines registration status is not included in this data |
| Number of PNF Entries | 1 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for moxifloxacin: "Moxifloxacin Tablet is a member of the fluoroquinolone class of antibacterial agents. […] The bactericidal action of moxifloxacin results from inhibition of the topoisomerase II (DNA gyrase) and topoisomerase IV required for bacterial DNA replication, transcription, repair, and recombination." ([DailyMed: Moxifloxacin (moxifloxacin hydrochloride) prescribing information, Kesin Pharma Corportation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5a6d3ff1-e853-a3d8-e063-6394a90a18f5), label version 2026-11-06; accessed 2026-11-19.) Moxifloxacin is generally known as a fluoroquinolone that inhibits bacterial DNA gyrase and topoisomerase IV.

For this prediction, no plausible mechanistic link was identified. Polyclonal hyperviscosity comes from excess immunoglobulin in the blood and is not an infectious process, so an antibacterial would not be expected to treat it. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. It is not a finding backed by clinical or literature evidence.

## Clinical Trial Evidence

Currently no related clinical trials are registered for polyclonal hyperviscosity syndrome.

For context, other lower-ranked predictions had only indirectly related trials, none of which studied the predicted disease itself:

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00062231](https://clinicaltrials.gov/study/NCT00062231) | NA | Terminated | 351 | Moxifloxacin alone vs. ciprofloxacin plus amoxicillin/clavulanic acid for fever in low-risk neutropenic cancer patients (matched to monoclonal gammopathy and congenital hematological disorder; indirect only) |
| [NCT00324324](https://clinicaltrials.gov/study/NCT00324324) | Phase 3 | Terminated | 240 | Moxifloxacin vs. placebo to prevent bacterial infections after allogeneic stem cell transplant (infection prevention, not the predicted disease) |

## Literature Evidence

Currently no related literature available for polyclonal hyperviscosity syndrome.

<!-- review:begin ph-lt-20261225-moxifloxacin-1 -->

## Clinical Trials Registered in the Philippines

This table lists interventional clinical trials registered on ClinicalTrials.gov that name Moxifloxacin as a studied intervention and that have at least one trial site in the Philippines. It is not the same as the “Clinical Trial Evidence” section on this page: that section covers trials of the indications predicted by the model, with no country filter, while this table answers whether this drug has registered trials in the Philippines. Trial titles and site names are quoted from the registry entry and are not translated. A registered trial is not evidence that the drug works for that indication, and it does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial site in the Philippines | Period |
|------|------|------|------|------|------|------|
| [NCT00656747](https://clinicaltrials.gov/study/NCT00656747) | Moxifloxacin Versus Amoxicillin Clavulanic Acid in Treatment of Acute Exacerbation of Chronic Bronchitis | Phase 4 | Completed | 1372 | Manila · Quezon City | 2008-03 – 2010-12 |
| [NCT04403334](https://clinicaltrials.gov/study/NCT04403334) | Postoperative Safety Outcomes of Intraoperative Intracameral Preservative-Free Moxifloxacin Versus Levofloxacin | Phase 4 | Completed | 114 | Peregrine Eye and Laser Instittute | 2018-01-02 – 2018-04-28 |
| [NCT01968733](https://clinicaltrials.gov/study/NCT01968733) | Efficacy and Safety Study of Intravenous to Oral Solithromycin (CEM-101) Compared to Intravenous to Oral Moxifloxacin in Treatment of Patients With Co… | Phase 3 | Completed | 863 | Lipa City · EDSA Caloocan City · Cebu City and 2 more | 2013-11 – 2015-09 |
| [NCT02531438](https://clinicaltrials.gov/study/NCT02531438) | Omadacycline vs Moxifloxacin for the Treatment of CABP (EudraCT #2013-004071-13) | Phase 3 | Completed | 774 | Site 555 · 552 · 554 and 2 more | 2015-11 – 2017-03-10 |
| [NCT02813694](https://clinicaltrials.gov/study/NCT02813694) | Study to Compare Lefamulin to Moxifloxacin for the Treatment of Adults With Pneumonia | Phase 3 | Completed | 738 | Site 2053 · Site 2055 · Site 2052 and 3 more | 2016-08 – 2018-01 |
| [NCT02559310](https://clinicaltrials.gov/study/NCT02559310) | Study to Compare Lefamulin to Moxifloxacin (With or Without Linezolid) for the Treatment of Adults With Pneumonia | Phase 3 | Completed | 551 | Site 2005 · Site 2003 · Site 2004 and 2 more | 2015-09 – 2017-05 |
| [NCT07209761](https://clinicaltrials.gov/study/NCT07209761) | A Study of Quabodepistat-containing Regimens for the Treatment of Drug-resistant Pulmonary Tuberculosis | Phase 3 | Recruiting | 532 | Silang Specialist Medical Center · Tropical Disease Foundation · Lung Center Of The Philippines and 1 more | 2025-10-16 – 2028-09-29 |
| [NCT00453349](https://clinicaltrials.gov/study/NCT00453349) | A Trial Comparing Moxifloxacin Versus Levofloxacin Plus Metronidazole In Uncomplicated Pelvic Inflammatory Disease | Phase 3 | Completed | 460 | Manila | 2007-01 – 2008-05 |
| [NCT03338621](https://clinicaltrials.gov/study/NCT03338621) | Trial to Evaluate the Efficacy, Safety and Tolerability of BPaMZ in Drug-Sensitive (DS-TB) Adult Patients and Drug-Resistant (DR-TB) Adult Patients | Phase 2/3 | Completed | 455 | Lung Center of Philippines · Tropical Disease Foundation | 2018-07-30 – 2022-06-10 |
| [NCT00254566](https://clinicaltrials.gov/study/NCT00254566) | A Trial To Evaluate Two Antibiotics For The Treatment Of Acute Exacerbation Of Chronic Bronchitis (AECB) | Phase 3 | Completed | 398 | Pfizer Investigational Site | 2006-02 – 2008-08 |
| [NCT02342886](https://clinicaltrials.gov/study/NCT02342886) | Shortening Treatment by Advancing Novel Drugs | Phase 3 | Completed | 284 | Philippine General Hospital · Vincent Balang · Lung Center of Philippines | 2015-02 – 2018-05 |
| [NCT07595042](https://clinicaltrials.gov/study/NCT07595042) | A Trial of Stratified Patient-Centered Treatment Regimens for Active TB (SPECTRA-TB) | Phase 2 | Not Yet Recruiting | 900 | TB HIV Innovations and Clinical Research Foundation Corp. (Site #: 31981) | 2027-06-30 – 2030-10-23 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]Philippines AND AREA[StudyType]INTERVENTIONAL); 12 trials found, 12 shown, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end ph-lt-20261225-moxifloxacin-1 -->

## Philippines Market Information

<!-- licenses:begin -->

| PNF entry (active ingredient) | Routes in the PNF |
|------|------|
| Moxifloxacin | Oral, Ophthalmic solution |

Source: Philippine National Formulary (PNF) Essential Medicines List, 8th Edition (as of 2 November 2022). PNF entries are formulary listings, not FDA Philippines registrations; FDA Philippines registration status is not included in this data.

<!-- licenses:end -->

The scores may reflect similarities the model learned between related diseases, not biological evidence, and the indications are not confirmed approvals.

<!-- review:begin ph-lic-20261106-moxifloxacin-1 -->

> **Review correction (2026-11-06)**: Originally stated: "This is a single-ingredient registration. The record contains no approved indication text, so the indications listed above come from the TxGNN model (deep learning). The scores may reflect similarities the model learned between related diseases, not biological evidence, and the indications are not confirmed approvals." Removed: it described the products as single-ingredient or combination products in a way that did not match the PNF data (the Philippine National Formulary as of 2026-11-06). Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261106-moxifloxacin-1 -->

## Safety Considerations

- **Relations recorded in the knowledge graph as contraindications** (not label text): long QT syndrome, familial long QT syndrome, torsades de pointes, sudden cardiac arrest, heart conduction disease, myocardial ischemia, coronary artery disease, epilepsy, cirrhosis of liver, drug-induced liver injury, potassium deficiency disease, tendinitis, peripheral neuropathy and other peripheral nervous system disease, myasthenia gravis, neuromuscular junction disease, Clostridium difficile colitis and perinatal necrotizing enterocolitis.
- **Drug Interactions**: 100 interactions were found. Major-level ones among those listed include hydrocortisone, dexamethasone, betamethasone, triamcinolone (corticosteroids), bupropion and chlorpropamide. Moderate-level ones include antidiabetic drugs (metformin, pioglitazone, acarbose, alogliptin, canagliflozin, albiglutide), famotidine, loperamide, acetylsalicylic acid and calcium or potassium salts.

Please also refer to the package insert for the full safety information, which was not available in the compiled data.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no supporting trials or literature and no plausible mechanism. The evidence level is L5. The contraindication profile (QT prolongation, neuropathy, dysglycemia) argues against use in this setting.

**To proceed, the following is needed:**
- A credible mechanistic hypothesis linking moxifloxacin to hyperviscosity from polyclonal immunoglobulin excess
- Mechanism of action data and Philippine package insert warnings and contraindications
- Preclinical or clinical studies that directly address this disease
- A benefit-risk review that takes the knowledge-graph contraindications into account

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Philippine National Formulary (PNF) data. Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-06 | Removed: "This is a single-ingredient registration. The record contains no approved indication text, so the indications listed above come from the TxG" | Corrected | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Moxifloxacin (moxifloxacin hydrochloride) prescribing information, Kesin Pharma Corportation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5a6d3ff1-e853-a3d8-e063-6394a90a18f5) |
| 2026-12-25 | Registered trials in the Philippines: 12 (selected from ClinicalTrials.gov by the country of the trial site) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

