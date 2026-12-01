---
layout: default
title: Colistin
parent: Model Prediction Only (L5)
nav_order: 88
evidence_level: L5
indication_count: 10
monitor_inn: "Colistin"
predicted_indications: ["postinfectious vasculitis", "post-bacterial disorder", "post-infectious syndrome", "Chagas cardiomyopathy", "infection-related hemolytic uremic syndrome", "infective urethral stricture", "paratyphoid fever", "sinusitis", "chronic rhinosinusitis", "chronic ethmoidal sinusitis"]
last_modified_at: 2026-11-12
description: "Colistin: predicted new indication postinfectious vasculitis (evidence level L5). In the Philippines: 1 PNF entry"
---

# Colistin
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

## Colistin: polymyxin antibiotic (Gram-negative outer-membrane disruptor) → postinfectious vasculitis
{: .text-alpha }

## One-Sentence Summary

Colistin is a polymyxin antibiotic that acts against Gram-negative bacteria.
The TxGNN model predicts it may be relevant to **postinfectious vasculitis**, with a score of 0.9991.
There are currently **no clinical trials** and **no publications** that study this disease, so the prediction rests on the model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | postinfectious vasculitis |
| TxGNN Prediction Score | 0.9991 |
| Evidence Level | L5 |
| Philippines Market Status | Listed in the Philippine National Formulary (PNF entries: 1) – FDA Philippines registration status is not included in this data |
| Number of PNF Entries | 1 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of colistin as: Cell outer membrane inhibitor ([ChEMBL CHEMBL6067482 (colistin sulfate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL6067482), CC BY-SA 3.0; accessed 2026-12-01.) Colistin belongs to the polymyxin class, which disrupts the outer membrane of Gram-negative bacteria. This is a direct antibacterial action.

Postinfectious vasculitis is an immune-mediated inflammatory condition that follows an infection rather than an active bacterial infection itself. No established link connects colistin's antibacterial mechanism to this immune process. The model's high score therefore should not be read as mechanistic support. In addition, colistin's known kidney and nerve toxicity argues against its use in this setting.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Philippines Market Information

<!-- licenses:begin -->

| PNF entry (active ingredient) | Routes in the PNF |
|------|------|
| Colistin | Injection |

Source: Philippine National Formulary (PNF) Essential Medicines List, 8th Edition (as of 2 November 2022). PNF entries are formulary listings, not FDA Philippines registrations; FDA Philippines registration status is not included in this data.

<!-- licenses:end -->

Its details, including indication text, are not recorded.

<!-- review:begin ph-lic-20261106-colistin-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The local data lists one licence for colistin as a single-ingredient product. Its details, including dosage form and indication text, are not recorded." Removed: the number or status of PNF entries stated here did not match the PNF data (the Philippine National Formulary as of 2026-11-06). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261106-colistin-1 -->

## Safety Considerations

Please refer to the package insert for safety information.

Colistin is generally known to carry risks to the kidneys and nervous system. These risks are a particular concern in a condition that may already involve kidney injury, such as vasculitis. The data compiled for this report records no drug interaction entries.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no supporting clinical trials or literature, and no plausible mechanistic link to an immune-mediated condition. Colistin's toxicity profile adds further caution. The evidence level is L5 (model prediction only).

**To proceed, the following is needed:**
- Mechanism of action data for colistin
- Package insert warnings and contraindications from the Philippines regulator
- Any preclinical or clinical studies that directly examine colistin in postinfectious vasculitis
- A clear immunological rationale for why an antibacterial would help in this condition

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Philippine National Formulary (PNF) data. Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The local data lists one licence for colistin as a single-ingredient product. dosage form and" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-12-01 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL6067482 (colistin sulfate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL6067482) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

