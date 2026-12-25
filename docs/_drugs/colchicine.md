---
layout: default
title: Colchicine
parent: Model Prediction Only (L5)
nav_order: 87
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-20
description: "Colchicine: predicted new indication Plasmodium falciparum malaria (evidence level L5). Approved use: Gout"
monitor_inn: "Colchicine"
predicted_indications: ["Plasmodium falciparum malaria", "dermatofibrosarcoma protuberans"]
---

# Colchicine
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

## Colchicine: From Gout to Plasmodium falciparum Malaria
{: .text-alpha }

## One-Sentence Summary

Colchicine was originally used to treat gout and familial Mediterranean fever (FMF).
The TxGNN model predicts it may be effective for **Plasmodium falciparum malaria**, but there are **0 clinical trials** and only **2 preclinical publications** (neither shows colchicine efficacy against malaria), so this prediction rests almost entirely on the model.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Gout; familial Mediterranean fever (the Philippines registration record has no approved indication text) |
| Predicted New Indication | Plasmodium falciparum malaria |
| TxGNN Prediction Score | 0.9960 |
| Evidence Level | L5 |
| Philippines Market Status | Listed in the Philippine National Formulary (PNF entries: 1) – FDA Philippines registration status is not included in this data |
| Number of PNF Entries | 1 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for colchicine: "Colchicine’s effectiveness as a treatment for gout has been postulated to be due to its ability to block neutrophil-mediated inflammatory responses induced by monosodium urate crystals in synovial fluid. Colchicine disrupts the polymerization of β-tubulin into microtubules, thereby preventing the activation, degranulation, and migration of neutrophils to sites of inflammation." ([DailyMed: Mitigare (colchicine) prescribing information, Hikma Specialty USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cb5f9d85-6b81-49f8-bcd6-17b7bfbc10f2), label version 2026-10-16; accessed 2026-11-19.) From general knowledge, colchicine is a microtubule polymerization inhibitor. Its anti-inflammatory effect is attributed to blocking neutrophil microtubule-dependent functions and inflammasome activation, which is why it works in gout and FMF.

The mechanistic link to malaria is theoretical: *P. falciparum* depends on tubulin and microtubules for division and morphology, so a microtubule-targeting drug could plausibly affect the parasite. However, the two retrieved papers do not test this. One studies curcumin, not colchicine, disrupting parasite microtubules. The other studies pfmdr1 expression in mammalian cells in the context of chloroquine susceptibility, which concerns drug resistance and transport, not therapeutic efficacy.

Colchicine also has a narrow therapeutic index and significant human toxicity, which argues against its use as an antimalarial. The high TxGNN score is a computational prediction only.

**Other predictions in the data (for context):**
- **Dermatofibrosarcoma protuberans (score 0.9937, L5):** There is no clinical or literature support. The disease is driven by the COL1A1-PDGFB fusion and treated with surgery and imatinib, and colchicine's toxicity at antimitotic doses limits plausibility.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [23505424](https://pubmed.ncbi.nlm.nih.gov/23505424/) | 2013 | Preclinical in vitro | PLoS One | Curcumin (not colchicine) disrupts *P. falciparum* microtubules; shows parasite microtubules are druggable targets |
| [7511206](https://pubmed.ncbi.nlm.nih.gov/7511206/) | 1994 | Preclinical in vitro | Mol Cell Biol | Expression of the plasmodial pfmdr1 gene in mammalian cells is linked to increased chloroquine susceptibility; relates to transporter and resistance, not colchicine efficacy |

<!-- review:begin ph-lt-20261225-colchicine-1 -->

## Clinical Trials Registered in the Philippines

This table lists interventional clinical trials registered on ClinicalTrials.gov that name Colchicine as a studied intervention and that have at least one trial site in the Philippines. It is not the same as the “Clinical Trial Evidence” section on this page: that section covers trials of the indications predicted by the model, with no country filter, while this table answers whether this drug has registered trials in the Philippines. Trial titles and site names are quoted from the registry entry and are not translated. A registered trial is not evidence that the drug works for that indication, and it does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial site in the Philippines | Period |
|------|------|------|------|------|------|------|
| [NCT04324463](https://clinicaltrials.gov/study/NCT04324463) | Anti-Coronavirus Therapies to Prevent Progression of Coronavirus Disease 2019 (COVID-19) Trial | Phase 3 | Completed | 6667 | Philippine General Hospital | 2020-04-21 – 2022-12-30 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]Philippines AND AREA[StudyType]INTERVENTIONAL); 1 trial found, 1 shown, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end ph-lt-20261225-colchicine-1 -->

## Philippines Market Information

<!-- licenses:begin -->

| PNF entry (active ingredient) | Routes in the PNF |
|------|------|
| Colchicine | Oral |

Source: Philippine National Formulary (PNF) Essential Medicines List, 8th Edition (as of 2 November 2022). PNF entries are formulary listings, not FDA Philippines registrations; FDA Philippines registration status is not included in this data.

<!-- licenses:end -->

## Safety Considerations

- **Contraindication signals (from the knowledge graph, not label text):** liver failure, impaired renal function, hematologic disease (thrombocytopenia, leukopenia, agranulocytosis, neutropenia, aplastic anemia and congenital neutropenia syndromes), peptic ulcer disease, diarrheal disease, myopathy and rhabdomyolysis, and acute urate nephropathy.
- **Drug Interactions:** 100 interactions were found. Major-level interactions among those listed include aprepitant, clarithromycin, cobicistat, deferiprone, eliglustat, rolapitant, rosuvastatin and simvastatin. Moderate-level examples include chloroquine, cimetidine, metronidazole, ticagrelor, deferasirox and disulfiram. The chloroquine interaction is notable given the malaria context.

Please also refer to the package insert for full safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no clinical trials and no direct evidence of colchicine activity against *P. falciparum*. Colchicine's narrow therapeutic index and toxicity make it an unlikely antimalarial candidate despite the high model score.

<!-- review:begin ph-lic-20261106-colchicine-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Colchicine's narrow therapeutic index and toxicity, plus its cancelled registration in the Philippines, make it an unlikely antimalarial candidate despite the high model score." Removed: it said the PNF entries were cancelled, discontinued, or not current, which did not match the PNF data (the Philippine National Formulary as of 2026-11-06). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261106-colchicine-1 -->

**To proceed, the following is needed:**
- In vitro and in vivo data showing colchicine's antiplasmodial activity at clinically achievable, tolerable doses
- Detailed mechanism of action data
- Package insert warnings and contraindications from the Philippine regulator
- A safety and therapeutic-index assessment against existing antimalarials

<!-- review:begin ph-lic-20261106-colchicine-2 -->

> **Review correction (2026-11-24)**: Originally stated: "A safety and therapeutic-index assessment against existing antimalarials / Clarification of the cancelled registration status if any use in the Philippines is contemplated" Removed: it said the PNF entries were cancelled, discontinued, or not current, which did not match the PNF data (the Philippine National Formulary as of 2026-11-06). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261106-colchicine-2 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Philippine National Formulary (PNF) data. Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "plus its cancelled registration in the Philippines" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-24 | Removed: "Clarification of the cancelled registration status if any use in the Philippines is contemplated" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Mitigare (colchicine) prescribing information, Hikma Specialty USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cb5f9d85-6b81-49f8-bcd6-17b7bfbc10f2) |
| 2026-12-25 | Registered trials in the Philippines: 1 (selected from ClinicalTrials.gov by the country of the trial site) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

