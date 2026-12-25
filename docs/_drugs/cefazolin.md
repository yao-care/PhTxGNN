---
layout: default
title: Cefazolin
parent: Model Prediction Only (L5)
nav_order: 64
evidence_level: L5
indication_count: 8
last_modified_at: 2026-11-20
description: "Cefazolin: predicted new indication Infectious otitis media (evidence level L5). Approved use: Bacterial pneumonia, endocarditis, bacterial arthritis, cholangitis"
monitor_inn: "Cefazolin"
predicted_indications: ["infectious otitis media", "bronchitis", "middle ear disease", "chronic otitis media", "suppurative otitis media", "otosalpingitis", "non-suppurative otitis media", "allergic otitis media"]
---

# Cefazolin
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

## Cefazolin: From Bacterial Infections to Infectious Otitis Media
{: .text-alpha }

## One-Sentence Summary

Cefazolin is a first-generation cephalosporin antibiotic, originally used for bacterial infections such as bacterial pneumonia, endocarditis, bacterial arthritis and cholangitis.
The TxGNN model predicts it may be effective for **infectious otitis media**, but **no clinical trials** and only **2 publications** (a review and a case report, both of limited relevance) currently support this direction.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Bacterial pneumonia, endocarditis, bacterial arthritis, cholangitis (approved indication text not available in the Philippines registration record) |
| Predicted New Indication | Infectious otitis media |
| TxGNN Prediction Score | 0.9944 |
| Evidence Level | L5 |
| Philippines Market Status | Listed in the Philippine National Formulary (PNF entries: 1) – FDA Philippines registration status is not included in this data |
| Number of PNF Entries | 1 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for cefazolin: "Cefazolin is an antibacterial drug. […] Cefazolin is a bactericidal agent that acts by inhibition of bacterial cell wall synthesis." ([DailyMed: Cefazolin (cefazolin sodium) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d91a8d13-99a0-4d87-88dc-71cbd37922b4), label version 2026-08-31; accessed 2026-11-19.) Based on known pharmacology, cefazolin is a first-generation cephalosporin that inhibits bacterial cell wall synthesis by binding penicillin-binding proteins (PBPs). It is active against Gram-positive organisms such as Streptococcus and methicillin-susceptible *Staphylococcus aureus*.

Its established uses are bacterial infections of the lung, bile ducts, heart valves and joints. Some of the pathogens involved in these infections can also cause middle ear infection, which is why the model links the two. The very high TxGNN score is consistent with this antibacterial class effect, but it is not independent clinical evidence.

There are important limits. Cefazolin has limited activity against *Haemophilus influenzae* and *Moraxella catarrhalis*, two common otitis media pathogens. It is also given only by injection, so it is not a typical first-line choice for this condition.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [39567876](https://pubmed.ncbi.nlm.nih.gov/39567876/) | 2025 | Case report | Ann Otol Rhinol Laryngol | Ceftazidime-cefazolin empiric therapy in pediatric Gradenigo syndrome, a rare complication of acute otitis media |
| [3742953](https://pubmed.ncbi.nlm.nih.gov/3742953/) | 1986 | Review | Clin Pharm | Stevens-Johnson syndrome management; otitis media appears only as a background illness in the case described, so it gives little direct support |

---

<!-- review:begin ph-lt-20261225-cefazolin-1 -->

## Clinical Trials Registered in the Philippines

This table lists interventional clinical trials registered on ClinicalTrials.gov that name Cefazolin as a studied intervention and that have at least one trial site in the Philippines. It is not the same as the “Clinical Trial Evidence” section on this page: that section covers trials of the indications predicted by the model, with no country filter, while this table answers whether this drug has registered trials in the Philippines. Trial titles and site names are quoted from the registry entry and are not translated. A registered trial is not evidence that the drug works for that indication, and it does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial site in the Philippines | Period |
|------|------|------|------|------|------|------|
| [NCT01558986](https://clinicaltrials.gov/study/NCT01558986) | Routine Preoperative Antibiotic Prophylaxis in Modified Radical Mastectomy | Phase 3 | Completed | 254 | Philippine General Hospital - University of the Philippines Manila | 2007-12 – 2011-09 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]Philippines AND AREA[StudyType]INTERVENTIONAL); 1 trial found, 1 shown, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end ph-lt-20261225-cefazolin-1 -->

## Philippines Market Information

<!-- licenses:begin -->

| PNF entry (active ingredient) | Routes in the PNF |
|------|------|
| Cefazolin (as sodium salt) | Injection |

Source: Philippine National Formulary (PNF) Essential Medicines List, 8th Edition (as of 2 November 2022). PNF entries are formulary listings, not FDA Philippines registrations; FDA Philippines registration status is not included in this data.

<!-- licenses:end -->

---

## Safety Considerations

- **Drug Interactions**: 100 potential interactions were identified in the data compiled for this report. The moderate-level ones are:
  - Kanamycin
  - Neomycin
  - Streptomycin
  - Picosulfuric acid

  The other listed interactions (for example calcitriol, epinephrine, amphotericin B, mannitol, aspirin, amoxicillin and metformin) have an unknown severity level.
- **Disease-level contraindication signals (from the knowledge graph, not label text)**: blood coagulation disease, *Clostridium difficile* colitis, perinatal necrotizing enterocolitis, and congenital prothrombin deficiency.

Please refer to the package insert for full warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a model score and the general antibacterial class effect. No clinical trials exist, and the two publications are a case report and an unrelated review. Cefazolin is parenteral only and has limited coverage of key otitis media pathogens.

<!-- review:begin ph-lic-20261106-cefazolin-2 -->

> **Review correction (2026-11-24)**: Originally stated: "Cefazolin is parenteral only and has limited coverage of key otitis media pathogens. The only registration in the Philippines is cancelled." Removed: it said the PNF entries were cancelled, discontinued, or not current, which did not match the PNF data (the Philippine National Formulary as of 2026-11-06). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261106-cefazolin-2 -->

**To proceed, the following is needed:**
- Package insert warnings and contraindications (a blocking gap for safety screening)
- Detailed mechanism of action data from DrugBank
- Evidence that cefazolin offers an advantage over standard oral or topical otitis media treatment, such as a comparative clinical study

<!-- review:begin ph-lic-20261031-cefazolin-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Evidence that cefazolin offers an advantage over standard oral or topical otitis media treatment, such as a comparative clinical study / Clarification of the regulatory situation, since the only Philippines registration is cancelled" Removed: it said the PNF entries were cancelled, discontinued, or not current, which did not match the PNF data (the Philippine National Formulary as of 2026-10-31). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261031-cefazolin-1 -->

**Note on other predicted indications:** Among the other predictions, bronchitis (L3), chronic otitis media (L3) and suppurative otitis media (L3) have some dated, limited human data, including a 1982 comparative study in suppurative otitis media in which cefazolin served as the comparator. They are better treated as research questions than as repurposing candidates. Middle ear disease (L4) rests on indirect veterinary and microbiological data. Otosalpingitis, non-suppurative otitis media and allergic otitis media (L5) have no supporting studies. The last two are not primarily bacterial conditions, so the antibacterial rationale is weak.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Philippine National Formulary (PNF) data. Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "Clarification of the regulatory situation, since the only Philippines registration is cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-24 | Removed: "The only registration in the Philippines is cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available from the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Cefazolin (cefazolin sodium) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d91a8d13-99a0-4d87-88dc-71cbd37922b4) |
| 2026-12-25 | Registered trials in the Philippines: 1 (selected from ClinicalTrials.gov by the country of the trial site) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

