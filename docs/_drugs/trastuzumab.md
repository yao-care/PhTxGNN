---
layout: default
title: Trastuzumab
parent: Model Prediction Only (L5)
nav_order: 344
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-20
monitor_inn: "Trastuzumab"
predicted_indications: ["malignant cutaneous granular cell skin tumor", "ectomesenchymoma", "human herpesvirus 8-related tumor", "middle ear neuroendocrine tumor", "kidney pelvis sarcomatoid transitional cell carcinoma", "prostatic urethra urothelial carcinoma"]
description: "Trastuzumab: predicted new indication Malignant cutaneous granular cell skin tumor (evidence level L5). In the Philippines: 1 PNF entry"
---

# Trastuzumab
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **6** 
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

## Trastuzumab: Malignant cutaneous granular cell skin tumor
{: .text-alpha }

## One-Sentence Summary

Trastuzumab is a HER2-targeted antibody originally used to treat HER2-positive breast carcinoma.
This is best understood as a subpopulation of the original indication (HR+/HER2+ disease) rather than a true new use.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Malignant cutaneous granular cell skin tumor |
| TxGNN Prediction Score | 0.9948 |
| Evidence Level | L5 |
| Philippines Market Status | Listed in the Philippine National Formulary (PNF entries: 1) – FDA Philippines registration status is not included in this data |
| Number of PNF Entries | 1 |
| Recommended Decision | Proceed with Guardrails |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for trastuzumab: "The HER2 (or c-erbB2) proto-oncogene encodes a transmembrane receptor protein of 185 kDa, which is structurally related to the epidermal growth factor receptor. Trastuzumab products have been shown, in both in vitro assays and in animals, to inhibit the proliferation of human tumor cells that overexpress HER2." ([DailyMed: Ogivri (trastuzumab-dkst) prescribing information, Biocon Biologics Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b6465b44-a6dd-f99c-d009-6851cf05169c), label version 2026-06-26; accessed 2026-11-19.) Based on known information, trastuzumab is a monoclonal antibody that targets HER2 and is already approved for HER2-positive breast cancer.

Progesterone-receptor (PR) positivity is a hormone-receptor status that frequently co-occurs with HER2 positivity (HR+/HER2+ disease). The prediction therefore describes a subpopulation of the approved indication rather than a distinct disease. Combining HER2 blockade with endocrine therapy is a recognized strategy for these patients.

The benefit is driven by HER2 expression, not by PR status. The evidence does not extend to HR+/HER2-negative disease, so any use should be restricted to confirmed HER2-positive tumours.

---

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT01275677](https://clinicaltrials.gov/study/NCT01275677) | Phase 3 | Completed | 3270 | Adjuvant chemotherapy with or without trastuzumab in node-positive or high-risk node-negative breast cancer; direct Phase 3 evidence in a population that includes HR+/HER2+ patients |
| [NCT04629846](https://clinicaltrials.gov/study/NCT04629846) | Phase 3 | Completed | 517 | Pertuzumab biosimilar QL1209 plus trastuzumab and docetaxel in HER2-positive, ER/PR-negative early breast cancer (a hormone-receptor-negative population) |
| [NCT00194779](https://clinicaltrials.gov/study/NCT00194779) | Phase 2 | Completed | 50 | Neoadjuvant chemotherapy regimen including trastuzumab in HER2-positive breast cancer; small single-arm study |
| [NCT01750073](https://clinicaltrials.gov/study/NCT01750073) | Phase 2 | Completed | 92 | Neoadjuvant paclitaxel and cyclophosphamide with or without trastuzumab |
| [NCT00134680](https://clinicaltrials.gov/study/NCT00134680) | Phase 2 | Completed | 33 | Letrozole plus trastuzumab in ErbB2-positive, ER and/or PR-positive metastatic breast cancer |
| [NCT04886531](https://clinicaltrials.gov/study/NCT04886531) | Phase 2 | Recruiting | 30 | Pre-operative neratinib, endocrine therapy and trastuzumab in ER-positive, HER2-positive cancers |
| [NCT04334330](https://clinicaltrials.gov/study/NCT04334330) | Phase 2 | Unknown | 34 | Palbociclib, trastuzumab, pyrotinib and fulvestrant for brain metastases from ER/PR-positive, HER2-positive breast cancer |
| [NCT02260531](https://clinicaltrials.gov/study/NCT02260531) | Phase 2 | Completed | 36 | Cabozantinib alone or with trastuzumab in breast cancer with brain metastases |
| [NCT02152943](https://clinicaltrials.gov/study/NCT02152943) | Phase 1 | Completed | 37 | Everolimus, letrozole and trastuzumab in HR+/HER2+ advanced breast cancer and other solid tumours |
| [NCT00053339](https://clinicaltrials.gov/study/NCT00053339) | Phase 3 | Withdrawn | 0 | Trastuzumab with or without tamoxifen in HR+/HER2+ stage IV disease; withdrawn, so no evidence |

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [27179402](https://pubmed.ncbi.nlm.nih.gov/27179402/) | 2016 | RCT | Lancet Oncol | NeoSphere 5-year analysis: neoadjuvant pertuzumab plus trastuzumab in HER2-positive breast cancer |
| [32353342](https://pubmed.ncbi.nlm.nih.gov/32353342/) | 2020 | RCT | Lancet Oncol | monarcHER: abemaciclib plus trastuzumab with or without fulvestrant versus trastuzumab plus chemotherapy in HR+/HER2+ advanced breast cancer |
| [28945833](https://pubmed.ncbi.nlm.nih.gov/28945833/) | 2017 | RCT | Ann Oncol | WSG-ADAPT HER2+/HR-: de-escalation with 12 weeks of trastuzumab and pertuzumab with or without paclitaxel |
| [41780642](https://pubmed.ncbi.nlm.nih.gov/41780642/) | 2026 | RCT | Ann Oncol | DESTINY-Breast06: trastuzumab deruxtecan in HR+, HER2-low/ultralow metastatic breast cancer (a different molecule) |
| [29117498](https://pubmed.ncbi.nlm.nih.gov/29117498/) | 2017 | Meta-analysis | N Engl J Med | 20-year recurrence risk after stopping endocrine therapy in ER-positive early breast cancer |
| [15894097](https://pubmed.ncbi.nlm.nih.gov/15894097/) | 2005 | Meta-analysis | Lancet | Overview of randomised trials of chemotherapy and hormonal therapy in early breast cancer |
| [21151204](https://pubmed.ncbi.nlm.nih.gov/21151204/) | 2011 | Review | Nat Rev Clin Oncol | HER2 and hormone-receptor-positive breast cancer: combining aromatase inhibitors with anti-HER2 therapy |
| [35640077](https://pubmed.ncbi.nlm.nih.gov/35640077/) | 2022 | Guideline | J Clin Oncol | ASCO guideline update on systemic therapy for advanced HER2-positive breast cancer |
| [40339592](https://pubmed.ncbi.nlm.nih.gov/40339592/) | 2025 | Phase 2a | Lancet Oncol | Zanidatamab plus palbociclib and fulvestrant in HR+/HER2+ metastatic breast cancer (a different molecule) |
| [26253814](https://pubmed.ncbi.nlm.nih.gov/26253814/) | 2015 | Review | Breast | Clinical implications of the intrinsic molecular subtypes of breast cancer |

---

<!-- review:begin ph-lt-20261225-trastuzumab-1 -->

## Clinical Trials Registered in the Philippines

This table lists interventional clinical trials registered on ClinicalTrials.gov that name Trastuzumab as a studied intervention and that have at least one trial site in the Philippines. It is not the same as the “Clinical Trial Evidence” section on this page: that section covers trials of the indications predicted by the model, with no country filter, while this table answers whether this drug has registered trials in the Philippines. Trial titles and site names are quoted from the registry entry and are not translated. A registered trial is not evidence that the drug works for that indication, and it does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial site in the Philippines | Period |
|------|------|------|------|------|------|------|
| [NCT00490139](https://clinicaltrials.gov/study/NCT00490139) | ALTTO (Adjuvant Lapatinib And/Or Trastuzumab Treatment Optimisation) Study; BIG 2-06/N063D | Phase 3 | Completed | 8381 | Novartis Investigative Site | 2007-05-16 – 2021-07-01 |
| [NCT01358877](https://clinicaltrials.gov/study/NCT01358877) | A Study of Pertuzumab in Addition to Chemotherapy and Trastuzumab as Adjuvant Therapy in Participants With Human Epidermal Growth Receptor 2 (HER2)-Po… | Phase 3 | Completed | 4804 | University Of Santo Tomas · Rizal Medical Center · Veterans Memorial Medical Ctr | 2011-11-08 – 2024-11-28 |
| [NCT00625898](https://clinicaltrials.gov/study/NCT00625898) | BETH Study: Treatment of HER2 Positive Breast Cancer With Chemotherapy Plus Trastuzumab vs Chemotherapy Plus Trastuzumab Plus Bevacizumab | Phase 3 | Terminated | 3509 | Cebu Doctors University Hospital | 2008-04 – 2014-07 |
| [NCT01966471](https://clinicaltrials.gov/study/NCT01966471) | A Study of Trastuzumab Emtansine (Kadcyla) Plus Pertuzumab (Perjeta) Following Anthracyclines in Comparison With Trastuzumab (Herceptin) Plus Pertuzum… | Phase 3 | Completed | 1846 | San Juan de Dios Hospital;Oncology Unit · East Avenue Medical Center | 2014-01-31 – 2021-06-04 |
| [NCT04784715](https://clinicaltrials.gov/study/NCT04784715) | Trastuzumab Deruxtecan (T-DXd) With or Without Pertuzumab Versus Taxane, Trastuzumab and Pertuzumab in HER2-positive Metastatic Breast Cancer (DESTINY… | Phase 3 | Active Not Recruiting | 1157 | Research Site | 2021-04-26 – 2029-12-31 |
| [NCT01120184](https://clinicaltrials.gov/study/NCT01120184) | A Study of Trastuzumab Emtansine (T-DM1) Plus Pertuzumab/Pertuzumab Placebo Versus Trastuzumab [Herceptin] Plus a Taxane in Participants With Metastat… | Phase 3 | Completed | 1095 | Cebu Cancer Institute; Perpetual Succour Hospital · Cardinal Santos Medical Center | 2010-07-31 – 2016-09-16 |
| [NCT00829166](https://clinicaltrials.gov/study/NCT00829166) | A Study of Trastuzumab Emtansine Versus Capecitabine + Lapatinib in Participants With HER2-positive Locally Advanced or Metastatic Breast Cancer | Phase 3 | Completed | 991 | Diliman, Quezon City · Quezon City, Luzon | 2009-02 – 2015-09 |
| [NCT05113251](https://clinicaltrials.gov/study/NCT05113251) | Trastuzumab Deruxtecan (T-DXd) Alone or in Sequence With THP, Versus Standard Treatment (ddAC-THP), in HER2-positive Early Breast Cancer | Phase 3 | Active Not Recruiting | 927 | Research Site | 2021-10-25 – 2027-04-30 |
| [NCT03556358](https://clinicaltrials.gov/study/NCT03556358) | Trial to Compare the Safety, Efficacy and Immunogenicity of TX05 With Herceptin® in HER2+ Early Breast Cancer | Phase 3 | Completed | 809 | Tanvex Investigational Site 1210 · Tanvex Investigational Site 1203 · Tanvex Investigational Site 1204 and 9 more | 2018-06-28 – 2021-02-04 |
| [NCT00567190](https://clinicaltrials.gov/study/NCT00567190) | A Study to Evaluate Pertuzumab + Trastuzumab + Docetaxel vs. Placebo + Trastuzumab + Docetaxel in Previously Untreated HER2-Positive Metastatic Breast… | Phase 3 | Completed | 808 | Cebu Cancer Institute; Perpetual Succour Hospital · Veterans Memorial Medical Center; Oncology · St Luke'S Medical Centre; Oncology | 2008-02-12 – 2018-11-23 |
| [NCT06467357](https://clinicaltrials.gov/study/NCT06467357) | Phase 3 Study of T-DXd and Rilvegostomig Versus SoC in Advanced HER2-expressing Biliary Tract Cancer | Phase 3 | Recruiting | 620 | Research Site | 2024-08-12 – 2029-05-16 |
| [NCT02162667](https://clinicaltrials.gov/study/NCT02162667) | Efficacy and Safety Evaluating Study of CT-P6 in Her2 Positive Early Breast Cancer | Phase 3 | Completed | 562 | Cebu · City of Taguig · Makati and 4 more | 2014-06 – 2018-10 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]Philippines AND AREA[StudyType]INTERVENTIONAL); 17 trials found, 12 shown, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end ph-lt-20261225-trastuzumab-1 -->

## Philippines Market Information

<!-- licenses:begin -->

| PNF entry (active ingredient) | Routes in the PNF |
|------|------|
| Trastuzumab | Injection |

Source: Philippine National Formulary (PNF) Essential Medicines List, 8th Edition (as of 2 November 2022). PNF entries are formulary listings, not FDA Philippines registrations; FDA Philippines registration status is not included in this data.

<!-- licenses:end -->

---

## Cytotoxicity

Trastuzumab is an antineoplastic agent, so this section applies.

<!-- review:begin ph-lic-20261106-trastuzumab-2 -->

> **Review correction (2026-11-24)**: Originally stated: "The data compiled for this report show one registration, which is cancelled." Removed: the number or status of PNF entries stated here did not match the PNF data (the Philippine National Formulary as of 2026-11-06). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261106-trastuzumab-2 -->

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (anti-HER2 monoclonal antibody) |
| Myelosuppression Risk | Low as a single agent; the risk is mainly from combined chemotherapy |
| Emetogenicity Classification | Low |
| Monitoring Items | Cardiac function (e.g. left ventricular ejection fraction), CBC when combined with chemotherapy. Please also refer to the package insert warnings and precautions |
| Handling Protection | Please refer to the package insert warnings and precautions |

Published literature in the compiled data (PMID 17687157) discusses trastuzumab-related cardiotoxicity, which is why cardiac monitoring is listed.

---

## Safety Considerations

- **Drug Interactions**: 94 interactions were identified. Major-level interactions include deferiprone, samarium (153Sm) lexidronam, adalimumab and baricitinib. Moderate-level interactions include paclitaxel, warfarin, dicoumarol, zidovudine, chloramphenicol, roflumilast, alemtuzumab, azathioprine and several vaccines. Only the first 20 are listed in the compiled data.

Please refer to the package insert for other safety information, including warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Proceed with Guardrails**

**Rationale:**
Large Phase 3 data, including a completed adjuvant trial of 3,270 patients, support trastuzumab in HER2-positive breast cancer, which includes HR+/HER2+ disease. This is a subpopulation of the existing indication, not a new disease, so the benefit depends on HER2 status and not PR status.

**To proceed, the following is needed:**
- Restrict use to confirmed HER2-positive disease; no benefit is expected in HR+/HER2-negative or triple-negative disease
- Package insert warnings and contraindications, which are not yet available
- Detailed mechanism of action data
- A cardiac monitoring plan and a review of the Major drug interactions

<!-- review:begin ph-lic-20261031-trastuzumab-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Restrict use to confirmed HER2-positive disease; no benefit is expected in HR+/HER2-negative or triple-negative disease / A currently valid Philippines registration (the only registration on record is cancelled)" Removed: it said the PNF entries were cancelled, discontinued, or not current, which did not match the PNF data (the Philippine National Formulary as of 2026-10-31). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261031-trastuzumab-1 -->

**Other predicted indications (for reference):**
- Luminal A is generally HER2-negative, so no HER2-directed benefit is expected.
- The "normal breast-like subtype" prediction is Hold (L4). The only related trial involves a different molecule (trastuzumab rezetecan) and has not started recruiting.
- Predictions ranked 5 to 10 (including malignant cutaneous granular cell tumour, ectomesenchymoma, HHV-8-related tumour, middle ear neuroendocrine tumour, and two urothelial carcinomas) have no clinical or literature evidence (L5) and are Hold.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Philippine National Formulary (PNF) data. Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "A currently valid Philippines registration (the only registration on record is cancelled)" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-24 | Removed: "The data compiled for this report show one registration, which is cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Ogivri (trastuzumab-dkst) prescribing information, Biocon Biologics Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b6465b44-a6dd-f99c-d009-6851cf05169c) |
| 2026-12-25 | Registered trials in the Philippines: 12 (selected from ClinicalTrials.gov by the country of the trial site) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

