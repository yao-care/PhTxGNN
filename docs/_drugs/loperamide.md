---
layout: default
title: Loperamide
parent: Model Prediction Only (L5)
nav_order: 211
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-20
description: "Loperamide: predicted new indication Acute contagious conjunctivitis (evidence level L5). Approved use: Diarrheal disease, dysentery"
monitor_inn: "Loperamide"
predicted_indications: ["acute contagious conjunctivitis", "amebic dysentery", "conjunctivitis", "gastroduodenitis", "pseudomembranous conjunctivitis", "conjunctival folliculosis", "serous conjunctivitis except viral", "chronic follicular conjunctivitis", "parasitic conjunctivitis", "Angelucci syndrome"]
---

# Loperamide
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

## Loperamide: From Diarrheal Disease to Acute Contagious Conjunctivitis
{: .text-alpha }

## One-Sentence Summary

Loperamide is an anti-diarrheal drug, originally used for diarrheal disease and dysentery.
The TxGNN model predicts it may be effective for **acute contagious conjunctivitis**,
but there are **0 clinical trials** and **0 publications** supporting this prediction. The high score is most likely a computational artifact.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Diarrheal disease, dysentery |
| Predicted New Indication | Acute contagious conjunctivitis |
| TxGNN Prediction Score | 0.9997 |
| Evidence Level | L5 |
| Philippines Market Status | Listed in the Philippine National Formulary (PNF entries: 1) – FDA Philippines registration status is not included in this data |
| Number of PNF Entries | 1 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Loperamide is a peripheral mu-opioid receptor agonist. It acts on the myenteric neurons of the gut to reduce motility. According to the Mechanism of Action section of the US FDA-approved prescribing information for loperamide: "In vitro and animal studies show that loperamide hydrochloride capsules act by slowing intestinal motility and by affecting water and electrolyte movement through the bowel. Loperamide binds to the opiate receptor in the gut wall." ([DailyMed: loperamide hydrochloride prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=74b9893a-18c3-4117-85c2-edab8e7b3b3b), label version 2026-07-09; accessed 2026-11-20.)

No plausible mechanistic link was identified between this gut-acting mechanism and infectious conjunctivitis. Ocular exposure and relevance to the eye are unsupported. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

The same pattern appears in the other top-ranked predictions, which are mostly conjunctivitis variants (conjunctivitis, pseudomembranous conjunctivitis, serous conjunctivitis except viral, conjunctival folliculosis, chronic follicular conjunctivitis, parasitic conjunctivitis and Angelucci syndrome). None has clinical or mechanistic support. For amebic dysentery and gastroduodenitis, the only available literature points to safety concerns rather than efficacy (see Literature Evidence).

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

No literature is available for the top-ranked prediction (acute contagious conjunctivitis). The table below lists publications found for other high-ranking predictions, for context only. Both are safety signals rather than efficacy evidence.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [17241255](https://pubmed.ncbi.nlm.nih.gov/17241255/) | 2007 | Case Report | Journal of Travel Medicine | Fulminant amoebic colitis (toxic megacolon) in a patient with heavy loperamide use. Anti-motility agents may worsen invasive infectious diarrhea (amebic dysentery prediction). |
| [41924411](https://pubmed.ncbi.nlm.nih.gov/41924411/) | 2026 | Case Report | Cureus | Loperamide-induced respiratory depression in severe chemotherapy-related GI inflammation. Inflamed mucosa may increase systemic absorption and central opioid effects (gastroduodenitis prediction). |
| [3893119](https://pubmed.ncbi.nlm.nih.gov/3893119/) | 1985 | Review | The American Journal of Medicine | Review of non-fluid therapy and chemoprophylaxis for acute diarrhea. Not related to the predicted ocular indication (amebic dysentery prediction). |

<!-- review:begin ph-lt-20261225-loperamide-1 -->

## Clinical Trials Registered in the Philippines

This table lists interventional clinical trials registered on ClinicalTrials.gov that name Loperamide as a studied intervention and that have at least one trial site in the Philippines. It is not the same as the “Clinical Trial Evidence” section on this page: that section covers trials of the indications predicted by the model, with no country filter, while this table answers whether this drug has registered trials in the Philippines. Trial titles and site names are quoted from the registry entry and are not translated. A registered trial is not evidence that the drug works for that indication, and it does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial site in the Philippines | Period |
|------|------|------|------|------|------|------|
| [NCT05677282](https://clinicaltrials.gov/study/NCT05677282) | Single Dose Antibiotic Treatment of Acute Watery Diarrhea, Rifaximin Versus Azithromycin, With Loperamide Adjunct | Phase 4 | Active Not Recruiting | 128 | Fort Magsaysay & Camp Aguinaldo | 2022-10-28 – 2026-12 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]Philippines AND AREA[StudyType]INTERVENTIONAL); 1 trial found, 1 shown, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end ph-lt-20261225-loperamide-1 -->

## Philippines Market Information

<!-- licenses:begin -->

| PNF entry (active ingredient) | Routes in the PNF |
|------|------|
| Loperamide (as hydrochloride) | Oral |

Source: Philippine National Formulary (PNF) Essential Medicines List, 8th Edition (as of 2 November 2022). PNF entries are formulary listings, not FDA Philippines registrations; FDA Philippines registration status is not included in this data.

<!-- licenses:end -->

## Safety Considerations

- **Contraindications (from the knowledge graph, not label text)**: liver disease, gallbladder disease, paralytic ileus, intestinal obstruction, familial visceral myopathy, dysentery, diarrheal disease, infectious diarrheal disease, intestinal infectious disease.
- **Drug Interactions**: 100 interactions were found. Examples of Major interactions: abiraterone, ranitidine, fosamprenavir, gemfibrozil. Examples of Moderate interactions: codeine, dihydrocodeine, tramadol, chlorpheniramine, cetirizine, salbutamol, ethanol, galantamine, alfuzosin.
- **Safety signals from the literature**: toxic megacolon with anti-motility use in invasive infection, and systemic opioid effects (respiratory depression) when the inflamed gut mucosa increases absorption.

Please also refer to the package insert for full warnings and precautions.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a model score alone (L5), with no clinical trials, no literature and no plausible mechanism for ocular use.

<!-- review:begin ph-lic-20261106-loperamide-2 -->

> **Review correction (2026-11-24)**: Originally stated: "The prediction rests on a model score alone (L5), with no clinical trials, no literature and no plausible mechanism for ocular use. The only registration in the Philippines is cancelled." Removed: it said the PNF entries were cancelled, discontinued, or not current, which did not match the PNF data (the Philippine National Formulary as of 2026-11-06). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261106-loperamide-2 -->

**To proceed, the following is needed:**
- A plausible mechanistic rationale for loperamide in ocular surface disease, plus preclinical data
- Detailed mechanism of action data
- Package insert warnings and contraindications from the DOH-FDA Philippines
- Consideration of other candidate indications or drugs with better evidence

<!-- review:begin ph-lic-20261031-loperamide-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Package insert warnings and contraindications from the DOH-FDA Philippines / Clarification of the regulatory status, since the only registration is cancelled" Removed: it said the PNF entries were cancelled, discontinued, or not current, which did not match the PNF data (the Philippine National Formulary as of 2026-10-31). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261031-loperamide-1 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Philippine National Formulary (PNF) data. Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "Clarification of the regulatory status, since the only registration is cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-24 | Removed: "The only registration in the Philippines is cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-20 | "Detailed mechanism of action data is not otherwise available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: loperamide hydrochloride prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=74b9893a-18c3-4117-85c2-edab8e7b3b3b) |
| 2026-12-25 | Registered trials in the Philippines: 1 (selected from ClinicalTrials.gov by the country of the trial site) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

