---
layout: default
title: Imatinib
parent: Model Prediction Only (L5)
nav_order: 172
evidence_level: L5
indication_count: 10
monitor_inn: "Imatinib"
predicted_indications: ["heart fibrosarcoma", "fibroblastic neoplasm", "conventional fibrosarcoma", "kidney fibrosarcoma", "low grade fibromyxoid sarcoma", "liposarcoma", "liver fibrosarcoma", "autosomal recessive familial Mediterranean fever", "ovarian myxoid liposarcoma", "familial rhabdoid tumor"]
last_modified_at: 2026-11-20
description: "Imatinib: predicted new indication heart fibrosarcoma (evidence level L5). In the Philippines: 1 PNF entry"
---

# Imatinib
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

## Imatinib: tyrosine kinase inhibitor (BCR-ABL, KIT, PDGFR) → heart fibrosarcoma
{: .text-alpha }

## One-Sentence Summary

Imatinib is a tyrosine kinase inhibitor developed for blood cancers and gastrointestinal tumours. The TxGNN model predicts it may be effective for **heart fibrosarcoma**, with a score of 0.9994. The data compiled for this report contain **no clinical trials** and **1 publication** (a 2008 drug bulletin) for this specific disease, so the evidence is very weak.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | heart fibrosarcoma |
| TxGNN Prediction Score | 0.9994 |
| Evidence Level | L5 |
| Philippines Market Status | Listed in the Philippine National Formulary (PNF entries: 1) – FDA Philippines registration status is not included in this data |
| Number of PNF Entries | 1 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for imatinib: "Imatinib mesylate is a protein-tyrosine kinase inhibitor that inhibits the BCR-ABL tyrosine kinase, the constitutive abnormal tyrosine kinase created by the Philadelphia chromosome abnormality in CML. Imatinib inhibits proliferation and induces apoptosis in BCR-ABL positive cell lines as well as fresh leukemic cells from Philadelphia chromosome positive chronic myeloid leukemia." ([DailyMed: Gleevec (imatinib mesylate) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=211ef2da-2868-4a77-8055-1cb2cd78e24b), label version 2026-07-13; accessed 2026-11-19.) Imatinib is generally known to inhibit the BCR-ABL, KIT and PDGFR tyrosine kinases.

The only link to the predicted disease is indirect. The single cited publication is a 2008 drug bulletin on new imatinib indications, which concluded that the evidence was "not robust". It is most likely about dermatofibrosarcoma protuberans, a different tumour. In that tumour, a COL1A1-PDGFB fusion drives PDGFRB signalling, which imatinib blocks. Cardiac fibrosarcoma is not known to carry this fusion, so the mechanistic rationale is speculative.

Because no cited study directly examines heart fibrosarcoma, the evidence level is L5 (model prediction only).

## Clinical Trial Evidence

Currently no related clinical trials registered.

<!-- review:begin ph-lic-20261106-imatinib-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Local registration data list imatinib as marketed, with one single-ingredient licence record on file. The record carries no dosage form or approved-indication text." Removed: the number or status of PNF entries stated here did not match the PNF data (the Philippine National Formulary as of 2026-11-06). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261106-imatinib-1 -->

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [18623899](https://pubmed.ncbi.nlm.nih.gov/18623899/) | 2008 | Review | Prescrire international | Drug bulletin on new imatinib indications; it notes that the supporting evidence was not robust. It does not study heart fibrosarcoma. |

<!-- review:begin ph-lt-20261225-imatinib-1 -->

## Clinical Trials Registered in the Philippines

This table lists interventional clinical trials registered on ClinicalTrials.gov that name Imatinib as a studied intervention and that have at least one trial site in the Philippines. It is not the same as the “Clinical Trial Evidence” section on this page: that section covers trials of the indications predicted by the model, with no country filter, while this table answers whether this drug has registered trials in the Philippines. Trial titles and site names are quoted from the registry entry and are not translated. A registered trial is not evidence that the drug works for that indication, and it does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial site in the Philippines | Period |
|------|------|------|------|------|------|------|
| [NCT01511289](https://clinicaltrials.gov/study/NCT01511289) | Radotinib Versus Imatinib in Newly Diagnosed Philadelphia Chromosome and Chronic Myeloid Leukemia Chronic Phase Patients | Phase 3 | Completed | 242 | Local Institution | 2011-08 |
| [NCT00103844](https://clinicaltrials.gov/study/NCT00103844) | Dasatinib (BMS-354835) Versus Imatinib Mesylate in Subjects With Chronic Myeloid Leukemia | Phase 2 | Completed | 150 | Local Institution | 2005-02 – 2008-03 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]Philippines AND AREA[StudyType]INTERVENTIONAL); 2 trials found, 2 shown, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end ph-lt-20261225-imatinib-1 -->

## Philippines Market Information

<!-- licenses:begin -->

| PNF entry (active ingredient) | Routes in the PNF |
|------|------|
| Imatinib (as mesilate) | Injection |

Source: Philippine National Formulary (PNF) Essential Medicines List, 8th Edition (as of 2 November 2022). PNF entries are formulary listings, not FDA Philippines registrations; FDA Philippines registration status is not included in this data.

<!-- licenses:end -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (tyrosine kinase inhibitor) |
| Myelosuppression Risk | Please refer to the package insert warnings and precautions |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Please refer to the package insert warnings and precautions; blood counts and liver and renal function are generally monitored for antineoplastic kinase inhibitors |
| Handling Protection | Follow local rules for handling antineoplastic drugs |

## Safety Considerations

- **Drug Interactions**: Interaction screening returned 100 records. Examples of interactions rated **Major** are eliglustat and naloxegol. Examples rated **Moderate** are hydrocortisone, dexamethasone, clarithromycin, cimetidine, pioglitazone, glimepiride and morphine.

Please refer to the package insert for other safety information, including warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is high, but no trial and no study directly addresses heart fibrosarcoma. The one cited publication is a general drug bulletin. A mechanistic link is not established, because cardiac fibrosarcoma is not known to carry the PDGFB fusion that makes related tumours imatinib-sensitive.

**To proceed, the following is needed:**
- Case series, tumour molecular profiling (KIT, PDGFRA/PDGFRB, COL1A1-PDGFB) or preclinical data specific to heart fibrosarcoma
- Detailed mechanism-of-action data
- Package insert warnings and contraindications for the Philippine product, and a safety plan for the risks listed above

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Philippine National Formulary (PNF) data. Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "Local registration data list imatinib as marketed, with one single-ingredient licence record on file. The record carries no dosage form or a" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-19 | "Detailed mechanism-of-action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Gleevec (imatinib mesylate) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=211ef2da-2868-4a77-8055-1cb2cd78e24b) |
| 2026-12-25 | Registered trials in the Philippines: 2 (selected from ClinicalTrials.gov by the country of the trial site) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

