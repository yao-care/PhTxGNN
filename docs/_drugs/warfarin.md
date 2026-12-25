---
layout: default
title: Warfarin
parent: Model Prediction Only (L5)
nav_order: 359
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-20
monitor_inn: "Warfarin"
predicted_indications: ["heparin cofactor 2 deficiency", "factor 5 excess with spontaneous thrombosis", "antithrombin deficiency type 2", "thrombophilia", "rheumatoid arthritis", "breast fibrocystic disease", "benign mammary dysplasia"]
description: "Warfarin: predicted new indication Heparin cofactor 2 deficiency (evidence level L5). In the Philippines: 1 PNF entry"
---

# Warfarin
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

## Warfarin: Heparin cofactor 2 deficiency
{: .text-alpha }

## One-Sentence Summary

Warfarin is an oral anticoagulant (vitamin K antagonist), originally used to treat pulmonary embolism, thrombotic disease and intracranial embolism.
The TxGNN model predicts it may be effective for **Thrombophilia** (a state of increased clotting tendency), with **1 clinical trial** and **20 publications** currently supporting this direction.
Most of the evidence consists of reviews and case reports, and the new indication is very close to warfarin's existing uses, so it is not a truly novel repurposing.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Heparin cofactor 2 deficiency |
| TxGNN Prediction Score | 0.9987 |
| Evidence Level | L5 (one Phase 3 trial, but status unknown and not a direct warfarin-versus-control comparison; the data compilation conservatively rates it below L1) |
| Philippines Market Status | Listed in the Philippine National Formulary (PNF entries: 1) – FDA Philippines registration status is not included in this data |
| Number of PNF Entries | 1 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for warfarin: "Warfarin acts by inhibiting the synthesis of vitamin K-dependent clotting factors, which include Factors II, VII, IX, and X, and the anticoagulant proteins C and S. Vitamin K is an essential cofactor for the post ribosomal synthesis of the vitamin K-dependent clotting factors. Vitamin K promotes the biosynthesis of γ-carboxyglutamic acid residues in the proteins that are essential for biological activity." ([DailyMed: Jantoven (warfarin sodium) prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=19a69a72-ac5d-45d5-a94d-a5aaecbe4730), label version 2026-10-28; accessed 2026-11-19.) From known pharmacology, warfarin is a vitamin K antagonist. It reduces the synthesis of clotting factors II, VII, IX and X, which lowers the tendency of blood to clot. Its efficacy in venous thromboembolism and other thrombotic disease is well established, and mechanistically it may be applicable to inherited or acquired thrombophilia.

Thrombophilia is a state in which the blood clots too readily, so the original and predicted indications are closely related. Long-term anticoagulation to prevent recurrent venous thromboembolism is already standard practice for many patients with thrombophilia. This prediction therefore mostly confirms an existing clinical use rather than revealing a new one.

The other predictions are weaker. Heparin cofactor II deficiency and antithrombin deficiency type 2 are supported only by case reports. Factor V excess is supported by model prediction alone. Rheumatoid arthritis, fibrocystic breast disease and benign mammary dysplasia appear to be artifacts of drug-interaction co-occurrence, with no therapeutic rationale.

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00895505](https://clinicaltrials.gov/study/NCT00895505) | Phase 3 | Unknown | 300 | Tests whether D-dimer testing can tailor the duration of oral anticoagulation after an unprovoked deep vein thrombosis (randomized, controlled). It evaluates a guidance strategy, not warfarin itself in thrombophilia. |

For the other predicted indications, there are no relevant trials of warfarin as a treatment. The four Phase 1 trials listed under rheumatoid arthritis are drug-interaction studies in which warfarin was only a probe substrate.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [33141212](https://pubmed.ncbi.nlm.nih.gov/33141212/) | 2020 | Review | JAMA | Diagnosis and treatment of lower-limb venous thromboembolism; recurrence rates of 20-36% over 10 years |
| [39233011](https://pubmed.ncbi.nlm.nih.gov/39233011/) | 2024 | Review | J Thromb Haemost | ISTH communication on direct oral anticoagulants for secondary VTE prevention in severe thrombophilia; evidence is limited to cohort and single-centre studies |
| [39244017](https://pubmed.ncbi.nlm.nih.gov/39244017/) | 2024 | Review | Presse Med | Impact of thrombophilia on VTE management; factor V Leiden and prothrombin mutations are not clearly linked to recurrence |
| [32214817](https://pubmed.ncbi.nlm.nih.gov/32214817/) | 2020 | Cohort | Vasc Health Risk Manag | Prevalence and outcomes of thrombophilia in acute pulmonary embolism |
| [12871277](https://pubmed.ncbi.nlm.nih.gov/12871277/) | 2003 | Review | J Thromb Haemost | Management of thrombophilia; uncertainty about how test results should guide prolonged anticoagulation |
| [15706484](https://pubmed.ncbi.nlm.nih.gov/15706484/) | 2005 | Review | Semin Thromb Hemost | Inherited thrombophilia should not change the intensity of anticoagulant therapy |
| [7607583](https://pubmed.ncbi.nlm.nih.gov/7607583/) | 1995 | Case report | Haemostasis | Severe protein S deficiency; thrombosis not fully prevented by warfarin plus adjusted-dose heparin |
| [10718793](https://pubmed.ncbi.nlm.nih.gov/10718793/) | 2000 | Other | Br J Surg | Warfarin-induced skin necrosis is a rare complication (0.01-0.1%) |
| [3046272](https://pubmed.ncbi.nlm.nih.gov/3046272/) | 1988 | Other | Am Fam Physician | In cancer-associated coagulopathy (Trousseau's syndrome), heparin is preferred and warfarin does not seem beneficial |
| [14633797](https://pubmed.ncbi.nlm.nih.gov/14633797/) | 2003 | Other | Hematology Am Soc Hematol Educ Program | Diagnosis and treatment of thrombotic disorders |

Literature for other predicted indications is limited to case reports (for example heparin cofactor II deficiency, PMID 2214444, and antithrombin type IIB deficiency, PMID 29582922).

<!-- review:begin ph-lt-20261225-warfarin-1 -->

## Clinical Trials Registered in the Philippines

This table lists interventional clinical trials registered on ClinicalTrials.gov that name Warfarin as a studied intervention and that have at least one trial site in the Philippines. It is not the same as the “Clinical Trial Evidence” section on this page: that section covers trials of the indications predicted by the model, with no country filter, while this table answers whether this drug has registered trials in the Philippines. Trial titles and site names are quoted from the registry entry and are not translated. A registered trial is not evidence that the drug works for that indication, and it does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial site in the Philippines | Period |
|------|------|------|------|------|------|------|
| [NCT00781391](https://clinicaltrials.gov/study/NCT00781391) | Global Study to Assess the Safety and Effectiveness of Edoxaban (DU-176b) vs Standard Practice of Dosing With Warfarin in Patients With Atrial Fibrill… | Phase 3 | Completed | 21105 | Cebu · Cebu City · Davao City and 2 more | 2008-11 – 2013-05 |
| [NCT00412984](https://clinicaltrials.gov/study/NCT00412984) | Apixaban for the Prevention of Stroke in Subjects With Atrial Fibrillation | Phase 3 | Completed | 20976 | Local Institution | 2006-12-31 – 2011-05-25 |
| [NCT00262600](https://clinicaltrials.gov/study/NCT00262600) | Randomized Evaluation of Long Term Anticoagulant Therapy (RE-LY) With Dabigatran Etexilate | Phase 3 | Completed | 18113 | 1160.26.1421 Philippine General Hospital · 1160.26.1422 Manila Doctors Hospital · 1160.26.1424 The Medical City and 2 more | 2005-12 |
| [NCT00403767](https://clinicaltrials.gov/study/NCT00403767) | An Efficacy and Safety Study of Rivaroxaban With Warfarin for the Prevention of Stroke and Non-Central Nervous System Systemic Embolism in Patients Wi… | Phase 3 | Completed | 14269 | Cebuu City · Davao City · Iloilo City and 2 more | 2006-12 – 2010-09 |
| [NCT00986154](https://clinicaltrials.gov/study/NCT00986154) | Comparative Investigation of Low Molecular Weight (LMW) Heparin/Edoxaban Tosylate (DU176b) Versus (LMW) Heparin/Warfarin in the Treatment of Symptomat… | Phase 3 | Completed | 8292 | Pasig · Investigational Site 4800 · Investigational site 4801 and 1 more | 2009-10 – 2013-04 |
| [NCT00580216](https://clinicaltrials.gov/study/NCT00580216) | Evaluation of Weekly Idrabiotaparinux Sodium Versus Oral Adjusted-dose Warfarin to Prevent Stroke and Systemic Thromboembolic Events in Patients With… | Phase 3 | Terminated | 3773 | Sanofi-Aventis Investigational Site Number 608001 | 2007-12 – 2010-10 |
| [NCT00345618](https://clinicaltrials.gov/study/NCT00345618) | Clinical Study Assessing Idrabiotaparinux Sodium Injections Once-weekly in Pulmonary Embolism Therapeutic Approach | Phase 3 | Completed | 3202 | Sanofi-Aventis Administrative Office | 2006-06 – 2010-10 |
| [NCT00680186](https://clinicaltrials.gov/study/NCT00680186) | Phase III Study Testing Efficacy & Safety of Oral Dabigatran Etexilate vs Warfarin for 6 m Treatment for Acute Symp Venous Thromboembolism (VTE) | Phase 3 | Completed | 2589 | 1160.46.63005 Boehringer Ingelheim Investigational Site · 1160.46.63001 Boehringer Ingelheim Investigational Site · 1160.46.63003 Boehringer Ingelheim Investigational Site and 1 more | 2008-04 |
| [NCT00938730](https://clinicaltrials.gov/study/NCT00938730) | A Study Evaluating Safety and Tolerability of YM150 Compared to Warfarin in Subjects With Atrial Fibrillation | Phase 2 | Completed | 1280 | Iloilo City | 2009-06 – 2010-09 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]Philippines AND AREA[StudyType]INTERVENTIONAL); 9 trials found, 9 shown, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end ph-lt-20261225-warfarin-1 -->

## Philippines Market Information

<!-- licenses:begin -->

| PNF entry (active ingredient) | Routes in the PNF |
|------|------|
| Warfarin (as sodium salt) | Oral |

Source: Philippine National Formulary (PNF) Essential Medicines List, 8th Edition (as of 2 November 2022). PNF entries are formulary listings, not FDA Philippines registrations; FDA Philippines registration status is not included in this data.

<!-- licenses:end -->

## Cytotoxicity

Not applicable. Warfarin is not an antineoplastic drug, so this section is omitted.

## Safety Considerations

- **Contraindications (from the knowledge graph, not label text)**: Hypertension, liver failure and liver disease, gallbladder disease, congestive heart failure, hypothyroidism, nephrotic syndrome, impaired renal function, psychotic and other mental disorders, connective tissue disease, bone and cartilage disease, substance abuse or dependence, blood coagulation disease, hyperlipidemia, anemia, cholestasis, chronic diarrheal disease.
- **Drug Interactions**: 100 interactions were found in total. Notable examples:
  - **Major**: acetylsalicylic acid (aspirin), metronidazole.
  - **Moderate**: ranitidine, rabeprazole, doxycycline, metformin, amoxicillin, bupropion, aprepitant, mesalazine, chenodeoxycholic acid, and corticosteroids (hydrocortisone, dexamethasone, betamethasone, budesonide, triamcinolone).
  - **Minor**: acarbose, albiglutide, ascorbic acid.
- **Other safety signals from the literature**: Warfarin-induced skin necrosis is rare. Danazol and leflunomide have been reported to increase warfarin's anticoagulant effect and require dose adjustment.

Please refer to the package insert for label warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
- Thrombophilia is essentially an extension of warfarin's existing anticoagulant use, so the prediction is plausible but not novel. The only Phase 3 trial has unknown status and tests a D-dimer-guided strategy rather than warfarin itself, and the literature is mostly reviews and case reports.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the DOH-FDA Philippines (currently missing and a blocking gap for safety screening)
- Detailed mechanism of action data (for example from DrugBank)
- Direct comparative evidence (warfarin versus control or versus direct oral anticoagulants) in specific thrombophilia subtypes
- A safety monitoring plan (INR monitoring, interaction management) for the intended population

<!-- review:begin ph-lic-20261106-warfarin-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Detailed mechanism of action data (for example from DrugBank) / Clarification of why the Philippines registration was cancelled and whether another warfarin product is currently available" Removed: it said the PNF entries were cancelled, discontinued, or not current, which did not match the PNF data (the Philippine National Formulary as of 2026-11-06). The Quick Overview and the PNF entry table under Philippines Market Information show the current number of PNF entries. Source: [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/).

<!-- review:end ph-lic-20261106-warfarin-1 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official Philippine National Formulary (PNF) data. Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "Clarification of why the Philippines registration was cancelled and whether another warfarin product is currently available" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Philippine National Formulary (DOH)](https://pnf.doh.gov.ph/) |
| 2026-11-19 | "Detailed mechanism of action data is not currently available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Jantoven (warfarin sodium) prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=19a69a72-ac5d-45d5-a94d-a5aaecbe4730) |
| 2026-12-25 | Registered trials in the Philippines: 9 (selected from ClinicalTrials.gov by the country of the trial site) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

