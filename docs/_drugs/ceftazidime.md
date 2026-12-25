---
layout: default
title: Ceftazidime
parent: Model Prediction Only (L5)
nav_order: 66
evidence_level: L5
indication_count: 9
monitor_inn: "Ceftazidime"
predicted_indications: ["hyperamylasemia", "polyclonal hyperviscosity syndrome", "congenital analbuminemia", "epiglottitis", "gonococcal urethritis", "Ureaplasma urethritis", "blood group incompatibility", "infectious otitis media", "Peptostreptococcus infectious disease"]
last_modified_at: 2026-11-20
description: "Ceftazidime: predicted new indication hyperamylasemia (evidence level L5). In the Philippines: 1 PNF entry"
---

# Ceftazidime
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

## Ceftazidime: third-generation cephalosporin (inhibitor of bacterial cell wall synthesis) → hyperamylasemia
{: .text-alpha }

## One-Sentence Summary

Ceftazidime is a beta-lactam antibiotic of the cephalosporin class that acts against bacteria.
The TxGNN model predicts it may be relevant for **hyperamylasemia**, with a score of **0.9951**.
No clinical trials or publications were found for this prediction, so it rests on the model output alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | hyperamylasemia |
| TxGNN Prediction Score | 0.9951 |
| Evidence Level | L5 |
| Philippines Market Status | Listed in the Philippine National Formulary (PNF entries: 1) – FDA Philippines registration status is not included in this data |
| Number of PNF Entries | 1 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for ceftazidime: "Ceftazidime is a bactericidal agent that acts by inhibition of bacterial cell wall synthesis. Ceftazidime has activity in the presence of some beta-lactamases, both penicillinases and cephalosporinases, of Gram-negative and Gram-positive bacteria." ([DailyMed: ceftazidime prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=112c5457-8d71-49f5-b531-9761d7d38c93), label version 2026-08-03; accessed 2026-11-19.) Ceftazidime is known as a beta-lactam antibiotic that inhibits bacterial cell wall synthesis.

Hyperamylasemia is a biochemical finding (raised serum amylase) and has no direct antibacterial target. No plausible mechanistic link between ceftazidime and this condition could be identified, and the high model score is most likely an artifact of the model rather than a sign of real therapeutic benefit. The prediction should therefore be treated as a hypothesis only.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

<!-- review:begin ph-lt-20261225-ceftazidime-1 -->

## Clinical Trials Registered in the Philippines

This table lists interventional clinical trials registered on ClinicalTrials.gov that name Ceftazidime as a studied intervention and that have at least one trial site in the Philippines. It is not the same as the “Clinical Trial Evidence” section on this page: that section covers trials of the indications predicted by the model, with no country filter, while this table answers whether this drug has registered trials in the Philippines. Trial titles and site names are quoted from the registry entry and are not translated. A registered trial is not evidence that the drug works for that indication, and it does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial site in the Philippines | Period |
|------|------|------|------|------|------|------|
| [NCT01808092](https://clinicaltrials.gov/study/NCT01808092) | A Study Comparing Ceftazidime-Avibactam Versus Meropenem in Hospitalized Adults With Nosocomial Pneumonia | Phase 3 | Completed | 969 | Research Site | 2013-04 – 2016-01 |
| [NCT01644643](https://clinicaltrials.gov/study/NCT01644643) | Ceftazidime-Avibactam for the Treatment of Infections Due to Ceftazidime Resistant Pathogens | Phase 3 | Completed | 345 | Research Site | 2013-01 – 2014-09 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]Philippines AND AREA[StudyType]INTERVENTIONAL); 2 trials found, 2 shown, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end ph-lt-20261225-ceftazidime-1 -->

## Philippines Market Information

<!-- licenses:begin -->

| PNF entry (active ingredient) | Routes in the PNF |
|------|------|
| Ceftaxidime (Ceftazidime) | Injection |

Source: Philippine National Formulary (PNF) Essential Medicines List, 8th Edition (as of 2 November 2022). PNF entries are formulary listings, not FDA Philippines registrations; FDA Philippines registration status is not included in this data.

<!-- licenses:end -->

## Safety Considerations

- **Conditions listed as contraindications in the reference data** (not label text): kidney disease, pyoureter, liver disease, gallbladder disease, blood coagulation disease, Clostridium difficile colitis, perinatal necrotizing enterocolitis, congenital prothrombin deficiency.
- **Drug Interactions** (100 interactions identified; main examples):
  - Moderate: amphotericin B (including cholesteryl sulfate, lipid complex and liposomal forms), kanamycin, neomycin, streptomycin, picosulfuric acid.
  - Unknown severity: calcitriol, pantoprazole, doxycycline, morphine, metformin, omeprazole, sucralfate, lansoprazole, vancomycin, atropine, lactulose, triamcinolone.

Please refer to the package insert for full safety information, as local label warnings were not available.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no supporting trials or publications and no plausible mechanism, so the evidence level is L5 and there is no basis to advance it.

**To proceed, the following is needed:**
- A credible mechanistic hypothesis linking ceftazidime to hyperamylasemia
- Any clinical or preclinical studies directly examining this condition
- Local package insert warnings and contraindications
- Mechanism of action data

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Philippine National Formulary (PNF) data. Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: ceftazidime prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=112c5457-8d71-49f5-b531-9761d7d38c93) |
| 2026-12-25 | Registered trials in the Philippines: 2 (selected from ClinicalTrials.gov by the country of the trial site) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

