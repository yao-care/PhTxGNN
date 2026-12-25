---
layout: default
title: Tenofovir
parent: Moderate Evidence (L3-L4)
nav_order: 329
evidence_level: L4
indication_count: 3
monitor_inn: "Tenofovir"
predicted_indications: ["simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
last_modified_at: 2026-12-01
description: "Tenofovir: predicted new indication Simian immunodeficiency virus infection (evidence level L4). Approved use: Chronic hepatitis B virus infection, HIV infectious disease, AIDS"
---

# Tenofovir
{: .fs-9 }

Evidence Level: **L4** | Predicted Indications: **3** 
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

## Tenofovir: From Chronic Hepatitis B and HIV Infection to Simian Immunodeficiency Virus Infection
{: .text-alpha }

## One-Sentence Summary

Tenofovir is an antiviral drug whose recorded uses in the knowledge graph are chronic hepatitis B virus infection, HIV infectious disease and AIDS.
The TxGNN model predicts it may be effective for **simian immunodeficiency virus infection**, a disease of non-human primates.
There are **no registered clinical trials** and **20 publications** (mostly macaque studies) behind this prediction, so it mainly confirms the existing HIV use rather than opening a new human indication.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Chronic hepatitis B virus infection, HIV infectious disease, AIDS (relations recorded in the knowledge graph; the local licence contains no indication text) |
| Predicted New Indication | Simian immunodeficiency virus infection |
| TxGNN Prediction Score | 0.9996 |
| Evidence Level | L4 |
| Philippines Market Status | Listed in the Philippine National Formulary (PNF entries: 6) – FDA Philippines registration status is not included in this data |
| Number of PNF Entries | 6 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for tenofovir: "Tenofovir alafenamide is an antiviral drug against the hepatitis B virus. […] Tenofovir alafenamide is a phosphonamidate prodrug of tenofovir (2'-deoxyadenosine monophosphate analog). Tenofovir alafenamide as a lipophilic cell-permeant compound enters primary hepatocytes by passive diffusion and by the hepatic uptake transporters OATP1B1 and OATP1B3." ([DailyMed: Vemlidy (tenofovir alafenamide) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=72e6b33c-0351-4070-9172-eeaa186c01d2), label version 2025-07-14; accessed 2026-12-01.) Tenofovir is generally known as a nucleotide reverse transcriptase inhibitor that stops viral DNA chain elongation. This is background knowledge, not something supplied in the compiled data.

SIV and SHIV (a simian-human hybrid virus) are lentiviruses closely related to HIV-1, so reverse transcriptase inhibition is a plausible mechanism. Macaque studies report that tenofovir-based regimens protected animals from SHIV challenge by the vaginal and rectal routes, and that tenofovir suppressed SIV viraemia.

However, SIV infection in macaques is a preclinical model of HIV, not a human disease. The signal therefore mostly reflects the existing HIV indication and is not a new human repurposing opportunity. The other predictions are weaker:
- **Feline acquired immunodeficiency syndrome** (rank 2): only two veterinary studies, and it is outside the human scope.
- **A rare neurodevelopmental disorder with ataxic gait, absent speech and decreased cortical white matter** (rank 3): no mechanistic link and no studies, so it is an unvalidated computational signal.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

The 20 publications listed for this prediction are almost all animal studies or reviews. The table shows the most relevant ones.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [38134382](https://pubmed.ncbi.nlm.nih.gov/38134382/) | 2024 | Animal study | J Infect Dis | Vaginal tenofovir alafenamide/elvitegravir inserts gave extended post-exposure protection against SHIV in macaques |
| [31362305](https://pubmed.ncbi.nlm.nih.gov/31362305/) | 2019 | Animal study | J Infect Dis | Oral tenofovir alafenamide with or without emtricitabine tested against vaginal SHIV infection in macaques |
| [27465645](https://pubmed.ncbi.nlm.nih.gov/27465645/) | 2016 | Animal study | J Infect Dis | Oral emtricitabine/tenofovir alafenamide protected macaques from rectal SHIV infection |
| [36477356](https://pubmed.ncbi.nlm.nih.gov/36477356/) | 2022 | Animal study | JCI Insight | Hypo-osmolar tenofovir rectal douche prevented SHIV acquisition in macaques |
| [22072766](https://pubmed.ncbi.nlm.nih.gov/22072766/) | 2012 | Animal study | J Virol | Vaginal 1% tenofovir gel gave durable protection in macaques, related to tissue drug levels |
| [16960777](https://pubmed.ncbi.nlm.nih.gov/16960777/) | 2006 | Animal study | J Infect Dis | Tenofovir disoproxil fumarate gave partial protection against repeated SHIV challenges |
| [15113912](https://pubmed.ncbi.nlm.nih.gov/15113912/) | 2004 | Animal study | J Virol | Tenofovir suppressed virulent SIV viraemia in macaques, partly dependent on CD8+ cells |
| [10684272](https://pubmed.ncbi.nlm.nih.gov/10684272/) | 2000 | Animal study | J Virol | Transient tenofovir treatment after SIV inoculation contained infection and affected rechallenge protection |
| [19622373](https://pubmed.ncbi.nlm.nih.gov/19622373/) | 2010 | Review | Antiviral Res | Review of antiretrovirals in animal models of HIV infection |
| [41012620](https://pubmed.ncbi.nlm.nih.gov/41012620/) | 2025 | Review | Viruses | Review of nonhuman primate models for advancing HIV PrEP |

<!-- review:begin ph-lt-20261225-tenofovir-1 -->

## Clinical Trials Registered in the Philippines

This table lists interventional clinical trials registered on ClinicalTrials.gov that name Tenofovir as a studied intervention and that have at least one trial site in the Philippines. It is not the same as the “Clinical Trial Evidence” section on this page: that section covers trials of the indications predicted by the model, with no country filter, while this table answers whether this drug has registered trials in the Philippines. Trial titles and site names are quoted from the registry entry and are not translated. A registered trial is not evidence that the drug works for that indication, and it does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial site in the Philippines | Period |
|------|------|------|------|------|------|------|
| [NCT00410202](https://clinicaltrials.gov/study/NCT00410202) | Entecavir Plus Adefovir Combination Therapy Versus Entecavir Monotherapy vs Therapy With Adefovir Plus Lamivudine for Chronic Hepatitis B Infected Sub… | Phase 3 | Completed | 629 | Local Institution | 2008-03 – 2012-07 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]Philippines AND AREA[StudyType]INTERVENTIONAL); 1 trial found, 1 shown, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end ph-lt-20261225-tenofovir-1 -->

## Philippines Market Information

<!-- licenses:begin -->

| PNF entry (active ingredient) | Routes in the PNF |
|------|------|
| Tenofovir alafenamide fumarate | Oral |
| Tenofovir disoproxil fumarate | Oral |
| Emtricitabine + Tenofovir Disoproxil Fumarate | Oral |
| Lamivudine + Efavirenz + Tenofovir | Oral |
| Lamivudine +Tenofovir | Oral |
| Tenofovir + Lamivudine + Dolutegravir | Oral |

Source: Philippine National Formulary (PNF) Essential Medicines List, 8th Edition (as of 2 November 2022). PNF entries are formulary listings, not FDA Philippines registrations; FDA Philippines registration status is not included in this data.

<!-- licenses:end -->

## Safety Considerations

Package insert warnings and contraindications are not available in the data compiled for this report. Please refer to the package insert for safety information.

The knowledge graph records contraindication relations (not label text) for several conditions. They include:
- Kidney disease and Fanconi renotubular syndrome
- Liver disease, liver failure, fatty liver disease and non-alcoholic steatohepatitis
- Lactic acidosis
- Hypophosphatemia, osteomalacia and rickets
- Long QT syndrome and torsades de pointes
- Hepatitis C virus infection

These should be checked against the official label. No drug-interaction records were found.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The only supported prediction is for an animal-model disease, with no registered clinical trials and preclinical evidence only. It does not represent a new human indication, and the safety data are incomplete.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from DOH-FDA Philippines
- Mechanism-of-action data (for example from DrugBank)
- Approved indication and dosage form details
- Identification of a human disease target, since the current predictions are veterinary, animal-model or unsupported

<!-- review:begin ph-lic-20261106-tenofovir-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Approved indication and dosage form details for licence PNF-xxxx" Removed: the number or status of PNF entries stated here did not match the PNF data (the Philippine National Formulary as of 2026-11-06). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. "PNF-xxxx" stands for a code an earlier version of this site's software assigned to the record; the PNF has no entry numbers, so the code is not shown. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261106-tenofovir-1 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Philippine National Formulary (PNF) data. Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "for licence PNF-xxxx" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-12-01 | "Detailed mechanism-of-action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Vemlidy (tenofovir alafenamide) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=72e6b33c-0351-4070-9172-eeaa186c01d2) |
| 2026-12-25 | Registered trials in the Philippines: 1 (selected from ClinicalTrials.gov by the country of the trial site) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

