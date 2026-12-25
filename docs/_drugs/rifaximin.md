---
layout: default
title: Rifaximin
parent: Model Prediction Only (L5)
nav_order: 296
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-20
monitor_inn: "Rifaximin"
predicted_indications: ["oral candidiasis", "commissural lip fistula", "osteoradionecrosis of the mandible", "oral leukoedema", "burning mouth syndrome", "candidiasis"]
description: "Rifaximin: predicted new indication Oral candidiasis (evidence level L5). In the Philippines: 1 PNF entry"
---

# Rifaximin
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

## Rifaximin: Oral candidiasis
{: .text-alpha }

## One-Sentence Summary

Rifaximin is a gut-restricted oral antibiotic, originally used for hepatic encephalopathy and hepatic coma.
The TxGNN model predicts it may be effective for **oral candidiasis**,
but there are **0 clinical trials** and only **1 publication**, and that publication points to a possible *risk* rather than a benefit.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Oral candidiasis |
| TxGNN Prediction Score | 0.9975 |
| Evidence Level | L5 |
| Philippines Market Status | Listed in the Philippine National Formulary (PNF entries: 1) – FDA Philippines registration status is not included in this data |
| Number of PNF Entries | 1 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for rifaximin: "Rifaximin is an antibacterial drug. […] Rifaximin is a semi-synthetic derivative of rifampin and acts by binding to the beta-subunit of bacterial DNA-dependent RNA polymerase blocking one of the steps in transcription. This results in inhibition of bacterial protein synthesis and consequently inhibits the growth of bacteria." ([DailyMed: Xifaxan (rifaximin) prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7afafa63-3236-4212-9589-045db6b01c0b), label version 2025-08-27; accessed 2026-11-19.) Based on known information, rifaximin is an oral, minimally absorbed antibiotic that acts mainly in the gut. Its efficacy in hepatic encephalopathy is attributed to reducing gut bacteria.

For oral candidiasis, a mechanistic link is hard to support. Rifaximin has no known antifungal activity. The only publication found (PMID 34180023) is a cohort study in allogeneic stem cell transplant recipients. It suggests rifaximin use was associated with **micafungin-resistant Candida infections**. This points to a possible safety concern, likely through disruption of the gut microbiome, rather than a therapeutic benefit.

The high prediction score therefore appears to reflect network similarity in the model rather than a validated biological rationale. The related prediction for general candidiasis (score 0.9915) shows the same pattern. Its two observational studies also suggest increased risk, not benefit.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [34180023](https://pubmed.ncbi.nlm.nih.gov/34180023/) | 2021 | Cohort | Annals of Hematology | In allogeneic stem cell transplant recipients, rifaximin prophylaxis was associated with micafungin-resistant *Candida* infections. This is a safety signal, not evidence of benefit. |

<!-- review:begin ph-lt-20261225-rifaximin-1 -->

## Clinical Trials Registered in the Philippines

This table lists interventional clinical trials registered on ClinicalTrials.gov that name Rifaximin as a studied intervention and that have at least one trial site in the Philippines. It is not the same as the “Clinical Trial Evidence” section on this page: that section covers trials of the indications predicted by the model, with no country filter, while this table answers whether this drug has registered trials in the Philippines. Trial titles and site names are quoted from the registry entry and are not translated. A registered trial is not evidence that the drug works for that indication, and it does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial site in the Philippines | Period |
|------|------|------|------|------|------|------|
| [NCT05677282](https://clinicaltrials.gov/study/NCT05677282) | Single Dose Antibiotic Treatment of Acute Watery Diarrhea, Rifaximin Versus Azithromycin, With Loperamide Adjunct | Phase 4 | Active Not Recruiting | 128 | Fort Magsaysay & Camp Aguinaldo | 2022-10-28 – 2026-12 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]Philippines AND AREA[StudyType]INTERVENTIONAL); 1 trial found, 1 shown, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end ph-lt-20261225-rifaximin-1 -->

## Philippines Market Information

<!-- licenses:begin -->

| PNF entry (active ingredient) | Routes in the PNF |
|------|------|
| Rifaximin | Oral |

Source: Philippine National Formulary (PNF) Essential Medicines List, 8th Edition (as of 2 November 2022). PNF entries are formulary listings, not FDA Philippines registrations; FDA Philippines registration status is not included in this data.

<!-- licenses:end -->

## Safety Considerations

- **Contraindication-related conditions (knowledge graph, not label text)**: *Clostridium difficile* colitis; perinatal necrotizing enterocolitis.
- **Drug Interactions**: 69 interactions were identified. One is Major: live cholera vaccine (*Vibrio cholerae* CVD 103-HgR). The sample reviewed also included Moderate interactions with warfarin, cyclosporine, tolvaptan, apalutamide, darolutamide, cabozantinib, encorafenib, and the hepatitis C antivirals daclatasvir and ledipasvir, among others.
- **Infection risk signal**: The published literature links rifaximin use to resistant *Candida* infections in transplant recipients. This is directly relevant to the proposed indication.

Please refer to the package insert for further safety information, such as warnings and labelled contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The high TxGNN score is not supported by a plausible mechanism or by clinical evidence. The only available study suggests a possible harm (resistant *Candida* infections).

<!-- review:begin ph-lic-20261106-rifaximin-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The only available study suggests a possible harm (resistant *Candida* infections). The Philippines registration is also cancelled, with no indication or dosage form on file." Removed: it said the PNF entries were cancelled, discontinued, or not current, which did not match the PNF data (the Philippine National Formulary as of 2026-11-06). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261106-rifaximin-1 -->

**To proceed, the following is needed:**
- Mechanism of action data, to assess whether any biological link to oral candidiasis exists
- Package insert warnings and contraindications from the Philippines regulator
- Further analysis of the *Candida* resistance signal, ideally with controlled data that accounts for underlying disease
- Preclinical or in vitro evidence of any benefit in oral candidiasis before considering clinical studies

<!-- review:begin ph-lic-20261106-rifaximin-2 -->

> **Review correction (2026-11-24)**: Originally stated: "Package insert warnings and contraindications from the Philippines regulator (the current registration is cancelled)" Removed: it said the PNF entries were cancelled, discontinued, or not current, which did not match the PNF data (the Philippine National Formulary as of 2026-11-06). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261106-rifaximin-2 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Philippine National Formulary (PNF) data. Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The Philippines registration is also cancelled, with no indication or dosage form on file" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-24 | Removed: "(the current registration is cancelled)" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Xifaxan (rifaximin) prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7afafa63-3236-4212-9589-045db6b01c0b) |
| 2026-12-25 | Registered trials in the Philippines: 1 (selected from ClinicalTrials.gov by the country of the trial site) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

