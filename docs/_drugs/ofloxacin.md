---
layout: default
title: Ofloxacin
parent: Model Prediction Only (L5)
nav_order: 261
evidence_level: L5
indication_count: 10
monitor_inn: "Ofloxacin"
predicted_indications: ["polyclonal hyperviscosity syndrome", "hyperamylasemia", "congenital analbuminemia", "blood group incompatibility", "premalignant hematological system disease", "monoclonal gammopathy", "hematological disease associated with an acquired peripheral neuropathy", "septicemic plague", "congenital hematological disorder", "punctate epithelial keratoconjunctivitis"]
last_modified_at: 2026-11-20
description: "Ofloxacin: predicted new indication Polyclonal hyperviscosity syndrome (evidence level L5). In the Philippines: 1 PNF entry"
---

# Ofloxacin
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

## Ofloxacin: Polyclonal hyperviscosity syndrome
{: .text-alpha }

## One-Sentence Summary

Ofloxacin is a fluoroquinolone antibiotic.
The TxGNN model predicts it may be effective for **polyclonal hyperviscosity syndrome**, but **no clinical trials and no publications** support this prediction, so it rests on model output alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Polyclonal hyperviscosity syndrome |
| TxGNN Prediction Score | 0.9991 |
| Evidence Level | L5 |
| Philippines Market Status | Listed in the Philippine National Formulary (PNF entries: 1) – FDA Philippines registration status is not included in this data |
| Number of PNF Entries | 1 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for ofloxacin: "Ofloxacin exerts its antibacterial activity by inhibiting DNA gyrase, a bacterial topoisomerase. DNA gyrase is an essential enzyme which controls DNA topology and assists in DNA replication, repair, deactivation, and transcription." ([DailyMed: Ofloxacin Otic (ofloxacin) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=42366170-e536-46a1-9735-d76e5820a9de), label version 2026-10-23; accessed 2026-11-19.) Ofloxacin is generally known as a fluoroquinolone that inhibits bacterial DNA gyrase and topoisomerase IV.

Polyclonal hyperviscosity syndrome is driven by elevated serum immunoglobulins, not by bacterial infection. No plausible mechanistic link to ofloxacin's antibacterial action was identified. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. It should not be read as evidence of benefit.

The data also include other predictions, all at L5 except plague:
- **Septicemic plague** is biologically plausible, with in vitro and animal data (mouse and monkey plague models, susceptibility studies of *Yersinia pestis*). It has no human trials, and its listed level is L4 as a research question. This is a better-supported lead than the top-ranked prediction.
- **Punctate epithelial keratoconjunctivitis** has only one case report about a vernal shield ulcer, which does not show an ofloxacin effect. Under the evidence rules, it is L5, not the L4 shown in the source data.
- Hyperamylasemia, congenital analbuminemia, blood group incompatibility, premalignant hematological disease, monoclonal gammopathy, hematological disease with acquired peripheral neuropathy and congenital hematological disorder have no mechanistic rationale and no relevant evidence. Fluoroquinolones carry a peripheral neuropathy warning, so benefit in that last neuropathy-related condition is counterintuitive.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for polyclonal hyperviscosity syndrome.

<!-- review:begin ph-lt-20261225-ofloxacin-1 -->

## Clinical Trials Registered in the Philippines

This table lists interventional clinical trials registered on ClinicalTrials.gov that name Ofloxacin as a studied intervention and that have at least one trial site in the Philippines. It is not the same as the “Clinical Trial Evidence” section on this page: that section covers trials of the indications predicted by the model, with no country filter, while this table answers whether this drug has registered trials in the Philippines. Trial titles and site names are quoted from the registry entry and are not translated. A registered trial is not evidence that the drug works for that indication, and it does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial site in the Philippines | Period |
|------|------|------|------|------|------|------|
| [NCT04403334](https://clinicaltrials.gov/study/NCT04403334) | Postoperative Safety Outcomes of Intraoperative Intracameral Preservative-Free Moxifloxacin Versus Levofloxacin | Phase 4 | Completed | 114 | Peregrine Eye and Laser Instittute | 2018-01-02 – 2018-04-28 |
| [NCT03474198](https://clinicaltrials.gov/study/NCT03474198) | Two-month Regimens Using Novel Combinations to Augment Treatment Effectiveness for Drug-sensitive Tuberculosis | Phase 2/3 | Completed | 675 | Perpetual Succour Hospital · De La Salle Health Sciences Institute · Lung Center Philippines and 3 more | 2018-03-21 – 2022-01-20 |
| [NCT00453349](https://clinicaltrials.gov/study/NCT00453349) | A Trial Comparing Moxifloxacin Versus Levofloxacin Plus Metronidazole In Uncomplicated Pelvic Inflammatory Disease | Phase 3 | Completed | 460 | Manila | 2007-01 – 2008-05 |
| [NCT03828201](https://clinicaltrials.gov/study/NCT03828201) | Efficacy and Tolerability of Bedaquiline, Delamanid, Levofloxacin, Linezolid, and Clofazimine to Treat MDR-TB | Phase 2 | Active Not Recruiting | 271 | TB-HIV Innovations & Clinical Research Foundation Corp | 2022-06-07 – 2027-05 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]Philippines AND AREA[StudyType]INTERVENTIONAL); 4 trials found, 4 shown, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end ph-lt-20261225-ofloxacin-1 -->

## Philippines Market Information

<!-- licenses:begin -->

| PNF entry (active ingredient) | Routes in the PNF |
|------|------|
| Ofloxacin | Oral, Eye Drops Solution, Ear Drops Solution |

Source: Philippine National Formulary (PNF) Essential Medicines List, 8th Edition (as of 2 November 2022). PNF entries are formulary listings, not FDA Philippines registrations; FDA Philippines registration status is not included in this data.

<!-- licenses:end -->

No approved indication text is available in the data compiled for this report, so the approved uses in the Philippines cannot be confirmed. The infections listed above are relations recorded in the knowledge graph, not confirmed approved indications.

<!-- review:begin ph-lic-20261106-ofloxacin-1 -->

> **Review correction (2026-11-06)**: Originally stated: "The registration is a single-ingredient product with valid status. No approved indication text is available in the data compiled for this report, so the approved uses in the Philippines cannot be confirmed." Removed: it described the products as single-ingredient or combination products in a way that did not match the PNF data (the Philippine National Formulary as of 2026-11-06). Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261106-ofloxacin-1 -->

## Safety Considerations

- **Relations recorded in the knowledge graph as contraindications** (not label text): long QT syndrome, torsades de pointes, liver failure, drug-induced liver injury, epilepsy, kidney disease and impaired renal function, myasthenia gravis, peripheral neuropathy, tendinitis, rhabdomyolysis, diabetes mellitus, diabetic ketoacidosis, thrombocytopenia, leukopenia, anemia, potassium deficiency, *Clostridium difficile* colitis, and others.
- **Drug Interactions**: 100 interactions were found. The listed ones include:
  - **Major**: hydrocortisone, dexamethasone, betamethasone, triamcinolone, bupropion, chlorpropamide.
  - **Moderate**: antidiabetic drugs (metformin, pioglitazone, acarbose, alogliptin, albiglutide, canagliflozin), famotidine, loperamide, acetylsalicylic acid, balsalazide, bisacodyl, calcium and potassium salts.

Please refer to the package insert for official warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction for polyclonal hyperviscosity syndrome has no clinical, literature or mechanistic support and is L5. Several knowledge-graph contraindications, including QT prolongation, neuropathy and liver and kidney disease, add caution.

**To proceed, the following is needed:**
- A plausible mechanistic hypothesis linking ofloxacin to immunoglobulin-driven hyperviscosity
- Mechanism of action data and the Philippines package insert (warnings, contraindications, approved indications)
- If a repurposing lead is wanted, consider re-prioritising toward septicemic plague, where in vitro and animal data exist; it would need human evidence and a review of the local regulatory position

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Philippine National Formulary (PNF) data. Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-06 | Removed: "The registration is a single-ingredient product with valid status" | Corrected | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Ofloxacin Otic (ofloxacin) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=42366170-e536-46a1-9735-d76e5820a9de) |
| 2026-12-25 | Registered trials in the Philippines: 4 (selected from ClinicalTrials.gov by the country of the trial site) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

