---
layout: default
title: Primaquine
parent: Model Prediction Only (L5)
nav_order: 283
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-20
monitor_inn: "Primaquine"
predicted_indications: ["myiasis", "creeping myiasis", "wound myiasis", "furuncular myiasis", "toxoplasmosis", "nocardiosis", "pneumocystosis"]
description: "Primaquine: predicted new indication Myiasis (evidence level L5). In the Philippines: 1 PNF entry"
---

# Primaquine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **7** 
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

## Primaquine: Myiasis
{: .text-alpha }

## One-Sentence Summary

Primaquine is an 8-aminoquinoline antimalarial, originally used for radical cure of *Plasmodium vivax* malaria.
The TxGNN model predicts it may be effective for **myiasis** (fly-larva infestation), but **no clinical trials and no publications** support this prediction.
The data compiled for this report do show stronger evidence for another predicted use, *Pneumocystis* pneumonia (see "Other Predicted Indications With Evidence").

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Myiasis |
| TxGNN Prediction Score | 0.9976 |
| Evidence Level | L5 |
| Philippines Market Status | Listed in the Philippine National Formulary (PNF entries: 1) – FDA Philippines registration status is not included in this data |
| Number of PNF Entries | 1 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for primaquine: "Primaquine phosphate is an 8-aminoquinoline antimalarial drug. The mechanism of action has not been fully established. The major assumptions are an inhibition of the mitochondrial system of dormant parasites, and an oxidative stress generated through reactive metabolites in infected cells." ([DailyMed: primaquine phosphate prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1bfbf4ae-81b8-4160-a00d-6322aadd4b59), label version 2026-02-11; accessed 2026-11-19.) Primaquine is known to act on the liver stages (hypnozoites) and gametocytes of malaria parasites. Its efficacy in *P. vivax* malaria is well established.

For myiasis, however, no mechanistic rationale is evident. Myiasis is a tissue infestation by fly larvae, an ectoparasitic condition. Primaquine targets *Plasmodium*, a protozoan blood and liver parasite. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

Three related predictions (wound myiasis, creeping myiasis and furuncular myiasis) have nearly identical scores of about 0.9973. They appear to be inherited from the parent term "myiasis" rather than independently supported. Furuncular myiasis is usually managed by larval removal or occlusion, and sometimes ivermectin. Nothing suggests a role for primaquine.

---

## Clinical Trial Evidence

Currently no related clinical trials registered for myiasis.

---

## Literature Evidence

Currently no related literature available for myiasis.

---

## Other Predicted Indications With Evidence

These are not the lead prediction, but they are the only places where the compiled data show meaningful support.

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT01074905](https://clinicaltrials.gov/study/NCT01074905) | Phase 3 | Completed | 655 | Chloroquine/primaquine vs chloroquine vs artesunate for vivax malaria, Thai-Burmese border |
| [NCT00158587](https://clinicaltrials.gov/study/NCT00158587) | Phase 3 | Completed | 150 | Placebo-controlled trial of an 8-week primaquine regimen for vivax malaria |
| [NCT01814683](https://clinicaltrials.gov/study/NCT01814683) | N/A | Completed | 2388 | Multicentre comparison of short vs long course primaquine for radical cure |
| [NCT01906788](https://clinicaltrials.gov/study/NCT01906788) | Phase 4 | Unknown | 250 | Optimal timing of primaquine after artemisinin combination therapy to block transmission |
| [NCT02364583](https://clinicaltrials.gov/study/NCT02364583) | Phase 4 | Unknown | 150 | Safety and pilot efficacy of short-course, high-dose primaquine in children in Papua New Guinea |
| [NCT02802813](https://clinicaltrials.gov/study/NCT02802813) | Phase 1/2 | Completed | 41 | 14-day primaquine for subclinical vivax infection in Laos |

Supporting reviews include [25363455](https://pubmed.ncbi.nlm.nih.gov/25363455/) (2014, Malaria Journal, primaquine risks and benefits), [22152065](https://pubmed.ncbi.nlm.nih.gov/22152065/) (2011, Malaria Journal, primaquine in vivax malaria) and [38123228](https://pubmed.ncbi.nlm.nih.gov/38123228/) (2023, BMJ Global Health, individual patient data meta-analysis in South Asia).

**Pneumocystosis (score 0.9932, Evidence Level L1, Research Question).** Primaquine with clindamycin is an established second-line regimen for mild-to-moderate *Pneumocystis jirovecii* pneumonia. It is mainly used when TMP-SMX cannot be given. Primaquine alone has no supporting evidence.

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00000640](https://clinicaltrials.gov/study/NCT00000640) | Phase 3 | Completed | 290 | Dapsone/trimethoprim and clindamycin/primaquine vs TMP-SMX in AIDS-related PCP |
| [NCT00000717](https://clinicaltrials.gov/study/NCT00000717) | N/A | Completed | 50 | Clindamycin plus primaquine for mild-to-moderate PCP in AIDS |
| [NCT07357103](https://clinicaltrials.gov/study/NCT07357103) | Phase 4 | Not yet recruiting | 416 | Ranking of second-line PCP therapies when TMP-SMX cannot be used |

Supporting literature includes [39732393](https://pubmed.ncbi.nlm.nih.gov/39732393/) (2025, network meta-analysis of PCP regimens in people living with HIV) and [27550993](https://pubmed.ncbi.nlm.nih.gov/27550993/) (2016, ECIL guidelines for PCP in non-HIV haematology patients).

**Toxoplasmosis (score 0.9964, Evidence Level L4, Hold).** Only general protozoan reviews that mention primaquine incidentally were found. There is no toxoplasmosis-specific efficacy data.

---

<!-- review:begin ph-lt-20261225-primaquine-1 -->

## Clinical Trials Registered in the Philippines

This table lists interventional clinical trials registered on ClinicalTrials.gov that name Primaquine as a studied intervention and that have at least one trial site in the Philippines. It is not the same as the “Clinical Trial Evidence” section on this page: that section covers trials of the indications predicted by the model, with no country filter, while this table answers whether this drug has registered trials in the Philippines. Trial titles and site names are quoted from the registry entry and are not translated. A registered trial is not evidence that the drug works for that indication, and it does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial site in the Philippines | Period |
|------|------|------|------|------|------|------|
| [NCT01376167](https://clinicaltrials.gov/study/NCT01376167) | Ph 2B/3 Tafenoquine (TFQ) Study in Prevention of Vivax Relapse | Phase 2 | Completed | 851 | GSK Investigational Site | 2014-04-24 – 2016-11-18 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]Philippines AND AREA[StudyType]INTERVENTIONAL); 1 trial found, 1 shown, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end ph-lt-20261225-primaquine-1 -->

## Philippines Market Information

<!-- licenses:begin -->

| PNF entry (active ingredient) | Routes in the PNF |
|------|------|
| Primaquine (as diphosphate) | Oral |

Source: Philippine National Formulary (PNF) Essential Medicines List, 8th Edition (as of 2 November 2022). PNF entries are formulary listings, not FDA Philippines registrations; FDA Philippines registration status is not included in this data.

<!-- licenses:end -->

---

## Safety Considerations

- **Contraindication-related conditions (from knowledge-graph drug-disease links, not label text):** neutropenia, agranulocytosis, G6PD deficiency, hemolytic anemia, methemoglobinemia due to methemoglobin reductase deficiency, glycogen storage disease, cystinuria, galactosemia and pyruvate dehydrogenase E3 deficiency.
- **Hemolysis risk:** Trials and reviews consistently show primaquine can cause hemolysis in G6PD-deficient patients. G6PD testing is needed before any use. Primaquine-induced methemoglobinemia has also been reported.
- **Drug interactions:** 100 interactions were recorded, and the first 20 are summarised here.
  - **Major:** dolasetron.
  - **Moderate:** ondansetron, granisetron, palonosetron, clarithromycin, levofloxacin, famotidine, alosetron, loperamide and several laxatives or bowel-preparation agents.
  - **Minor:** metronidazole.

Please also refer to the package insert for label warnings, which were not available in the data compiled for this report.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The myiasis prediction is supported only by the model score, with no trials, no literature and no plausible mechanism. The high score looks like an ontology-propagation artefact. Primaquine's real evidence lies in malaria, essentially its existing indication, and in *Pneumocystis* pneumonia as a clindamycin combination.

**To proceed, the following is needed:**
- A mechanistic or in vitro/in vivo rationale for activity against fly larvae, which is currently absent.
- Package insert warnings and contraindications.
- Detailed mechanism of action data.
- A decision on whether to redirect the evaluation to the better-supported indications. These are malaria transmission-blocking and *Pneumocystis* pneumonia as a second-line combination, and both would need G6PD screening guardrails.

<!-- review:begin ph-lic-20261031-primaquine-1 -->

> **Review correction (2026-11-24)**: Originally stated: "These are malaria transmission-blocking and *Pneumocystis* pneumonia as a second-line combination, and both would need G6PD screening guardrails. / Clarification of the regulatory position in the Philippines, since the only registration (PNF-xxxx) is cancelled." Removed: the number or status of PNF entries stated here did not match the PNF data (the Philippine National Formulary as of 2026-10-31). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. "PNF-xxxx" stands for a code an earlier version of this site's software assigned to the record; the PNF has no entry numbers, so the code is not shown. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261031-primaquine-1 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Philippine National Formulary (PNF) data. Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "Clarification of the regulatory position in the Philippines, since the only registration (PNF-xxxx) is cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: primaquine phosphate prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1bfbf4ae-81b8-4160-a00d-6322aadd4b59) |
| 2026-12-25 | Registered trials in the Philippines: 1 (selected from ClinicalTrials.gov by the country of the trial site) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

