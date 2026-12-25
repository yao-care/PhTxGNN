---
layout: default
title: Tramadol
parent: Model Prediction Only (L5)
nav_order: 342
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-20
monitor_inn: "Tramadol"
predicted_indications: ["acromesomelic dysplasia, Hunter-Thompson type", "brachyolmia-amelogenesis imperfecta syndrome", "myosclerosis", "brachyolmia", "pseudoachondroplasia", "juvenile idiopathic arthritis", "juvenile arthritis due to defect in LACC1", "rheumatoid nodulosis", "rheumatoid factor-positive polyarticular juvenile idiopathic arthritis"]
description: "Tramadol: predicted new indication Acromesomelic dysplasia, Hunter-Thompson type (evidence level L5). In the Philippines: 1 PNF entry"
---

# Tramadol
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **9** 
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

## Tramadol: Acromesomelic dysplasia, Hunter-Thompson type
{: .text-alpha }

## One-Sentence Summary

Tramadol is an analgesic whose original indications are osteoarthritis and related joint disease.
The TxGNN model predicts it may be effective for **acromesomelic dysplasia, Hunter-Thompson type**, a rare skeletal disorder,
but **no clinical trials and no publications** currently support this prediction, so it rests on the model score alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Acromesomelic dysplasia, Hunter-Thompson type |
| TxGNN Prediction Score | 0.9999 |
| Evidence Level | L5 |
| Philippines Market Status | Listed in the Philippine National Formulary (PNF entries: 1) – FDA Philippines registration status is not included in this data |
| Number of PNF Entries | 1 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for tramadol: "Tramadol Hydrochloride Extended-Release Capsules contain tramadol, an opioid agonist, and an inhibitor of reuptake of norepinephrine and serotonin. Although its mode of action is not completely understood, from animal tests, at least two complementary mechanisms appear applicable: binding of parent and M1 metabolite to mu-opioid receptors and weak inhibition of reuptake of norepinephrine and serotonin." ([DailyMed: Tramadol Hydrochloride Extended-Release (tramadol hydrochloride) prescribing information, Trigen Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c0bc7218-3fd0-4646-96f4-25355fc84aa9), label version 2026-01-23; accessed 2026-11-19.) Based on general pharmacology, tramadol is an opioid/SNRI-type analgesic. It has been used for musculoskeletal pain such as osteoarthritis, but it is a symptomatic treatment and not a disease-modifying one.

Acromesomelic dysplasia, Hunter-Thompson type, is a rare skeletal dysplasia caused by defects in the CDMP1/GDF5 pathway. Tramadol has no known effect on this pathway. At most, it could offer symptomatic pain relief in a disease that affects the bones and joints. The high model score is therefore not backed by a mechanistic link.

The other top-ranked predictions show the same pattern. They include brachyolmia-amelogenesis imperfecta syndrome, myosclerosis, brachyolmia, pseudoachondroplasia, spondyloarthropathy, juvenile idiopathic arthritis, LACC1-related juvenile arthritis, rheumatoid nodulosis, and RF-positive polyarticular juvenile idiopathic arthritis. All are at evidence level L5 with no supporting trials. The only linked paper (PMID 20799760, for juvenile idiopathic arthritis) concerns the NSAID ketoprofen, not tramadol, so it is not direct evidence.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for the lead prediction.

<!-- review:begin ph-lt-20261225-tramadol-1 -->

## Clinical Trials Registered in the Philippines

This table lists interventional clinical trials registered on ClinicalTrials.gov that name Tramadol as a studied intervention and that have at least one trial site in the Philippines. It is not the same as the “Clinical Trial Evidence” section on this page: that section covers trials of the indications predicted by the model, with no country filter, while this table answers whether this drug has registered trials in the Philippines. Trial titles and site names are quoted from the registry entry and are not translated. A registered trial is not evidence that the drug works for that indication, and it does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial site in the Philippines | Period |
|------|------|------|------|------|------|------|
| [NCT01728246](https://clinicaltrials.gov/study/NCT01728246) | An Efficacy, Safety and Effects on Quality of Life of Tramadol/Paracetamol as Add-on Therapy in Chronic Osteoarthritis | Phase 4 | Completed | 473 | Janssen Philippines | 2007-10 – 2008-05 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]Philippines AND AREA[StudyType]INTERVENTIONAL); 1 trial found, 1 shown, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end ph-lt-20261225-tramadol-1 -->

## Philippines Market Information

<!-- licenses:begin -->

| PNF entry (active ingredient) | Routes in the PNF |
|------|------|
| Tramadol (as hydrochloride) | Oral, Injection |

Source: Philippine National Formulary (PNF) Essential Medicines List, 8th Edition (as of 2 November 2022). PNF entries are formulary listings, not FDA Philippines registrations; FDA Philippines registration status is not included in this data.

<!-- licenses:end -->

## Safety Considerations

- **Contraindications flagged in the knowledge graph** (these are model-graph associations, not package insert text): hypertension, liver failure, liver disease, cirrhosis, epilepsy, anxiety and neurotic disorders, dysthymic disorder, diabetes mellitus, diabetic ketoacidosis, substance abuse/dependence, substance-related disorder, alcohol withdrawal, substance withdrawal syndrome, hyperlipidemia, respiratory failure, paracetamol poisoning, serotonin syndrome, pseudotumor cerebri, intracranial hypertension, Wernicke-Korsakoff syndrome, gallbladder disease, and central nervous system infections.
- **Drug Interactions**: 100 interactions were found. The first 20 listed include these **Major** ones: alvimopan, bupropion, cisapride, dexfenfluramine, diethylpropion, dolasetron, dronabinol, ephedrine, and fenfluramine. **Moderate** ones include atropine, bisacodyl, cimetidine, clarithromycin, famotidine, and eliglustat.
- **Pediatric use**: Several predicted indications are juvenile arthritis conditions. Opioid use in children carries safety concerns, including CYP2D6-related risks.

Please refer to the package insert for full warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a very high model score but no clinical trials, no literature, and no plausible disease-modifying mechanism. The safety profile (opioid, serotonergic, and seizure risks) argues against pursuing a rare-disease indication without supporting evidence.

<!-- review:begin ph-lic-20261106-tramadol-2 -->

> **Review correction (2026-11-24)**: Originally stated: "The only registration in the Philippines has been cancelled, and the safety profile (opioid, serotonergic, and seizure risks) argues against pursuing a rare-disease indication without supporting evidence." Removed: it said the PNF entries were cancelled, discontinued, or not current, which did not match the PNF data (the Philippine National Formulary as of 2026-11-06). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261106-tramadol-2 -->

**To proceed, the following is needed:**
- Mechanism of action data and a biological rationale linking tramadol to the GDF5/CDMP1 pathway
- Preclinical or clinical evidence for the predicted indication (or a decision to focus on a symptomatic pain indication instead)
- Package insert warnings and contraindications from the DOH-FDA Philippines
- A safety assessment for the target population, especially children

<!-- review:begin ph-lic-20261031-tramadol-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Package insert warnings and contraindications from the DOH-FDA Philippines / Clarification of the regulatory status, since the only registration is cancelled" Removed: it said the PNF entries were cancelled, discontinued, or not current, which did not match the PNF data (the Philippine National Formulary as of 2026-10-31). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261031-tramadol-1 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Philippine National Formulary (PNF) data. Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "Clarification of the regulatory status, since the only registration is cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-24 | Removed: "he only registration in the Philippines has been cancelled, and t" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Tramadol Hydrochloride Extended-Release (tramadol hydrochloride) prescribing information, Trigen Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c0bc7218-3fd0-4646-96f4-25355fc84aa9) |
| 2026-12-25 | Registered trials in the Philippines: 1 (selected from ClinicalTrials.gov by the country of the trial site) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

