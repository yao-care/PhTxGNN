---
layout: default
title: Deferasirox
parent: Model Prediction Only (L5)
nav_order: 99
evidence_level: L5
indication_count: 5
monitor_inn: "Deferasirox"
predicted_indications: ["HIV infectious disease", "chronic hepatitis C virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "obsolete familial combined hyperlipidemia", "dermatofibrosarcoma protuberans"]
last_modified_at: 2026-11-20
description: "Deferasirox: predicted new indication HIV infectious disease (evidence level L5). In the Philippines: 1 PNF entry"
---

# Deferasirox
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **5** 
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

## Deferasirox: iron chelator → HIV infectious disease (HIV infectious disease)
{: .text-alpha }

## One-Sentence Summary

Deferasirox is an oral iron chelator used for conditions of iron overload.
The TxGNN model predicts it may be effective for **HIV infectious disease**,
but there are **0 clinical trials** and only **1 relevant preclinical publication** supporting this direction, so this remains a research question.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | HIV infectious disease |
| TxGNN Prediction Score | 0.9940 |
| Evidence Level | L5 |
| Philippines Market Status | Listed in the Philippine National Formulary (PNF entries: 1) – FDA Philippines registration status is not included in this data |
| Number of PNF Entries | 1 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for deferasirox: "Exjade (deferasirox) is an orally active chelator that is selective for iron (as Fe 3+ ). It is a tridentate ligand that binds iron with high affinity in a 2:1 ratio. Although deferasirox has very low affinity for zinc and copper there are variable decreases in the serum concentration of these trace metals after the administration of deferasirox." ([DailyMed: Exjade (deferasirox) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3495a70c-870c-4968-940e-8baea152cf85), label version 2026-01-28; accessed 2026-11-19.) Based on known information, deferasirox is an iron chelator, meaning it binds iron and reduces iron available inside the body and within cells.

A 2021 laboratory study (PMID 34550543) reports that iron inside endolysosomes restricts HIV-1 Tat-mediated activation of the viral promoter (LTR), by increasing Tat oligomerization and β-catenin expression. This suggests iron levels can influence HIV-1 transcription, so a link with an iron chelator is plausible.

However, the direction of the effect is unclear. Removing iron could relieve the restriction and increase viral transcription, or it could have the opposite effect. The net effect of chelation on HIV is therefore uncertain. No study retrieved for this report tests deferasirox in HIV infection, so the evidence level is capped at L5 despite the mechanistic hint.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [34550543](https://pubmed.ncbi.nlm.nih.gov/34550543/) | 2021 | Preclinical/In vitro mechanistic study | Journal of neurovirology | Endolysosomal iron restricts Tat-mediated HIV-1 LTR transactivation by increasing Tat oligomerization and β-catenin expression; does not test deferasirox |
| [16529348](https://pubmed.ncbi.nlm.nih.gov/16529348/) | 2006 | Review | Journal of the American Pharmacists Association | General overview of new drugs including deferasirox; no HIV-specific evidence |

<!-- review:begin ph-lt-20261225-deferasirox-1 -->

## Clinical Trials Registered in the Philippines

This table lists interventional clinical trials registered on ClinicalTrials.gov that name Deferasirox as a studied intervention and that have at least one trial site in the Philippines. It is not the same as the “Clinical Trial Evidence” section on this page: that section covers trials of the indications predicted by the model, with no country filter, while this table answers whether this drug has registered trials in the Philippines. Trial titles and site names are quoted from the registry entry and are not translated. A registered trial is not evidence that the drug works for that indication, and it does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial site in the Philippines | Period |
|------|------|------|------|------|------|------|
| [NCT02435212](https://clinicaltrials.gov/study/NCT02435212) | Study to Evaluate Treatment Compliance, Efficacy and Safety of an Improved Deferasirox Formulation (Granules) in Pediatric Patients (2-<18 Years Old)… | Phase 2 | Completed | 224 | Novartis Investigative Site | 2015-10-21 – 2024-01-15 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]Philippines AND AREA[StudyType]INTERVENTIONAL); 1 trial found, 1 shown, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end ph-lt-20261225-deferasirox-1 -->

## Philippines Market Information

<!-- licenses:begin -->

| PNF entry (active ingredient) | Routes in the PNF |
|------|------|
| Deferasirox | Oral |

Source: Philippine National Formulary (PNF) Essential Medicines List, 8th Edition (as of 2 November 2022). PNF entries are formulary listings, not FDA Philippines registrations; FDA Philippines registration status is not included in this data.

<!-- licenses:end -->

## Cytotoxicity

Not applicable. Deferasirox is not an antineoplastic drug, so this section is omitted.

## Safety Considerations

- **Drug Interactions**: 100 interactions were found in the interaction database. Examples classed as **Major** include hydrocortisone, dexamethasone, betamethasone, triamcinolone, acetylsalicylic acid, mesalazine, balsalazide and several amphotericin B formulations. Examples classed as **Moderate** include rabeprazole, pioglitazone, clarithromycin, aprepitant, saxagliptin and aluminum hydroxide.

For warnings and contraindications, please refer to the package insert.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is high, but no clinical trial exists and the only supportive paper is a laboratory study on iron and HIV-1 Tat that does not test deferasirox. The direction of the effect of iron chelation on HIV is unclear.

**To proceed, the following is needed:**
- Laboratory studies testing deferasirox directly on HIV-1 replication, to settle whether chelation helps or harms
- Mechanism of action data for deferasirox
- Package insert warnings and contraindications from the Philippines regulator, for safety screening
- A review of the major interactions, especially with corticosteroids and nephrotoxic agents, if HIV patients are considered

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Philippine National Formulary (PNF) data. Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Exjade (deferasirox) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3495a70c-870c-4968-940e-8baea152cf85) |
| 2026-12-25 | Registered trials in the Philippines: 1 (selected from ClinicalTrials.gov by the country of the trial site) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

