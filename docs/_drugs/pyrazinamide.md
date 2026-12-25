---
layout: default
title: Pyrazinamide
parent: Model Prediction Only (L5)
nav_order: 287
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-20
description: "Pyrazinamide: predicted new indication Infectious otitis media (evidence level L5). Approved use: Pulmonary tuberculosis, meningeal tuberculosis, tuberculous meningitis"
monitor_inn: "Pyrazinamide"
predicted_indications: ["infectious otitis media", "middle ear disease", "otosalpingitis", "chronic otitis media", "suppurative otitis media", "non-suppurative otitis media", "middle ear cholesterol granuloma", "allergic otitis media", "Lyme disease", "infectious otitis interna"]
---

# Pyrazinamide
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

## Pyrazinamide: From Tuberculosis to Infectious Otitis Media
{: .text-alpha }

## One-Sentence Summary

Pyrazinamide is an anti-tuberculosis drug, originally used for pulmonary tuberculosis and tuberculous meningitis.
The TxGNN model predicts it may be effective for **infectious otitis media**, but there are currently **no clinical trials** and **no publications** directly supporting this prediction. This is a model-only (L5) signal, and the evidence for the related middle ear conditions is limited to case reports of tuberculous ear infection.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Pulmonary tuberculosis, meningeal tuberculosis, tuberculous meningitis (the license record has no approved indication text) |
| Predicted New Indication | Infectious otitis media |
| TxGNN Prediction Score | 0.9996 |
| Evidence Level | L5 |
| Philippines Market Status | Listed in the Philippine National Formulary (PNF entries: 3) – FDA Philippines registration status is not included in this data |
| Number of PNF Entries | 3 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of pyrazinamide as: Fatty acid synthase inhibitor; 70S ribosome inhibitor ([ChEMBL CHEMBL614 (pyrazinamide): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL614), CC BY-SA 3.0; accessed 2026-11-19.) Based on known information, pyrazinamide is a first-line anti-tuberculosis agent. It is a prodrug that is converted to pyrazinoic acid by mycobacterial pyrazinamidase, so it acts specifically against *Mycobacterium tuberculosis*.

The prediction for infectious otitis media is therefore hard to support mechanistically. Pyrazinamide has no activity against the usual causes of otitis media (*S. pneumoniae*, *H. influenzae*, *M. catarrhalis*). The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

The other highly ranked ear-related predictions fall into two groups:
- **Tuberculous subset only:** Middle ear disease, chronic otitis media and suppurative otitis media have case reports where pyrazinamide was part of standard multidrug anti-TB therapy. This is an on-label use of the drug for extrapulmonary TB, not a new repurposing mechanism.
- **No plausible mechanism:** Otosalpingitis, non-suppurative otitis media, allergic otitis media, middle ear cholesterol granuloma and infectious otitis interna are driven by non-mycobacterial processes (Eustachian tube dysfunction, allergy, foreign-body reaction). They have no supporting data.

The Lyme disease prediction (rank 9) is a hypothesis only. The idea is that pyrazinamide targets dormant persister cells, and a similar concept has been discussed for *Borrelia*. The retrieved literature, however, concerns dapsone and a general review, not pyrazinamide data.

---

## Clinical Trial Evidence

Currently no related clinical trials registered for infectious otitis media or for any of the other top-ranked predictions.

---

## Literature Evidence

There is no literature for the top prediction (infectious otitis media). The table below shows the most relevant publications retrieved for related predictions, all of which are low-tier evidence.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [26785789](https://pubmed.ncbi.nlm.nih.gov/26785789/) | 2013 | Case report | Int J Mycobacteriol | A 55-year-old woman with nasal and middle ear TB was treated with rifampicin, isoniazid and pyrazinamide for 9 months. No recurrence after one year. |
| [15168420](https://pubmed.ncbi.nlm.nih.gov/15168420/) | 2004 | Case report | Am J Kidney Dis | Tuberculous otitis media in a renal transplant recipient, diagnosed after recurrent chronic otitis media was treated repeatedly with empiric antibiotics. |
| [41783873](https://pubmed.ncbi.nlm.nih.gov/41783873/) | 2026 | Case report | Cureus | Tuberculous otitis media is rare and often diagnosed late. The report describes a case presenting with otorrhea. |
| [8011030](https://pubmed.ncbi.nlm.nih.gov/8011030/) | 1994 | Case series | Laryngo-Rhino-Otologie | Twelve patients had tuberculosis first found in the head and neck area, one of them in the middle ear. |
| [2527907](https://pubmed.ncbi.nlm.nih.gov/2527907/) | 1989 | Review | Infect Dis Clin North Am | A general review of new uses for older antibiotics, including pyrazinamide. It is not specific to ear disease or Lyme disease. |
| [21439219](https://pubmed.ncbi.nlm.nih.gov/21439219/) | 2011 | Animal study | J Am Assoc Lab Anim Sci | Torticollis occurred in some TB-infected mice, including some on pyrazinamide-containing regimens. Not relevant to human ear disease. |

---

<!-- review:begin ph-lt-20261225-pyrazinamide-1 -->

## Clinical Trials Registered in the Philippines

This table lists interventional clinical trials registered on ClinicalTrials.gov that name Pyrazinamide as a studied intervention and that have at least one trial site in the Philippines. It is not the same as the “Clinical Trial Evidence” section on this page: that section covers trials of the indications predicted by the model, with no country filter, while this table answers whether this drug has registered trials in the Philippines. Trial titles and site names are quoted from the registry entry and are not translated. A registered trial is not evidence that the drug works for that indication, and it does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial site in the Philippines | Period |
|------|------|------|------|------|------|------|
| [NCT03474198](https://clinicaltrials.gov/study/NCT03474198) | Two-month Regimens Using Novel Combinations to Augment Treatment Effectiveness for Drug-sensitive Tuberculosis | Phase 2/3 | Completed | 675 | Perpetual Succour Hospital · De La Salle Health Sciences Institute · Lung Center Philippines and 3 more | 2018-03-21 – 2022-01-20 |
| [NCT03338621](https://clinicaltrials.gov/study/NCT03338621) | Trial to Evaluate the Efficacy, Safety and Tolerability of BPaMZ in Drug-Sensitive (DS-TB) Adult Patients and Drug-Resistant (DR-TB) Adult Patients | Phase 2/3 | Completed | 455 | Lung Center of Philippines · Tropical Disease Foundation | 2018-07-30 – 2022-06-10 |
| [NCT00130247](https://clinicaltrials.gov/study/NCT00130247) | Tuberculosis Treatment Shortening Trial | Phase 3 | Completed | 394 | Makati Medical Center | 2002-04-08 – 2008-11-28 |
| [NCT02342886](https://clinicaltrials.gov/study/NCT02342886) | Shortening Treatment by Advancing Novel Drugs | Phase 3 | Completed | 284 | Philippine General Hospital · Vincent Balang · Lung Center of Philippines | 2015-02 – 2018-05 |
| [NCT07595042](https://clinicaltrials.gov/study/NCT07595042) | A Trial of Stratified Patient-Centered Treatment Regimens for Active TB (SPECTRA-TB) | Phase 2 | Not Yet Recruiting | 900 | TB HIV Innovations and Clinical Research Foundation Corp. (Site #: 31981) | 2027-06-30 – 2030-10-23 |
| [NCT06192160](https://clinicaltrials.gov/study/NCT06192160) | Trial of Novel Regimens for the Treatment of Pulmonary Tuberculosis | Phase 2 | Suspended | 341 | 31981, TB HIV Innovations and Clinical Research Foundation Corp. | 2025-03-11 – 2028-01-03 |
| [NCT05383742](https://clinicaltrials.gov/study/NCT05383742) | Trial of a Six-Month Regimen of High-Dose Rifampicin, High-Dose Isoniazid, Linezolid, and Pyrazinamide Versus a Standard Nine-Month Regimen for the Tr… | Phase 2 | Recruiting | 330 | TB HIV Innovations and Clinical Research Foundation Corp (Site ID: 31981) | 2023-12-07 – 2030-03-05 |
| [NCT04504851](https://clinicaltrials.gov/study/NCT04504851) | Rosuvastatin Evaluation as a Tuberculosis Treatment Adjunct | Phase 2 | Unknown | 154 | Tropical Disease Foundation · De La Salle Health Sciences Institute · Lung Center Philippines | 2020-08-12 – 2021-03-31 |
| [NCT05971602](https://clinicaltrials.gov/study/NCT05971602) | Efficacy and Safety Evaluation of Two to Four Months of Treatment With the Combination Regimens of DBOS and PBOS in Adults With Pulmonary Tuberculosis | Phase 2 | Terminated | 93 | Tropical Disease Foundation · Lung Center of the Philippines · Silang Specialist Medical Center | 2023-07-26 – 2025-02-06 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]Philippines AND AREA[StudyType]INTERVENTIONAL); 9 trials found, 9 shown, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end ph-lt-20261225-pyrazinamide-1 -->

## Philippines Market Information

<!-- licenses:begin -->

| PNF entry (active ingredient) | Routes in the PNF |
|------|------|
| Pyrazinamide | Oral |
| Isoniazid + Rifampicin + Pyrazinamide | Oral |
| Isoniazid + Rifampicin + Pyrazinamide + Ethambutol | Oral |

Source: Philippine National Formulary (PNF) Essential Medicines List, 8th Edition (as of 2 November 2022). PNF entries are formulary listings, not FDA Philippines registrations; FDA Philippines registration status is not included in this data.

<!-- licenses:end -->

---

## Safety Considerations

Please refer to the package insert for safety information. Label warnings and contraindications were not available for this report.

- **Disease associations from the knowledge graph (not label text):** The knowledge graph links pyrazinamide with possible contraindications in liver failure and acute liver failure, liver disease, hepatitis, porphyria (including inherited porphyria and porphyrin metabolism disease), gout, diabetes mellitus, diabetic ketoacidosis, gallbladder disease, peripheral neuropathy and other peripheral nervous system disease, substance abuse or dependence, and slow acetylator status. These should be confirmed against an authoritative label.
- **Drug Interactions:** 56 interactions were identified. Two are rated Moderate: picosulfuric acid and naltrexone. Others, such as streptomycin, metronidazole, prednisone, amphotericin B, omeprazole, pantoprazole and morphine, have no assigned severity level.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
- The top prediction rests on a model score alone, with no trials or literature. The drug has no plausible activity against common otitis media pathogens.
- The only supporting evidence is case reports of tuberculous ear infection, which are already covered by pyrazinamide's standard use in TB.

<!-- review:begin ph-lic-20261106-pyrazinamide-2 -->

> **Review correction (2026-11-24)**: Originally stated: "The only supporting evidence is case reports of tuberculous ear infection, which are already covered by pyrazinamide's standard use in TB. In addition, the Philippines registration is cancelled." Removed: it said the PNF entries were cancelled, discontinued, or not current, which did not match the PNF data (the Philippine National Formulary as of 2026-11-06). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261106-pyrazinamide-2 -->

**To proceed, the following is needed:**
- Mechanism of action data and a clear rationale for any non-tuberculous ear indication.
- The package insert warnings and contraindications from the DOH-FDA Philippines, which are needed for safety screening.
- If the interest is TB of the ear, a focused review of extrapulmonary TB guidelines, since this is an existing use and not a repurposing opportunity.
- Any further exploration of the Lyme disease hypothesis would need laboratory data on pyrazinamide against *Borrelia* first.

<!-- review:begin ph-lic-20261031-pyrazinamide-1 -->

> **Review correction (2026-11-24)**: Originally stated: "If the interest is TB of the ear, a focused review of extrapulmonary TB guidelines, since this is an existing use and not a repurposing opportunity. / Confirmation of the current Philippines registration status, since the only record is cancelled." Removed: it said the PNF entries were cancelled, discontinued, or not current, which did not match the PNF data (the Philippine National Formulary as of 2026-10-31). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261031-pyrazinamide-1 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Philippine National Formulary (PNF) data. Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "Confirmation of the current Philippines registration status, since the only record is cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-24 | Removed: "In addition, the Philippines registration is cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL614 (pyrazinamide): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL614) |
| 2026-12-25 | Registered trials in the Philippines: 9 (selected from ClinicalTrials.gov by the country of the trial site) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

