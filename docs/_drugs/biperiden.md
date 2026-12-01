---
layout: default
title: Biperiden
parent: Model Prediction Only (L5)
nav_order: 45
evidence_level: L5
indication_count: 10
monitor_inn: "Biperiden"
predicted_indications: ["Rasmussen subacute encephalitis", "myelitis", "PLA2G6-associated neurodegeneration", "transaldolase deficiency", "fructose-1,6-bisphosphatase deficiency", "progressive supranuclear palsy-corticobasal syndrome", "paralysis agitans, juvenile, of Hunt", "Lewy body dementia", "attention deficit-hyperactivity disorder", "X-linked intellectual disability-ataxia-apraxia syndrome"]
last_modified_at: 2026-11-12
description: "Biperiden: predicted new indication Rasmussen subacute encephalitis (evidence level L5). In the Philippines: 1 PNF entry"
---

# Biperiden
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

## Biperiden: Central muscarinic antagonist → Rasmussen subacute encephalitis
{: .text-alpha }

## One-Sentence Summary

Biperiden is an anticholinergic medicine that acts on the central nervous system and is used for movement disorders.
The TxGNN model predicts it may be effective for **Rasmussen subacute encephalitis**, but **no clinical trials and no publications** on this disease were found, so the prediction rests on the model score alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Rasmussen subacute encephalitis |
| TxGNN Prediction Score | 0.9994 |
| Evidence Level | L5 |
| Philippines Market Status | Listed in the Philippine National Formulary (PNF entries: 1) – FDA Philippines registration status is not included in this data |
| Number of PNF Entries | 1 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of biperiden as: Muscarinic acetylcholine receptor M1 antagonist ([ChEMBL CHEMBL1201035 (biperiden hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201035), CC BY-SA 3.0; accessed 2026-12-01.) Biperiden is generally known as a central muscarinic anticholinergic agent. One speculative link is that modulating cholinergic signalling might affect a focal, inflammatory epileptic encephalopathy.

This link is weak. Rasmussen encephalitis is an immune-mediated disease driven by T-cell cytotoxicity, and biperiden has no known immunomodulatory action. The high score (0.9994) is a model-derived prediction only and should not be read as evidence of benefit.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Philippines Market Information

<!-- licenses:begin -->

| PNF entry (active ingredient) | Routes in the PNF |
|------|------|
| Biperiden | Oral, Injection |

Source: Philippine National Formulary (PNF) Essential Medicines List, 8th Edition (as of 2 November 2022). PNF entries are formulary listings, not FDA Philippines registrations; FDA Philippines registration status is not included in this data.

<!-- licenses:end -->

## Safety Considerations

- **Drug Interactions**: 75 interactions were found in total. The two classed as Major involve potassium salts (potassium chloride and potassium citrate). Many Moderate interactions involve other anticholinergic or antispasmodic agents (e.g., atropine, hyoscyamine, dicyclomine, glycopyrronium, propantheline), opioids and related agents (e.g., morphine, loperamide, opium), and others such as metoclopramide, dronabinol, nabilone, eluxadoline and pramlintide.

Please refer to the package insert for other safety information, including warnings and contraindications, which were not available in the data compiled for this report.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by a model score. There are no trials or publications on this disease, and the proposed mechanism is speculative and conflicts with the immune-mediated nature of the disease.

**To proceed, the following is needed:**
- Any clinical or preclinical study that directly examines biperiden in Rasmussen encephalitis
- Detailed mechanism of action data
- Package insert warnings and contraindications from the Philippines regulator
- A safety review for the target population, given the many interacting drugs

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1201035 (biperiden hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201035) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

