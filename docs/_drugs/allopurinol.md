---
layout: default
title: Allopurinol
parent: Model Prediction Only (L5)
nav_order: 19
evidence_level: L5
indication_count: 10
monitor_inn: "Allopurinol"
predicted_indications: ["hepatic porphyria", "hepatopulmonary syndrome", "idiopathic copper-associated cirrhosis", "hepatoportal sclerosis", "primitive portal vein thrombosis", "early-onset familial noncirrhotic portal hypertension", "disorder of phenylalanine metabolism", "immune-mediated necrotizing myopathy", "antisynthetase syndrome", "idiopathic eosinophilic myositis"]
last_modified_at: 2026-11-20
description: "Allopurinol: predicted new indication Hepatic porphyria (evidence level L5). Approved use: Gout, hyperuricemia and acute urate nephropathy"
---

# Allopurinol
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

## Allopurinol: From Gout to Hepatic Porphyria
{: .text-alpha }

## One-Sentence Summary

Allopurinol is a xanthine oxidase inhibitor whose relations recorded in the knowledge graph include gout, hyperuricemia and acute urate nephropathy.
The TxGNN model predicts it may be relevant to **hepatic porphyria**, but **no clinical trials** and only **2 hypothesis-level or off-target publications** are available, so the prediction rests on the model score alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Gout, hyperuricemia and acute urate nephropathy (relations recorded in the knowledge graph; the local licence record contains no indication text) |
| Predicted New Indication | Hepatic porphyria |
| TxGNN Prediction Score | 0.9995 |
| Evidence Level | L5 |
| Philippines Market Status | Listed in the Philippine National Formulary (PNF entries: 1) – FDA Philippines registration status is not included in this data |
| Number of PNF Entries | 1 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for allopurinol: "Allopurinol is a structural analogue of the natural purine base, hypoxanthine. Allopurinol and its oxypurinol metabolite inhibitor xanthine oxidase, the enzyme responsible for the conversion of hypoxanthine to xanthine and of xanthine to uric acid, the end product of purine metabolism in humans." ([DailyMed: Aloprim (allopurinol) prescribing information, Mylan Institutional LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=10cc918f-aa44-415b-932d-2404695ac449), label version 2022-02-18; accessed 2026-11-19.) Allopurinol is generally known as a xanthine oxidase inhibitor used to lower uric acid. This general background is not drawn from the compiled data.

The link to hepatic porphyria is weak and may even point in the opposite direction. Allopurinol has been reported to have porphyrinogenic effects in experimental models, possibly through interaction with hepatic heme biosynthesis (ALAS1 regulation). The two retrieved papers do not show a therapeutic benefit. One is a hypothesis paper proposing to target 5-aminolevulinate synthase in acute hepatic porphyrias. The other is a rat study of carbamazepine, a different drug.

The high TxGNN score is a model prediction only. It could reflect an association with adverse heme effects rather than benefit. Other predicted diseases, such as hepatopulmonary syndrome and several portal or hepatic disorders, share an identical score of 0.9994. The score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [31443750](https://pubmed.ncbi.nlm.nih.gov/31443750/) | 2019 | Hypothesis/Review | Medical Hypotheses | Proposes metabolic targeting of liver 5-aminolevulinate synthase, using tryptophan or inhibiting heme use by tryptophan 2,3-dioxygenase, as a therapy for acute hepatic porphyrias. It does not study allopurinol. |
| [1567472](https://pubmed.ncbi.nlm.nih.gov/1567472/) | 1992 | Animal study | Biochemical Pharmacology | Low-dose carbamazepine worsened heme metabolism changes in rat liver, relevant to porphyria exacerbation. It is a different drug. |

No clinical trials are currently registered for this prediction. Neither paper directly studies allopurinol in hepatic porphyria, so the evidence level is capped at L5.

---

<!-- review:begin ph-lt-20261225-allopurinol-1 -->

## Clinical Trials Registered in the Philippines

This table lists interventional clinical trials registered on ClinicalTrials.gov that name Allopurinol as a studied intervention and that have at least one trial site in the Philippines. It is not the same as the “Clinical Trial Evidence” section on this page: that section covers trials of the indications predicted by the model, with no country filter, while this table answers whether this drug has registered trials in the Philippines. Trial titles and site names are quoted from the registry entry and are not translated. A registered trial is not evidence that the drug works for that indication, and it does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial site in the Philippines | Period |
|------|------|------|------|------|------|------|
| [NCT05586971](https://clinicaltrials.gov/study/NCT05586971) | Tigulixostat, Phase 3 Study, Allopurinol Controlled in Gout Patients | Phase 3 | Completed | 2202 | Angeles University Foundation Medical Center · Baguio General Hospital and Medical Center · Cebu Doctors' University Hospital and 11 more | 2023-03-30 – 2025-05-06 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]Philippines AND AREA[StudyType]INTERVENTIONAL); 1 trial found, 1 shown, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end ph-lt-20261225-allopurinol-1 -->

## Philippines Market Information

<!-- licenses:begin -->

| PNF entry (active ingredient) | Routes in the PNF |
|------|------|
| Allopurinol | Oral |

Source: Philippine National Formulary (PNF) Essential Medicines List, 8th Edition (as of 2 November 2022). PNF entries are formulary listings, not FDA Philippines registrations; FDA Philippines registration status is not included in this data.

<!-- licenses:end -->

The list is complete.

<!-- review:begin ph-lic-20261106-allopurinol-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The record lists 1 single-ingredient registration with valid status. The list is complete." Removed: the number or status of PNF entries stated here did not match the PNF data (the Philippine National Formulary as of 2026-11-06). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261106-allopurinol-1 -->

---

## Safety Considerations

- **Relations recorded in the knowledge graph (not label text)**: Contraindication relations are recorded for liver disease, gallbladder disease, impaired renal function, hypersensitivity vasculitis, cutaneous leukocytoclastic angiitis, allergic cutaneous vasculitis and anti-glomerular basement membrane disease.
- **Drug Interactions**: 100 interactions were found in the DDI database. Moderate-level interactions include:
  - aluminum hydroxide
  - attapulgite
  - kaolin
  - magaldrate
  - sucralfate

  Minor-level interactions include amoxicillin and chlorpropamide. Several others, such as metformin, omeprazole, glimepiride and morphine, are of unknown severity.
- **Disease-specific concern**: The retrieved rationale notes that allopurinol may be a concern in porphyria. For other predicted diseases it notes rare hypersensitivity reactions (such as DRESS) and reports of myopathy.

Please refer to the package insert for the full warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by a model score. No trial or publication directly studies allopurinol in hepatic porphyria, and the available literature suggests possible harm rather than benefit. The other nine predicted diseases also have no direct supporting evidence.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the Philippine regulator
- Mechanism of action data
- Clinical or mechanistic evidence on allopurinol's effect on heme biosynthesis and porphyria, including safety in porphyria patients
- Expert review of whether the score reflects an adverse association rather than a therapeutic one

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Philippine National Formulary (PNF) data. Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The record lists 1 single-ingredient registration with valid status" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Aloprim (allopurinol) prescribing information, Mylan Institutional LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=10cc918f-aa44-415b-932d-2404695ac449) |
| 2026-12-25 | Registered trials in the Philippines: 1 (selected from ClinicalTrials.gov by the country of the trial site) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

