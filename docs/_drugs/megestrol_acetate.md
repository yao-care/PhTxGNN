---
layout: default
title: Megestrol Acetate
parent: Model Prediction Only (L5)
nav_order: 220
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-20
monitor_inn: "Megestrol acetate"
predicted_indications: ["hereditary breast ovarian cancer syndrome", "borderline epithelial tumor of ovary", "uterine carcinosarcoma", "placenta cancer", "ovarian clear cell adenocarcinoma", "ovarian cancer", "malignant dysgerminomatous germ cell tumor of ovary"]
description: "Megestrol Acetate: predicted new indication Hereditary breast ovarian cancer syndrome (evidence level L5). In the Philippines: 1 PNF entry"
---

# Megestrol Acetate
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

## Megestrol Acetate: Hereditary breast ovarian cancer syndrome
{: .text-alpha }

## One-Sentence Summary

Megestrol acetate is a synthetic progestin (hormonal agent) that is already linked to endometrial carcinoma as its original indication.
This is essentially the same disease family as the original indication, so it is not true repurposing.
Currently, **1 clinical trial** (a Phase 2 randomized study) and **no publications** specific to this prediction support it.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Hereditary breast ovarian cancer syndrome |
| TxGNN Prediction Score | 0.9989 |
| Evidence Level | L5 |
| Philippines Market Status | Listed in the Philippine National Formulary (PNF entries: 1) – FDA Philippines registration status is not included in this data |
| Number of PNF Entries | 1 |
| Recommended Decision | Proceed with Guardrails |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for megestrol acetate: "Several investigators have reported on the appetite enhancing property of megestrol acetate and its possible use in cachexia. The precise mechanism by which megestrol acetate produces effects in anorexia and cachexia is unknown at the present time." ([DailyMed: megestrol acetate prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2dc921d5-e423-4379-a345-151e87d13651), label version 2026-04-14; accessed 2026-11-19.) Based on known information, megestrol acetate is a synthetic progestin. It is thought to act through progesterone receptor signaling, promoting differentiation and suppressing proliferation of hormone-sensitive endometrial tumour cells.

The hormonal rationale is well supported. A randomized Phase 2 trial has also tested megestrol-containing hormonal therapy in advanced or recurrent disease.

This prediction should be read as confirmation of an existing use, not as a new therapeutic area.

---

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00729586](https://clinicaltrials.gov/study/NCT00729586) | Phase 2 | Completed | 73 | Randomized trial of temsirolimus alone versus temsirolimus plus hormonal therapy (megestrol acetate and tamoxifen) in advanced, persistent or recurrent endometrial carcinoma. Results are not summarized in the data compiled for this report. |

Megestrol is part of a combination regimen in this trial, so its individual effect cannot be separated out.

<!-- review:begin ph-lic-20261106-megestrol_acetate-2 -->

> **Review correction (2026-11-24)**: Originally stated: "Dosage form and approved indication are not recorded for this registration." Removed: its description of the Philippine products did not match the PNF data (the Philippine National Formulary as of 2026-11-06). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261106-megestrol_acetate-2 -->

---

<!-- review:begin ph-lt-20261225-megestrol_acetate-1 -->

## Clinical Trials Registered in the Philippines

This table lists interventional clinical trials registered on ClinicalTrials.gov that name Megestrol Acetate as a studied intervention and that have at least one trial site in the Philippines. It is not the same as the “Clinical Trial Evidence” section on this page: that section covers trials of the indications predicted by the model, with no country filter, while this table answers whether this drug has registered trials in the Philippines. Trial titles and site names are quoted from the registry entry and are not translated. A registered trial is not evidence that the drug works for that indication, and it does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial site in the Philippines | Period |
|------|------|------|------|------|------|------|
| [NCT00041275](https://clinicaltrials.gov/study/NCT00041275) | Megestrol in Treating Patients With Liver Cancer That Cannot Be Removed By Surgery | Phase 3 | Completed | 300 | Davao Doctors Hospital | 2002-05 – 2011-08 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]Philippines AND AREA[StudyType]INTERVENTIONAL); 1 trial found, 1 shown, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end ph-lt-20261225-megestrol_acetate-1 -->

## Philippines Market Information

<!-- licenses:begin -->

| PNF entry (active ingredient) | Routes in the PNF |
|------|------|
| Megestrol (as acetate) | Oral |

Source: Philippine National Formulary (PNF) Essential Medicines List, 8th Edition (as of 2 November 2022). PNF entries are formulary listings, not FDA Philippines registrations; FDA Philippines registration status is not included in this data.

<!-- licenses:end -->

---

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Hormonal (progestin) therapy, not a conventional cytotoxic agent |
| Myelosuppression Risk | Generally low; please refer to the package insert warnings and precautions |
| Emetogenicity Classification | Generally low; please refer to the package insert warnings and precautions |
| Monitoring Items | Blood glucose, blood pressure, liver and renal function, and signs of adrenal suppression (reported with megestrol therapy in the literature) |
| Handling Protection | Please refer to the package insert warnings and precautions, and follow local institutional policy |

---

## Safety Considerations

- **Disease associations from the knowledge graph (not label text):** Megestrol is linked to potential contraindications or cautions in hypertension, kidney disease, liver disease, gallbladder disease, hyperglycemia, diabetes mellitus and diabetic ketoacidosis, adrenocortical insufficiency (including Addison disease), pyoureter, male hypogonadism, eunuchism, premature menopause and androgen insensitivity syndrome. These need confirmation against the official label.
- **Drug Interactions:** The interaction screening returned 100 interactions, and the 20 shown are all moderate. Most involve diabetes medicines, such as metformin, pioglitazone, sitagliptin, semaglutide, insulin products, sulfonylureas and SGLT2 inhibitors. Blood glucose control may need closer monitoring when used together. Others include aprepitant and clarithromycin.

---

## Conclusion and Next Steps

**Decision: Proceed with Guardrails**

**Rationale:**
One completed randomized Phase 2 trial in endometrial cancer and a plausible hormonal mechanism support this indication. However, megestrol was tested only within a combination regimen.

**To proceed, the following is needed:**
- The official package insert (warnings and contraindications), which is currently missing
- Detailed mechanism of action data
- Trial results isolating the contribution of megestrol, or monotherapy data
- A glucose, blood pressure and adrenal function monitoring plan, especially for patients taking diabetes medicines

<!-- review:begin ph-lic-20261106-megestrol_acetate-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Trial results isolating the contribution of megestrol, or monotherapy data / Clarification of why the Philippines registration was cancelled, and of its dosage form and indication" Removed: it said the PNF entries were cancelled, discontinued, or not current, which did not match the PNF data (the Philippine National Formulary as of 2026-11-06). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261106-megestrol_acetate-1 -->

**Additional note:** Among the other predicted indications, ovarian cancer has the most supporting material, including Phase 2 studies of high-dose megestrol in previously treated disease. It shows only modest, limited activity, and is better treated as a separate research question.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Philippine National Formulary (PNF) data. Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "Clarification of why the Philippines registration was cancelled, and of its dosage form and indication" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-24 | Removed: "Dosage form and approved indication are not recorded for this registration" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-19 | "Detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: megestrol acetate prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2dc921d5-e423-4379-a345-151e87d13651) |
| 2026-12-25 | Registered trials in the Philippines: 1 (selected from ClinicalTrials.gov by the country of the trial site) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

