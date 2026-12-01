---
layout: default
title: Levobupivacaine
parent: Model Prediction Only (L5)
nav_order: 204
evidence_level: L5
indication_count: 1
monitor_inn: "Levobupivacaine"
predicted_indications: ["gastroduodenitis"]
last_modified_at: 2026-11-12
description: "Levobupivacaine: predicted new indication gastroduodenitis (evidence level L5). In the Philippines: 1 PNF entry"
---

# Levobupivacaine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **1** 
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

## Levobupivacaine: long-acting amide local anesthetic (sodium channel blocker) → gastroduodenitis
{: .text-alpha }

## One-Sentence Summary

Levobupivacaine is a long-acting amide local anesthetic that blocks voltage-gated sodium channels.
The TxGNN model predicts it may be relevant to **gastroduodenitis**, but **no clinical trials and no publications** were found to support this direction, so it rests on the model prediction alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | gastroduodenitis |
| TxGNN Prediction Score | 0.9909 |
| Evidence Level | L5 |
| Philippines Market Status | Listed in the Philippine National Formulary (PNF entries: 1) – FDA Philippines registration status is not included in this data |
| Number of PNF Entries | 1 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of levobupivacaine as: Sodium channel protein type IV alpha subunit blocker ([ChEMBL CHEMBL1200749 (levobupivacaine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200749), CC BY-SA 3.0; accessed 2026-12-01.) Based on general pharmacology, levobupivacaine is a long-acting amide local anesthetic that blocks voltage-gated sodium channels, and it is used mainly for infiltration, nerve block and epidural anesthesia.

A plausible but unverified link would be local suppression of visceral pain signaling or neurogenic inflammation in the gastroduodenal mucosa. This is speculative: no study in the compiled data tests the drug in gastroduodenitis. Systemic or oral delivery would also raise concerns about cardiotoxicity and central nervous system toxicity. Route compatibility has not been assessed.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## Philippines Market Information

<!-- licenses:begin -->

| PNF entry (active ingredient) | Routes in the PNF |
|------|------|
| Levobupivacaine | Injection |

Source: Philippine National Formulary (PNF) Essential Medicines List, 8th Edition (as of 2 November 2022). PNF entries are formulary listings, not FDA Philippines registrations; FDA Philippines registration status is not included in this data.

<!-- licenses:end -->

## Safety Considerations

- **Drug Interactions**: 62 interacting drugs were identified. Examples of moderate-level interactions include aprepitant, cimetidine, clarithromycin, obeticholic acid, miconazole, clotrimazole, cobicistat, deferasirox, ticlopidine, fostamatinib, thiabendazole, primaquine, and other topical or ophthalmic local anesthetics (lidocaine, benzocaine, cocaine). Minor-level examples include dexamethasone, omeprazole, hyaluronidase and albendazole.
- **Conditions flagged for caution in the data compiled for this report**: kidney disease, liver disease, gallbladder disease, myasthenia gravis, neuromuscular junction disease, butyrylcholinesterase deficiency, and cardiovascular or heart disease. These come from drug-disease relation data, not from label text.

Please also refer to the package insert for full safety information; label warnings and contraindications were not available.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The only support is a high model score (0.9909). There are no clinical trials or publications, the mechanism data is missing, and the likely route of delivery for an anesthetic does not obviously fit a gastroduodenal condition.

**To proceed, the following is needed:**
- Mechanism of action data and a mechanistic rationale specific to gastroduodenal inflammation
- Any preclinical or clinical studies of the drug in gastroduodenitis
- Package insert warnings and contraindications from the Philippines FDA
- Assessment of route and formulation compatibility, including systemic safety (cardiac and CNS toxicity)

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1200749 (levobupivacaine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200749) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

