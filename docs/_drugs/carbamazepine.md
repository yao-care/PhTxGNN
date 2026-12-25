---
layout: default
title: Carbamazepine
parent: Model Prediction Only (L5)
nav_order: 60
evidence_level: L5
indication_count: 3
monitor_inn: "Carbamazepine"
predicted_indications: ["trigeminal nerve neoplasm", "beta-ketothiolase deficiency", "Rett syndrome, congenital variant"]
last_modified_at: 2026-11-20
description: "Carbamazepine: predicted new indication trigeminal nerve neoplasm (evidence level L5). In the Philippines: 1 PNF entry"
---

# Carbamazepine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **3** 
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

## Carbamazepine: Sodium channel–blocking anticonvulsant → trigeminal nerve neoplasm
{: .text-alpha }

## One-Sentence Summary

Carbamazepine is an anticonvulsant that blocks voltage-gated sodium channels. The TxGNN model predicts it for **trigeminal nerve neoplasm**, with a score of 1.0000. The data compiled for this report include **no clinical trials** and **18 publications**, and none of them show that carbamazepine treats the tumour itself. They mostly describe tumours that cause secondary trigeminal neuralgia, which carbamazepine may relieve only as a symptom.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | trigeminal nerve neoplasm |
| TxGNN Prediction Score | 1.0000 |
| Evidence Level | L5 |
| Philippines Market Status | Listed in the Philippine National Formulary (PNF entries: 1) – FDA Philippines registration status is not included in this data |
| Number of PNF Entries | 1 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for carbamazepine: "Tegretol has demonstrated anticonvulsant properties in rats and mice with electrically and chemically induced seizures. It appears to act by reducing polysynaptic responses and blocking the post-tetanic potentiation. […] The principal metabolite of Tegretol, carbamazepine-10,11-epoxide, has anticonvulsant activity as demonstrated in several in vivo animal models of seizures." ([DailyMed: Tegretol (carbamazepine) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8d409411-aa9f-4f3a-a52c-fbcb0c3ec053), label version 2026-08-20; accessed 2026-11-19.) Carbamazepine is generally known to act by blocking voltage-gated sodium channels. This reduces abnormal nerve firing, and the literature shows it is a standard first-line treatment for trigeminal neuralgia.

The literature links the prediction to the nerve rather than to the tumour. Tumours of the trigeminal nerve or nearby structures (schwannoma, meningioma, dermoid cyst, lipoma, lymphoma, melanoma) can cause secondary trigeminal neuralgia. In these case reports, carbamazepine was often given for the pain, sometimes with partial or temporary benefit, and sometimes without relief. This is symptom control, not an anti-tumour effect. The high score most likely reflects the closeness of "trigeminal nerve neoplasm" to trigeminal neuralgia. No evidence supports treating the neoplasm itself.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

None of the publications below tests carbamazepine as a treatment for trigeminal nerve neoplasm. They are mainly reviews and case reports in which the drug is used for pain.

<!-- review:begin ph-lic-20261106-carbamazepine-1 -->

> **Review correction (2026-11-24)**: Originally stated: "One local record exists (PNF-xxxx, Carbamazepine, single-ingredient). It has no recorded dosage form or approved indication text." Removed: the number or status of PNF entries stated here did not match the PNF data (the Philippine National Formulary as of 2026-11-06). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. "PNF-xxxx" stands for a code an earlier version of this site's software assigned to the record; the PNF has no entry numbers, so the code is not shown. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261106-carbamazepine-1 -->

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [36824641](https://pubmed.ncbi.nlm.nih.gov/36824641/) | 2022 | Review | Acta Clinica Croatica | Treatment options for trigeminal neuralgia, which can be caused by vascular compression or a tumour |
| [17997704](https://pubmed.ncbi.nlm.nih.gov/17997704/) | 2007 | Review | Expert Review of Neurotherapeutics | Medical and surgical treatments for trigeminal neuralgia |
| [25968963](https://pubmed.ncbi.nlm.nih.gov/25968963/) | 2015 | Case report/Review | World Neurosurgery | Trigeminal neuralgia caused by venous angioma |
| [25433061](https://pubmed.ncbi.nlm.nih.gov/25433061/) | 2014 | Case report/Review | No Shinkei Geka | Cerebellopontine angle lipoma with trigeminal neuralgia; carbamazepine pain control was inadequate because of side effects |
| [30741017](https://pubmed.ncbi.nlm.nih.gov/30741017/) | 2023 | Case report | British Journal of Neurosurgery | Primary lymphoma of the trigeminal nerve; carbamazepine did not improve symptoms |
| [25142539](https://pubmed.ncbi.nlm.nih.gov/25142539/) | 2014 | Case report | Rinsho Shinkeigaku | Lymphoma spreading along the trigeminal nerve; pain initially improved with carbamazepine, then stopped responding |
| [15235745](https://pubmed.ncbi.nlm.nih.gov/15235745/) | 2004 | Case report | Arquivos de Neuro-Psiquiatria | Primary melanoma of Meckel's cave; pain not relieved by carbamazepine |
| [33989821](https://pubmed.ncbi.nlm.nih.gov/33989821/) | 2021 | Case report | World Neurosurgery | Petroclival meningioma causing trigeminal neuralgia, treated surgically |
| [27729607](https://pubmed.ncbi.nlm.nih.gov/27729607/) | 2016 | Case report | No Shinkei Geka | Dermoid cyst in Meckel's cave presenting with facial pain |
| [3181365](https://pubmed.ncbi.nlm.nih.gov/3181365/) | 1988 | Preclinical | Experimental Neurology | Carbamazepine inhibited spontaneous activity in experimental rat neuromas |

<!-- review:begin ph-lt-20261225-carbamazepine-1 -->

## Clinical Trials Registered in the Philippines

This table lists interventional clinical trials registered on ClinicalTrials.gov that name Carbamazepine as a studied intervention and that have at least one trial site in the Philippines. It is not the same as the “Clinical Trial Evidence” section on this page: that section covers trials of the indications predicted by the model, with no country filter, while this table answers whether this drug has registered trials in the Philippines. Trial titles and site names are quoted from the registry entry and are not translated. A registered trial is not evidence that the drug works for that indication, and it does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial site in the Philippines | Period |
|------|------|------|------|------|------|------|
| [NCT01243177](https://clinicaltrials.gov/study/NCT01243177) | Trial Comparing the Efficacy and Safety of Lacosamide (LCM) to Carbamazepine Controlled-Release (CBZ-CR); Initial Monotherapy in Epilepsy; Subjects Ag… | Phase 3 | Completed | 888 | 673 · 672 · 676 | 2011-04 – 2015-08 |
| [NCT01465997](https://clinicaltrials.gov/study/NCT01465997) | Evaluating Long Term Safety of Lacosamide (LCM) to Carbamazepine Controlled-release (CBZ-CR); Initial Monotherapy in Epilepsy Subjects 16 Years and Ol… | Phase 3 | Completed | 551 | 673 · 672 · 676 | 2012-05 – 2017-01 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]Philippines AND AREA[StudyType]INTERVENTIONAL); 2 trials found, 2 shown, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end ph-lt-20261225-carbamazepine-1 -->

## Philippines Market Information

<!-- licenses:begin -->

| PNF entry (active ingredient) | Routes in the PNF |
|------|------|
| Carbamazepine | Oral |

Source: Philippine National Formulary (PNF) Essential Medicines List, 8th Edition (as of 2 November 2022). PNF entries are formulary listings, not FDA Philippines registrations; FDA Philippines registration status is not included in this data.

<!-- licenses:end -->

## Safety Considerations

- **Disease-related cautions (relations recorded in the data, not label text):** hypertension, kidney disease, liver disease, glaucoma, heart conduction disease and atrioventricular block, and blood disorders (thrombocytopenia, neutropenia, agranulocytosis, pancytopenia, anaemia).
- **Drug Interactions:** 100 interactions were found. Major ones listed include clarithromycin and eliglustat. Moderate ones include doxycycline, hydrocortisone, dexamethasone, metronidazole, cimetidine, bupropion, morphine, aprepitant and pioglitazone.

Please also refer to the package insert for full safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is high, but no trial or publication shows that carbamazepine acts on the trigeminal nerve tumour itself. The literature only describes symptomatic pain relief in tumour-related trigeminal neuralgia, so the evidence level is L5.

**To proceed, the following is needed:**
- Evidence that carbamazepine has an effect on the neoplasm itself, rather than on associated pain
- Mechanism-of-action data
- Package insert warnings and contraindications from the Philippine regulator
- A clear clinical question, for example whether the aim is symptom control in tumour-related neuralgia, which is a different question from treating the tumour

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Philippine National Formulary (PNF) data. Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "One local record exists (PNF-xxxx, Carbamazepine, single-ingredient). It has no recorded dosage form or approved indication text" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-19 | "Detailed mechanism-of-action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Tegretol (carbamazepine) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8d409411-aa9f-4f3a-a52c-fbcb0c3ec053) |
| 2026-12-25 | Registered trials in the Philippines: 2 (selected from ClinicalTrials.gov by the country of the trial site) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

