---
layout: default
title: Thiopental
parent: Model Prediction Only (L5)
nav_order: 336
evidence_level: L5
indication_count: 8
last_modified_at: 2026-11-12
monitor_inn: "Thiopental"
predicted_indications: ["trichotillomania", "Prinzmetal angina", "migraine disorder", "Tourette syndrome", "migraine with brainstem aura", "obsolete bundle branch block", "substance abuse/dependence", "nephrogenic syndrome of inappropriate antidiuresis"]
description: "Thiopental: predicted new indication Trichotillomania (evidence level L5). In the Philippines: 1 PNF entry"
---

# Thiopental
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **8** 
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

## Thiopental: Trichotillomania
{: .text-alpha }

## One-Sentence Summary

Thiopental is a barbiturate, originally associated with epilepsy, pseudotumor cerebri and intracranial hypertension.
The TxGNN model predicts it may be effective for **trichotillomania**, but there are **0 clinical trials** and **0 publications** supporting this prediction, so it rests on the model score alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Trichotillomania |
| TxGNN Prediction Score | 0.9995 |
| Evidence Level | L5 |
| Philippines Market Status | Listed in the Philippine National Formulary (PNF entries: 1) – FDA Philippines registration status is not included in this data |
| Number of PNF Entries | 1 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of thiopental as: GABA-A receptor; anion channel positive allosteric modulator ([ChEMBL CHEMBL738 (thiopental sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL738), CC BY-SA 3.0; accessed 2026-12-01.) Thiopental is a barbiturate, a class known to enhance GABA-A receptor signaling.

The link to trichotillomania, a compulsive hair-pulling disorder, is speculative. One could argue that GABAergic modulation might dampen compulsive or impulsive circuitry, but no trial or publication supports this for thiopental. The prediction score is very high (rank 627 among model outputs), but a high score alone does not establish a plausible therapeutic effect.

<!-- review:begin ph-lic-20261106-thiopental-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The prediction score is very high (rank 627 among model outputs), but a high score alone does not establish a plausible therapeutic effect. The drug's registration in the Philippines has also been cancelled." Removed: it said the PNF entries were cancelled, discontinued, or not current, which did not match the PNF data (the Philippine National Formulary as of 2026-11-06). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261106-thiopental-1 -->

### Other Predicted Indications (for reference)

Other high-scoring predictions were also reviewed. None has trial evidence.

| Rank | Predicted Indication | Score | Evidence Level | Comment |
|---|---|---|---|---|
| 3 | Prinzmetal angina | 0.9994 | L5 | No evidence; cardiovascular depressant effects argue against benefit |
| 4 | Migraine disorder | 0.9994 | L5 | The only paper retrieved concerns a plant extract, not thiopental |
| 6 | Tourette syndrome | 0.9990 | L5 | No evidence |
| 7 | Migraine with brainstem aura | 0.9990 | L5 | The only paper concerns metoprolol, not thiopental |
| 8 | Bundle branch block (obsolete term) | 0.9990 | L5 | Likely an ontology mapping issue |
| 9 | Substance abuse/dependence | 0.9989 | L5 | Papers describe barbiturate dependence and misuse, which is a safety signal rather than a therapeutic one |
| 10 | Nephrogenic syndrome of inappropriate antidiuresis | 0.9985 | L5 | No plausible mechanism |

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for trichotillomania.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [8223422](https://pubmed.ncbi.nlm.nih.gov/8223422/) | 1993 | Cohort | Epilepsy Res | Thiopental test in 103 epilepsy surgery candidates, using EEG changes to localize focal dysfunction (a diagnostic use, not a treatment) |
| [18759609](https://pubmed.ncbi.nlm.nih.gov/18759609/) | 2009 | Cohort | J Neurosurg | EEG seizure activity in head-injury patients treated with an ICP-targeted protocol |
| [9805996](https://pubmed.ncbi.nlm.nih.gov/9805996/) | 1998 | Case report | Rinsho Shinkeigaku | Severe frontal-origin status epilepticus treated with corticosteroids |
| [12446223](https://pubmed.ncbi.nlm.nih.gov/12446223/) | 2002 | Case report | Epileptic Disord | Epilepsy surgery for status epilepticus caused by cortical dysplasia in an infant |

## Philippines Market Information

<!-- licenses:begin -->

| PNF entry (active ingredient) | Routes in the PNF |
|------|------|
| Thiopental Sodium | Injection |

Source: Philippine National Formulary (PNF) Essential Medicines List, 8th Edition (as of 2 November 2022). PNF entries are formulary listings, not FDA Philippines registrations; FDA Philippines registration status is not included in this data.

<!-- licenses:end -->

## Safety Considerations

  - Kidney and liver disease, kidney failure, uremia, gallbladder disease
  - Asthma (including intrinsic and allergic asthma)
  - Hypotensive disorder
  - Anemia
  - Adrenal insufficiency (Addison disease, congenital adrenal hyperplasia and related disorders)
  - Myasthenia gravis and neuromuscular junction disease
  - Variegate porphyria and acute intermittent porphyria
  - Hypothyroidism and myxedema
- **Drug Interactions**: 45 interactions were identified in total. Major interactions include **ethanol** and **warfarin**. Moderate interactions include morphine, codeine, hydrocodone, dextromethorphan, dronabinol, nabilone, cetirizine, doxycycline, methylene blue, nitisinone, and radioactive iodide (I-123 and I-131). Minor interactions include cimetidine, promethazine, pyridoxine, and sulfasalazine.
- **Misuse potential**: The literature describes barbiturate tolerance, physical dependence, and overdose risk.

Please refer to the package insert for full warnings and contraindications, as label-based safety data were not available.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction for trichotillomania is based only on a model score, with no clinical trials or publications (Evidence Level L5). The mechanism is speculative, safety data from the label are missing. Thiopental is also an injectable anesthetic-class barbiturate with significant safety constraints, which makes it a poor fit for a chronic behavioral disorder.

<!-- review:begin ph-lic-20261106-thiopental-2 -->

> **Review correction (2026-11-24)**: Originally stated: "The mechanism is speculative, safety data from the label are missing, and the Philippines registration is cancelled." Removed: it said the PNF entries were cancelled, discontinued, or not current, which did not match the PNF data (the Philippine National Formulary as of 2026-11-06). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261106-thiopental-2 -->

**To proceed, the following is needed:**
- Mechanism of action data to assess whether any link to trichotillomania is credible
- Package insert warnings and contraindications from the DOH-FDA Philippines
- Any preclinical or clinical evidence for thiopental in trichotillomania
- Review of whether a barbiturate anesthetic is a practical candidate for this condition, including route of administration, dosing, and risk-benefit
- Consideration of better-supported alternatives, such as the epilepsy-related predictions, which already have indirect literature

<!-- review:begin ph-lic-20261106-thiopental-3 -->

> **Review correction (2026-11-24)**: Originally stated: "Review of whether a barbiturate anesthetic is a practical candidate for this condition, including route of administration, dosing, and risk-benefit / Clarification of the cancelled registration status and whether any product is available locally" Removed: it said the PNF entries were cancelled, discontinued, or not current, which did not match the PNF data (the Philippine National Formulary as of 2026-11-06). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261106-thiopental-3 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Philippine National Formulary (PNF) data. Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The drug's registration in the Philippines has also been cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-24 | Removed: "and the Philippines registration is cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-24 | Removed: "Clarification of the cancelled registration status and whether any product is available locally" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-12-01 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL738 (thiopental sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL738) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

