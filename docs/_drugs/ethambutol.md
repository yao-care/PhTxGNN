---
layout: default
title: Ethambutol
parent: Model Prediction Only (L5)
nav_order: 132
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-12
description: "Ethambutol: predicted new indication Epiglottitis (evidence level L5). Approved use: Pulmonary tuberculosis"
monitor_inn: "Ethambutol"
predicted_indications: ["epiglottitis", "laryngitis", "meningococcal infection", "peritonitis", "infectious otitis media"]
---

# Ethambutol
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

## Ethambutol: From Pulmonary Tuberculosis to Epiglottitis
{: .text-alpha }

## One-Sentence Summary

Ethambutol is an anti-mycobacterial drug originally used to treat pulmonary tuberculosis.
The TxGNN model predicts it may be effective for **epiglottitis**,
but there are **0 clinical trials** and only **1 publication** (a case series on laryngeal tuberculosis) behind this prediction, so the evidence is very weak.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Pulmonary tuberculosis |
| Predicted New Indication | Epiglottitis |
| TxGNN Prediction Score | 0.9990 |
| Evidence Level | L5 |
| Philippines Market Status | Listed in the Philippine National Formulary (PNF entries: 3) – FDA Philippines registration status is not included in this data |
| Number of PNF Entries | 3 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of ethambutol as: Arabinosyltransferase A inhibitor ([ChEMBL CHEMBL3140361 (ethambutol hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3140361), CC BY-SA 3.0; accessed 2026-12-01.) Based on known information, ethambutol is an anti-mycobacterial agent used as part of multi-drug tuberculosis regimens, and its efficacy in pulmonary tuberculosis is established.

The only linked publication is a case series of 41 patients with laryngeal tuberculosis, in which the epiglottis was one of the affected sites. This points to tuberculous involvement of the upper airway, not to epiglottitis in general. Typical epiglottitis is bacterial (for example, *Haemophilus influenzae* type b), and there is no plausible mechanism by which ethambutol would act against it. The very high TxGNN score most likely reflects the network proximity of TB-related laryngeal disease and is not a validated signal. At best, the prediction applies to tuberculous epiglottic involvement, which is the approved anti-TB use at a different site rather than true repurposing.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [2806495](https://pubmed.ncbi.nlm.nih.gov/2806495/) | 1989 | Case series | The European Respiratory Journal | 41 cases of laryngeal tuberculosis (1975–1985). All had current or prior pulmonary TB. The epiglottis was the second most frequently affected site. Patients were treated with isoniazid, rifampicin, ethambutol and other agents. |

<!-- review:begin ph-lt-20261225-ethambutol-1 -->

## Clinical Trials Registered in the Philippines

This table lists interventional clinical trials registered on ClinicalTrials.gov that name Ethambutol as a studied intervention and that have at least one trial site in the Philippines. It is not the same as the “Clinical Trial Evidence” section on this page: that section covers trials of the indications predicted by the model, with no country filter, while this table answers whether this drug has registered trials in the Philippines. Trial titles and site names are quoted from the registry entry and are not translated. A registered trial is not evidence that the drug works for that indication, and it does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial site in the Philippines | Period |
|------|------|------|------|------|------|------|
| [NCT03474198](https://clinicaltrials.gov/study/NCT03474198) | Two-month Regimens Using Novel Combinations to Augment Treatment Effectiveness for Drug-sensitive Tuberculosis | Phase 2/3 | Completed | 675 | Perpetual Succour Hospital · De La Salle Health Sciences Institute · Lung Center Philippines and 3 more | 2018-03-21 – 2022-01-20 |
| [NCT00130247](https://clinicaltrials.gov/study/NCT00130247) | Tuberculosis Treatment Shortening Trial | Phase 3 | Completed | 394 | Makati Medical Center | 2002-04-08 – 2008-11-28 |
| [NCT02342886](https://clinicaltrials.gov/study/NCT02342886) | Shortening Treatment by Advancing Novel Drugs | Phase 3 | Completed | 284 | Philippine General Hospital · Vincent Balang · Lung Center of Philippines | 2015-02 – 2018-05 |
| [NCT07595042](https://clinicaltrials.gov/study/NCT07595042) | A Trial of Stratified Patient-Centered Treatment Regimens for Active TB (SPECTRA-TB) | Phase 2 | Not Yet Recruiting | 900 | TB HIV Innovations and Clinical Research Foundation Corp. (Site #: 31981) | 2027-06-30 – 2030-10-23 |
| [NCT06192160](https://clinicaltrials.gov/study/NCT06192160) | Trial of Novel Regimens for the Treatment of Pulmonary Tuberculosis | Phase 2 | Suspended | 341 | 31981, TB HIV Innovations and Clinical Research Foundation Corp. | 2025-03-11 – 2028-01-03 |
| [NCT05383742](https://clinicaltrials.gov/study/NCT05383742) | Trial of a Six-Month Regimen of High-Dose Rifampicin, High-Dose Isoniazid, Linezolid, and Pyrazinamide Versus a Standard Nine-Month Regimen for the Tr… | Phase 2 | Recruiting | 330 | TB HIV Innovations and Clinical Research Foundation Corp (Site ID: 31981) | 2023-12-07 – 2030-03-05 |
| [NCT04504851](https://clinicaltrials.gov/study/NCT04504851) | Rosuvastatin Evaluation as a Tuberculosis Treatment Adjunct | Phase 2 | Unknown | 154 | Tropical Disease Foundation · De La Salle Health Sciences Institute · Lung Center Philippines | 2020-08-12 – 2021-03-31 |
| [NCT05971602](https://clinicaltrials.gov/study/NCT05971602) | Efficacy and Safety Evaluation of Two to Four Months of Treatment With the Combination Regimens of DBOS and PBOS in Adults With Pulmonary Tuberculosis | Phase 2 | Terminated | 93 | Tropical Disease Foundation · Lung Center of the Philippines · Silang Specialist Medical Center | 2023-07-26 – 2025-02-06 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]Philippines AND AREA[StudyType]INTERVENTIONAL); 8 trials found, 8 shown, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end ph-lt-20261225-ethambutol-1 -->

## Philippines Market Information

<!-- licenses:begin -->

| PNF entry (active ingredient) | Routes in the PNF |
|------|------|
| Ethambutol (as hydrochloride) | Oral |
| Isoniazid + Rifampicin + Ethambutol | Oral |
| Isoniazid + Rifampicin + Pyrazinamide + Ethambutol | Oral |

Source: Philippine National Formulary (PNF) Essential Medicines List, 8th Edition (as of 2 November 2022). PNF entries are formulary listings, not FDA Philippines registrations; FDA Philippines registration status is not included in this data.

<!-- licenses:end -->

## Safety Considerations

- **Contraindications flagged in the knowledge graph** (these come from the TxGNN knowledge graph, not from label text): kidney disease, pyoureter, gout, diabetic retinopathy, diabetic cataract, optic neuritis.
- **Drug Interactions**: 100 interactions were identified in total. Those rated Moderate include metronidazole, picosulfuric acid, naltrexone, rosuvastatin, simvastatin, tinidazole and aluminum hydroxide. Others, such as pantoprazole, omeprazole, lansoprazole, prednisone and morphine, have an unknown severity level.

Please also refer to the package insert for full safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
There are no clinical trials, the only supporting literature is a single case series on laryngeal tuberculosis, and no plausible mechanism links ethambutol to typical (bacterial) epiglottitis. The high model score is not backed by evidence.

<!-- review:begin ph-lic-20261106-ethambutol-2 -->

> **Review correction (2026-11-24)**: Originally stated: "The high model score is not backed by evidence. In addition, ethambutol is currently marketed in the Philippines, with 1 valid licence of 1." Removed: the number or status of PNF entries stated here did not match the PNF data (the Philippine National Formulary as of 2026-11-06). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261106-ethambutol-2 -->

**To proceed, the following is needed:**
- Mechanism of action data for ethambutol
- Package insert warnings and contraindications from the Philippine regulator
- Clarification of whether the question is tuberculous epiglottic involvement (already covered by standard anti-TB regimens) or epiglottitis of other causes
- Controlled clinical evidence, if the indication is to be pursued at all

<!-- review:begin ph-lic-20261031-ethambutol-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Controlled clinical evidence, if the indication is to be pursued at all / A review of the current registration status, since the only registration is cancelled" Removed: it said the PNF entries were cancelled, discontinued, or not current, which did not match the PNF data (the Philippine National Formulary as of 2026-10-31). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261031-ethambutol-1 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Philippine National Formulary (PNF) data. Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "A review of the current registration status, since the only registration is cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-24 | Removed: "In addition, ethambutol is currently marketed in the Philippines, with 1 valid licence of 1" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-12-01 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL3140361 (ethambutol hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3140361) |
| 2026-12-25 | Registered trials in the Philippines: 8 (selected from ClinicalTrials.gov by the country of the trial site) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

