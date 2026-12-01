---
layout: default
title: Daclatasvir
parent: Model Prediction Only (L5)
nav_order: 94
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-12
description: "Daclatasvir: predicted new indication Hepatitis B virus infection (evidence level L5). Approved use: Chronic hepatitis C virus infection"
monitor_inn: "Daclatasvir"
predicted_indications: ["hepatitis B virus infection", "HIV infectious disease", "hepatitis E virus infection", "hepatitis A virus infection", "hepatitis, viral, animal", "Omsk hemorrhagic fever", "Kyasanur forest disease", "simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
---

# Daclatasvir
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

## Daclatasvir: From Chronic Hepatitis C to Hepatitis B Virus Infection
{: .text-alpha }

## One-Sentence Summary

Daclatasvir is an NS5A inhibitor originally used to treat chronic hepatitis C virus (HCV) infection.
The TxGNN model predicts it may be effective for **hepatitis B virus infection**, but the **4 clinical trials** and **20 publications** compiled for this prediction all concern HCV treatment or HBV reactivation, not HBV efficacy. The prediction is best read as a research question, not as supported repurposing.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Chronic hepatitis C virus infection |
| Predicted New Indication | Hepatitis B virus infection |
| TxGNN Prediction Score | 0.9980 |
| Evidence Level | L5 (the data compiled for this report assign L2, but none of the trials test HBV efficacy; see below) |
| Philippines Market Status | Listed in the Philippine National Formulary (PNF entries: 1) – FDA Philippines registration status is not included in this data |
| Number of PNF Entries | 1 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of daclatasvir as: Nonstructural protein 5A inhibitor ([ChEMBL CHEMBL2303621 (daclatasvir dihydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2303621), CC BY-SA 3.0; accessed 2026-12-01.) Based on known information, daclatasvir is a direct-acting antiviral that targets the HCV NS5A protein, and its efficacy in hepatitis C is well established.

HCV and HBV are both hepatotropic viruses, which may partly explain the high TxGNN score: the score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. However, the data show **no established anti-HBV mechanism** for daclatasvir. HCV is an RNA virus and HBV is a DNA virus that replicates through reverse transcription, and the NS5A target has no known counterpart in HBV.

The literature points the other way. Several case reports and cohorts describe **HBV reactivation** during daclatasvir-based therapy in HCV/HBV co-infected patients. This is a safety signal, not evidence of benefit.

**Evidence level note:** The automated scoring assigned L2 because one Phase 2/3 trial was completed. That trial (NCT02555943) enrolled only 23 patients and studied HBV reactivation during anti-HCV treatment, not HBV efficacy. Judged on whether any study tests daclatasvir against HBV, the evidence is closer to L5 (model prediction only). The table above reflects this.

---

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT02555943](https://clinicaltrials.gov/study/NCT02555943) | Phase 2/3 | Completed | 23 | DAA therapy in HCV/HBV co-infected patients; focuses on the incidence and predictors of HBV reactivation, so it informs safety more than HBV efficacy |
| [NCT03186313](https://clinicaltrials.gov/study/NCT03186313) | Phase 3 | Completed | 72 | Single-dose sofosbuvir + daclatasvir ± ribavirin combinations in Egyptian adults with genotype 4 HCV; HBV relevance is limited to co-infection |
| [NCT01795911](https://clinicaltrials.gov/study/NCT01795911) | Phase 2 | Completed | 165 | Peginterferon lambda with daclatasvir and ribavirin in genotype 1 HCV; HBV link is indirect |
| [NCT01425970](https://clinicaltrials.gov/study/NCT01425970) | Phase 2 | Terminated | 210 | INX-08189 with daclatasvir and/or ribavirin in genotype 2/3 HCV; not connected to HBV efficacy |

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [26297529](https://pubmed.ncbi.nlm.nih.gov/26297529/) | 2016 | Cohort/Case | Hepatol Res | HBV reactivation during interferon-free daclatasvir + asunaprevir in an HBV/HCV co-infected patient |
| [27329484](https://pubmed.ncbi.nlm.nih.gov/27329484/) | 2016 | Case report | Clin J Gastroenterol | Acute hepatitis B after daclatasvir + asunaprevir in a chronic hepatitis C patient; reactivation vs. self-limited hepatitis unclear |
| [29194858](https://pubmed.ncbi.nlm.nih.gov/29194858/) | 2018 | Cohort | J Viral Hepat | Low incidence of HBV reactivation among 25 co-infected and 765 resolved-HBV patients receiving DAAs |
| [31722032](https://pubmed.ncbi.nlm.nih.gov/31722032/) | 2020 | Cohort | Trans R Soc Trop Med Hyg | Sofosbuvir/daclatasvir therapy in HCV and HCV/HBV co-infected patients in Egypt |
| [26904396](https://pubmed.ncbi.nlm.nih.gov/26904396/) | 2016 | Review | Acta Pharm Sin B | Overview of direct anti-HCV agents; notes that HCV is curable, unlike HBV |
| [24631495](https://pubmed.ncbi.nlm.nih.gov/24631495/) | 2014 | Review | Gastroenterology | New HCV therapies, strategies and challenges |
| [23567084](https://pubmed.ncbi.nlm.nih.gov/23567084/) | 2013 | Review | J Hepatol | NS5A inhibitors in hepatitis C |
| [31114957](https://pubmed.ncbi.nlm.nih.gov/31114957/) | 2019 | Review | Clin Pharmacokinet | Pharmacokinetic and pharmacodynamic considerations for HCV therapy |
| [24786290](https://pubmed.ncbi.nlm.nih.gov/24786290/) | 2014 | Review | Int J Mol Sci | Current therapy of liver diseases, including viral hepatitis |
| [36838792](https://pubmed.ncbi.nlm.nih.gov/36838792/) | 2023 | In silico | Molecules | Virtual screening of HBV pre-genomic RNA as a target; not specific to daclatasvir |

---

## Philippines Market Information

<!-- licenses:begin -->

| PNF entry (active ingredient) | Routes in the PNF |
|------|------|
| Daclatasvir | Oral |

Source: Philippine National Formulary (PNF) Essential Medicines List, 8th Edition (as of 2 November 2022). PNF entries are formulary listings, not FDA Philippines registrations; FDA Philippines registration status is not included in this data.

<!-- licenses:end -->

---

## Safety Considerations

- **Drug Interactions**: 89 interactions were identified in total. Major-level interactions include:
  - Dexamethasone
  - Clarithromycin
  - Eluxadoline
  - Cobicistat

  Moderate-level interactions include metformin, loperamide, aprepitant, rosuvastatin, simvastatin, apixaban and rifaximin, among others.
- **HBV reactivation**: Published case reports and cohorts describe HBV reactivation during daclatasvir-based therapy in HCV/HBV co-infected patients. HBV screening is therefore important before use.

Please refer to the package insert for further safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
- Daclatasvir has no known anti-HBV mechanism, and none of the compiled trials or publications tests HBV efficacy. The high TxGNN score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.
- The only HBV-related findings are reactivation events, which are a safety concern.

<!-- review:begin ph-lic-20261031-daclatasvir-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The only HBV-related findings are reactivation events, which are a safety concern. / The only Philippines registration is cancelled." Removed: it said the PNF entries were cancelled, discontinued, or not current, which did not match the PNF data (the Philippine National Formulary as of 2026-10-31). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261031-daclatasvir-1 -->

**To proceed, the following is needed:**
- Mechanism of action data and preclinical (in vitro) evidence of anti-HBV activity
- Package insert warnings and contraindications from the Philippines regulator
- A decision on whether to pursue this prediction at all, given that other predicted indications (HIV, hepatitis E, hepatitis A and others) also lack direct evidence

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Philippine National Formulary (PNF) data. Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The only Philippines registration is cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-12-01 | "Detailed mechanism of action data is not currently available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL2303621 (daclatasvir dihydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2303621) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

