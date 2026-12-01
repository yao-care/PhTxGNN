---
layout: default
title: Methylergometrine
parent: Model Prediction Only (L5)
nav_order: 229
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-01
description: "Methylergometrine: predicted new indication hypertrichosis (disease) (evidence level L5). Approved use: Not available"
monitor_inn: "Methylergometrine"
predicted_indications: ["hypertrichosis (disease)", "pulmonary hypertension", "migraine disorder", "Ambras type hypertrichosis universalis congenita", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "isolated genetic hair shaft abnormality", "kyphoscoliotic heart disease", "migraine with brainstem aura", "nephrogenic syndrome of inappropriate antidiuresis"]
---

# Methylergometrine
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

## Methylergometrine: From Uterotonic Use (Original Indication Not Recorded) to hypertrichosis (disease)
{: .text-alpha }

## One-Sentence Summary

Methylergometrine is an ergot-derived agent with uterotonic activity. Its original approved indication is not recorded in the local registration data compiled for this report.
The TxGNN model predicts it may be effective for **hypertrichosis**, but there are **0 clinical trials** and **0 publications** supporting this prediction.
Evidence is limited to a computational prediction, and the top-ranked prediction has no identified mechanistic rationale.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not available (the only registration has no indication text) |
| Predicted New Indication | Hypertrichosis |
| TxGNN Prediction Score | 0.9987 |
| Evidence Level | L5 |
| Philippines Market Status | Listed in the Philippine National Formulary (PNF entries: 1) – FDA Philippines registration status is not included in this data |
| Number of PNF Entries | 1 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for methylergometrine: "Methylergonovine maleate acts directly on the smooth muscle of the uterus and increases the tone, rate, and amplitude of rhythmic contractions. Thus, it induces a rapid and sustained tetanic uterotonic effect which shortens the third stage of labor and reduces blood loss." ([DailyMed: methylergonovine maleate prescribing information, Breckenridge Pharmaceutical, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8bccff44-2a39-400a-b8a4-2eb5249fdbc8), label version 2026-10-23; accessed 2026-12-01.) Based on known information, methylergometrine is an ergot-derived serotonergic, adrenergic and dopaminergic agent with uterotonic activity.

No known pathway links it to hair growth regulation. The high TxGNN score reflects network-based proximity only, and no trials or literature support it. The prediction is therefore not mechanistically supported at this stage.

Other predictions for this drug point the same way:

- **Pulmonary hypertension (rank 2):** Ergot alkaloids act on 5-HT2B receptors, and this activity is associated with pulmonary arterial hypertension and valvulopathy. This suggests potential harm rather than benefit.
- **Migraine disorder (rank 3):** This is the only prediction with some indirect literature. The ergot class link is plausible, but there is no direct evidence for methylergometrine itself.
- **Other predictions (ranks 4-10):** These include rare genetic or malformation conditions and have no plausible mechanism or evidence.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

For hypertrichosis, there is currently no related literature available.

For reference, the following two publications were retrieved for the third-ranked prediction, migraine disorder. They are indirect and do not support the hypertrichosis prediction.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [18644039](https://pubmed.ncbi.nlm.nih.gov/18644039/) | 2008 | Review | Cephalalgia | History of methysergide (synthesized from lysergic acid) in migraine, linked to the serotonin and vasodilation theories of migraine |
| [9665056](https://pubmed.ncbi.nlm.nih.gov/9665056/) | 1998 | Review | Circulation | Compared coronary vasoconstrictor potential of antimigraine drugs, including methysergide and its metabolite methylergometrine, because ergotamine and sumatriptan can cause angina-like symptoms |

---

## Philippines Market Information

<!-- licenses:begin -->

| PNF entry (active ingredient) | Routes in the PNF |
|------|------|
| Methylergometrine (methylergonovine) (as hydrogen maleate or maleate) | Injection |

Source: Philippine National Formulary (PNF) Essential Medicines List, 8th Edition (as of 2 November 2022). PNF entries are formulary listings, not FDA Philippines registrations; FDA Philippines registration status is not included in this data.

<!-- licenses:end -->

---

## Safety Considerations

- **Contraindication signals from the knowledge graph** (drug-disease contraindication links, not package insert text): hypertension and hypertensive disorders, epilepsy, kidney disease, liver disease, gallbladder disease, pyoureter, stroke and cerebrovascular disorders, cerebral infarction, arteriosclerosis obliterans, and HELLP syndrome.
- **Drug Interactions:** 92 interactions were identified, and the 20 listed in the compiled data include these main ones:
  - **Major:** isometheptene, epinephrine (including ophthalmic and topical forms), ephedrine (including nasal), lorcaserin, clarithromycin
  - **Moderate:** doxycycline, tetracycline, minocycline, aprepitant, dexamethasone, cimetidine, clotrimazole, miconazole, eluxadoline, glycerol phenylbutyrate, metreleptin, troglitazone
- **Class-related concerns:** Ergot vasoconstriction and 5-HT2B agonism raise concerns about ischemia, valvulopathy and fibrosis. These are particularly relevant for the cardiac, pulmonary hypertension and migraine-with-brainstem-aura predictions.

Package insert warnings and contraindications were not available, so please refer to the package insert for full safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a model score alone (Evidence Level L5), with no trials, no literature and no plausible mechanism for hypertrichosis.

<!-- review:begin ph-lic-20261031-methylergometrine-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The prediction rests on a model score alone (Evidence Level L5), with no trials, no literature and no plausible mechanism for hypertrichosis. The drug's only Philippines registration is cancelled, and the knowledge graph and class pharmacology raise vasoconstrictive and cardiovascular safety concerns." Removed: it said the PNF entries were cancelled, discontinued, or not current, which did not match the PNF data (the Philippine National Formulary as of 2026-10-31). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261031-methylergometrine-1 -->

**To proceed, the following is needed:**
- The mechanism of action data for methylergometrine, to test whether any link to the predicted disease exists
- The approved indication and package insert warnings and contraindications from the Philippines registration
- Preclinical or clinical evidence for the predicted indication; migraine is the only prediction with indirect supporting literature, but a safety review of its vasoconstrictive risk would come first

<!-- review:begin ph-lic-20261031-methylergometrine-2 -->

> **Review correction (2026-11-24)**: Originally stated: "Preclinical or clinical evidence for the predicted indication; migraine is the only prediction with indirect supporting literature, but a safety review of its vasoconstrictive risk would come first / Confirmation of the current market and supply status, since the only registration is cancelled" Removed: it said the PNF entries were cancelled, discontinued, or not current, which did not match the PNF data (the Philippine National Formulary as of 2026-10-31). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261031-methylergometrine-2 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Philippine National Formulary (PNF) data. Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The drug's only Philippines registration is cancelled, and the knowledge graph and class pharmacology raise vasoconstrictive and cardiovascu" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-24 | Removed: "Confirmation of the current market and supply status, since the only registration is cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-12-01 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: methylergonovine maleate prescribing information, Breckenridge Pharmaceutical, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8bccff44-2a39-400a-b8a4-2eb5249fdbc8) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

