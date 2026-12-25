---
layout: default
title: Entecavir
parent: Model Prediction Only (L5)
nav_order: 125
evidence_level: L5
indication_count: 9
monitor_inn: "Entecavir"
predicted_indications: ["chronic hepatitis C virus infection", "HIV infectious disease", "hepatitis C virus infection", "feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "hepatitis, viral, animal", "hepatitis E virus infection", "hepatitis A virus infection"]
last_modified_at: 2026-11-20
description: "Entecavir: predicted new indication chronic hepatitis C virus infection (evidence level L5). In the Philippines: 1 PNF entry"
---

# Entecavir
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

## Entecavir: nucleoside analogue (HBV polymerase inhibitor) → chronic hepatitis C virus infection
{: .text-alpha }

## One-Sentence Summary

Entecavir is a guanosine nucleoside analogue that inhibits hepatitis B virus (HBV) polymerase.
The TxGNN model predicts it may be relevant to **chronic hepatitis C virus infection**, with a score of **0.9998**.
The data compiled for this report include **2 clinical trials** and **20 publications**, but none shows entecavir treating hepatitis C itself; they concern HBV in people co-infected with HCV.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | chronic hepatitis C virus infection |
| TxGNN Prediction Score | 0.9998 |
| Evidence Level | L5 |
| Philippines Market Status | Listed in the Philippine National Formulary (PNF entries: 1) – FDA Philippines registration status is not included in this data |
| Number of PNF Entries | 1 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for entecavir: "Entecavir is an antiviral drug against hepatitis B virus. […] Entecavir, a deoxyguanosine nucleoside analogue with activity against HBV reverse transcriptase (rt), is efficiently phosphorylated to the active triphosphate form, which has an intracellular half-life of 15 hours. By competing with the natural substrate deoxyguanosine triphosphate, entecavir triphosphate functionally inhibits all three activities of the HBV reverse transcriptase: base priming, reverse transcription of the negative strand from the pregenomic messenger RNA, and synthesis of the positive strand of HBV DNA." ([DailyMed: Baraclude (entecavir) prescribing information, E.R. Squibb & Sons, L.L.C.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=046e61c9-9298-4b2e-b76e-b26b81fecd20), label version 2019-11-06; accessed 2026-11-19.) Entecavir is known to act on HBV polymerase, a DNA-virus enzyme.

Hepatitis C virus is an RNA virus that replicates with the NS5B RNA-dependent RNA polymerase. Entecavir has no known direct activity against it. The only link is indirect: in patients infected with both viruses, entecavir suppresses HBV and can prevent HBV reactivation during or after HCV direct-acting antiviral (DAA) therapy. That benefit is for HBV, not for clearing HCV.

The high model score probably reflects the two infections being closely associated in the literature, not a demonstrated antiviral effect on HCV.

<!-- review:begin ph-lic-20261106-entecavir-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The Philippines records list one registration for entecavir (PNF-xxxx), and the local data do not record an approved indication, dosage form or manufacturer for it." Removed: the number or status of PNF entries stated here did not match the PNF data (the Philippine National Formulary as of 2026-11-06). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. "PNF-xxxx" stands for a code an earlier version of this site's software assigned to the record; the PNF has no entry numbers, so the code is not shown. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261106-entecavir-1 -->

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT02555943](https://clinicaltrials.gov/study/NCT02555943) | Phase 2/3 | Completed | 23 | DAA treatment of HCV/HBV co-infection; studies HBV reactivation during anti-HCV therapy. Does not test entecavir against HCV. |
| [NCT04405011](https://clinicaltrials.gov/study/NCT04405011) | Not applicable | Unknown | 60 | Randomized trial of nucleos(t)ide analogue prophylaxis (12 vs 24 weeks) to prevent HBV reactivation in HCV/HBV co-infected patients on DAAs. HBV-directed. |

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [34864158](https://pubmed.ncbi.nlm.nih.gov/34864158/) | 2022 | Randomized trial | Clin Gastroenterol Hepatol | Entecavir prevents HBV reactivation during DAA treatment of HCV/HBV dual infection. |
| [36146665](https://pubmed.ncbi.nlm.nih.gov/36146665/) | 2022 | Cohort | Viruses | HCV reactivation and viral load in anti-HCV-positive chronic hepatitis B patients on nucleos(t)ide analogues. |
| [24773464](https://pubmed.ncbi.nlm.nih.gov/24773464/) | 2014 | Review | Expert Opin Pharmacother | Advances in treating HBV/HCV co-infection. |
| [25027705](https://pubmed.ncbi.nlm.nih.gov/25027705/) | 2014 | Review | Minerva Gastroenterol Dietol | Antiviral drugs for hepatitis B and C and their effects on kidney function. |
| [16937041](https://pubmed.ncbi.nlm.nih.gov/16937041/) | 2006 | Review | Wien Med Wochenschr | Current treatment and prospects for chronic hepatitis B and C. |
| [32173307](https://pubmed.ncbi.nlm.nih.gov/32173307/) | 2020 | Not classified | Clin Res Hepatol Gastroenterol | Management of viral hepatitis B and C in children. |
| [28230928](https://pubmed.ncbi.nlm.nih.gov/28230928/) | 2017 | Not classified | J Gastroenterol Hepatol | HBV reactivation risk during DAA therapy in HCV patients with HBV infection. |
| [35108715](https://pubmed.ncbi.nlm.nih.gov/35108715/) | 2022 | Not classified | Dig Dis | Incidence and course of HBV reactivation in patients treated with DAAs for HCV. |

<!-- review:begin ph-lt-20261225-entecavir-1 -->

## Clinical Trials Registered in the Philippines

This table lists interventional clinical trials registered on ClinicalTrials.gov that name Entecavir as a studied intervention and that have at least one trial site in the Philippines. It is not the same as the “Clinical Trial Evidence” section on this page: that section covers trials of the indications predicted by the model, with no country filter, while this table answers whether this drug has registered trials in the Philippines. Trial titles and site names are quoted from the registry entry and are not translated. A registered trial is not evidence that the drug works for that indication, and it does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial site in the Philippines | Period |
|------|------|------|------|------|------|------|
| [NCT00410202](https://clinicaltrials.gov/study/NCT00410202) | Entecavir Plus Adefovir Combination Therapy Versus Entecavir Monotherapy vs Therapy With Adefovir Plus Lamivudine for Chronic Hepatitis B Infected Sub… | Phase 3 | Completed | 629 | Local Institution | 2008-03 – 2012-07 |
| [NCT00065507](https://clinicaltrials.gov/study/NCT00065507) | Comparison of Entecavir to Adefovir in Chronic Hepatitis B Virus (HBV) Patients With Hepatic Decompensation | Phase 3 | Completed | 195 | Local Institution | 2003-08 – 2013-05 |
| [NCT00096785](https://clinicaltrials.gov/study/NCT00096785) | Comparative Trial of Entecavir Versus Adefovir in the Treatment of Chronic Hepatitis B Infection | Phase 3 | Completed | 69 | Local Institution | 2004-12 – 2008-04 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]Philippines AND AREA[StudyType]INTERVENTIONAL); 3 trials found, 3 shown, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end ph-lt-20261225-entecavir-1 -->

## Philippines Market Information

<!-- licenses:begin -->

| PNF entry (active ingredient) | Routes in the PNF |
|------|------|
| Entecavir | Oral |

Source: Philippine National Formulary (PNF) Essential Medicines List, 8th Edition (as of 2 November 2022). PNF entries are formulary listings, not FDA Philippines registrations; FDA Philippines registration status is not included in this data.

<!-- licenses:end -->

## Safety Considerations

- **Drug Interactions**: 44 interactions were found. The ones listed are all of Moderate level, including famotidine, ranitidine, cimetidine, metformin, amphotericin B products, vancomycin, kanamycin, neomycin, polymyxin B, levofloxacin, amoxicillin, mesalazine, sulfasalazine, balsalazide, olsalazine and orlistat.

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The cited studies address HBV in patients also infected with HCV, not HCV treatment with entecavir, and entecavir has no known anti-HCV mechanism. No study directly examines the predicted disease as a treatment target, so the evidence level is L5. Effective DAA therapy already exists for HCV.

**To proceed, the following is needed:**
- Laboratory or clinical evidence of anti-HCV activity, otherwise the prediction should not be pursued
- Mechanism of action data
- Package insert warnings and contraindications from the Philippines FDA
- If the co-infection setting is the interest, a separate question on HBV reactivation prophylaxis during DAA therapy

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Philippine National Formulary (PNF) data. Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The Philippines records list one registration for entecavir (PNF-xxxx), and the local data do not record an approved indication, dosage form" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-19 | "Detailed mechanism of action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Baraclude (entecavir) prescribing information, E.R. Squibb & Sons, L.L.C.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=046e61c9-9298-4b2e-b76e-b26b81fecd20) |
| 2026-12-25 | Registered trials in the Philippines: 3 (selected from ClinicalTrials.gov by the country of the trial site) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

