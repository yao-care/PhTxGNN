---
layout: default
title: Morphine
parent: Model Prediction Only (L5)
nav_order: 241
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-20
monitor_inn: "Morphine"
predicted_indications: ["myofascial pain syndrome", "manic bipolar affective disorder", "Tourette syndrome", "restless legs syndrome", "attention deficit hyperactivity disorder, inattentive type", "migraine disorder", "trichotillomania", "methemoglobinemia", "migraine with brainstem aura", "specific developmental disorder"]
description: "Morphine: predicted new indication Myofascial pain syndrome (evidence level L5). In the Philippines: 1 PNF entry"
---

# Morphine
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

## Morphine: Myofascial pain syndrome
{: .text-alpha }

## One-Sentence Summary

Morphine is an opioid analgesic.
The TxGNN model predicts it may be useful for **myofascial pain syndrome**, but **no clinical trials** and **no publications that directly test morphine in this disease** were found.
The evidence level is therefore L5, model prediction only.

<!-- review:begin ph-lic-20261201s-morphine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Morphine is an opioid analgesic that is on the Philippine market." Removed a fixed statement about the product's market or registration status (review 2026-12-01): it would change with the regulator data, and the PNF data used by this site are formulary listings, not FDA Philippines registrations. The Quick Overview and the PNF entry table under Philippines Market Information show the current PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261201s-morphine-1 -->

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Myofascial pain syndrome |
| TxGNN Prediction Score | 0.9975 |
| Evidence Level | L5 |
| Philippines Market Status | Listed in the Philippine National Formulary (PNF entries: 1) – FDA Philippines registration status is not included in this data |
| Number of PNF Entries | 1 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for morphine: "Morphine is a full opioid agonist and is relatively selective for the mu-opioid receptor, although it can bind to other opioid receptors at higher doses. The principal therapeutic action of morphine is analgesia. Like all full opioid agonists, there is no ceiling effect for analgesia with morphine." ([DailyMed: Ms Contin (morphine sulfate) prescribing information, Rhodes Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c354b3bf-86c0-4bb8-8b1f-be2164942698), label version 2026-08-14; accessed 2026-11-19.) Morphine is a well-known mu-opioid receptor agonist with established pain-relieving effects, so a link to chronic musculoskeletal pain is plausible in principle.

The retrieved literature is only indirect. It covers a stretching exercise program in patients with "legacy pain" and opioid use, opioid use in temporomandibular joint dysfunction, and perioperative or nerve-block studies. None of these tests morphine as a treatment for myofascial pain syndrome. Opioids are also generally not recommended for long-term management of myofascial pain, so the high model score should be treated as a hypothesis, not as evidence of benefit.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

None of the publications below directly studies morphine in myofascial pain syndrome.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [35066974](https://pubmed.ncbi.nlm.nih.gov/35066974/) | 2022 | Cohort | Pain Pract | Structured stretching program for myofascial pain and opioid usage in "legacy pain" patients; tests exercise, not morphine |
| [41664327](https://pubmed.ncbi.nlm.nih.gov/41664327/) | 2026 | RCT | Asian Spine J | Dexmedetomidine plus morphine versus ropivacaine for myofascial infiltration in spinal fusion; concerns postoperative pain, not myofascial pain syndrome |
| [39793344](https://pubmed.ncbi.nlm.nih.gov/39793344/) | 2025 | RCT | Eur J Obstet Gynecol Reprod Biol | Pudendal nerve block for pain after botulinum toxin injection in myofascial pelvic pain; morphine not studied |
| [21419546](https://pubmed.ncbi.nlm.nih.gov/21419546/) | 2011 | Review | J Oral Maxillofac Surg | Long-term opioid use in temporomandibular joint dysfunction can be neither supported nor refuted by current evidence |
| [16967674](https://pubmed.ncbi.nlm.nih.gov/16967674/) | 2006 | Review | J Calif Dent Assoc | Use of oral medications, infusions and injections in differential diagnosis of orofacial pain |
| [16713811](https://pubmed.ncbi.nlm.nih.gov/16713811/) | 2006 | Not classified | J Oral Maxillofac Surg | Arthrocentesis followed by intra-articular morphine for refractory temporomandibular joint pain |

## Philippines Market Information

<!-- licenses:begin -->

| PNF entry (active ingredient) | Routes in the PNF |
|------|------|
| Morphine (as sulfate) | Oral, Injection |

Source: Philippine National Formulary (PNF) Essential Medicines List, 8th Edition (as of 2 November 2022). PNF entries are formulary listings, not FDA Philippines registrations; FDA Philippines registration status is not included in this data.

<!-- licenses:end -->

## Safety Considerations

- **Drug Interactions**: The interaction data compiled for this report list many entries (100 in total). Major interactions include other opioids and central nervous system depressants such as fentanyl, codeine, dihydrocodeine, tramadol, alprazolam, butalbital, dichloralphenazone and ethanol. Moderate interactions include chlorpheniramine, cetirizine, nifedipine, hydrochlorothiazide and metformin.

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The model score is high, but no study tests morphine in myofascial pain syndrome, so the evidence level is L5. Opioids are generally not recommended for long-term myofascial pain, and dependence and respiratory depression are significant concerns.

**To proceed, the following is needed:**
- Controlled clinical studies of morphine in myofascial pain syndrome
- Package insert warnings and contraindications from the Philippine regulator
- Mechanism of action data
- A risk-benefit comparison against established non-opioid treatments

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Philippine National Formulary (PNF) data. Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "Confirmation of the Philippines regulatory pathway, since the only registration is cancelled" | No longer present after the report was regenerated (2026-11-12: the report was regenerated in 2026-11 and no longer contains this statement; was: Corrected (revised 2026-11-24; earlier version kept in the record)) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Ms Contin (morphine sulfate) prescribing information, Rhodes Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c354b3bf-86c0-4bb8-8b1f-be2164942698) |
| 2026-12-01 | “…that is on the Philippine market” → market status statement removed | Corrected | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

