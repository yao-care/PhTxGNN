---
layout: default
title: Epirubicin
parent: Model Prediction Only (L5)
nav_order: 128
evidence_level: L5
indication_count: 7
monitor_inn: "Epirubicin"
predicted_indications: ["primary pulmonary lymphoma", "well-differentiated fetal adenocarcinoma of the lung", "small cell lung carcinoma", "pulmonary blastoma", "lung mixed small cell and squamous cell carcinoma", "myeloid leukemia", "upper aerodigestive tract neoplasm"]
last_modified_at: 2026-11-24
description: "Epirubicin: predicted new indication primary pulmonary lymphoma (evidence level L5). In the Philippines: 1 PNF entry"
---

# Epirubicin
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

## Epirubicin: anthracycline topoisomerase II inhibitor → primary pulmonary lymphoma
{: .text-alpha }

## One-Sentence Summary

Epirubicin is an anthracycline cytotoxic chemotherapy drug that damages DNA and blocks topoisomerase II.
The TxGNN model predicts it may be useful for **primary pulmonary lymphoma**, with a score of 0.9971.
**No clinical trials** are registered for this disease, and the **6 publications** retrieved are general reviews, case reports, or studies of regimens for other lymphomas. The evidence is therefore still at the model-prediction stage.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | primary pulmonary lymphoma |
| TxGNN Prediction Score | 0.9971 |
| Evidence Level | L5 |
| Philippines Market Status | Listed in the Philippine National Formulary (PNF entries: 1) – FDA Philippines registration status is not included in this data |
| Number of PNF Entries | 1 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for epirubicin: "Epirubicin is an anthracycline cytotoxic agent. Although it is known that anthracyclines can interfere with a number of biochemical and biological functions within eukaryotic cells, the precise mechanisms of epirubicin's cytotoxic and/or antiproliferative properties have not been completely elucidated." ([DailyMed: Ellence (epirubicin hydrochloride) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0a03c798-a652-4895-b29c-3b521a89ba42), label version 2026-07-24; accessed 2026-11-19.) Epirubicin is known as an anthracycline (a doxorubicin epimer) that intercalates into DNA and inhibits topoisomerase II. Drugs of this class are components of several lymphoma regimens, including CHOP-like regimens and the VEBEP regimen used in Hodgkin lymphoma. This gives a plausible class-level link to lymphoma.

The link to primary pulmonary lymphoma is indirect, for three reasons:
- The retrieved literature mostly covers other lymphoma types, such as diffuse large B-cell lymphoma and pleural MALT lymphoma.
- The DLBCL regimens in that literature (R-CHOP, Pola-R-CHP) use doxorubicin, not epirubicin.
- No study in the data shows epirubicin being used or tested in primary pulmonary lymphoma itself.

The high TxGNN score is a computational prediction. It is not backed by direct clinical evidence for this disease.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [7686469](https://pubmed.ncbi.nlm.nih.gov/7686469/) | 1993 | Review | Drugs | Review of epirubicin pharmacology and its use across cancers; general background, not specific to pulmonary lymphoma |
| [1866500](https://pubmed.ncbi.nlm.nih.gov/1866500/) | 1991 | Case report | Rev Invest Clin | Case of primary non-Hodgkin lymphoma of the lung with pleural effusion; the only retrieved report on the disease itself, with no epirubicin link evident in the available abstract |
| [36237246](https://pubmed.ncbi.nlm.nih.gov/36237246/) | 2022 | Case report | Transl Cancer Res | Misdiagnosed primary MALT lymphoma of the pleura (a related but different site) |
| [39192408](https://pubmed.ncbi.nlm.nih.gov/39192408/) | 2024 | Cohort | Zhongguo Shi Yan Xue Ye Xue Za Zhi | Single-centre retrospective analysis of primary extranodal DLBCL in the rituximab era |
| [10526668](https://pubmed.ncbi.nlm.nih.gov/10526668/) | 1999 | Cohort | Cancer J Sci Am | Pilot study of the intensive VEBEP regimen plus radiotherapy in advanced Hodgkin disease |
| [40728626](https://pubmed.ncbi.nlm.nih.gov/40728626/) | 2025 | Cohort | Ann Hematol | Retrospective study of Pola-R-CHP in 117 DLBCL patients; the regimen contains doxorubicin, not epirubicin |

---

<!-- review:begin ph-lt-20261225-epirubicin-1 -->

## Clinical Trials Registered in the Philippines

This table lists interventional clinical trials registered on ClinicalTrials.gov that name Epirubicin as a studied intervention and that have at least one trial site in the Philippines. It is not the same as the “Clinical Trial Evidence” section on this page: that section covers trials of the indications predicted by the model, with no country filter, while this table answers whether this drug has registered trials in the Philippines. Trial titles and site names are quoted from the registry entry and are not translated. A registered trial is not evidence that the drug works for that indication, and it does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial site in the Philippines | Period |
|------|------|------|------|------|------|------|
| [NCT01358877](https://clinicaltrials.gov/study/NCT01358877) | A Study of Pertuzumab in Addition to Chemotherapy and Trastuzumab as Adjuvant Therapy in Participants With Human Epidermal Growth Receptor 2 (HER2)-Po… | Phase 3 | Completed | 4804 | University Of Santo Tomas · Rizal Medical Center · Veterans Memorial Medical Ctr | 2011-11-08 – 2024-11-28 |
| [NCT00625898](https://clinicaltrials.gov/study/NCT00625898) | BETH Study: Treatment of HER2 Positive Breast Cancer With Chemotherapy Plus Trastuzumab vs Chemotherapy Plus Trastuzumab Plus Bevacizumab | Phase 3 | Terminated | 3509 | Cebu Doctors University Hospital | 2008-04 – 2014-07 |
| [NCT06966700](https://clinicaltrials.gov/study/NCT06966700) | A Clinical Study of Sacituzumab Tirumotecan (Sac-TMT, MK-2870) in People With Breast Cancer (MK-2870-032) | Phase 3 | Recruiting | 2400 | Makati Medical Center ( Site 1609) · THE MEDICAL CITY ( Site 1602) | 2025-06-30 – 2034-12-29 |
| [NCT01966471](https://clinicaltrials.gov/study/NCT01966471) | A Study of Trastuzumab Emtansine (Kadcyla) Plus Pertuzumab (Perjeta) Following Anthracyclines in Comparison With Trastuzumab (Herceptin) Plus Pertuzum… | Phase 3 | Completed | 1846 | San Juan de Dios Hospital;Oncology Unit · East Avenue Medical Center | 2014-01-31 – 2021-06-04 |
| [NCT03556358](https://clinicaltrials.gov/study/NCT03556358) | Trial to Compare the Safety, Efficacy and Immunogenicity of TX05 With Herceptin® in HER2+ Early Breast Cancer | Phase 3 | Completed | 809 | Tanvex Investigational Site 1210 · Tanvex Investigational Site 1203 · Tanvex Investigational Site 1204 and 9 more | 2018-06-28 – 2021-02-04 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]Philippines AND AREA[StudyType]INTERVENTIONAL); 5 trials found, 5 shown, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end ph-lt-20261225-epirubicin-1 -->

## Philippines Market Information

<!-- licenses:begin -->

| PNF entry (active ingredient) | Routes in the PNF |
|------|------|
| Epirubicin (as hydrochloride) | Injection |

Source: Philippine National Formulary (PNF) Essential Medicines List, 8th Edition (as of 2 November 2022). PNF entries are formulary listings, not FDA Philippines registrations; FDA Philippines registration status is not included in this data.

<!-- licenses:end -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Conventional cytotoxic (anthracycline class) |
| Myelosuppression Risk | High (neutropenia and thrombocytopenia are expected; please refer to the package insert) |
| Emetogenicity Classification | Moderate to high, depending on dose |
| Monitoring Items | CBC with differential, liver and renal function, cardiac function (anthracycline cardiotoxicity) |
| Handling Protection | Must follow cytotoxic drug handling regulations |

---

## Safety Considerations

- **Drug Interactions**: Screening returned 100 potential interactions. Those shown in the data include:
  - **Major**: cimetidine, dolasetron.
  - **Moderate**: acarbose, famotidine, pioglitazone, loperamide, bupropion, clarithromycin, levofloxacin, minocycline, naltrexone, palonosetron.
  - **Minor**: metronidazole.

Please refer to the package insert for warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is high, but there are no registered trials. No retrieved study tests epirubicin in primary pulmonary lymphoma, and the related lymphoma literature mainly involves other drugs or other lymphoma types. Evidence therefore rests on model prediction alone (L5).

**To proceed, the following is needed:**
- Detailed mechanism of action data
- A targeted literature review of anthracycline use in primary pulmonary lymphoma, including epirubicin-specific reports
- Package insert warnings and contraindications from the Philippine regulator
- A comparison with current standard lymphoma regimens, weighing cardiotoxicity and myelosuppression

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Philippine National Formulary (PNF) data. Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Ellence (epirubicin hydrochloride) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0a03c798-a652-4895-b29c-3b521a89ba42) |
| 2026-12-25 | Registered trials in the Philippines: 5 (selected from ClinicalTrials.gov by the country of the trial site) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

