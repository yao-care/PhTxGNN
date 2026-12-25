---
layout: default
title: Methotrexate
parent: Model Prediction Only (L5)
nav_order: 227
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-20
monitor_inn: "Methotrexate"
predicted_indications: ["pulmonary blastoma", "primary pulmonary lymphoma", "well-differentiated fetal adenocarcinoma of the lung", "Hodgkins lymphoma", "rhabdomyosarcoma (disease)", "parameningeal embryonal rhabdomyosarcoma", "botryoid-type embryonal rhabdomyosarcoma of the vagina"]
description: "Methotrexate: predicted new indication Pulmonary blastoma (evidence level L5). In the Philippines: 1 PNF entry"
---

# Methotrexate
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **7** 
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

## Methotrexate: Pulmonary blastoma
{: .text-alpha }

## One-Sentence Summary

Methotrexate is an established antifolate chemotherapy and immunosuppressant, used for acute lymphoblastic leukemia, lymphomas, rheumatoid arthritis and psoriasis.
The TxGNN model predicts it may be effective for **pulmonary blastoma**, but there are currently **0 clinical trials** and **0 publications** supporting this specific prediction, so it rests on the model score alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Pulmonary blastoma |
| TxGNN Prediction Score | 0.9945 |
| Evidence Level | L5 (model prediction only) |
| Philippines Market Status | Listed in the Philippine National Formulary (PNF entries: 1) – FDA Philippines registration status is not included in this data |
| Number of PNF Entries | 1 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for methotrexate: "Methotrexate inhibits dihydrofolic acid reductase. Dihydrofolates must be reduced to tetrahydrofolates by this enzyme before they can be utilized as carriers of one-carbon groups in the synthesis of purine nucleotides and thymidylate." ([DailyMed: Jylamvo (methotrexate) prescribing information, SHORLA ONCOLOGY INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=96e931f5-51ae-4bdf-a441-bb0dd26d4c0e), label version 2026-11-05; accessed 2026-11-19.) Based on known pharmacology, methotrexate is a dihydrofolate reductase (DHFR) inhibitor. It blocks folate-dependent DNA synthesis, so it is most active against rapidly dividing cells. Its efficacy in leukemia and lymphoma is well established.

Pulmonary blastoma is a rare, aggressive lung tumor made of rapidly proliferating cells. In principle, an antifolate could act on it. However, the only support for this link is the high TxGNN score (0.9945). There are no trials or publications specific to pulmonary blastoma, so the mechanistic argument is general and untested for this tumor.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available.

---

<!-- review:begin ph-lt-20261225-methotrexate-1 -->

## Clinical Trials Registered in the Philippines

This table lists interventional clinical trials registered on ClinicalTrials.gov that name Methotrexate as a studied intervention and that have at least one trial site in the Philippines. It is not the same as the “Clinical Trial Evidence” section on this page: that section covers trials of the indications predicted by the model, with no country filter, while this table answers whether this drug has registered trials in the Philippines. Trial titles and site names are quoted from the registry entry and are not translated. A registered trial is not evidence that the drug works for that indication, and it does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial site in the Philippines | Period |
|------|------|------|------|------|------|------|
| [NCT02187055](https://clinicaltrials.gov/study/NCT02187055) | An Efficacy And Safety Study Evaluating Tofacitinib With And Without Methotrexate Compared To Adalimumab With Methotrexate | Phase 4 | Completed | 1152 | Mary Mediatrix Medical Center · Brokenshire Integrated Health Ministries, Inc. · Iloilo Doctors' Hospital, Inc and 7 more | 2014-08 – 2016-12 |
| [NCT02831855](https://clinicaltrials.gov/study/NCT02831855) | Methotrexate Withdrawal Study of Tofacitinib Modified Release Formulation in Subjects With Rheumatoid Arthritis | Phase 4 | Completed | 694 | Mary Mediatrix Medical Center · Far Eastern University - Nicanor Reyes Medical Foundation, Marian Medical Arts Bldg | 2016-09-01 – 2018-12-17 |
| [NCT00422227](https://clinicaltrials.gov/study/NCT00422227) | Study Comparing Etanercept With Usual DMARD Therapy in Subjects With Rheumatoid Arthritis in the Asia Pacific Region | Phase 4 | Completed | 300 | Cebu · Makati City · Manila and 1 more | 2007-06 – 2009-03 |
| [NCT01061736](https://clinicaltrials.gov/study/NCT01061736) | Evaluation of Sarilumab (SAR153191/REGN88) on Top of Methotrexate in Rheumatoid Arthritis Patients | Phase 2/3 | Completed | 1675 | Investigational Site Number 608003 · Investigational Site Number 608001 · Investigational Site Number 608002 | 2010-03 – 2013-10 |
| [NCT01007435](https://clinicaltrials.gov/study/NCT01007435) | A Study of Tocilizumab as Monotherapy and in Combination With Methotrexate Versus Methotrexate in Patients With Early Moderate to Severe Rheumatoid Ar… | Phase 3 | Completed | 1162 | Philippine General Hospital; Rheumatology · Jose Reyes Memorial Medical Center · Uni of Santo Tomas Hospital; Rheumatology | 2009-10-31 – 2014-01-28 |
| [NCT00264537](https://clinicaltrials.gov/study/NCT00264537) | A Study of the Safety and Efficacy of Golimumab in Subjects With Rheumatoid Arthritis That Are Methotrexate-naive | Phase 3 | Completed | 637 | Cebu · Manila · Quezon | 2005-12 – 2012-06 |
| [NCT01856478](https://clinicaltrials.gov/study/NCT01856478) | LUX-Head&Neck 3: Afatinib (BIBW2992) Versus Methotrexate for the Treatment of Recurrent and/or Metastatic Head and Neck Squamous Cell Cancer After Pla… | Phase 3 | Completed | 340 | Perpetual Succour Hospital (Cebu) · St. Luke's Medical Center | 2013-06-07 – 2024-10-02 |
| [NCT01984099](https://clinicaltrials.gov/study/NCT01984099) | RCT on the Efficacy of Methotrexate for the Prevention of GTD | Phase 3 | Completed | 99 | Philippine General Hospital, University of the Philippines Manila | 2011-12 – 2013-08 |
| [NCT01909427](https://clinicaltrials.gov/study/NCT01909427) | An Efficacy And Safety Study of CNTO 6785 In Participants With Active Rheumatoid Arthritis Despite Methotrexate Therapy | Phase 2 | Completed | 257 | Cebu · Iloilo City · Lipa City and 1 more | 2013-06 – 2015-05 |
| [NCT06555497](https://clinicaltrials.gov/study/NCT06555497) | Topical 1% Methotrexate Gel Versus Clobetasol Propionate in Patients With Psoriasis | Early Phase 1 | Completed | 2 | Dr. Jose N. Rodriguez Memorial Hospital and Sanitarium | 2022-01-01 – 2023-12-31 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]Philippines AND AREA[StudyType]INTERVENTIONAL); 10 trials found, 10 shown, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end ph-lt-20261225-methotrexate-1 -->

## Philippines Market Information

<!-- licenses:begin -->

| PNF entry (active ingredient) | Routes in the PNF |
|------|------|
| Methotrexate | Oral, Injection |

Source: Philippine National Formulary (PNF) Essential Medicines List, 8th Edition (as of 2 November 2022). PNF entries are formulary listings, not FDA Philippines registrations; FDA Philippines registration status is not included in this data.

<!-- licenses:end -->

---

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Conventional cytotoxic (antimetabolite, antifolate class) |
| Myelosuppression Risk | High (leukopenia, thrombocytopenia and anemia are recognized risks; the safety data also lists these as contraindicated conditions) |
| Emetogenicity Classification | Low to moderate (higher at high doses) |
| Monitoring Items | CBC with differential, liver function, renal function (renal clearance is critical for methotrexate), and pulmonary symptoms |
| Handling Protection | Must follow cytotoxic drug handling regulations. Please also refer to the package insert warnings and precautions. |

---

## Safety Considerations

- **Conditions flagged as contraindications (not taken from label text):** liver failure, liver disease, kidney disease, gallbladder disease, thrombocytopenia, leukopenia, anemia (including macrocytic anemia), interstitial lung disease, pulmonary fibrosis, peptic and gastric ulcer, ulcerative colitis, inflammatory bowel disease, stomatitis, immune system disease, substance abuse/dependence, and pyoureter. Notably, the lung-related items (interstitial lung disease, pulmonary fibrosis) matter for a lung tumor indication.
- **Drug Interactions:** 100 interactions were recorded, and the 20 reviewed include these major ones:
  - Rabeprazole (Major)
  - Amoxicillin (Major)
  - Acetylsalicylic acid (Major)
  
  Moderate interactions include corticosteroids (hydrocortisone, dexamethasone, betamethasone, budesonide, triamcinolone), tetracyclines (doxycycline, tetracycline), clarithromycin, amphotericin B, mesalazine, balsalazide, pioglitazone, acarbose and bupropion.
- Label-based warnings and contraindications from the Philippines package insert were not available. Please refer to the package insert.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a model score alone (L5), with no trials, no literature and no tumor-specific mechanistic evidence for pulmonary blastoma.

<!-- review:begin ph-lic-20261031-methotrexate-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The prediction rests on a model score alone (L5), with no trials, no literature and no tumor-specific mechanistic evidence for pulmonary blastoma. The only Philippines registration is cancelled, and methotrexate has significant toxicity, including pulmonary toxicity." Removed: it said the PNF entries were cancelled, discontinued, or not current, which did not match the PNF data (the Philippine National Formulary as of 2026-10-31). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261031-methotrexate-1 -->

**To proceed, the following is needed:**
- Case reports, series or preclinical data on methotrexate in pulmonary blastoma, or a clear mechanistic rationale for this tumor
- Detailed mechanism of action data (MOA) from a curated source
- The Philippines package insert (warnings and contraindications)
- A review of other predicted indications that have more evidence, such as Hodgkin lymphoma and rhabdomyosarcoma (both L2), which may be better candidates to pursue first

<!-- review:begin ph-lic-20261106-methotrexate-2 -->

> **Review correction (2026-11-24)**: Originally stated: "The Philippines package insert (warnings and contraindications) and the status of any valid methotrexate registration" Removed: the number or status of PNF entries stated here did not match the PNF data (the Philippine National Formulary as of 2026-11-06). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261106-methotrexate-2 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Philippine National Formulary (PNF) data. Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The only Philippines registration is cancelled, and methotrexate has significant toxicity, including pulmonary toxicity" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-24 | Removed: "and the status of any valid methotrexate registration" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Jylamvo (methotrexate) prescribing information, SHORLA ONCOLOGY INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=96e931f5-51ae-4bdf-a441-bb0dd26d4c0e) |
| 2026-12-25 | Registered trials in the Philippines: 10 (selected from ClinicalTrials.gov by the country of the trial site) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

