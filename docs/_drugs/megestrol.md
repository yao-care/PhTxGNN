---
layout: default
title: Megestrol
parent: Model Prediction Only (L5)
nav_order: 223
evidence_level: L5
indication_count: 7
drugbank_id: DB00351
monitor_inn: "Megestrol acetate"
predicted_indications: ["hereditary breast ovarian cancer syndrome", "borderline epithelial tumor of ovary", "uterine carcinosarcoma", "placenta cancer", "ovarian clear cell adenocarcinoma", "ovarian cancer", "malignant dysgerminomatous germ cell tumor of ovary"]
last_modified_at: 2026-12-22
description: "Megestrol: predicted new indication Hereditary breast ovarian cancer syndrome (evidence level L5). In the Philippines: 1 PNF entry"
---

# Megestrol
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

## Megestrol: Hereditary breast ovarian cancer syndrome
{: .text-alpha }

## One-Sentence Summary

Megestrol is a synthetic progestin (a hormone-like drug) that is marketed in the Philippines as an oral product.
The TxGNN model predicts it may be useful for **hereditary breast ovarian cancer syndrome**.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Hereditary breast ovarian cancer syndrome |
| TxGNN Prediction Score | 0.9989 |
| Evidence Level | L5 |
| Philippines Market Status | Listed in the Philippine National Formulary (PNF entries: 1) – FDA Philippines registration status is not included in this data |
| Number of PNF Entries | 1 |
| Number of licences | 1 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for megestrol: "Several investigators have reported on the appetite enhancing property of megestrol acetate and its possible use in cachexia. The precise mechanism by which megestrol acetate produces effects in anorexia and cachexia is unknown at the present time." ([DailyMed: megestrol acetate prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2dc921d5-e423-4379-a345-151e87d13651), label version 2026-04-14; accessed 2026-12-21.) Megestrol is a progestin. A hormonal rationale is therefore plausible for tumours that respond to hormones, such as some breast and gynaecologic cancers.

However, nothing retrieved links megestrol to reducing the risk of, or treating, BRCA-associated cancer. Hereditary breast ovarian cancer syndrome is an inherited predisposition to breast and ovarian cancer, and its biology is not defined by hormone responsiveness alone. The high model score is a signal for follow-up, not evidence of benefit.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

<!-- review:begin ph-lt-20261225-megestrol-1 -->

## Clinical Trials Registered in the Philippines

This table lists interventional clinical trials registered on ClinicalTrials.gov that name Megestrol as a studied intervention and that have at least one trial site in the Philippines. It is not the same as the “Clinical Trial Evidence” section on this page: that section covers trials of the indications predicted by the model, with no country filter, while this table answers whether this drug has registered trials in the Philippines. Trial titles and site names are quoted from the registry entry and are not translated. A registered trial is not evidence that the drug works for that indication, and it does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial site in the Philippines | Period |
|------|------|------|------|------|------|------|
| [NCT00041275](https://clinicaltrials.gov/study/NCT00041275) | Megestrol in Treating Patients With Liver Cancer That Cannot Be Removed By Surgery | Phase 3 | Completed | 300 | Davao Doctors Hospital | 2002-05 – 2011-08 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]Philippines AND AREA[StudyType]INTERVENTIONAL); 1 trial found, 1 shown, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end ph-lt-20261225-megestrol-1 -->

## Philippines Market Information

<!-- licenses:begin -->

| PNF entry (active ingredient) | Routes in the PNF |
|------|------|
| Megestrol (as acetate) | Oral |

Source: Philippine National Formulary (PNF) Essential Medicines List, 8th Edition (as of 2 November 2022). PNF entries are formulary listings, not FDA Philippines registrations; FDA Philippines registration status is not included in this data.

<!-- licenses:end -->

No indication text is recorded for that licence in the local data.

## Safety Considerations

Please refer to the package insert for safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by the model score (0.9989). No clinical trials or publications address hereditary breast ovarian cancer syndrome, and no mechanistic link to BRCA-associated disease could be established. The evidence level is therefore L5.

**To proceed, the following is needed:**
- A targeted search for studies of progestins in BRCA mutation carriers or hereditary breast and ovarian cancer settings
- Mechanism of action data for megestrol, to test whether a hormonal pathway is relevant to this syndrome
- The Philippine package insert, including warnings and contraindications, for safety screening
- Clinical or expert input on whether risk reduction or treatment is the intended goal, and whether the oral route fits it

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Philippine National Formulary (PNF) data. Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-21 | "Detailed mechanism of action data for megestrol are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: megestrol acetate prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2dc921d5-e423-4379-a345-151e87d13651) |
| 2026-12-25 | Registered trials in the Philippines: 1 (selected from ClinicalTrials.gov by the country of the trial site) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

