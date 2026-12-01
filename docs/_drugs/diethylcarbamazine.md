---
layout: default
title: Diethylcarbamazine
parent: Model Prediction Only (L5)
nav_order: 107
evidence_level: L5
indication_count: 2
monitor_inn: "Diethylcarbamazine"
predicted_indications: ["syndromic lymphedema", "primary lymphedema"]
last_modified_at: 2026-11-12
description: "Diethylcarbamazine: predicted new indication syndromic lymphedema (evidence level L5). In the Philippines: 1 PNF entry"
---

# Diethylcarbamazine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **2** 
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

## Diethylcarbamazine: antifilarial anthelmintic → syndromic lymphedema
{: .text-alpha }

## One-Sentence Summary

Diethylcarbamazine is an antifilarial medicine used against filarial parasite infections. The TxGNN model predicts it may be relevant to **syndromic lymphedema**, but the data compiled for this report contain **no clinical trials** and **no publications that directly study this disease**. The prediction therefore rests on the model score alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | syndromic lymphedema |
| TxGNN Prediction Score | 0.9959 |
| Evidence Level | L5 |
| Philippines Market Status | Listed in the Philippine National Formulary (PNF entries: 1) – FDA Philippines registration status is not included in this data |
| Number of PNF Entries | 1 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of diethylcarbamazine as: Nematode GABA-A receptor positive modulator ([ChEMBL CHEMBL937 (diethylcarbamazine citrate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL937), CC BY-SA 3.0; accessed 2026-12-01.) Published reviews describe diethylcarbamazine as mainly a microfilaricide, acting on the parasite's neuromuscular system and promoting immune-mediated killing of the parasite.

The link to lymphedema is indirect. Filarial infection can damage the lymphatic system and cause secondary lymphedema (elephantiasis), and diethylcarbamazine treats the infection. Syndromic lymphedema, however, is a genetic, non-infectious condition caused by developmental defects of the lymphatic system. Nothing in the available data shows that an antiparasitic action would correct such defects.

The high score (0.9959) most likely reflects the model's proximity between this drug and filarial lymphedema, not a true mechanism in syndromic disease. The prediction should be treated as a hypothesis only.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

None of the retrieved publications studies syndromic lymphedema directly. The two items below were retrieved for this prediction, and both concern filarial disease.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [1580599](https://pubmed.ncbi.nlm.nih.gov/1580599/) | 1992 | Review | Annual Review of Medicine | Tropical pulmonary eosinophilia is an immune hyperreaction to filarial parasites, with nocturnal cough, breathlessness and blood eosinophilia. |
| [24772754](https://pubmed.ncbi.nlm.nih.gov/24772754/) | 2013 | Case report | J Assoc Physicians India | A woman with filarial chyluria and nephrotic-range proteinuria was treated with renal pelvic sclerotherapy plus diethylcarbamazine and stayed asymptomatic for 19 months. |

## Philippines Market Information

<!-- licenses:begin -->

| PNF entry (active ingredient) | Routes in the PNF |
|------|------|
| Diethylcarbamazine | Oral |

Source: Philippine National Formulary (PNF) Essential Medicines List, 8th Edition (as of 2 November 2022). PNF entries are formulary listings, not FDA Philippines registrations; FDA Philippines registration status is not included in this data.

<!-- licenses:end -->

No manufacturer or indication text is recorded for it.

<!-- review:begin ph-lic-20261106-diethylcarbamazine-1 -->

> **Review correction (2026-11-24)**: Originally stated: "One single-ingredient registration is recorded locally (PNF-xxxx, Diethylcarbamazine). No dosage form, manufacturer or indication text is recorded for it." Removed: the number or status of PNF entries stated here did not match the PNF data (the Philippine National Formulary as of 2026-11-06). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. "PNF-xxxx" stands for a code an earlier version of this site's software assigned to the record; the PNF has no entry numbers, so the code is not shown. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261106-diethylcarbamazine-1 -->

## Safety Considerations

Please refer to the package insert for safety information. No drug-interaction records were found in the data compiled for this report. Published reviews note that diethylcarbamazine can cause severe adverse ocular events in people with onchocerciasis, which limits its use where that infection is present.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
No trial or publication studies syndromic lymphedema directly, so the evidence level is L5. The high score appears to come from the drug's link to filarial lymphedema, not from a mechanism relevant to genetic lymphatic defects.

**To proceed, the following is needed:**
- Mechanism-of-action data for diethylcarbamazine
- Any preclinical or clinical study of the drug in syndromic lymphedema
- Package insert warnings and contraindications from the Philippine regulator
- Clarification of the registration's indication text and dosage form

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Philippine National Formulary (PNF) data. Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "One single-ingredient registration is recorded locally (PNF-xxxx, Diethylcarbamazine). dosage form" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-12-01 | "Detailed mechanism-of-action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL937 (diethylcarbamazine citrate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL937) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

