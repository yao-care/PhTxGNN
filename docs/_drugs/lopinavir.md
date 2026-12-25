---
layout: default
title: Lopinavir
parent: Model Prediction Only (L5)
nav_order: 212
evidence_level: L5
indication_count: 3
monitor_inn: "Lopinavir"
predicted_indications: ["simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
last_modified_at: 2026-11-20
description: "Lopinavir: predicted new indication Simian immunodeficiency virus infection (evidence level L5). Approved use: HIV infectious disease and AIDS"
---

# Lopinavir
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

## Lopinavir: From HIV Infection to Simian Immunodeficiency Virus Infection
{: .text-alpha }

## One-Sentence Summary

Lopinavir is an HIV-1 protease inhibitor; its original uses are HIV infectious disease and AIDS.
The TxGNN model predicts it may be effective for **simian immunodeficiency virus infection**, but this is essentially an animal-model counterpart of the original HIV use.
Currently there are **0 clinical trials** and **3 publications** (all non-human primate studies), so the evidence is weak.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | HIV infectious disease and AIDS (relation recorded in the knowledge graph; no approved indication text is available in the local licence record) |
| Predicted New Indication | Simian immunodeficiency virus infection |
| TxGNN Prediction Score | 0.9990 |
| Evidence Level | L5 |
| Philippines Market Status | Listed in the Philippine National Formulary (PNF entries: 1) – FDA Philippines registration status is not included in this data |
| Number of PNF Entries | 1 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of lopinavir as: Human immunodeficiency virus type 1 protease inhibitor ([ChEMBL CHEMBL729 (lopinavir): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL729), CC BY-SA 3.0; accessed 2026-11-19.) Lopinavir is generally known as an HIV-1 protease inhibitor. SIV is a closely related lentivirus whose protease is structurally similar to that of HIV-1, so a mechanistic link is plausible.

The relationship between the original and new indication is close, since both are lentiviral infections. However, SIV infection is an animal-model disease in macaques, not a new human indication. It therefore offers little in terms of genuine human repurposing value.

The three publications are all preclinical primate studies, and none of them tests lopinavir alone against SIV infection in a controlled way. They involved antiretroviral combinations or a chimeric SHIV virus. Because no cited study directly addresses this disease with lopinavir as a clearly evaluated agent, the evidence level is held at L5.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [16973590](https://pubmed.ncbi.nlm.nih.gov/16973590/) | 2006 | Preclinical animal study (non-human primate) | Journal of virology | Rapid viral decay in SIV-infected macaques given quadruple antiretroviral therapy over 7 days |
| [17350308](https://pubmed.ncbi.nlm.nih.gov/17350308/) | 2007 | Preclinical animal study (chimeric SHIV in rhesus macaques) | Microbes and infection | Built a novel SHIV carrying an HIV-1 protease gene, proposed as a tool for testing protease inhibitors in vivo |
| [12951220](https://pubmed.ncbi.nlm.nih.gov/12951220/) | 2003 | Preclinical animal study (non-human primate, HAART) | Journal of virological methods | Oral AZT, 3TC and lopinavir/ritonavir in two SHIV-infected macaques; looked at effects on the CD8 subset |

<!-- review:begin ph-lt-20261225-lopinavir-1 -->

## Clinical Trials Registered in the Philippines

This table lists interventional clinical trials registered on ClinicalTrials.gov that name Lopinavir as a studied intervention and that have at least one trial site in the Philippines. It is not the same as the “Clinical Trial Evidence” section on this page: that section covers trials of the indications predicted by the model, with no country filter, while this table answers whether this drug has registered trials in the Philippines. Trial titles and site names are quoted from the registry entry and are not translated. A registered trial is not evidence that the drug works for that indication, and it does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial site in the Philippines | Period |
|------|------|------|------|------|------|------|
| [NCT05024006](https://clinicaltrials.gov/study/NCT05024006) | Public Health Emergency: SOLIDARITY TRIAL Philippines | N/A | Completed | 1314 | Baguio General Hospital · Cebu Doctor's University Hospital · Perpetual Succor Hospital Cebu and 22 more | 2020-04-23 – 2021-04-17 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]Philippines AND AREA[StudyType]INTERVENTIONAL); 1 trial found, 1 shown, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end ph-lt-20261225-lopinavir-1 -->

## Philippines Market Information

<!-- licenses:begin -->

| PNF entry (active ingredient) | Routes in the PNF |
|------|------|
| Lopinavir + Ritonavir | Oral |

Source: Philippine National Formulary (PNF) Essential Medicines List, 8th Edition (as of 2 November 2022). PNF entries are formulary listings, not FDA Philippines registrations; FDA Philippines registration status is not included in this data.

<!-- licenses:end -->

## Safety Considerations

- **Contraindication-type relations recorded in the knowledge graph** (not label text): long QT syndrome, familial long QT syndrome, torsades de pointes, sudden cardiac arrest, heart conduction disease, atrioventricular block, pancreatitis, liver disease, cirrhosis of liver, chronic hepatitis B and C virus infection, hyperbilirubinemia, Gilbert syndrome, hyperglycemia, diabetes mellitus, diabetic ketoacidosis, hypertriglyceridemia, familial combined hyperlipidemia, potassium deficiency disease, gallbladder disease, coronary artery disease, myocardial ischemia, cardiomyopathy and hemophilia.
- **Drug Interactions**: 65 interactions were found in total. Examples of major-level interactions are **dolasetron** and **papaverine**. Moderate-level examples include ondansetron, palonosetron, levofloxacin, metformin, dapagliflozin, acarbose, famotidine, and several laxatives (bisacodyl, lactulose, lactitol, castor oil, magnesium citrate, magnesium hydroxide, mineral oil, glycerin, phenolphthalein). Minor-level examples include cimetidine and clotrimazole.

Please refer to the package insert for the full warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by non-human primate studies of an animal model of HIV. There are no human clinical trials, and SIV infection is not a human disease, so it does not offer a real new human indication. The prediction score is high, but the evidence level is L5. The package insert data are also missing, which blocks safety screening.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the Philippines FDA, to enable safety screening
- Mechanism of action data for lopinavir
- Approved indication text and dosage form
- A clear rationale for why an SIV model indication would be relevant to human repurposing; otherwise consider other predicted indications with human disease relevance

<!-- review:begin ph-lic-20261106-lopinavir-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Approved indication text and dosage form for licence PNF-xxxx" Removed: the number or status of PNF entries stated here did not match the PNF data (the Philippine National Formulary as of 2026-11-06). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. "PNF-xxxx" stands for a code an earlier version of this site's software assigned to the record; the PNF has no entry numbers, so the code is not shown. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261106-lopinavir-1 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Philippine National Formulary (PNF) data. Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "for licence PNF-xxxx" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL729 (lopinavir): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL729) |
| 2026-12-25 | Registered trials in the Philippines: 1 (selected from ClinicalTrials.gov by the country of the trial site) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

