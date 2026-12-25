---
layout: default
title: Fluorouracil
parent: Model Prediction Only (L5)
nav_order: 149
evidence_level: L5
indication_count: 10
monitor_inn: "Fluorouracil"
predicted_indications: ["botryoid-type embryonal rhabdomyosarcoma of the vagina", "rhabdomyosarcoma (disease)", "parameningeal embryonal rhabdomyosarcoma", "embryonal extrahepatic bile duct rhabdomyosarcoma", "prostate embryonal rhabdomyosarcoma", "extrahepatic bile duct rhabdomyosarcoma", "liver sarcoma", "hereditary persistence of fetal hemoglobin-sickle cell disease syndrome", "sickle cell-hemoglobin d disease syndrome", "sickle cell-beta-thalassemia disease syndrome"]
last_modified_at: 2026-11-20
description: "Fluorouracil: predicted new indication Botryoid-type embryonal rhabdomyosarcoma of the vagina (evidence level L5). Approved use: Relations recorded in the knowledge graph (not label-approved): super…"
---

# Fluorouracil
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

## Fluorouracil: From Gastric and Colorectal Cancer to Botryoid-Type Embryonal Rhabdomyosarcoma of the Vagina
{: .text-alpha }

## One-Sentence Summary

Fluorouracil is a cytotoxic antimetabolite.
The TxGNN model predicts it may be effective for **rhabdomyosarcoma** and related subtypes. No clinical trials have been found, and only **4 publications** (all indirect: older reviews, a cohort of nasopharyngeal carcinoma and one case report) were retrieved for the broader rhabdomyosarcoma entry, so the evidence is very limited.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Relations recorded in the knowledge graph (not label-approved): superficial basal cell carcinoma, actinic keratosis, colon cancer metastasis, pancreatic adenocarcinoma, gastric cancer. No approved indication text is available in the local licence record. |
| Predicted New Indication | Botryoid-type embryonal rhabdomyosarcoma of the vagina (top-ranked prediction); the broader "rhabdomyosarcoma" entry is also discussed below |
| TxGNN Prediction Score | 0.9975 |
| Evidence Level | L5 (no cited study directly addresses the top-ranked disease; no clinical trials) |
| Philippines Market Status | Listed in the Philippine National Formulary (PNF entries: 1) – FDA Philippines registration status is not included in this data |
| Number of PNF Entries | 1 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for fluorouracil: "Fluorouracil is a nucleoside metabolic inhibitor that interferes with the synthesis of deoxyribonucleic acid (DNA) and to a lesser extent inhibits the formation of ribonucleic acid (RNA); these affect rapidly growing cells and may lead to cell death. Fluorouracil is converted to three main active metabolites: 5-fluoro-2′-deoxyuridine-5′-monophosphate (FdUMP), 5-fluorouridine-5′triphosphate (FUTP) and 5-fluoro-2′-deoxyuridine-5′-triphosphate (FdUTP)." ([DailyMed: Favlyxa (fluorouracil) prescribing information, Avyxa Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1daf714b-704c-4bcc-b6e0-6f0eb2bfe66b), label version 2026-10-23; accessed 2026-11-19.) Based on general pharmacology, fluorouracil is a pyrimidine antimetabolite that inhibits thymidylate synthase and interferes with DNA and RNA synthesis in rapidly dividing cells. That mechanism could plausibly apply to a fast-growing sarcoma.

The very high scores for rhabdomyosarcoma subtypes come from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. Standard rhabdomyosarcoma regimens (for example vincristine, dactinomycin, cyclophosphamide) do not centre on fluorouracil, so any role would be unproven.

The same pattern appears in other predictions: several sickle cell syndromes (rank 8–10) share an identical score of 0.9962, which may reflect similarities the model learned between related diseases rather than disease-specific evidence. A fetal-hemoglobin induction rationale is speculative, and fluorouracil's toxicity makes it unattractive for a chronic non-malignant condition.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

No literature was found for the top-ranked disease (botryoid-type embryonal rhabdomyosarcoma of the vagina). The table below shows the publications retrieved for the broader "rhabdomyosarcoma" prediction (rank 2). None is a controlled study of fluorouracil in this disease.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [3884137](https://pubmed.ncbi.nlm.nih.gov/3884137/) | 1985 | Review | Cancer | Value of adjuvant chemotherapy for childhood sarcomas, about half of which are rhabdomyosarcomas; general overview |
| [6277228](https://pubmed.ncbi.nlm.nih.gov/6277228/) | 1981 | Review | Ann Acad Med Singapore | Chemotherapy can cure several cancers, including childhood rhabdomyosarcoma; not specific to fluorouracil |
| [3951398](https://pubmed.ncbi.nlm.nih.gov/3951398/) | 1986 | Cohort | Med Pediatr Oncol | Childhood nasopharyngeal carcinoma outcomes; a different disease |
| [42483493](https://pubmed.ncbi.nlm.nih.gov/42483493/) | 2026 | Case report | Case Rep Oncol Med | Young adult with lingual rhabdomyosarcoma; cisplatin plus 5-fluorouracil was followed by disease progression, and a later vincristine/actinomycin D-based regimen was used |

<!-- review:begin ph-lt-20261225-fluorouracil-1 -->

## Clinical Trials Registered in the Philippines

This table lists interventional clinical trials registered on ClinicalTrials.gov that name Fluorouracil as a studied intervention and that have at least one trial site in the Philippines. It is not the same as the “Clinical Trial Evidence” section on this page: that section covers trials of the indications predicted by the model, with no country filter, while this table answers whether this drug has registered trials in the Philippines. Trial titles and site names are quoted from the registry entry and are not translated. A registered trial is not evidence that the drug works for that indication, and it does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial site in the Philippines | Period |
|------|------|------|------|------|------|------|
| [NCT01358877](https://clinicaltrials.gov/study/NCT01358877) | A Study of Pertuzumab in Addition to Chemotherapy and Trastuzumab as Adjuvant Therapy in Participants With Human Epidermal Growth Receptor 2 (HER2)-Po… | Phase 3 | Completed | 4804 | University Of Santo Tomas · Rizal Medical Center · Veterans Memorial Medical Ctr | 2011-11-08 – 2024-11-28 |
| [NCT00625898](https://clinicaltrials.gov/study/NCT00625898) | BETH Study: Treatment of HER2 Positive Breast Cancer With Chemotherapy Plus Trastuzumab vs Chemotherapy Plus Trastuzumab Plus Bevacizumab | Phase 3 | Terminated | 3509 | Cebu Doctors University Hospital | 2008-04 – 2014-07 |
| [NCT01966471](https://clinicaltrials.gov/study/NCT01966471) | A Study of Trastuzumab Emtansine (Kadcyla) Plus Pertuzumab (Perjeta) Following Anthracyclines in Comparison With Trastuzumab (Herceptin) Plus Pertuzum… | Phase 3 | Completed | 1846 | San Juan de Dios Hospital;Oncology Unit · East Avenue Medical Center | 2014-01-31 – 2021-06-04 |
| [NCT00384176](https://clinicaltrials.gov/study/NCT00384176) | First Line Metastatic Colorectal Cancer Therapy in Combination With FOLFOX | Phase 2/3 | Completed | 1814 | Research Site | 2006-08-30 – 2015-08-19 |
| [NCT00399035](https://clinicaltrials.gov/study/NCT00399035) | Cediranib (AZD2171, RECENTIN™) in Addition to Chemotherapy in Patients With Untreated Metastatic Colorectal Cancer | Phase 3 | Completed | 1254 | Research Site | 2006-11 – 2016-08 |
| [NCT05568095](https://clinicaltrials.gov/study/NCT05568095) | A Clinical Trial of a New Combination Treatment, Domvanalimab and Zimberelimab, Plus Chemotherapy, for People With an Upper Gastrointestinal Tract Can… | Phase 3 | Completed | 1040 | Research Site | 2022-11-21 – 2026-08-28 |
| [NCT03221426](https://clinicaltrials.gov/study/NCT03221426) | Study of Pembrolizumab (MK-3475) Plus Chemotherapy Versus Placebo Plus Chemotherapy in Participants With Gastric or Gastroesophageal Junction (GEJ) Ad… | Phase 3 | Completed | 1007 | St. Luke s Medical Center ( Site 0622) | 2017-10-09 – 2025-04-23 |
| [NCT02551159](https://clinicaltrials.gov/study/NCT02551159) | Phase III Open Label Study of MEDI 4736 With/Without Tremelimumab Versus Standard of Care (SOC) in Recurrent/Metastatic Head and Neck Cancer | Phase 3 | Completed | 823 | Research Site | 2015-10-15 – 2021-05-21 |
| [NCT06997497](https://clinicaltrials.gov/study/NCT06997497) | A Clinical Study of Calderasib (MK-1084) With Targeted Therapy and Chemotherapy in People With Colorectal Cancer (MK-1084-012/KANDLELIT-012) | Phase 3 | Recruiting | 477 | Mary Mediatrix Medical Center ( Site 0600) · Davao Doctors Hospital ( Site 0603) · Philippine General Hospital ( Site 0609) and 1 more | 2025-07-16 – 2030-10-27 |
| [NCT00565448](https://clinicaltrials.gov/study/NCT00565448) | Docetaxel in Combination With Cisplatin-5-fluorouracil for the Induction Treatment of Nasopharyngeal Carcinoma in Children and Adolescents | Phase 2 | Completed | 75 | Investigational Site Number 608002 | 2007-11 – 2012-01 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]Philippines AND AREA[StudyType]INTERVENTIONAL); 10 trials found, 10 shown, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end ph-lt-20261225-fluorouracil-1 -->

## Philippines Market Information

<!-- licenses:begin -->

| PNF entry (active ingredient) | Routes in the PNF |
|------|------|
| Fluorouracil | Injection |

Source: Philippine National Formulary (PNF) Essential Medicines List, 8th Edition (as of 2 November 2022). PNF entries are formulary listings, not FDA Philippines registrations; FDA Philippines registration status is not included in this data.

<!-- licenses:end -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Conventional cytotoxic (fluoropyrimidine antimetabolite) |
| Myelosuppression Risk | Medium to high; the knowledge graph lists thrombocytopenia, neutropenia, leukopenia and agranulocytosis as contraindication-related conditions |
| Emetogenicity Classification | Low to moderate |
| Monitoring Items | CBC with differential, liver and renal function, electrolytes; mucosal and gastrointestinal toxicity |
| Handling Protection | Follow cytotoxic drug handling regulations |

## Safety Considerations

- **Contraindication-related conditions (from the knowledge graph, not label text)**: kidney disease, liver disease, gallbladder disease, thrombocytopenia, neutropenia, agranulocytosis, leukopenia, diarrhoeal disease, active peptic ulcer disease, pharyngitis, stomatitis, pyoureter and dihydropyrimidine dehydrogenase (DPD) deficiency.
- **Drug Interactions**: 100 interactions were found in total. Moderate-level interactions include metronidazole and tinidazole. Minor-level interactions include cimetidine and levofloxacin. Many others (for example omeprazole, pantoprazole, metformin, morphine) have an unclassified severity level.

Please also refer to the package insert, as no label warnings were available.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The predictions rest on model scores alone. The top-ranked disease has no trials or literature, and the literature for broader rhabdomyosarcoma is indirect and does not show a fluorouracil-specific benefit. Fluorouracil is also not part of standard rhabdomyosarcoma therapy and carries significant toxicity.

**To proceed, the following is needed:**
- Package insert warnings, contraindications and approved indications for the Philippine licence
- Mechanism of action data
- Disease-specific preclinical or clinical data on fluorouracil in rhabdomyosarcoma subtypes
- A comparison against standard rhabdomyosarcoma regimens
- DPD deficiency screening and a haematological safety monitoring plan if any further study is considered

<!-- review:begin ph-lic-20261106-fluorouracil-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Package insert warnings, contraindications and approved indications for the Philippine licence (PNF-xxxx)" Removed: it conflicted with the PNF data (the Philippine National Formulary as of 2026-11-06). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. "PNF-xxxx" stands for a code an earlier version of this site's software assigned to the record; the PNF has no entry numbers, so the code is not shown. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261106-fluorouracil-1 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Philippine National Formulary (PNF) data. Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "(PNF-xxxx)" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-19 | "Detailed mechanism-of-action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Favlyxa (fluorouracil) prescribing information, Avyxa Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1daf714b-704c-4bcc-b6e0-6f0eb2bfe66b) |
| 2026-12-25 | Registered trials in the Philippines: 10 (selected from ClinicalTrials.gov by the country of the trial site) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

