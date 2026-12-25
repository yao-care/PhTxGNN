---
layout: default
title: Tamoxifen
parent: Model Prediction Only (L5)
nav_order: 324
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-20
description: "Tamoxifen: predicted new indication Mammary Paget disease (evidence level L5). Approved use: Female breast carcinoma, invasive ductal breast carcinoma…"
monitor_inn: "Tamoxifen"
predicted_indications: ["mammary Paget disease", "Ehrlich tumor carcinoma", "botryoid-type embryonal rhabdomyosarcoma of the vagina"]
---

# Tamoxifen
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **3** 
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

## Tamoxifen: From Breast Cancer to Mammary Paget Disease
{: .text-alpha }

## One-Sentence Summary

Tamoxifen is an estrogen receptor-blocking hormone therapy, originally used to treat breast carcinoma.
The TxGNN model predicts it may be effective for **mammary Paget disease**,
but only **1 clinical trial** (which does not test tamoxifen for this condition) and **10 publications** (mostly case reports and case series) are available. This is a weak evidence base.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Female breast carcinoma, invasive ductal breast carcinoma, breast ductal adenocarcinoma |
| Predicted New Indication | Mammary Paget disease |
| TxGNN Prediction Score | 0.9969 |
| Evidence Level | L5 |
| Philippines Market Status | Listed in the Philippine National Formulary (PNF entries: 1) – FDA Philippines registration status is not included in this data |
| Number of PNF Entries | 1 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for tamoxifen: "Tamoxifen is an estrogen agonist/antagonist. Tamoxifen competes with estrogen for binding to the estrogen receptor, which can result in a decrease in estrogen receptor signaling-dependent growth in breast tissue. Tamoxifen has demonstrated antitumor activity against human breast cancer cell lines xenografted in mice." ([DailyMed: Soltamox (tamoxifen citrate) prescribing information, Mayne Pharma](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e6ff055-590c-41e6-9530-1fdf04cdbd02), label version 2021-11-29; accessed 2026-11-19.) Tamoxifen is known as an estrogen receptor antagonist, and its efficacy in hormone receptor-positive breast cancer is well established.

Mammary Paget disease is usually associated with underlying ductal carcinoma in situ or invasive breast cancer, and these lesions are often hormone receptor-positive. Blocking estrogen signalling is therefore biologically plausible. In practice, this would be an extension of tamoxifen's existing breast cancer use rather than a new mechanism.

The evidence does not yet show direct benefit. The literature consists of case reports, case series and one recurrence meta-analysis. None of it establishes that tamoxifen works specifically for Paget disease. The high TxGNN score (deep learning model) may reflect similarities the model learned between related diseases, not biological evidence.

---

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00002920](https://clinicaltrials.gov/study/NCT00002920) | Phase 3 | Completed | 313 | Medroxyprogesterone vs observation to prevent endometrial disorder in postmenopausal breast cancer patients (including Paget's disease of the nipple) taking tamoxifen. It does not test tamoxifen's efficacy for Paget disease. |

The Phase 3 label on this trial does not translate into direct evidence for the predicted indication.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [25759627](https://pubmed.ncbi.nlm.nih.gov/25759627/) | 2014 | Meta-analysis (cohort data) | Breast Care | Local recurrence after mastectomy vs breast-conserving surgery for Paget's disease; total recurrence reported as high as 20-40%. Not tamoxifen-specific. |
| [18288984](https://pubmed.ncbi.nlm.nih.gov/18288984/) | 2008 | Review | Curr Med Chem | Review of therapies for bone loss, including estrogen receptor modulators. Little relevance to Paget disease of the breast. |
| [1648987](https://pubmed.ncbi.nlm.nih.gov/1648987/) | 1991 | Review | Br J Surg | 48 women with Paget's disease of the nipple; most were treated surgically, and tamoxifen was used in only one case. |
| [34463889](https://pubmed.ncbi.nlm.nih.gov/34463889/) | 2022 | Case report | Invest New Drugs | Successful tamoxifen treatment of hormone receptor-positive metastatic *extramammary* Paget disease, a related but different disease. |
| [14965622](https://pubmed.ncbi.nlm.nih.gov/14965622/) | 2001 | Case report | Breast | Extensive Paget's disease of the nipple; response achieved with tamoxifen, followed by radiotherapy. |
| [8955252](https://pubmed.ncbi.nlm.nih.gov/8955252/) | 1996 | Case report | Am Surg | Paget's disease of the male breast and review of 32 reported cases. |
| [19112575](https://pubmed.ncbi.nlm.nih.gov/19112575/) | 2009 | Cohort/case report | Arch Gynecol Obstet | Vulvar and breast Paget's disease with synchronous underlying cancer. |
| [12924421](https://pubmed.ncbi.nlm.nih.gov/12924421/) | 2003 | Case report | Surg Today | Synchronous bilateral breast cancer with Paget's disease and invasive ductal carcinoma. |
| [16277886](https://pubmed.ncbi.nlm.nih.gov/16277886/) | 2005 | Case report | Clin Breast Cancer | Paget's disease of the nipple as local recurrence after breast-conservation treatment. |
| [17319355](https://pubmed.ncbi.nlm.nih.gov/17319355/) | 2006 | Case series | Niger J Clin Pract | 8 of 240 breast cancer patients (3.3%) in Benin City had Paget's disease of the nipple-areola complex. |

---

<!-- review:begin ph-lt-20261225-tamoxifen-1 -->

## Clinical Trials Registered in the Philippines

This table lists interventional clinical trials registered on ClinicalTrials.gov that name Tamoxifen as a studied intervention and that have at least one trial site in the Philippines. It is not the same as the “Clinical Trial Evidence” section on this page: that section covers trials of the indications predicted by the model, with no country filter, while this table answers whether this drug has registered trials in the Philippines. Trial titles and site names are quoted from the registry entry and are not translated. A registered trial is not evidence that the drug works for that indication, and it does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial site in the Philippines | Period |
|------|------|------|------|------|------|------|
| [NCT05952557](https://clinicaltrials.gov/study/NCT05952557) | An Adjuvant Endocrine-based Therapy Study of Camizestrant (AZD9833) in ER+/HER2- Early Breast Cancer (CAMBRIA-2) | Phase 3 | Active Not Recruiting | 5511 | Research Site | 2023-10-05 – 2037-05-06 |
| [NCT05774951](https://clinicaltrials.gov/study/NCT05774951) | A Study of Camizestrant in ER+/HER2- Early Breast Cancer After at Least 2 Years of Standard Adjuvant Endocrine Therapy | Phase 3 | Recruiting | 4300 | Research Site | 2023-03-31 – 2036-05-29 |
| [NCT00201851](https://clinicaltrials.gov/study/NCT00201851) | Adjuvant Oophorectomy and Tamoxifen in Premenopausal Women With Hormone Receptor-Positive Breast Cancer | Phase 3 | Completed | 740 | Vicente Soto Memorial Medical Center · East Avenue Medical Center · Philippine General Hospital and 2 more | 2004-01 – 2013-05 |
| [NCT00002777](https://clinicaltrials.gov/study/NCT00002777) | Exemestane Compared With Tamoxifen in Treating Women With Locally Recurrent or Metastatic Breast Cancer | Phase 3 | Completed | 342 | Chong Hua Medical Arts Center | 1996-05 |
| [NCT00293540](https://clinicaltrials.gov/study/NCT00293540) | Luteal vs Follicular Surgical Oophorectomy and Tamoxifen in Premenopausal Women With Metastatic Hormone Receptor Positive Breast Cancer | Phase 3 | Completed | 249 | East Avenue Medical Center · Jose Reyes · Philippines General Hospital and 2 more | 2006-02 – 2015-03 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]Philippines AND AREA[StudyType]INTERVENTIONAL); 5 trials found, 5 shown, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end ph-lt-20261225-tamoxifen-1 -->

## Philippines Market Information

<!-- licenses:begin -->

| PNF entry (active ingredient) | Routes in the PNF |
|------|------|
| Tamoxifen (as citrate) | Oral |

Source: Philippine National Formulary (PNF) Essential Medicines List, 8th Edition (as of 2 November 2022). PNF entries are formulary listings, not FDA Philippines registrations; FDA Philippines registration status is not included in this data.

<!-- licenses:end -->

---

## Cytotoxicity

Tamoxifen is an antineoplastic drug. It is a hormonal agent rather than a conventional cytotoxic chemotherapy.

<!-- review:begin ph-lic-20261106-tamoxifen-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Tamoxifen is marketed in the Philippines, with 1 valid licence out of 1." Removed: the number or status of PNF entries stated here did not match the PNF data (the Philippine National Formulary as of 2026-11-06). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261106-tamoxifen-1 -->

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted/hormonal therapy (selective estrogen receptor modulator), not a conventional cytotoxic |
| Myelosuppression Risk | Generally low; leukopenia and thrombocytopenia appear among the drug's knowledge-graph contraindication associations |
| Emetogenicity Classification | Low |
| Monitoring Items | CBC, liver function, calcium; gynaecological (endometrial) and thromboembolic symptom surveillance |
| Handling Protection | Please refer to the package insert warnings and precautions and local hazardous-drug handling policy |

---

## Safety Considerations

- **Conditions linked to contraindication or caution (from the TxGNN model (deep learning); these may reflect similarities the model learned between related diseases, not biological evidence or label text)**: thrombocytopenia, leukopenia, hypercalcemia, nephrocalcinosis, phosphorus metabolism disease, stroke and other cerebrovascular disorders, cerebral infarction, pulmonary embolism, vision disorder, and blindness.
- **Drug Interactions**: 100 interactions were identified. Major-level interactions include bupropion, lorcaserin, cimetidine, dolasetron, eliglustat, cisapride, dexfenfluramine, and fenfluramine. Moderate-level examples include famotidine, loperamide, aprepitant, dexamethasone, clarithromycin, granisetron, and levofloxacin.

Please refer to the package insert for official warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
There is no direct trial evidence for tamoxifen in mammary Paget disease, and the available literature consists mainly of case reports, case series and one non-drug-specific recurrence analysis. The mechanistic rationale is plausible but only extends tamoxifen's existing breast cancer indication.

<!-- review:begin ph-lic-20261106-tamoxifen-2 -->

> **Review correction (2026-11-24)**: Originally stated: "The mechanistic rationale is plausible but only extends tamoxifen's existing breast cancer indication. The product is marketed in the Philippines, with 1 valid licence out of 1." Removed: the number or status of PNF entries stated here did not match the PNF data (the Philippine National Formulary as of 2026-11-06). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261106-tamoxifen-2 -->

**To proceed, the following is needed:**
- Mechanism of action data and the package insert, including warnings and contraindications
- Hormone receptor status data in Paget disease cohorts, plus any prospective or comparative studies of endocrine therapy
- A review of the underlying breast disease (DCIS or invasive carcinoma), where tamoxifen evidence is already strong, to see whether Paget disease can be managed within existing indications
- A thromboembolism and endometrial risk-benefit plan, given the safety signals above

<!-- review:begin ph-lic-20261106-tamoxifen-3 -->

> **Review correction (2026-11-24)**: Originally stated: "A review of the underlying breast disease (DCIS or invasive carcinoma), where tamoxifen evidence is already strong, to see whether Paget disease can be managed within existing indications / A regulatory assessment of the cancelled Philippines registration" Removed: it said the PNF entries were cancelled, discontinued, or not current, which did not match the PNF data (the Philippine National Formulary as of 2026-11-06). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261106-tamoxifen-3 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Philippine National Formulary (PNF) data. Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "Tamoxifen is marketed in the Philippines, with 1 valid licence out of 1" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-24 | Removed: "The product is marketed in the Philippines, with 1 valid licence out of 1" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-24 | Removed: "A regulatory assessment of the cancelled Philippines registration" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Soltamox (tamoxifen citrate) prescribing information, Mayne Pharma](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e6ff055-590c-41e6-9530-1fdf04cdbd02) |
| 2026-12-25 | Registered trials in the Philippines: 5 (selected from ClinicalTrials.gov by the country of the trial site) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

