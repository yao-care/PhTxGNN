---
layout: default
title: Delamanid
parent: Model Prediction Only (L5)
nav_order: 101
evidence_level: L5
indication_count: 1
monitor_inn: "Delamanid"
predicted_indications: ["allergic urticaria"]
last_modified_at: 2026-11-20
description: "Delamanid: predicted new indication Allergic urticaria (evidence level L5). In the Philippines: 1 PNF entry"
---

# Delamanid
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

## Delamanid: Nitroimidazole antimycobacterial → allergic urticaria
{: .text-alpha }

## One-Sentence Summary

Delamanid is an antimycobacterial drug used against tuberculosis. The TxGNN model predicts it may be relevant for **allergic urticaria**, but no clinical trials and only **1 publication** (a case report about a different drug) are linked to this prediction, so the evidence is very weak.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Allergic urticaria |
| TxGNN Prediction Score | 0.9956 |
| Evidence Level | L5 |
| Philippines Market Status | Listed in the Philippine National Formulary (PNF entries: 1) – FDA Philippines registration status is not included in this data |
| Number of PNF Entries | 1 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of delamanid as: Mycobacterium tuberculosis H37Rv inhibitor ([ChEMBL CHEMBL218650 (delamanid): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL218650), CC BY-SA 3.0; accessed 2026-11-19.) It is known as an antimycobacterial agent, but this does not explain any effect on allergic urticaria.

No credible mechanistic link between delamanid's antimycobacterial action and allergic urticaria was identified. The high TxGNN score (0.9956) is most likely an artifact of the model's network-based patterns rather than a true therapeutic signal. The only publication found describes urticaria *caused by* another antibiotic (piperacillin-tazobactam); it concerns a different drug and an adverse reaction, not a treatment effect. This prediction should be regarded as likely spurious.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [38800261](https://pubmed.ncbi.nlm.nih.gov/38800261/) | 2024 | Case report | Cureus | Piperacillin-tazobactam-induced urticaria and angioedema in a 35-year-old man; concerns a different drug and an adverse reaction, not delamanid or a therapeutic effect |

<!-- review:begin ph-lt-20261225-delamanid-1 -->

## Clinical Trials Registered in the Philippines

This table lists interventional clinical trials registered on ClinicalTrials.gov that name Delamanid as a studied intervention and that have at least one trial site in the Philippines. It is not the same as the “Clinical Trial Evidence” section on this page: that section covers trials of the indications predicted by the model, with no country filter, while this table answers whether this drug has registered trials in the Philippines. Trial titles and site names are quoted from the registry entry and are not translated. A registered trial is not evidence that the drug works for that indication, and it does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial site in the Philippines | Period |
|------|------|------|------|------|------|------|
| [NCT03568383](https://clinicaltrials.gov/study/NCT03568383) | Protecting Households On Exposure to Newly Diagnosed Index Multidrug-Resistant Tuberculosis Patients | Phase 3 | Completed | 5832 | TB HIV Innovations and Clinical Research Foundation Corp. | 2019-06-13 – 2026-11-17 |
| [NCT01424670](https://clinicaltrials.gov/study/NCT01424670) | Safety and Efficacy Trial of Delamanid for 6 Months in Participants With Multidrug-resistant Tuberculosis | Phase 3 | Completed | 511 | Dasmariñas · Quezon City · Makati City | 2011-09-02 – 2016-07-04 |
| [NCT00685360](https://clinicaltrials.gov/study/NCT00685360) | A Trial to Evaluate OPC 67683 in Participants With Pulmonary Sputum Culture-positive, Multidrug-resistant Tuberculosis (TB) | Phase 2 | Completed | 481 | Tropical Disease Foundation | 2008-05-08 – 2010-06-11 |
| [NCT03828201](https://clinicaltrials.gov/study/NCT03828201) | Efficacy and Tolerability of Bedaquiline, Delamanid, Levofloxacin, Linezolid, and Clofazimine to Treat MDR-TB | Phase 2 | Active Not Recruiting | 271 | TB-HIV Innovations & Clinical Research Foundation Corp | 2022-06-07 – 2027-05 |
| [NCT02573350](https://clinicaltrials.gov/study/NCT02573350) | A Trial to Evaluate Safety, Tolerability, and Efficacy of Orally Administered OPC-67683 | Phase 2 | Completed | 213 | Tropical Disease Foundation | 2009-03-26 – 2011-10-27 |
| [NCT05007821](https://clinicaltrials.gov/study/NCT05007821) | Linezolid Dosing Strategies in Drug-Resistant TB | Phase 2 | Completed | 138 | De La Salle Health Science Institute Angelo King Medical Research Center (DLSHSI-AKMRC) (Site ID: 31981) | 2022-09-27 – 2026-01-13 |
| [NCT05971602](https://clinicaltrials.gov/study/NCT05971602) | Efficacy and Safety Evaluation of Two to Four Months of Treatment With the Combination Regimens of DBOS and PBOS in Adults With Pulmonary Tuberculosis | Phase 2 | Terminated | 93 | Tropical Disease Foundation · Lung Center of the Philippines · Silang Specialist Medical Center | 2023-07-26 – 2025-02-06 |
| [NCT01859923](https://clinicaltrials.gov/study/NCT01859923) | A 6-Month Safety, Efficacy, and Pharmacokinetic (PK) Trial of Delamanid in Pediatric Participants With Multidrug Resistant Tuberculosis (MDR-TB) | Phase 2 | Completed | 37 | De La Salle Health Sciences Institute · Lung Center of the Philippines | 2013-07-20 – 2020-01-13 |
| [NCT01856634](https://clinicaltrials.gov/study/NCT01856634) | Pharmacokinetic and Safety Trial to Determine the Appropriate Dose for Pediatric Patients With Multidrug Resistant Tuberculosis | Phase 1 | Completed | 37 | De La Salle Health Sciences Institute | 2013-06-14 – 2017-12-28 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]Philippines AND AREA[StudyType]INTERVENTIONAL); 9 trials found, 9 shown, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end ph-lt-20261225-delamanid-1 -->

## Philippines Market Information

<!-- licenses:begin -->

| PNF entry (active ingredient) | Routes in the PNF |
|------|------|
| Delamanid | Oral |

Source: Philippine National Formulary (PNF) Essential Medicines List, 8th Edition (as of 2 November 2022). PNF entries are formulary listings, not FDA Philippines registrations; FDA Philippines registration status is not included in this data.

<!-- licenses:end -->

## Safety Considerations

Please refer to the package insert for safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a model score alone. No study tests delamanid in allergic urticaria, no mechanistic link is apparent, and the single publication is unrelated to the drug's therapeutic use.

**To proceed, the following is needed:**
- Mechanism of action data for delamanid
- Package insert warnings and contraindications from DOH-FDA Philippines (a blocking gap for safety screening)
- Any direct preclinical or clinical evidence of delamanid in allergic urticaria

<!-- review:begin ph-lic-20261106-delamanid-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Any direct preclinical or clinical evidence of delamanid in allergic urticaria / Clarification of the local licence record (dosage form and approved indication are missing)" Removed: its description of the Philippine products did not match the PNF data (the Philippine National Formulary as of 2026-11-06). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261106-delamanid-1 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Philippine National Formulary (PNF) data. Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "Clarification of the local licence record (dosage form and approved indication are missing)" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available for delamanid" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL218650 (delamanid): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL218650) |
| 2026-12-25 | Registered trials in the Philippines: 9 (selected from ClinicalTrials.gov by the country of the trial site) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

