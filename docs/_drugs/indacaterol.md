---
layout: default
title: Indacaterol
parent: Model Prediction Only (L5)
nav_order: 175
evidence_level: L5
indication_count: 10
monitor_inn: "Indacaterol"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis", "headache disorder", "trigeminal autonomic cephalalgia", "paratenonitis", "calcific tendinitis", "hypertrichosis (disease)", "bronchial disease", "myositis", "anaphylaxis", "Ambras type hypertrichosis universalis congenita"]
last_modified_at: 2026-11-12
description: "Indacaterol: predicted new indication Nephrogenic syndrome of inappropriate antidiuresis (evidence level L5). In the Philippines: 1 PNF entry"
---

# Indacaterol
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

## Indacaterol: ultra-long-acting beta2-agonist → nephrogenic syndrome of inappropriate antidiuresis
{: .text-alpha }

## One-Sentence Summary

Indacaterol is an inhaled, ultra-long-acting beta2-adrenergic agonist.
The TxGNN model predicts it may be relevant for **nephrogenic syndrome of inappropriate antidiuresis**, but **no clinical trials and no publications** currently support this prediction, so it rests on model output alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Nephrogenic syndrome of inappropriate antidiuresis |
| TxGNN Prediction Score | 0.9954 |
| Evidence Level | L5 |
| Philippines Market Status | Listed in the Philippine National Formulary (PNF entries: 1) – FDA Philippines registration status is not included in this data |
| Number of PNF Entries | 1 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of indacaterol as: Beta-2 adrenergic receptor agonist ([ChEMBL CHEMBL1789842 (indacaterol maleate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1789842), CC BY-SA 3.0; accessed 2026-12-01.) Indacaterol belongs to the long-acting beta2-adrenergic agonist class, which acts through cAMP signalling.

Nephrogenic syndrome of inappropriate antidiuresis is caused by gain-of-function variants in the vasopressin V2 receptor gene (AVPR2), which also works through cAMP signalling. A link to beta2-adrenergic agonism through this shared pathway is conceivable, but it is speculative. No data support it, and a beta2-agonist could just as plausibly not influence this condition. The high score is a computational prediction only.

## Clinical Trial Evidence

Currently no related clinical trials registered for this disease.

## Literature Evidence

Currently no related literature available for this disease.

## Philippines Market Information

<!-- review:begin ph-lic-20261106-indacaterol-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The local licence record for this drug (PNF-xxxx, Indacaterol, single-ingredient) carries no recorded dosage form or approved indication text. Market status in the Philippines is recorded as marketed." Removed: the number or status of PNF entries stated here did not match the PNF data (the Philippine National Formulary as of 2026-11-06). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. "PNF-xxxx" stands for a code an earlier version of this site's software assigned to the record; the PNF has no entry numbers, so the code is not shown. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261106-indacaterol-1 -->

<!-- licenses:begin -->

| PNF entry (active ingredient) | Routes in the PNF |
|------|------|
| Indacaterol (as maleate) + glycopyrronium (as bromide) | Inhalation |

Source: Philippine National Formulary (PNF) Essential Medicines List, 8th Edition (as of 2 November 2022). PNF entries are formulary listings, not FDA Philippines registrations; FDA Philippines registration status is not included in this data.

<!-- licenses:end -->

## Safety Considerations

- **Drug Interactions**: The interaction screen returned 100 recorded interactions. Examples with moderate severity include acarbose, famotidine, epinephrine, metformin, pioglitazone, clarithromycin, canagliflozin, dapagliflozin, alogliptin, saxagliptin, albiglutide, chlorpropamide and isometheptene. Several corticosteroids (hydrocortisone, dexamethasone, budesonide, beclomethasone, betamethasone, triamcinolone) and aprepitant are listed as minor.
- **Conditions requiring caution (from the drug-class profile, not label text)**: hypertension, long QT syndrome and other heart conduction disorders, coronary artery disease, sudden cardiac arrest, epilepsy, diabetes mellitus and hyperglycaemia, diabetic ketoacidosis, potassium deficiency, and thyrotoxicosis/hyperthyroidism.

Package insert warnings and contraindications were not available; please refer to the package insert for full safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no supporting trials or publications, so it is a model output only. The proposed mechanistic link is speculative, and the drug carries cardiovascular and metabolic cautions.

**To proceed, the following is needed:**
- Mechanistic and preclinical studies testing whether beta2-agonism affects V2 receptor/cAMP-driven water retention in this condition
- Detailed mechanism of action data
- Package insert warnings and contraindications from the Philippines regulator
- Confirmation of the current licence status and formulation

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Philippine National Formulary (PNF) data. Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The local licence record for this drug (PNF-xxxx, Indacaterol, single-ingredient) carries no recorded dosage form or approved indication tex" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-12-01 | "Detailed mechanism of action data is not available for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1789842 (indacaterol maleate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1789842) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

