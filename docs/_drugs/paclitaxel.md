---
layout: default
title: Paclitaxel
parent: Model Prediction Only (L5)
nav_order: 269
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-20
monitor_inn: "Paclitaxel"
predicted_indications: ["parameningeal embryonal rhabdomyosarcoma", "botryoid-type embryonal rhabdomyosarcoma of the vagina"]
description: "Paclitaxel: predicted new indication Parameningeal embryonal rhabdomyosarcoma (evidence level L5). In the Philippines: 1 PNF entry"
---

# Paclitaxel
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **2** 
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

## Paclitaxel: Parameningeal embryonal rhabdomyosarcoma
{: .text-alpha }

## One-Sentence Summary

Paclitaxel is a microtubule-stabilizing cytotoxic drug, originally used for ovarian cancer.
with **40 clinical trials** and **20 publications** currently listed for this direction. Most of the trials are Phase 1/2 combination studies, and paclitaxel is already a mainstream breast cancer treatment, so this is not a novel repurposing signal.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Parameningeal embryonal rhabdomyosarcoma |
| TxGNN Prediction Score | 0.9973 |
| Evidence Level | L5 (L1 for the ER-positive breast cancer sub-node) |
| Philippines Market Status | Listed in the Philippine National Formulary (PNF entries: 1) – FDA Philippines registration status is not included in this data |
| Number of PNF Entries | 1 |
| Recommended Decision | Proceed with Guardrails |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for paclitaxel: "Paclitaxel protein-bound particles for injectable suspension (albumin-bound) is a microtubule inhibitor that promotes the assembly of microtubules from tubulin dimers and stabilizes microtubules by preventing depolymerization. This stability results in the inhibition of the normal dynamic reorganization of the microtubule network that is essential for vital interphase and mitotic cellular functions." ([DailyMed: Paclitaxel Protein-Bound Particles For Injectable Suspension (Albumin-Bound) (paclitaxel) prescribing information, NorthStar Rx LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e9d5093-fbfc-470a-8520-811c46a8870c), label version 2025-09-17; accessed 2026-11-19.) Based on known information, paclitaxel is a taxane that stabilizes microtubules. This blocks mitotic spindle disassembly and causes G2/M arrest and apoptosis in rapidly dividing tumor cells.

Ovarian and breast cancers are both common solid tumors treated with cytotoxic chemotherapy. Taxanes are widely accepted, evidence-based components of therapy for advanced breast and ovarian carcinomas (Lancet 2000 review). Paclitaxel's antimitotic action does not depend on hormone receptor status, so it is also expected to work in ER-negative, ER-positive and hormone-resistant disease.

The prediction is therefore reasonable, but it largely reflects established clinical practice. The supplied trials for this disease node are mostly Phase 2 or combination studies, and none is a Phase 3 trial specific to this node.

## Clinical Trial Evidence

The list below shows 10 of the trials compiled for this disease node (40 in total).

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00006459](https://clinicaltrials.gov/study/NCT00006459) | Phase 3 | Completed | Not reported | Paclitaxel with or without gemcitabine in unresectable, locally recurrent or metastatic breast cancer |
| [NCT00667251](https://clinicaltrials.gov/study/NCT00667251) | Phase 3 | Completed | 652 | Taxane plus lapatinib vs trastuzumab as first-line therapy in HER2-positive metastatic breast cancer |
| [NCT00075270](https://clinicaltrials.gov/study/NCT00075270) | Phase 3 | Completed | 580 | Lapatinib plus paclitaxel vs paclitaxel alone in first-line advanced or metastatic breast cancer |
| [NCT00553358](https://clinicaltrials.gov/study/NCT00553358) | Phase 3 | Completed | 455 | NeoALTTO: neoadjuvant lapatinib and/or trastuzumab plus paclitaxel in HER2-positive breast cancer |
| [NCT01822314](https://clinicaltrials.gov/study/NCT01822314) | Phase 3 | Completed | 632 | Neoadjuvant nab-paclitaxel vs solvent-based paclitaxel, then anthracycline regimens, measuring pathological complete response |
| [NCT00431080](https://clinicaltrials.gov/study/NCT00431080) | Phase 3 | Completed | 478 | Dose-dense FE75C followed by docetaxel vs paclitaxel as adjuvant therapy in node-positive breast cancer |
| [NCT00513292](https://clinicaltrials.gov/study/NCT00513292) | Phase 3 | Completed | 280 | Neoadjuvant FEC then paclitaxel plus trastuzumab vs the reverse sequence in HER2-positive operable breast cancer |
| [NCT00006120](https://clinicaltrials.gov/study/NCT00006120) | Phase 2 | Unknown | Not reported | Randomized comparison of two schedules of docetaxel or paclitaxel in metastatic breast cancer |
| [NCT00003539](https://clinicaltrials.gov/study/NCT00003539) | Phase 2 | Completed | 50 | Weekly paclitaxel plus trastuzumab in metastatic breast cancer; single-arm |
| [NCT05020860](https://clinicaltrials.gov/study/NCT05020860) | Phase 2 | Recruiting | 185 | Whether clinical response predicts pathological response after neoadjuvant therapy |

## Literature Evidence

The list below shows 10 of the 20 publications compiled for this disease node.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [22331946](https://pubmed.ncbi.nlm.nih.gov/22331946/) | 2012 | Phase 3 trial | J Clin Oncol | Weekly paclitaxel vs docetaxel combined with capecitabine in operable breast cancer, measuring relapse-free survival |
| [11147586](https://pubmed.ncbi.nlm.nih.gov/11147586/) | 2000 | Phase 2 trial | Cancer | Doxorubicin plus paclitaxel in metastatic breast carcinoma; efficacy and toxicity, with attention to prior adjuvant anthracycline |
| [10791395](https://pubmed.ncbi.nlm.nih.gov/10791395/) | 2000 | Review | Lancet | Taxanes are accepted evidence-based therapy for advanced breast, lung and ovarian carcinoma; paclitaxel approved in the USA for adjuvant node-positive breast cancer |
| [9282422](https://pubmed.ncbi.nlm.nih.gov/9282422/) | 1997 | Review | Drug Ther Bull | Paclitaxel and docetaxel in breast and ovarian cancer; licence extended to metastatic breast cancer |
| [7904376](https://pubmed.ncbi.nlm.nih.gov/7904376/) | 1993 | Review | Semin Oncol Nurs | Overview of paclitaxel development and mechanism |
| [11745249](https://pubmed.ncbi.nlm.nih.gov/11745249/) | 2001 | Clinical study | Cancer | Paclitaxel in multimodality treatment of inflammatory breast carcinoma |
| [24823476](https://pubmed.ncbi.nlm.nih.gov/24823476/) | 2014 | Translational study | Nat Commun | TEKT4 germline variations linked to breast cancer resistance to paclitaxel |
| [39317691](https://pubmed.ncbi.nlm.nih.gov/39317691/) | 2024 | Computational/preclinical | Chem Biol Drug Des | Paclitaxel combinations against breast carcinoma and in vivo biomarkers |
| [20665703](https://pubmed.ncbi.nlm.nih.gov/20665703/) | 2011 | Preclinical | J Cell Physiol | ZD6474 enhances paclitaxel antiproliferative and apoptotic effects in breast carcinoma cells |
| [9445630](https://pubmed.ncbi.nlm.nih.gov/9445630/) | 1997 | Review | Gynakol Geburtshilfliche Rundsch | New drugs in breast carcinoma therapy |

<!-- review:begin ph-lt-20261225-paclitaxel-1 -->

## Clinical Trials Registered in the Philippines

This table lists interventional clinical trials registered on ClinicalTrials.gov that name Paclitaxel as a studied intervention and that have at least one trial site in the Philippines. It is not the same as the “Clinical Trial Evidence” section on this page: that section covers trials of the indications predicted by the model, with no country filter, while this table answers whether this drug has registered trials in the Philippines. Trial titles and site names are quoted from the registry entry and are not translated. A registered trial is not evidence that the drug works for that indication, and it does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial site in the Philippines | Period |
|------|------|------|------|------|------|------|
| [NCT01358877](https://clinicaltrials.gov/study/NCT01358877) | A Study of Pertuzumab in Addition to Chemotherapy and Trastuzumab as Adjuvant Therapy in Participants With Human Epidermal Growth Receptor 2 (HER2)-Po… | Phase 3 | Completed | 4804 | University Of Santo Tomas · Rizal Medical Center · Veterans Memorial Medical Ctr | 2011-11-08 – 2024-11-28 |
| [NCT06966700](https://clinicaltrials.gov/study/NCT06966700) | A Clinical Study of Sacituzumab Tirumotecan (Sac-TMT, MK-2870) in People With Breast Cancer (MK-2870-032) | Phase 3 | Recruiting | 2400 | Makati Medical Center ( Site 1609) · THE MEDICAL CITY ( Site 1602) | 2025-06-30 – 2034-12-29 |
| [NCT01966471](https://clinicaltrials.gov/study/NCT01966471) | A Study of Trastuzumab Emtansine (Kadcyla) Plus Pertuzumab (Perjeta) Following Anthracyclines in Comparison With Trastuzumab (Herceptin) Plus Pertuzum… | Phase 3 | Completed | 1846 | San Juan de Dios Hospital;Oncology Unit · East Avenue Medical Center | 2014-01-31 – 2021-06-04 |
| [NCT00322452](https://clinicaltrials.gov/study/NCT00322452) | First Line IRESSA™ Versus Carboplatin/Paclitaxel in Asia | Phase 3 | Completed | 1329 | Research Site | 2006-03 – 2010-06 |
| [NCT06312176](https://clinicaltrials.gov/study/NCT06312176) | A Study of Sacituzumab Tirumotecan (MK-2870) as a Single Agent and in Combination With Pembrolizumab (MK-3475) Versus Treatment of Physician's Choice… | Phase 3 | Active Not Recruiting | 1320 | Metro Davao Medical and Research Center ( Site 2202) · ST. LUKE'S MEDICAL CENTER-Medicine ( Site 2200) | 2024-04-14 – 2032-06-11 |
| [NCT01120184](https://clinicaltrials.gov/study/NCT01120184) | A Study of Trastuzumab Emtansine (T-DM1) Plus Pertuzumab/Pertuzumab Placebo Versus Trastuzumab [Herceptin] Plus a Taxane in Participants With Metastat… | Phase 3 | Completed | 1095 | Cebu Cancer Institute; Perpetual Succour Hospital · Cardinal Santos Medical Center | 2010-07-31 – 2016-09-16 |
| [NCT07216703](https://clinicaltrials.gov/study/NCT07216703) | A Clinical Study of Sacituzumab Tirumotecan (MK-2870) in Combination With Pembrolizumab (MK-3475) as First-line Maintenance Treatment of Cervical Canc… | Phase 3 | Recruiting | 1023 | Perpetual Succour Hospital ( Site 2502) · Makati Medical Center ( Site 2503) · Manila Doctors Hospital ( Site 2501) | 2026-01-19 – 2031-10-29 |
| [NCT06841354](https://clinicaltrials.gov/study/NCT06841354) | A Study of Sacituzumab Tirumotecan (Sac-TMT, MK-2870) as Monotherapy and in Combination With Pembrolizumab (MK-3475) in Participants With Triple-Negat… | Phase 3 | Recruiting | 1000 | Mary Mediatrix Medical Center ( Site 5702) · Manila Doctors Hospital ( Site 5701) · THE MEDICAL CITY ILOILO ( Site 5704) | 2025-03-16 – 2030-05-18 |
| [NCT02542293](https://clinicaltrials.gov/study/NCT02542293) | Study of Durvalumab With Tremelimumab Versus SoC as 1st Line Therapy in Metastatic Non Small-Cell Lung Cancer (NSCLC) (NEPTUNE) | Phase 3 | Active Not Recruiting | 953 | Research Site | 2015-11-03 – 2026-12-31 |
| [NCT05113251](https://clinicaltrials.gov/study/NCT05113251) | Trastuzumab Deruxtecan (T-DXd) Alone or in Sequence With THP, Versus Standard Treatment (ddAC-THP), in HER2-positive Early Breast Cancer | Phase 3 | Active Not Recruiting | 927 | Research Site | 2021-10-25 – 2027-04-30 |
| [NCT03997123](https://clinicaltrials.gov/study/NCT03997123) | Capivasertib+Paclitaxel as First Line Treatment for Patients With Locally Advanced or Metastatic TNBC | Phase 3 | Active Not Recruiting | 923 | Research Site | 2019-06-25 – 2026-03-16 |
| [NCT03800134](https://clinicaltrials.gov/study/NCT03800134) | A Study of Neoadjuvant/Adjuvant Durvalumab for the Treatment of Patients With Resectable Non-small Cell Lung Cancer | Phase 3 | Active Not Recruiting | 825 | Research Site | 2018-12-06 – 2028-09-11 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]Philippines AND AREA[StudyType]INTERVENTIONAL); 31 trials found, 12 shown, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end ph-lt-20261225-paclitaxel-1 -->

## Philippines Market Information

<!-- licenses:begin -->

| PNF entry (active ingredient) | Routes in the PNF |
|------|------|
| Paclitaxel | Injection |

Source: Philippine National Formulary (PNF) Essential Medicines List, 8th Edition (as of 2 November 2022). PNF entries are formulary listings, not FDA Philippines registrations; FDA Philippines registration status is not included in this data.

<!-- licenses:end -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Conventional cytotoxic (taxane, microtubule stabilizer) |
| Emetogenicity Classification | Low to moderate |
| Monitoring Items | CBC with differential, liver and renal function, peripheral neuropathy assessment, hypersensitivity monitoring during infusion |
| Handling Protection | Must follow cytotoxic drug handling regulations |

Please also refer to the package insert warnings and precautions.

## Safety Considerations

- **Drug Interactions**: The interaction screen returned 100 interactions in total; 20 are shown in the data compiled for this report. Most are of moderate severity. Moderate-level examples include aprepitant, rolapitant, cimetidine, clarithromycin, clotrimazole, miconazole, dexamethasone, eliglustat, metronidazole, tinidazole, rosuvastatin, simvastatin and troglitazone. Minor-level examples are ascorbic acid and levofloxacin. Several others, such as glimepiride, doxycycline, morphine, metformin and omeprazole, have an unknown level.
- **Knowledge-graph contraindication signals** (not from label text): neutropenia, agranulocytosis, thrombocytopenia, anemia, liver disease, kidney disease, peripheral neuropathy, myocardial infarction, sudden cardiac arrest, hyperbilirubinemia, Gilbert syndrome, asthma, diabetes mellitus, diabetic ketoacidosis, psoriasis, hypotensive disorder, and several psychiatric disorders. These need confirmation against the package insert.
- Literature in the compiled data also describes paclitaxel-associated pneumonitis, uveitis, corneal epithelial lesions, periarticular thenar erythema with onycholysis, and taxane-induced polyneuropathy.

The package insert warnings and contraindications could not be obtained, so please refer to the package insert for authoritative safety information.

## Conclusion and Next Steps

**Decision: Proceed with Guardrails**

**Rationale:**
Paclitaxel has extensive Phase 2 and Phase 3 trial activity and long-standing guideline use in breast cancer, so the biological plausibility is strong. However, this is an established use rather than a new repurposing finding. The package insert safety data is missing.

<!-- review:begin ph-lic-20261106-paclitaxel-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The Philippines registration is cancelled and the package insert safety data is missing." Removed: it said the PNF entries were cancelled, discontinued, or not current, which did not match the PNF data (the Philippine National Formulary as of 2026-11-06). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261106-paclitaxel-1 -->

**To proceed, the following is needed:**
- Obtain the package insert warnings and contraindications from DOH-FDA Philippines (a blocking data gap for safety screening)
- Obtain detailed mechanism of action data (for example from DrugBank)
- Select a Phase 3 trial specific to paclitaxel efficacy in breast cancer, since most listed trials test combination partners
- Define a safety monitoring plan covering myelosuppression, neuropathy, hypersensitivity and drug interactions

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Philippine National Formulary (PNF) data. Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "he Philippines registration is cancelled and t" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Paclitaxel Protein-Bound Particles For Injectable Suspension (Albumin-Bound) (paclitaxel) prescribing information, NorthStar Rx LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e9d5093-fbfc-470a-8520-811c46a8870c) |
| 2026-12-25 | Registered trials in the Philippines: 12 (selected from ClinicalTrials.gov by the country of the trial site) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

